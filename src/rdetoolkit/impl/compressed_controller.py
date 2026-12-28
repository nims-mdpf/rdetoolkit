from __future__ import annotations

import os
import re
import shutil
import tarfile
import zipfile
from pathlib import Path
from collections.abc import Callable, Iterable

import pandas as pd

from rdetoolkit._interrupt import is_run_interrupted
from rdetoolkit.exceptions import StructuredError
from rdetoolkit.impl._zip_encoding import extract_zip_with_encoding
from rdetoolkit.interfaces.filechecker import IArtifactPackageCompressor, ICompressedFileStructParser
from rdetoolkit.invoicefile import check_exist_rawfiles
from rdetoolkit.rdelogger import get_logger

logger = get_logger(__name__)


def _remove_best_effort(path: Path, remove: Callable[[Path], object], kind: str) -> bool:
    """Remove ``path``, logging an ordinary failure instead of raising it.

    Removal is best-effort, but the run interruption (3004) is the run being
    stopped, not a removal failure, so it always propagates (#635).

    Returns:
        Whether ``path`` was removed.
    """
    try:
        remove(path)
    except Exception as e:
        if is_run_interrupted(e):
            raise
        logger.warning(f"Failed to remove {kind} {path}: {e}")
        return False
    logger.debug(f"Removed {kind}: {path}")
    return True


class SystemFilesCleaner:
    """Utility class to clean up OS and application-specific files after extraction.

    This class identifies and removes system-generated files that should not be
    included in the processed data, such as .DS_Store (macOS), Thumbs.db (Windows),
    and temporary files from various applications.
    """

    # OS-specific files
    OS_PATTERNS = [
        "__MACOSX",  # macOS resource fork directory
        ".DS_Store",  # macOS directory metadata
        "Thumbs.db",  # Windows thumbnail cache
        "desktop.ini",  # Windows folder settings
        "$RECYCLE.BIN",  # Windows recycle bin
        ".Spotlight-V100",  # macOS Spotlight index
        ".Trashes",  # macOS trash folder
        ".fseventsd",  # macOS file system events
        ".TemporaryItems",  # macOS temporary items
        "System Volume Information",  # Windows system folder
    ]

    # Application temporary files
    APP_PATTERNS = [
        r"~\$.*\.(docx|xlsx|pptx|doc|xls|ppt)",  # MS Office temp files
        r"\.~lock\.",  # LibreOffice lock files
        r".*\.tmp$",  # General temp files
        r".*\.temp$",  # General temp files
        r".*\.swp$",  # Vim swap files
        r".*\.swo$",  # Vim swap files
        r".*\.swn$",  # Vim swap files
        r".*\.bak$",  # Backup files
        r".*~$",  # Editor backup files
        r".*\.pyc$",  # Python compiled files
    ]

    # Development and version control files
    DEV_PATTERNS = [
        ".git",
        ".svn",
        ".hg",
        ".bzr",
        ".gitignore",
        ".gitattributes",
        ".idea",  # IntelliJ IDEA
        ".vscode",  # Visual Studio Code
        "__pycache__",  # Python cache
        ".pytest_cache",  # Pytest cache
        ".tox",  # Tox test environments
        ".coverage",  # Coverage reports
        ".ipynb_checkpoints",  # Jupyter checkpoints
        "node_modules",  # Node.js modules
        ".sass-cache",  # Sass cache
    ]

    def __init__(self) -> None:
        """Initialize the SystemFilesCleaner with compiled regex patterns."""
        self.regex_patterns = []
        for pattern in self.APP_PATTERNS:
            try:
                self.regex_patterns.append(re.compile(pattern))
            except re.error as e:
                logger.warning(f"Invalid regex pattern '{pattern}': {e}")

    def is_excluded(self, file_path: Path) -> bool:
        """Check if a file or directory should be excluded.

        Args:
            file_path: Path to check

        Returns:
            True if the file/directory should be excluded, False otherwise
        """
        # Check against OS patterns (exact match in path parts)
        for pattern in self.OS_PATTERNS:
            if pattern in file_path.parts:
                return True
            if file_path.name == pattern:
                return True

        # Check against development patterns
        for pattern in self.DEV_PATTERNS:
            if pattern in file_path.parts or file_path.name == pattern:
                return True

        # Check against regex patterns
        str_path = str(file_path)
        return any(regex.search(str_path) for regex in self.regex_patterns)

    def clean_directory(self, directory: Path) -> list[Path]:
        """Remove all excluded files and directories from the given directory.

        Args:
            directory: Path to the directory to clean

        Returns:
            List of paths that were removed
        """
        removed_paths: list[Path] = []

        if not directory.exists() or not directory.is_dir():
            logger.warning(f"Directory does not exist or is not a directory: {directory}")
            return removed_paths

        # Collect all files and directories to remove
        to_remove_files = []
        to_remove_dirs = []

        for path in directory.rglob("*"):
            if self.is_excluded(path):
                if path.is_file() or path.is_symlink():
                    to_remove_files.append(path)
                elif path.is_dir():
                    to_remove_dirs.append(path)

        # Remove files first, then directories (deepest first)
        for file_path in to_remove_files:
            if _remove_best_effort(file_path, Path.unlink, "file"):
                removed_paths.append(file_path)
        for dir_path in sorted(to_remove_dirs, key=lambda p: -len(p.parts)):
            if _remove_best_effort(dir_path, shutil.rmtree, "directory"):
                removed_paths.append(dir_path)

        return removed_paths

    def get_excluded_patterns(self) -> dict[str, list[str]]:
        """Get all excluded patterns organized by category.

        Returns:
            Dictionary with categories as keys and pattern lists as values
        """
        return {
            "os_patterns": self.OS_PATTERNS,
            "app_patterns": self.APP_PATTERNS,
            "dev_patterns": self.DEV_PATTERNS,
        }


class CompressedFlatFileParser(ICompressedFileStructParser):
    """Parser for compressed flat files, providing functionality to read and extract the contents.

    This parser specifically deals with flat files that are compressed. It extracts the files
    and ensures they match the expected structure described in an excelinvoice.

    Attributes:
        xlsx_invoice (pd.DataFrame): DataFrame representing the expected structure or content description
            of the compressed files.
    """

    def __init__(self, xlsx_invoice: pd.DataFrame):
        self.xlsx_invoice = xlsx_invoice

    def read(self, zipfile: Path, target_path: Path) -> list[tuple[Path, ...]]:
        """Extracts the contents of the zipfile to the target path and checks their existence against the Excelinvoice.

        Args:
            zipfile (Path): Path to the compressed flat file to be read.
            target_path (Path): Destination directory where the zipfile will be extracted to.

        Returns:
            List[Tuple[Path, ...]]: A list of tuples containing file paths. Each tuple
            represents files from the compressed archive that matched the xlsx_invoice structure.
        """
        _extracted_files = self._unpacked(zipfile, target_path)
        return [(f,) for f in check_exist_rawfiles(self.xlsx_invoice, _extracted_files)]

    def _unpacked(self, zipfile: Path | str, target_dir: Path | str) -> list[Path]:
        if isinstance(target_dir, str):
            target_dir = Path(target_dir)
        self._extract_zip_with_encoding(zipfile, target_dir)

        # Clean up system files after extraction
        cleaner = SystemFilesCleaner()
        removed_paths = cleaner.clean_directory(target_dir)
        if removed_paths:
            logger.info(f"Removed {len(removed_paths)} system/temporary files after extraction")

        # Sorted: the directory listing order differs between filesystems (and
        # between runner images), and the first raw file of a tile decides
        # ``${filename}``; the tile contents must not depend on it.
        return sorted(f for f in target_dir.glob("**/*") if f.is_file() and not self._is_excluded(f))

    def _extract_zip_with_encoding(self, zip_path: Path | str, extract_path: Path | str) -> None:
        """Extracts a ZIP file, handling filenames with a specified encoding to prevent garbled text.

        This function attempts to detect and correct the encoding of filenames within the ZIP file to ensure they are extracted with the correct filenames, avoiding issues with garbled text due to encoding mismatches.

        Args:
            zip_path (Path | str): The path to the ZIP file to be extracted.
            extract_path (Path | str): The directory where the contents of the ZIP file will be extracted.

        Example:
            >>> zip_path = 'path/to/your/archive.zip'
            >>> extract_path = 'path/to/extract/directory'
            >>> self._extract_zip_with_encoding(zip_path, extract_path)
        """
        extract_zip_with_encoding(zip_path, extract_path)

    def _is_excluded(self, file: Path) -> bool:
        """Checks a specific file pattern to determine whether it should be excluded.

        This method checks if the file matches any of the predefined excluded patterns or regex.
        The excluded patterns are `__MACOSX` and `.DS_Store`.
        The excluded regex matches any file that starts with `~$` and ends with `.docx`, `.xlsx`, or `.pptx`.

        Args:
            file (Path): The file to check.

        Returns:
            bool: True if the file should be excluded, False otherwise.

        Rules:
            Specifically, the files to be excluded are:

            - Files containing "__MACOSX" or ".DS_Store" in their paths.
            - Files starting with "~$" and ending with ".docx", ".xlsx", or ".pptx".
        """
        excluded_patterns = ["__MACOSX", ".DS_Store"]
        excluded_regex = re.compile(r"~\$.*\.(docx|xlsx|pptx)")
        return any(pattern in file.parts for pattern in excluded_patterns) or bool(excluded_regex.search(str(file)))


class CompressedFolderParser(ICompressedFileStructParser):
    """Parser for compressed folders, extracting contents and ensuring they match an expected structure.

    This parser is specifically designed for compressed folders. It extracts the content
    and verifies against a provided xlsx invoice structure.

    Attributes:
        xlsx_invoice (pd.DataFrame): DataFrame representing the expected structure or content description
            of the compressed folder contents.
    """

    def __init__(self, xlsx_invoice: pd.DataFrame):
        self.xlsx_invoice = xlsx_invoice

    def read(self, zipfile: Path, target_path: Path) -> list[tuple[Path, ...]]:
        """Extracts the contents of the zipfile and returns validated file paths.

        Args:
            zipfile (Path): Path to the compressed folder to be read.
            target_path (Path): Destination directory where the zipfile will be extracted.

        Returns:
            List[Tuple[Path, ...]]: A list of tuples containing file paths that have been
            validated based on unique directory names.
        """
        _ = self._unpacked(zipfile, target_path)
        safe_verification_files = self.validation_uniq_fspath(target_path, exclude_names=["invoice_org.json"])
        return [tuple(f) for f in safe_verification_files.values()]

    def _unpacked(self, zipfile: Path | str, target_dir: Path | str) -> list[Path]:
        if isinstance(target_dir, str):
            target_dir = Path(target_dir)
        self._extract_zip_with_encoding(zipfile, target_dir)

        cleaner = SystemFilesCleaner()
        removed_paths = cleaner.clean_directory(target_dir)
        if removed_paths:
            logger.info(f"Removed {len(removed_paths)} system/temporary files after extraction")

        # Sorted: the directory listing order differs between filesystems (and
        # between runner images), and the first raw file of a tile decides
        # ``${filename}``; the tile contents must not depend on it.
        return sorted(f for f in target_dir.glob("**/*") if f.is_file() and not self._is_excluded(f))

    def _extract_zip_with_encoding(self, zip_path: Path | str, extract_path: Path | str) -> None:
        """Extracts a ZIP file, handling filenames with a specified encoding to prevent garbled text.

        This function attempts to detect and correct the encoding of filenames within the ZIP file to ensure they are extracted with the correct filenames, avoiding issues with garbled text due to encoding mismatches.

        Args:
            zip_path (Path | str): The path to the ZIP file to be extracted.
            extract_path (Path | str): The directory where the contents of the ZIP file will be extracted.

        Example:
            >>> zip_path = 'path/to/your/archive.zip'
            >>> extract_path = 'path/to/extract/directory'
            >>> self._extract_zip_with_encoding(zip_path, extract_path)
        """
        extract_zip_with_encoding(zip_path, extract_path)

    def _is_excluded(self, file: Path) -> bool:
        """Checks a specific file pattern to determine whether it should be excluded.

        This method checks if the file matches any of the predefined excluded patterns or regex.
        The excluded patterns are `__MACOSX` and `.DS_Store`.
        The excluded regex matches any file that starts with `~$` and ends with `.docx`, `.xlsx`, or `.pptx`.

        Args:
            file (Path): The file to check.

        Returns:
            bool: True if the file should be excluded, False otherwise.

        Rules:
            Specifically, the files to be excluded are:

            - Files containing "__MACOSX" or ".DS_Store" in their paths.
            - Files starting with "~$" and ending with ".docx", ".xlsx", or ".pptx".
        """
        excluded_patterns = ["__MACOSX", ".DS_Store"]
        excluded_regex = re.compile(r"~\$.*\.(docx|xlsx|pptx)")
        return any(pattern in file.parts for pattern in excluded_patterns) or bool(excluded_regex.search(str(file)))

    def validation_uniq_fspath(self, target_path: str | Path, exclude_names: list[str]) -> dict[str, list[Path]]:
        """Check if there are any non-unique directory names under the target directory.

        Args:
            target_path (str | Path): The directory path to scan
            exclude_names (list[str]): Excluded files

        Raises:
            StructuredError: An exception is raised when duplicate directory names are detected

        Returns:
            dict[str, Path]: Returns the unique directory names and a list of files under each directory

        Note:
            This function checks for the existence of folders with the same name,
            differing only in case (e.g., 'folder1' and 'Folder1'). In a Unix-based filesystem,
            such folders can coexist when creating a zip file. However, Windows does not allow
            for this coexistence when downloading and unzipping the file, leading to an unzip
            failure in my environment. Therefore, it's necessary to check for folders whose names
            differ only in case.
        """
        verification_files: dict[str, list[Path]] = {}
        unique_dirname_set = set()
        for d, dirs, fnames in os.walk(target_path):
            # Walk and group in sorted order so the tile tuples (and their first
            # raw file) do not depend on the filesystem's listing order.
            dirs.sort()
            if not fnames:
                continue
            # check file
            _filered_paths = [Path(d) / Path(f) for f in sorted(fnames) if f not in exclude_names]
            for f in _filered_paths:
                if str(f).lower() in unique_dirname_set:
                    emsg = "ERROR: folder paths and file paths stored in a zip file must always have unique names."
                    raise StructuredError(emsg)
                unique_dirname_set.add(str(f).lower())

            # check folder
            lower_dir = str(d).lower()
            if lower_dir in unique_dirname_set:
                emsg = "ERROR: folder paths and file paths stored in a zip file must always have unique names."
                raise StructuredError(emsg)
            unique_dirname_set.add(lower_dir)
            verification_files[lower_dir] = _filered_paths

        return verification_files


def parse_compressedfile_mode(
    xlsx_invoice: pd.DataFrame,
) -> ICompressedFileStructParser:
    """Parses the mode of a compressed file and returns the corresponding parser object.

    Args:
        xlsx_invoice (pandas.DataFrame): The invoice data in Excel format.

    Returns:
        ICompressedFileStructParser: An instance of the compressed file structure parser.
    """
    if "data_file_names/name" in xlsx_invoice.columns:
        # File Mode
        return CompressedFlatFileParser(xlsx_invoice)
    return CompressedFolderParser(xlsx_invoice)


BUILTIN_EXCLUDED_DIR_NAMES = frozenset({"venv", "site-packages"})
"""Directory names the built-in artifact exclusion drops, besides hidden entries."""


def is_builtin_artifact_exclusion(rel_path: str) -> bool:
    """Whether the built-in rule excludes ``rel_path`` (relative to the source directory).

    The rule matches path components only: a component that starts with ``.``
    (``.git``, ``.env``, ``.venv``) or is named ``venv`` / ``site-packages``.
    Components above the source directory never take part (#787).
    """
    return any(part.startswith(".") or part in BUILTIN_EXCLUDED_DIR_NAMES for part in Path(rel_path).parts)


class _ArtifactPackageCompressor(IArtifactPackageCompressor):
    r"""Shared walk and exclusion logic for the artifact archivers.

    ``exclude_patterns`` are regular expressions searched against each path
    relative to ``source_dir``. They also see a separator before a top-level
    entry, so ``/tests/`` matches a top-level ``tests`` directory, while ``^``
    and ``\A`` match only at the start of the relative path.
    ``builtin_exclusions`` additionally applies :func:`is_builtin_artifact_exclusion`.

    The output archive, ``skip_paths`` and file links whose target is outside
    ``source_dir`` are never archived. ``skipped_links`` holds the relative
    paths of the links left out by the last :meth:`archive` call.
    """

    def __init__(
        self,
        source_dir: str | Path,
        exclude_patterns: list[str],
        *,
        builtin_exclusions: bool = False,
        skip_paths: Iterable[str | Path] = (),
    ) -> None:
        self.source_dir = Path(source_dir)
        self._exclude_patterns = [re.compile(pattern) for pattern in exclude_patterns]
        self.builtin_exclusions = builtin_exclusions
        self.skip_paths = [Path(path) for path in skip_paths]
        self.skipped_links: list[Path] = []

    @property
    def exclude_patterns(self) -> list[str]:
        """Get the list of exclude patterns."""
        return [pattern.pattern for pattern in self._exclude_patterns]

    @exclude_patterns.setter
    def exclude_patterns(self, patterns: list[str]) -> None:
        """Set the list of exclude patterns."""
        self._exclude_patterns = [re.compile(pattern) for pattern in patterns]

    def _is_excluded(self, rel_path: str) -> bool:
        if self.builtin_exclusions and is_builtin_artifact_exclusion(rel_path):
            return True
        # Patterns were searched against absolute paths before #787, so an unanchored
        # pattern such as "/tests/" must still see a separator before a top-level entry.
        # Searching from pos=1 keeps "^" and "\A" from matching at that separator.
        rooted_path = "_" + os.sep + rel_path
        return any(pattern.search(rel_path) or pattern.search(rooted_path, 1) for pattern in self._exclude_patterns)

    def _collect_files(self, output: str | Path) -> list[tuple[str, str]]:
        """Return ``(file_path, rel_path)`` pairs to archive into ``output``.

        Raises:
            StructuredError: When case-insensitive duplicate paths are detected
        """
        source_root = self.source_dir.resolve()
        generated = {Path(path).resolve() for path in (output, *self.skip_paths)}
        self.skipped_links = []
        seen_lower: set[str] = set()
        collected: list[tuple[str, str]] = []
        for root, dirs, files in os.walk(self.source_dir):
            rel_root = os.path.relpath(root, self.source_dir)
            rel_root = "" if rel_root == os.curdir else rel_root
            dirs[:] = [d for d in dirs if not self._is_excluded(os.path.join(rel_root, d))]

            for file in files:
                rel_path = os.path.join(rel_root, file)
                if self._is_excluded(rel_path):
                    continue

                target = Path(root, file).resolve()
                if target in generated:
                    continue
                if not target.is_relative_to(source_root):
                    self.skipped_links.append(Path(rel_path))
                    continue

                lower_path = rel_path.lower()
                if lower_path in seen_lower:
                    emsg = f"ERROR: Case-insensitive duplicate path detected: {rel_path}"
                    raise StructuredError(emsg)

                seen_lower.add(lower_path)
                collected.append((os.path.join(root, file), rel_path))
        return collected


class ZipArtifactPackageCompressor(_ArtifactPackageCompressor):

    def archive(self, output_zip: str | Path) -> list[Path]:
        """Archives the source directory into a zip file with case-insensitive path validation.

        Args:
            output_zip: Path to the output zip file

        Returns:
            Paths (relative to the source directory) of the archived files

        Raises:
            StructuredError: When case-insensitive duplicate paths are detected
        """
        files_to_zip = self._collect_files(output_zip)
        with zipfile.ZipFile(output_zip, "w", zipfile.ZIP_DEFLATED) as zipf:
            for file_path, rel_path in files_to_zip:
                zipf.write(file_path, rel_path)
        return [Path(rel_path) for _, rel_path in files_to_zip]


class TarGzArtifactPackageCompressor(_ArtifactPackageCompressor):

    def archive(self, output_tar: str | Path) -> list[Path]:
        """Archives the source directory into a tar.gz file with case-insensitive path validation.

        Args:
            output_tar: Path to the output tar.gz file

        Returns:
            Paths (relative to the source directory) of the archived files

        Raises:
            StructuredError: When case-insensitive duplicate paths are detected
        """
        files_to_targz = self._collect_files(output_tar)
        with tarfile.open(output_tar, "w:gz") as tar:
            for file_path, rel_path in files_to_targz:
                tar.add(file_path, arcname=rel_path)
        return [Path(rel_path) for _, rel_path in files_to_targz]


# Dispatch table for archive format to archiver class mapping
_ARCHIVE_FORMAT_REGISTRY: dict[str, type[_ArtifactPackageCompressor]] = {
    "zip": ZipArtifactPackageCompressor,
    "tar.gz": TarGzArtifactPackageCompressor,
    "targz": TarGzArtifactPackageCompressor,
    "tgz": TarGzArtifactPackageCompressor,
}


def get_artifact_archiver(
    fmt: str,
    source_dir: str | Path,
    exclude_patterns: list[str],
    *,
    builtin_exclusions: bool = False,
    skip_paths: Iterable[str | Path] = (),
) -> _ArtifactPackageCompressor:
    """Factory function to get the appropriate archiver based on the format.

    Args:
        fmt (str): The format of the archive (e.g., 'zip', 'tar.gz').
        source_dir (str | Path): The source directory to be archived.
        exclude_patterns (list[str]): Regular expressions searched against each path relative to ``source_dir``.
        builtin_exclusions (bool): Also drop hidden entries, ``venv`` and ``site-packages`` path components.
        skip_paths (Iterable[str | Path]): Files never archived, such as a report written next to the archive.

    Returns:
        _ArtifactPackageCompressor: An instance of the appropriate archiver class.

    Raises:
        ValueError: If the format is not supported.
    """
    archiver_class = _ARCHIVE_FORMAT_REGISTRY.get(fmt.lower())
    if archiver_class is None:
        emsg = "Unsupported archive format. Use 'zip' or 'tar.gz'."
        raise ValueError(emsg)
    return archiver_class(source_dir, exclude_patterns, builtin_exclusions=builtin_exclusions, skip_paths=skip_paths)
