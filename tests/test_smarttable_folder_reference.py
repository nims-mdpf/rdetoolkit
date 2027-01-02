"""SmartTable ``inputdataN`` cells can name a folder in the uploaded zip (Issue #789).

A non-empty ``inputdataN`` cell is resolved as a file first (unchanged). Only when
no file matches is it resolved as a folder, which expands to every file below
that folder. A cell that matches neither keeps the existing missing-reference
error.

Equivalence Partitioning:
| API | Input/State Partition | Rationale | Expected Outcome | Test ID |
| --- | --- | --- | --- | --- |
| `match_folders` | Reference equals a folder path, with or without surrounding separators | The same folder can be written several ways | That folder is returned | `TC-EP-001` |
| `match_folders` | Reference names a folder below a wrapper folder | A zip often has one top folder around its contents | The nested folder is returned | `TC-EP-002` |
| `match_folders` | Two folders share the referenced name | A choice between them would be a guess | Both are returned so the caller can reject the reference | `TC-EP-003` |
| `match_folders` | Reference matches no folder | Nothing to expand | Empty list | `TC-EP-004` |
| `list_folder_files` | Folder with files and subfolders | The whole folder belongs to one tile | Every file below it, ordered by path | `TC-EP-005` |
| `SmartTableFile.generate_row_csvs_with_file_mapping` | Cell names a folder | The feature itself | The folder's files replace the cell, in path order | `TC-EP-006` |
| `SmartTableFile.generate_row_csvs_with_file_mapping` | File cells and folder cells in one table and in one row | No table-wide mode exists | Each cell is resolved on its own; column order is kept | `TC-EP-007` |
| `SmartTableFile.generate_row_csvs_with_file_mapping` | Value matches a file and a folder | Inputs that work today must not change | The file wins | `TC-EP-008` |
| `SmartTableFile.generate_row_csvs_with_file_mapping` | Folder name found in two places | Ambiguous reference | `StructuredError` naming row, column and basename | `TC-EP-009` |
| `SmartTableFile.generate_row_csvs_with_file_mapping` | Folder expansion puts two files with one name in a tile | Instruments reuse file names per measurement folder | Accepted: the tile holds every file | `TC-EP-010` |
| `SmartTableFile.generate_row_csvs_with_file_mapping` | Value matches neither a file nor a folder | Existing contract | The existing missing-reference message, unchanged | `TC-EP-011` |
| `SmartTableChecker.parse` | Zip holds a folder without files | An empty folder gives a tile nothing | Missing-reference error | `TC-EP-012` |
| `rdetoolkit.workflows.run` | Folder row and file row in one table | End-to-end acceptance | The callback gets files only; every file is copied to raw storage | `TC-EP-013` |
| `rdetoolkit.workflows.run` | Folder whose measurement subfolders hold same-named files (the #789 report) | Raw storage is flat by file name | The callback gets every file; raw storage keeps the last one in path order | `TC-EP-014` |

Boundary Value:
| API | Boundary | Rationale | Expected Outcome | Test ID |
| --- | --- | --- | --- | --- |
| `match_folders` | `xfolder1` against reference `folder1` | Matching is per path component, not per character | No match | `TC-BV-001` |
| `match_folders` | Empty reference, or separators only | Nothing was named | No match | `TC-BV-002` |
| `list_folder_files` | `folder10` against folder `folder1` | Same prefix, different folder | Not included | `TC-BV-003` |
| `SmartTableFile.generate_row_csvs_with_file_mapping` | Same-named files in a row with file cells only | Existing behaviour, outside this change | Still accepted | `TC-BV-005` |
| `SmartTableFile.generate_row_csvs_with_file_mapping` | No ``extract_root`` given | Callers written before this change | Folder cells stay missing references | `TC-BV-006` |
| `SmartTableFile.generate_row_csvs_with_file_mapping` | The same file listed twice in ``extracted_files`` | Two zips are extracted into one directory and listed twice | Each file of the folder appears once | `TC-BV-007` |
"""

from __future__ import annotations

import json
import shutil
import zipfile
from pathlib import Path
from typing import Any

import pytest

from rdetoolkit.exceptions import StructuredError
from rdetoolkit.impl.input_controller import SmartTableChecker
from rdetoolkit.invoicefile import SmartTableFile
from rdetoolkit.invoicefile._smarttable import list_folder_files, match_folders
from rdetoolkit.models.rde2types import RdeInputDirPaths, RdeOutputResourcePath
from rdetoolkit.workflows import run

SAMPLEFILE_DIR = Path(__file__).parent / "samplefile"
LOGGER_NAME = "rdetoolkit.invoicefile._smarttable"

# Extraction root used by the SmartTableFile tests. The files do not need to
# exist: references are resolved against paths, not against the filesystem.
ROOT = Path("/temp")


def _table(tmp_path: Path, key_row: str, *data_rows: str) -> SmartTableFile:
    """Write a SmartTable CSV (display row, key row, data rows) and open it."""
    display_row = ",".join(["Display"] * len(key_row.split(",")))
    csv_file = tmp_path / "smarttable_folder.csv"
    csv_file.write_text("\n".join([display_row, key_row, *data_rows]) + "\n", encoding="utf-8")
    return SmartTableFile(csv_file)


def _extracted(*relative_paths: str) -> list[Path]:
    """Absolute paths of archive members below ROOT, in the given order."""
    return [ROOT / relative_path for relative_path in relative_paths]


class TestMatchFolders:
    """The shared rule that decides which folders a cell value names."""

    @pytest.mark.parametrize("reference", ["folder1", "folder1/", "/folder1", "/folder1/", "folder1\\", "\\folder1\\"])
    def test_reference_equal_to_folder_path__tc_ep_001(self, reference: str) -> None:
        # Given: an archive with two top-level folders
        relative_paths = ["folder1/a.txt", "folder1/b.txt", "folder2/c.txt"]

        # When: matching a reference written with or without surrounding separators
        result = match_folders(reference, relative_paths)

        # Then: the folder is found
        assert result == ["folder1"]

    def test_backslash_separated_reference__tc_ep_001(self) -> None:
        # Given: a nested folder
        relative_paths = ["a/folder1/x.txt", "b/folder1/y.txt"]

        # When: the reference uses Windows separators
        result = match_folders("a\\folder1", relative_paths)

        # Then: it is read as a/folder1
        assert result == ["a/folder1"]

    def test_folder_below_a_wrapper_folder__tc_ep_002(self) -> None:
        # Given: an archive whose contents sit in one top folder
        relative_paths = ["wrap/folder1/a.txt", "wrap/folder2/c.txt"]

        # When: matching the inner folder name
        result = match_folders("folder1", relative_paths)

        # Then: the nested folder is found
        assert result == ["wrap/folder1"]

    def test_subfolder_is_a_candidate__tc_ep_002(self) -> None:
        # Given: a folder that only appears as a subfolder
        relative_paths = ["folder1/a.txt", "folder1/sub/c.txt"]

        # When: matching the subfolder name
        result = match_folders("sub", relative_paths)

        # Then: the subfolder is found
        assert result == ["folder1/sub"]

    def test_name_found_in_two_places_returns_both__tc_ep_003(self) -> None:
        # Given: the same folder name under two parents
        relative_paths = ["b/folder1/y.txt", "a/folder1/x.txt"]

        # When: matching the bare name, then the name with its parent
        ambiguous = match_folders("folder1", relative_paths)
        qualified = match_folders("a/folder1", relative_paths)

        # Then: the bare name is ambiguous, the qualified one is not
        assert ambiguous == ["a/folder1", "b/folder1"]
        assert qualified == ["a/folder1"]

    @pytest.mark.parametrize("reference", ["missing", "a.txt", "folder1/a.txt"])
    def test_reference_that_names_no_folder__tc_ep_004(self, reference: str) -> None:
        # Given: an archive with one folder and one top-level file
        relative_paths = ["folder1/a.txt", "a.txt"]

        # When: matching a name that is absent, or that names a file
        result = match_folders(reference, relative_paths)

        # Then: no folder is found
        assert result == []

    def test_match_is_per_path_component__tc_bv_001(self) -> None:
        # Given: a folder whose name only ends with the reference
        relative_paths = ["xfolder1/a.txt", "wrap/xfolder1/b.txt"]

        # When: matching the shorter name
        result = match_folders("folder1", relative_paths)

        # Then: it does not match
        assert result == []

    @pytest.mark.parametrize("reference", ["", "/", "\\", "//"])
    def test_empty_reference__tc_bv_002(self, reference: str) -> None:
        # Given: any archive
        relative_paths = ["folder1/a.txt"]

        # When: the reference names nothing
        result = match_folders(reference, relative_paths)

        # Then: no folder is found
        assert result == []


class TestListFolderFiles:
    """Which files a matched folder expands to, and in which order."""

    def test_files_and_subfolders_in_path_order__tc_ep_005(self) -> None:
        # Given: a folder with files, a subfolder, and a sibling folder
        relative_paths = ["folder1/sub/c.txt", "folder2/z.txt", "folder1/b.txt", "folder1/a.txt"]

        # When: listing the folder
        result = list_folder_files("folder1", relative_paths)

        # Then: every file below it is returned, ordered by path
        assert result == ["folder1/a.txt", "folder1/b.txt", "folder1/sub/c.txt"]

    def test_order_compares_path_components__tc_ep_005(self) -> None:
        # Given: sibling folders "a" and "a-b" ("-" sorts before "/" as a character)
        relative_paths = ["folder1/a-b/x.txt", "folder1/a/y.txt"]

        # When: listing the folder
        result = list_folder_files("folder1", relative_paths)

        # Then: folder "a" comes before folder "a-b"
        assert result == ["folder1/a/y.txt", "folder1/a-b/x.txt"]

    def test_folder_with_the_same_prefix_is_excluded__tc_bv_003(self) -> None:
        # Given: folder1 and folder10
        relative_paths = ["folder1/a.txt", "folder10/b.txt"]

        # When: listing folder1
        result = list_folder_files("folder1", relative_paths)

        # Then: folder10 is not part of it
        assert result == ["folder1/a.txt"]


class TestFolderReferenceInSmartTableFile:
    """Folder cells in ``SmartTableFile.generate_row_csvs_with_file_mapping``."""

    @pytest.mark.parametrize("cell", ["folder1", "folder1/"])
    def test_folder_cell_expands_to_its_files__tc_ep_006(self, tmp_path: Path, cell: str) -> None:
        # Given: a row whose inputdata1 names a folder of the zip
        st_file = _table(tmp_path, "inputdata1,basic/dataName", f"{cell},Sample1")
        extracted = _extracted("folder1/b.txt", "folder2/c.txt", "folder1/a.txt")

        # When: mapping rows to files
        result = st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: the tile holds the folder's files in path order
        assert len(result) == 1
        assert result[0][1] == (ROOT / "folder1/a.txt", ROOT / "folder1/b.txt")

    def test_files_in_subfolders_are_included__tc_ep_006(self, tmp_path: Path) -> None:
        # Given: a folder that has a subfolder
        st_file = _table(tmp_path, "inputdata1,basic/dataName", "folder1,Sample1")
        extracted = _extracted("folder1/sub/c.txt", "folder1/a.txt")

        # When: mapping rows to files
        result = st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: the subfolder's file is part of the tile
        assert result[0][1] == (ROOT / "folder1/a.txt", ROOT / "folder1/sub/c.txt")

    def test_folder_below_a_wrapper_folder__tc_ep_006(self, tmp_path: Path) -> None:
        # Given: a zip whose contents sit in one top folder
        st_file = _table(tmp_path, "inputdata1,basic/dataName", "folder1,Sample1")
        extracted = _extracted("wrap/folder1/a.txt", "wrap/folder2/c.txt")

        # When: mapping rows to files
        result = st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: the inner folder is found
        assert result[0][1] == (ROOT / "wrap/folder1/a.txt",)

    def test_file_rows_and_folder_rows_in_one_table__tc_ep_007(self, tmp_path: Path) -> None:
        # Given: one row that names a file and one row that names a folder
        st_file = _table(
            tmp_path,
            "inputdata1,basic/dataName",
            "folder2/c.txt,Sample1",
            "folder1,Sample2",
        )
        extracted = _extracted("folder1/a.txt", "folder1/b.txt", "folder2/c.txt")

        # When: mapping rows to files
        result = st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: each row is resolved on its own
        assert result[0][1] == (ROOT / "folder2/c.txt",)
        assert result[1][1] == (ROOT / "folder1/a.txt", ROOT / "folder1/b.txt")

    @pytest.mark.parametrize(
        ("row", "expected"),
        [
            ("folder2/c.txt,folder1,Sample1", ("folder2/c.txt", "folder1/a.txt", "folder1/b.txt")),
            ("folder1,folder2/c.txt,Sample1", ("folder1/a.txt", "folder1/b.txt", "folder2/c.txt")),
        ],
    )
    def test_file_cell_and_folder_cell_in_one_row__tc_ep_007(
        self,
        tmp_path: Path,
        row: str,
        expected: tuple[str, ...],
    ) -> None:
        # Given: a row with a file cell and a folder cell
        st_file = _table(tmp_path, "inputdata1,inputdata2,basic/dataName", row)
        extracted = _extracted("folder1/a.txt", "folder1/b.txt", "folder2/c.txt")

        # When: mapping rows to files
        result = st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: the folder's files sit at the position of the folder cell
        assert result[0][1] == tuple(ROOT / relative_path for relative_path in expected)

    def test_value_that_matches_a_file_and_a_folder_resolves_to_the_file__tc_ep_008(self, tmp_path: Path) -> None:
        # Given: a file named "sample" and a folder named "sample"
        st_file = _table(tmp_path, "inputdata1,basic/dataName", "sample,Sample1")
        extracted = _extracted("other/sample/x.txt", "data/sample")

        # When: mapping rows to files
        result = st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: the result is the file, as before this change
        assert result[0][1] == (ROOT / "data/sample",)

    def test_folder_name_in_two_places_is_rejected__tc_ep_009(
        self,
        tmp_path: Path,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        # Given: the same folder name under two parents
        st_file = _table(tmp_path, "inputdata1,basic/dataName", "folder1,Sample1")
        extracted = _extracted("a/folder1/x.txt", "b/folder1/y.txt")
        caplog.set_level("ERROR", logger=LOGGER_NAME)

        # When: mapping rows to files
        with pytest.raises(StructuredError) as exc_info:
            st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: the error names row, column and basename; the log lists the candidates
        error = exc_info.value
        assert str(error) == (
            "SmartTable row 3 references folder that matches multiple folders in uploaded zip: inputdata1=folder1"
        )
        assert error.eobj == [(3, "inputdata1", "folder1", ("a/folder1", "b/folder1"))]
        assert "row 3: inputdata1=folder1 -> a/folder1, b/folder1" in caplog.text

    def test_parent_folder_resolves_the_ambiguity__tc_ep_009(self, tmp_path: Path) -> None:
        # Given: the same folder name under two parents
        st_file = _table(tmp_path, "inputdata1,basic/dataName", "a/folder1,Sample1")
        extracted = _extracted("a/folder1/x.txt", "b/folder1/y.txt")

        # When: the cell also names the parent folder
        result = st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: one folder is selected
        assert result[0][1] == (ROOT / "a/folder1/x.txt",)

    def test_same_file_name_inside_the_folder_is_accepted__tc_ep_010(self, tmp_path: Path) -> None:
        # Given: a folder holding a.txt at two levels
        st_file = _table(tmp_path, "inputdata1,basic/dataName", "folder1,Sample1")
        extracted = _extracted("folder1/a.txt", "folder1/sub/a.txt")

        # When: mapping rows to files
        result = st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: the tile holds both files, in path order
        assert result[0][1] == (ROOT / "folder1/a.txt", ROOT / "folder1/sub/a.txt")

    def test_same_file_name_in_folder_cell_and_file_cell_is_accepted__tc_ep_010(self, tmp_path: Path) -> None:
        # Given: a file cell and a folder cell that both bring a file named a.txt
        st_file = _table(tmp_path, "inputdata1,inputdata2,basic/dataName", "other/a.txt,folder1,Sample1")
        extracted = _extracted("other/a.txt", "folder1/a.txt", "folder1/b.txt")

        # When: mapping rows to files
        result = st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: the tile holds every file, in column order
        assert result[0][1] == (ROOT / "other/a.txt", ROOT / "folder1/a.txt", ROOT / "folder1/b.txt")

    def test_same_file_name_in_file_cells_only_is_still_accepted__tc_bv_005(self, tmp_path: Path) -> None:
        # Given: two file cells naming a.txt in different folders (no folder cell)
        st_file = _table(tmp_path, "inputdata1,inputdata2,basic/dataName", "folder1/a.txt,folder2/a.txt,Sample1")
        extracted = _extracted("folder1/a.txt", "folder2/a.txt")

        # When: mapping rows to files
        result = st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: the row is accepted as before this change
        assert result[0][1] == (ROOT / "folder1/a.txt", ROOT / "folder2/a.txt")

    @pytest.mark.parametrize("cell", ["missing", "xfolder", "folder1/missing"])
    def test_value_that_matches_nothing_keeps_the_existing_message__tc_ep_011(self, tmp_path: Path, cell: str) -> None:
        # Given: a cell that names neither a file nor a folder of the zip
        st_file = _table(tmp_path, "inputdata1,basic/dataName", f"{cell},Sample1")
        extracted = _extracted("folder1/a.txt", "xfolder1/b.txt")

        # When: mapping rows to files
        with pytest.raises(StructuredError) as exc_info:
            st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: the message is the one used before this change
        basename = cell.rsplit("/", maxsplit=1)[-1]
        assert str(exc_info.value) == (
            f"SmartTable row 3 references missing file in uploaded zip: inputdata1={basename}"
        )
        assert exc_info.value.eobj == [(3, "inputdata1", cell)]

    def test_every_problem_is_logged_before_the_first_is_raised(
        self,
        tmp_path: Path,
        caplog: pytest.LogCaptureFixture,
    ) -> None:
        # Given: ambiguous folders in rows 3 and 4
        st_file = _table(
            tmp_path,
            "inputdata1,basic/dataName",
            "folder1,Sample1",
            "dup,Sample2",
        )
        extracted = _extracted("a/folder1/x.txt", "b/folder1/y.txt", "a/dup/z.txt", "b/dup/w.txt")
        caplog.set_level("ERROR", logger=LOGGER_NAME)

        # When: mapping rows to files
        with pytest.raises(StructuredError) as exc_info:
            st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: both rows are in the log, and the first row is the error raised
        assert "inputdata1=folder1" in str(exc_info.value)
        assert "row 3: inputdata1=folder1 -> a/folder1, b/folder1" in caplog.text
        assert "row 4: inputdata1=dup -> a/dup, b/dup" in caplog.text

    def test_without_extract_root_a_folder_cell_is_a_missing_reference__tc_bv_006(self, tmp_path: Path) -> None:
        # Given: a caller that does not say where the zip was extracted
        st_file = _table(tmp_path, "inputdata1,basic/dataName", "folder1,Sample1")
        extracted = _extracted("folder1/a.txt")

        # When: mapping rows to files without extract_root
        with pytest.raises(StructuredError) as exc_info:
            st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted)

        # Then: the behaviour is the one from before this change
        assert str(exc_info.value) == "SmartTable row 3 references missing file in uploaded zip: inputdata1=folder1"

    def test_file_listed_twice_appears_once__tc_bv_007(self, tmp_path: Path) -> None:
        # Given: extracted_files that lists every file twice (two zips in one directory)
        st_file = _table(tmp_path, "inputdata1,basic/dataName", "folder1,Sample1")
        extracted = _extracted("folder1/a.txt", "folder1/b.txt") * 2

        # When: mapping rows to files
        result = st_file.generate_row_csvs_with_file_mapping(tmp_path / "out", extracted, extract_root=ROOT)

        # Then: the tile holds each file once
        assert result[0][1] == (ROOT / "folder1/a.txt", ROOT / "folder1/b.txt")


def _write_inputdata(input_dir: Path, zip_members: dict[str, str], key_row: str, *data_rows: str) -> None:
    """Write ``files.zip`` and ``smarttable_test.csv`` into an inputdata directory."""
    input_dir.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(input_dir / "files.zip", "w") as zf:
        for name, content in zip_members.items():
            zf.writestr(name, content)
    display_row = ",".join(["Display"] * len(key_row.split(",")))
    (input_dir / "smarttable_test.csv").write_text(
        "\n".join([display_row, key_row, *data_rows]) + "\n",
        encoding="utf-8",
    )


class TestFolderReferenceInSmartTableChecker:
    """The checker extracts the zip and tells SmartTableFile where it extracted it."""

    def test_folder_cell_is_resolved_against_the_extracted_zip(self, tmp_path: Path) -> None:
        # Given: an inputdata directory with a zip that has a folder
        input_dir = tmp_path / "inputdata"
        _write_inputdata(
            input_dir,
            {"folder1/b.txt": "b", "folder1/a.txt": "a", "folder2/c.txt": "c"},
            "inputdata1,basic/dataName",
            "folder1,Sample1",
        )
        temp_dir = tmp_path / "temp"
        temp_dir.mkdir()

        # When: parsing the input directory
        rawfiles, _ = SmartTableChecker(temp_dir).parse(input_dir)

        # Then: the tile holds the folder's files, and only files
        assert len(rawfiles) == 1
        assert rawfiles[0][1] == (temp_dir / "folder1/a.txt", temp_dir / "folder1/b.txt")
        assert all(path.is_file() for path in rawfiles[0][1])

    def test_folder_without_files_is_a_missing_reference__tc_ep_012(self, tmp_path: Path) -> None:
        # Given: a zip whose folder "empty" holds no file
        input_dir = tmp_path / "inputdata"
        _write_inputdata(
            input_dir,
            {"empty/": "", "folder1/a.txt": "a"},
            "inputdata1,basic/dataName",
            "empty,Sample1",
        )
        temp_dir = tmp_path / "temp"
        temp_dir.mkdir()

        # When: parsing the input directory
        with pytest.raises(StructuredError) as exc_info:
            SmartTableChecker(temp_dir).parse(input_dir)

        # Then: the empty folder is reported as a missing reference
        assert (temp_dir / "empty").is_dir()
        assert str(exc_info.value) == "SmartTable row 3 references missing file in uploaded zip: inputdata1=empty"


def _workspace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Create an RDE workspace in tmp_path that saves raw and nonshared_raw, and move into it."""
    monkeypatch.chdir(tmp_path)
    for name in ("inputdata", "invoice", "tasksupport"):
        Path("data", name).mkdir(parents=True, exist_ok=True)
    shutil.copy2(SAMPLEFILE_DIR / "invoice.schema.json", Path("data/tasksupport/invoice.schema.json"))
    shutil.copy2(SAMPLEFILE_DIR / "invoice.json", Path("data/invoice/invoice.json"))
    Path("data/tasksupport/rdeconfig.yml").write_text(
        "system:\n"
        "  extended_mode: null\n"
        "  save_raw: true\n"
        "  save_nonshared_raw: true\n"
        "  save_thumbnail_image: false\n"
        "  magic_variable: false\n"
        "smarttable:\n"
        "  save_table_file: false\n",
        encoding="utf-8",
    )


def test_workflow_registers_every_file_of_a_folder__tc_ep_013(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """TC-EP-013: a folder row and a file row run end to end through ``run()``."""
    # Given: an RDE workspace whose SmartTable has a folder row and a file row
    _workspace(tmp_path, monkeypatch)
    _write_inputdata(
        Path("data/inputdata"),
        {"folder1/a.txt": "a", "folder1/b.txt": "b", "folder2/c.txt": "c"},
        "inputdata1,basic/dataName",
        "folder1,Experiment_1",
        "folder2/c.txt,Experiment_2",
    )
    calls: list[tuple[Path, ...]] = []

    def dataset(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath) -> None:
        calls.append(resource_paths.rawfiles)

    # When: running the workflow
    result: dict[str, Any] = json.loads(run(custom_dataset_function=dataset))

    # Then: both tiles succeed (the last row is registered first, at data/)
    assert [status["status"] for status in result["statuses"]] == ["success", "success"]
    assert calls[0] == (Path("data/temp/folder2/c.txt"),)
    assert calls[1] == (Path("data/temp/folder1/a.txt"), Path("data/temp/folder1/b.txt"))

    # Then: the callback received files only
    assert all(path.is_file() for rawfiles in calls for path in rawfiles)

    # Then: every file of the folder is in raw storage, under its file name
    for raw_dir_name in ("raw", "nonshared_raw"):
        assert {p.name for p in Path("data", raw_dir_name).iterdir()} == {"c.txt"}
        assert {p.name for p in Path("data/divided/0001", raw_dir_name).iterdir()} == {"a.txt", "b.txt"}


def test_workflow_accepts_same_named_files_in_measurement_folders__tc_ep_014(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """TC-EP-014: the layout from the #789 report, one batch folder per tile."""
    # Given: a batch folder whose measurement folders hold files of the same name
    _workspace(tmp_path, monkeypatch)
    _write_inputdata(
        Path("data/inputdata"),
        {
            "batch.b/001.d/AcqMethod.xml": "method-1",
            "batch.b/001.d/AcqData/MSProfile.bin": "profile-1",
            "batch.b/002.d/AcqMethod.xml": "method-2",
            "batch.b/002.d/AcqData/MSProfile.bin": "profile-2",
        },
        "inputdata1,basic/dataName",
        "batch.b,Batch_1",
    )
    calls: list[tuple[Path, ...]] = []

    def dataset(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath) -> None:
        calls.append(resource_paths.rawfiles)

    # When: running the workflow
    result: dict[str, Any] = json.loads(run(custom_dataset_function=dataset))

    # Then: the tile succeeds and the callback gets every file, in path order
    assert [status["status"] for status in result["statuses"]] == ["success"]
    assert calls == [
        (
            Path("data/temp/batch.b/001.d/AcqData/MSProfile.bin"),
            Path("data/temp/batch.b/001.d/AcqMethod.xml"),
            Path("data/temp/batch.b/002.d/AcqData/MSProfile.bin"),
            Path("data/temp/batch.b/002.d/AcqMethod.xml"),
        ),
    ]

    # Then: raw storage is flat, so each name holds the last file in path order
    for raw_dir_name in ("raw", "nonshared_raw"):
        raw_dir = Path("data", raw_dir_name)
        assert {p.name for p in raw_dir.iterdir()} == {"AcqMethod.xml", "MSProfile.bin"}
        assert (raw_dir / "MSProfile.bin").read_text(encoding="utf-8") == "profile-2"
        assert (raw_dir / "AcqMethod.xml").read_text(encoding="utf-8") == "method-2"
