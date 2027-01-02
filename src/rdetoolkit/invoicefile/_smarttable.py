"""SmartTable file handling.

This module provides the SmartTableFile class for processing SmartTable
files, which are used in extended_mode for intelligent tabular data handling.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import TYPE_CHECKING

from rdetoolkit.exceptions import StructuredError
from rdetoolkit.invoicefile._helpers import _ensure_pandas
from rdetoolkit.rdelogger import get_logger

if TYPE_CHECKING:
    from collections.abc import Iterable

    import pandas as pd

logger = get_logger(__name__)


def _normalize_reference(reference: str) -> str:
    """Return an inputdata cell value as a relative POSIX path without surrounding separators."""
    return reference.replace("\\", "/").strip("/")


def match_folders(reference: str, relative_paths: Iterable[str]) -> list[str]:
    r"""Return the folders of an archive that an inputdata cell value names.

    The folders of an archive are the parent directories of its files, so a
    folder without files is never returned. The caller decides what the number
    of results means: none is a missing reference, one is the folder to expand
    with :func:`list_folder_files`, more than one is an ambiguous reference.

    Args:
        reference: Cell value as written in the table. Surrounding ``/`` and
            ``\`` are ignored and ``\`` is read as ``/``.
        relative_paths: Paths of the archive's files relative to the archive
            root, with ``/`` separators.

    Returns:
        Paths of the matching folders relative to the archive root, sorted.

    Example:
        >>> match_folders("folder1/", ["wrap/folder1/a.txt", "wrap/folder2/c.txt"])
        ['wrap/folder1']
    """
    target = _normalize_reference(reference)
    if not target:
        return []
    folders = {
        parent.as_posix()
        for relative_path in relative_paths
        for parent in PurePosixPath(relative_path).parents
        if parent.name
    }
    # Compare whole path components: "folder1" names "wrap/folder1" but not "xfolder1".
    return sorted(folder for folder in folders if folder == target or folder.endswith(f"/{target}"))


def list_folder_files(folder: str, relative_paths: Iterable[str]) -> list[str]:
    """Return the files below a folder of an archive, subfolders included.

    Args:
        folder: Folder path relative to the archive root, as returned by
            :func:`match_folders`.
        relative_paths: Paths of the archive's files relative to the archive
            root, with ``/`` separators.

    Returns:
        Paths of the files below the folder, each once, ordered by comparing
        path components (``a/y.txt`` comes before ``a-b/x.txt``).

    Example:
        >>> list_folder_files("folder1", ["folder1/sub/c.txt", "folder1/a.txt", "folder10/b.txt"])
        ['folder1/a.txt', 'folder1/sub/c.txt']
    """
    prefix = f"{folder}/"
    members = {relative_path for relative_path in relative_paths if relative_path.startswith(prefix)}
    return sorted(members, key=lambda relative_path: PurePosixPath(relative_path).parts)


@dataclass
class _ReferenceProblems:
    """inputdata references that could not be resolved, collected over all rows.

    Attributes:
        missing: ``(row number, column, cell value)`` for values that name
            neither a file nor a folder.
        ambiguous: ``(row number, column, cell value, matching folders)`` for
            values that name more than one folder.
    """

    missing: list[tuple[int, str, str]] = field(default_factory=list)
    ambiguous: list[tuple[int, str, str, tuple[str, ...]]] = field(default_factory=list)


class SmartTableFile:
    """Handles SmartTable files (Excel/CSV/TSV) for invoice generation.

    This class reads table files containing metadata and maps them to invoice structure
    according to SmartTable format specifications. The first row (display names) is
    skipped, and the second row is used as the mapping key headers.
    """

    def __init__(self, smarttable_path: Path):
        """Initialize SmartTableFile with the path to the table file.

        Args:
            smarttable_path: Path to the SmartTable file (.xlsx, .csv, .tsv)

        Raises:
            StructuredError: If file format is not supported or file doesn't exist.
        """
        self.smarttable_path = smarttable_path
        self._validate_file()
        self._data: pd.DataFrame | None = None

    def _validate_file(self) -> None:
        """Validate the SmartTable file format and existence."""
        if not self.smarttable_path.exists():
            error_msg = f"SmartTable file not found: {self.smarttable_path}"
            raise StructuredError(error_msg)

        supported_extensions = [".xlsx", ".csv", ".tsv"]
        if self.smarttable_path.suffix.lower() not in supported_extensions:
            error_msg = f"Unsupported file format: {self.smarttable_path.suffix}. Supported formats: {supported_extensions}"
            raise StructuredError(error_msg)

        if not self.smarttable_path.name.startswith("smarttable_"):
            error_msg = f"Invalid naming convention: {self.smarttable_path.name}. File must start with 'smarttable_'"
            raise StructuredError(error_msg)

    def read_table(self) -> pd.DataFrame:
        """Read the SmartTable file and return as DataFrame.

        The first row (display names) is skipped, and the second row is used
        as column headers (mapping keys).

        Returns:
            DataFrame containing the table data with mapping key headers.

        Raises:
            StructuredError: If file reading fails or format is invalid.
        """
        if self._data is not None:
            return self._data

        pd = _ensure_pandas()
        try:
            if self.smarttable_path.suffix.lower() == ".xlsx":
                # Read Excel file, skip first row (display names), use second row as header
                self._data = pd.read_excel(self.smarttable_path, sheet_name=0, dtype=str, skiprows=[0], header=0)
            elif self.smarttable_path.suffix.lower() == ".csv":
                # Read CSV file, skip first row (display names), use second row as header
                self._data = pd.read_csv(self.smarttable_path, dtype=str, skiprows=[0], header=0)
            elif self.smarttable_path.suffix.lower() == ".tsv":
                # Read TSV file, skip first row (display names), use second row as header
                self._data = pd.read_csv(self.smarttable_path, sep="\t", dtype=str, skiprows=[0], header=0)

            if self._data is None:
                error_msg = (
                    "Unsupported SmartTable file extension: "
                    f"{self.smarttable_path.suffix}"
                )
                raise StructuredError(error_msg)

            mapping_prefixes = ["basic/", "custom/", "sample/", "meta/", "inputdata"]
            has_mapping_keys = any(
                any(col.startswith(prefix) for prefix in mapping_prefixes)
                for col in self._data.columns
            )
            if not has_mapping_keys:
                error_msg = "SmartTable file must have mapping keys with prefixes: basic/, custom/, sample/, meta/, inputdata"
                raise StructuredError(error_msg)

            return self._data

        except Exception as e:
            if isinstance(e, StructuredError):
                raise
            error_msg = f"Failed to read SmartTable file {self.smarttable_path}: {str(e)}"
            raise StructuredError(error_msg) from e

    def generate_row_csvs_with_file_mapping(
        self,
        output_dir: Path,
        extracted_files: list[Path] | None = None,
        *,
        extract_root: Path | None = None,
    ) -> list[tuple[Path, tuple[Path, ...]]]:
        """Generate individual CSV files for each row with file mapping.

        This method creates a CSV file for each data row and maps inputdata<N> columns
        to actual file paths from extracted zip files.

        Each non-empty inputdata<N> value is resolved as a file first. A value that
        matches no file is resolved as a folder of the zip when ``extract_root`` is
        given: the folder's files, subfolders included, take the place of the value
        in path order. A value that matches neither is a missing reference.

        Files with the same name are all kept in the row, as in ExcelInvoice folder
        mode. Raw storage copies files under their file name, so only the last of
        them in row order remains there.

        Args:
            output_dir: Directory to save individual CSV files.
            extracted_files: List of extracted files from zip (optional).
            extract_root: Directory the zip was extracted into. Folder references
                are resolved relative to it; without it no value is read as a folder.

        Returns:
            List of tuples where each tuple contains:
            - Path to the generated CSV file
            - Tuple of related file paths based on inputdata<N> columns

        Raises:
            StructuredError: If CSV generation or file mapping fails, a value
                names neither a file nor a folder, or a value names more than
                one folder.
        """
        data = self.read_table()
        csv_file_mappings = []
        problems = _ReferenceProblems()
        zip_was_uploaded = extracted_files is not None

        pd = _ensure_pandas()
        try:
            output_dir.mkdir(parents=True, exist_ok=True)
            inputdata_columns = [col for col in data.columns if col.startswith("inputdata")]
            available_files = extracted_files if extracted_files is not None else []
            files_by_relative_path = self._index_by_relative_path(available_files, extract_root)

            for idx, row in data.iterrows():
                # New naming convention: smarttable_<original_filename>_XXXX.csv
                csv_filename = f"f{self.smarttable_path.stem}_{idx:04d}.csv"
                csv_path = output_dir / csv_filename

                single_row_df = pd.DataFrame([row], columns=data.columns)
                single_row_df.to_csv(csv_path, index=False)

                # Map inputdata<N> values to actual file paths
                references = [
                    (col, str(row[col]))
                    for col in inputdata_columns
                    if not (pd.isna(row[col]) or row[col] == "")
                ]
                related_files = self._resolve_row_references(
                    self._to_smarttable_row_number(idx),
                    references,
                    available_files,
                    files_by_relative_path,
                    problems,
                )

                csv_file_mappings.append((csv_path, tuple(related_files)))

            self._raise_for_reference_problems(problems, zip_was_uploaded=zip_was_uploaded)
            return csv_file_mappings

        except StructuredError:
            raise
        except Exception as e:
            error_msg = f"Failed to generate CSV files with file mapping: {str(e)}"
            raise StructuredError(error_msg) from e

    def _index_by_relative_path(
        self,
        extracted_files: list[Path],
        extract_root: Path | None,
    ) -> dict[str, Path]:
        """Map each extracted file's path relative to the extraction root to the file.

        Returns an empty mapping when no extraction root is known, which turns
        folder resolution off. A file listed more than once is kept once.
        """
        if extract_root is None:
            return {}
        files_by_relative_path: dict[str, Path] = {}
        for file_path in extracted_files:
            if extract_root in file_path.parents:
                files_by_relative_path.setdefault(file_path.relative_to(extract_root).as_posix(), file_path)
        return files_by_relative_path

    def _resolve_row_references(
        self,
        row_number: int,
        references: list[tuple[str, str]],
        extracted_files: list[Path],
        files_by_relative_path: dict[str, Path],
        problems: _ReferenceProblems,
    ) -> list[Path]:
        """Resolve the inputdata values of one row to files, in column order.

        Args:
            row_number: SmartTable display row number, used in problem reports.
            references: ``(column, cell value)`` for each non-empty inputdata cell.
            extracted_files: Files extracted from the uploaded zip.
            files_by_relative_path: Extracted files by path relative to the
                extraction root; empty when folder resolution is off.
            problems: Collector the unresolved references of this row are added to.

        Returns:
            The files of the row. A folder contributes its files at the position
            of its cell.
        """
        related_files: list[Path] = []
        for column, reference in references:
            matching_file = self._find_file_by_relative_path(reference, extracted_files)
            if matching_file:
                related_files.append(matching_file)
                continue

            folders = match_folders(reference, files_by_relative_path)
            if len(folders) == 1:
                related_files.extend(
                    files_by_relative_path[relative_path]
                    for relative_path in list_folder_files(folders[0], files_by_relative_path)
                )
            elif folders:
                problems.ambiguous.append((row_number, column, reference, tuple(folders)))
            else:
                problems.missing.append((row_number, column, reference))
        return related_files

    def _raise_for_reference_problems(self, problems: _ReferenceProblems, *, zip_was_uploaded: bool) -> None:
        """Log every unresolved reference, then raise for the first one.

        All rows are resolved before this is called, so the log lists every
        problem of the table. A missing reference is raised before an ambiguous
        folder.
        """
        if problems.ambiguous:
            logger.error(
                "SmartTable references folders that match more than one folder in the uploaded zip:\n%s",
                "\n".join(
                    f"row {row_number}: {self._sanitize_text(column)}={self._sanitize_text(reference)}"
                    f" -> {', '.join(self._sanitize_text(folder) for folder in folders)}"
                    for row_number, column, reference, folders in problems.ambiguous
                ),
            )

        if problems.missing:
            self._raise_missing_reference_error(problems.missing, zip_was_uploaded=zip_was_uploaded)
        if problems.ambiguous:
            row_number, column, reference, _ = problems.ambiguous[0]
            error_msg = (
                f"SmartTable row {row_number} references folder that matches multiple folders in uploaded zip: "
                f"{self._sanitize_text(column)}={self._basename_for_message(reference)}"
            )
            raise StructuredError(error_msg, eobj=problems.ambiguous)

    def _find_file_by_relative_path(self, relative_path: str, extracted_files: list[Path]) -> Path | None:
        """Find extracted file by relative path.

        Args:
            relative_path: Relative path from inputdata<N> column.
            extracted_files: List of extracted files.

        Returns:
            Path to the matching file or None if not found.
        """
        # Normalize the relative path (remove leading/trailing slashes)
        normalized_path = relative_path.strip("/\\")

        for file_path in extracted_files:
            file_str = str(file_path)

            if file_str.replace("\\", "/").endswith(normalized_path.replace("\\", "/")):
                return file_path

            # Also check by exact relative path match
            # Extract relative part after temp directory
            path_parts = file_path.parts
            min_parts = 2  # at least temp/file
            if len(path_parts) >= min_parts:
                relative_part = "/".join(path_parts[-len(Path(normalized_path).parts):])
                if relative_part == normalized_path.replace("\\", "/"):
                    return file_path
        return None

    def _to_smarttable_row_number(self, data_row_index: int) -> int:
        """Convert a zero-based data row index to a SmartTable display row number."""
        first_data_row_number = 3
        return int(data_row_index) + first_data_row_number

    def _raise_missing_reference_error(
        self,
        missing_references: list[tuple[int, str, str]],
        *,
        zip_was_uploaded: bool,
    ) -> None:
        """Raise a user-facing error for unresolved inputdata references."""
        logger.error(
            self._missing_reference_log_message(zip_was_uploaded),
            self._format_missing_references_for_log(missing_references),
        )
        first_row_number, first_column, first_path = missing_references[0]
        first_column_label = self._sanitize_text(first_column)
        first_basename = self._basename_for_message(first_path)
        if zip_was_uploaded:
            error_msg = (
                "SmartTable row "
                f"{first_row_number} references missing file in uploaded zip: "
                f"{first_column_label}={first_basename}"
            )
        else:
            error_msg = (
                "SmartTable row "
                f"{first_row_number} references {first_column_label}={first_basename} "
                "but no zip was uploaded"
            )
        raise StructuredError(error_msg, eobj=missing_references)

    def _missing_reference_log_message(self, zip_was_uploaded: bool) -> str:
        """Return the summary log message for unresolved inputdata references."""
        if zip_was_uploaded:
            return "SmartTable references files missing from the uploaded zip:\n%s"
        return "SmartTable references inputdata files but no zip was uploaded:\n%s"

    def _format_missing_references_for_log(self, missing_references: list[tuple[int, str, str]]) -> str:
        """Render missing references as a control-character-safe log payload."""
        return "\n".join(
            "row "
            f"{row_number}: {self._sanitize_text(column)}={self._sanitize_text(relative_path)}"
            for row_number, column, relative_path in missing_references
        )

    def _basename_for_message(self, relative_path: str) -> str:
        """Return a short filename for user-facing error messages."""
        normalized_path = relative_path.strip().strip("/\\").replace("\\", "/")
        if not normalized_path:
            return self._sanitize_text(relative_path)
        return self._sanitize_text(Path(normalized_path).name)

    def _sanitize_text(self, value: str) -> str:
        """Escape control characters before including user-provided text in logs/messages."""
        replacements = {
            "\n": "\\n",
            "\r": "\\r",
            "\t": "\\t",
        }
        return "".join(
            replacements.get(char, char if char.isprintable() else f"\\x{ord(char):02x}")
            for char in value
        )
