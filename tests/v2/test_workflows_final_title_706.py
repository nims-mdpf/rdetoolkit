"""Issue #706: a completed callback status is titled by the tile's saved invoice.

v1.7.1 read ``basic.dataName`` from each tile's own ``invoice.json`` when its
pipeline finished, so a rename made by the callback or by magic-variable
expansion was the title ``workflows.run`` returned.

This module uses only API that v1.7.1 also has. Running the same file against
an installed ``rdetoolkit==1.7.1`` checks the expectations against v1 itself,
independently of the v2 title helper. Keep it that way: tests that need v2
internals live in ``tests/v2/runner/test_final_title_706.py``.

| API | Partition | Input | Expected title | Test ID |
|-----|-----------|-------|----------------|---------|
| ``workflows.run`` | EP valid | callback renames the invoice | the saved name | TC-706-001 |
| ``workflows.run`` | EP valid | invoice left alone | the original name | TC-706-002 |
| ``workflows.run`` | EP valid | ``${filename}`` in the source invoice | the expanded name | TC-706-003 |
| ``workflows.run`` | EP valid | callback writes ``${filename}`` | the expanded name | TC-706-004 |
| ``workflows.run`` | EP valid | two tiles, one name each | own names, tile order | TC-706-005 |
| ``workflows.run`` | EP valid | SmartTable with the table registered | table name and row names | TC-706-006 |
| ``workflows.run`` | EP invalid | ``ignore_errors``, middle tile fails after renaming | failed entry keeps the v1 shape | TC-706-007 |
| ``workflows.run`` | EP invalid | the callback leaves an invalid invoice | exit 1, no statuses | TC-706-008 |
| ``workflows.run`` | BV | the callback saves an empty name | the empty name | TC-706-009 |
"""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from rdetoolkit import workflows
from rdetoolkit.exceptions import StructuredError
from rdetoolkit.models.config import Config, MultiDataTileSettings, SmartTableSettings, SystemSettings

_ORIGINAL = "sample001"
_RENAMED = "sample001_XRD_300K"


def _seed(root: Path, *, data_name: str = _ORIGINAL, inputs: tuple[str, ...] = ("a.txt",)) -> None:
    data = root / "data"
    for dirname in ("inputdata", "invoice", "tasksupport"):
        (data / dirname).mkdir(parents=True)
    for name in inputs:
        (data / "inputdata" / name).write_text(name, encoding="utf-8")
    invoice = {
        "datasetId": "issue-706",
        "basic": {"dateSubmitted": "2026-12-23", "dataOwnerId": "0" * 56, "dataName": data_name},
        "sample": {
            "sampleId": "",
            "names": ["sample"],
            "composition": None,
            "referenceUrl": None,
            "description": None,
            "generalAttributes": [],
            "specificAttributes": [],
            "ownerId": "0" * 56,
        },
    }
    (data / "invoice" / "invoice.json").write_text(json.dumps(invoice), encoding="utf-8")
    sample_schema = {"type": "object", "label": {"ja": "試料", "en": "Sample"}, "properties": {}}
    schema = {"required": ["sample"], "properties": {"sample": sample_schema}}
    (data / "tasksupport" / "invoice.schema.json").write_text(json.dumps(schema), encoding="utf-8")
    (data / "tasksupport" / "metadata-def.json").write_text("{}", encoding="utf-8")


@pytest.fixture
def root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Return an empty project root, set as the working directory."""
    monkeypatch.chdir(tmp_path)
    return tmp_path


def _config(
    mode: str | None = None,
    *,
    magic: bool = False,
    ignore_errors: bool = False,
    save_table_file: bool = False,
) -> Config:
    return Config(
        system=SystemSettings(extended_mode=mode, save_thumbnail_image=False, magic_variable=magic),
        multidata_tile=MultiDataTileSettings(ignore_errors=ignore_errors),
        smarttable=SmartTableSettings(save_table_file=save_table_file),
    )


def _rename(resource_paths: Any, name: str) -> None:
    path = Path(resource_paths.invoice) / "invoice.json"
    invoice = json.loads(path.read_text(encoding="utf-8"))
    invoice["basic"]["dataName"] = name
    path.write_text(json.dumps(invoice), encoding="utf-8")


def _rename_to(name: str) -> Callable[[Any, Any], None]:
    def callback(srcpaths: Any, resource_paths: Any) -> None:
        del srcpaths
        _rename(resource_paths, name)

    return callback


def _rename_by_input(srcpaths: Any, resource_paths: Any) -> None:
    del srcpaths
    _rename(resource_paths, f"final-{Path(resource_paths.rawfiles[0]).stem}")


def _no_op(srcpaths: Any, resource_paths: Any) -> None:
    del srcpaths, resource_paths


def _statuses(callback: Callable[[Any, Any], None] | None, config: Config) -> list[dict[str, Any]]:
    return json.loads(workflows.run(custom_dataset_function=callback, config=config))["statuses"]


def _saved_name(root: Path, tile: int) -> str:
    base = root / "data" if tile == 0 else root / "data" / "divided" / f"{tile:04d}"
    return json.loads((base / "invoice" / "invoice.json").read_text(encoding="utf-8"))["basic"]["dataName"]


def _assert_titles_are_saved_names(root: Path, statuses: list[dict[str, Any]], expected: list[str]) -> None:
    assert [status["run_id"] for status in statuses] == [f"{index:04d}" for index in range(len(expected))]
    assert [status["title"] for status in statuses] == expected
    assert [_saved_name(root, index) for index in range(len(expected))] == expected


def test_callback_rename_is_the_title__tc_706_001(root: Path) -> None:
    """TC-706-001: the status reports the name the callback saved."""
    # Given: a one-tile invoice run
    _seed(root)

    # When: the callback renames the data in the tile's invoice
    statuses = _statuses(_rename_to(_RENAMED), _config())

    # Then: the title is the saved name, and the other fields are unaffected
    _assert_titles_are_saved_names(root, statuses, [_RENAMED])
    assert (statuses[0]["status"], statuses[0]["mode"], statuses[0]["target"]) == ("success", "invoice", "data/inputdata")


@pytest.mark.parametrize("callback", [None, _no_op], ids=["no-callback", "no-op"])
def test_unchanged_name_is_the_title__tc_706_002(root: Path, callback: Any) -> None:
    """TC-706-002: a run that leaves the invoice alone keeps the original name."""
    # Given: a one-tile invoice run
    _seed(root)

    # When: nothing changes the invoice
    statuses = _statuses(callback, _config())

    # Then: the title is the original name
    _assert_titles_are_saved_names(root, statuses, [_ORIGINAL])


@pytest.mark.parametrize(
    ("source_name", "callback"),
    [
        pytest.param("${filename}", None, id="tc_706_003-source-expression"),
        pytest.param(_ORIGINAL, _rename_to("${filename}"), id="tc_706_004-callback-expression"),
    ],
)
def test_expanded_name_is_the_title__tc_706_003_004(root: Path, source_name: str, callback: Any) -> None:
    """TC-706-003/004: the title is read after magic variables are expanded."""
    # Given: magic variables enabled, and an expression from either author
    _seed(root, data_name=source_name)

    # When: post-processing expands the expression after the callback
    statuses = _statuses(callback, _config(magic=True))

    # Then: the title is the expanded name
    _assert_titles_are_saved_names(root, statuses, ["a.txt"])


def test_each_tile_keeps_its_own_title__tc_706_005(root: Path) -> None:
    """TC-706-005: titles come from each tile's invoice, not the run's."""
    # Given: two MultiDataTile inputs
    _seed(root, inputs=("a.txt", "b.txt"))

    # When: the callback gives each tile its own name
    statuses = _statuses(_rename_by_input, _config("MultiDataTile"))

    # Then: titles follow tile order
    _assert_titles_are_saved_names(root, statuses, ["final-a", "final-b"])


def test_smarttable_early_completion__tc_706_006(root: Path) -> None:
    """TC-706-006: the tile that skips the callback is titled by its invoice too."""
    # Given: a two-row SmartTable whose original file is registered as a tile
    _seed(root, inputs=())
    table = "Name\nbasic/dataName\nrow-1\nrow-2\n"
    (root / "data" / "inputdata" / "smarttable_names.csv").write_text(table, encoding="utf-8")

    def callback(srcpaths: Any, resource_paths: Any) -> None:
        del srcpaths
        saved = json.loads((Path(resource_paths.invoice) / "invoice.json").read_text(encoding="utf-8"))
        _rename(resource_paths, f"final-{saved['basic']['dataName']}")

    # When: the run completes
    statuses = _statuses(callback, _config(save_table_file=True))

    # Then: every title, the early-completed table tile's included, is the
    # name saved in that tile's own invoice
    titles = [status["title"] for status in statuses]
    assert titles == [_saved_name(root, int(status["run_id"])) for status in statuses]
    assert sorted(titles) == ["final-row-1", "final-row-2", "smarttable_names.csv"]


def test_partial_run_keeps_failed_entry__tc_706_007(root: Path) -> None:
    """TC-706-007: a failed tile is not titled by the invoice it left behind."""
    # Given: three tiles under ignore_errors
    _seed(root, inputs=("a.txt", "b.txt", "c.txt"))

    def callback(srcpaths: Any, resource_paths: Any) -> None:
        _rename_by_input(srcpaths, resource_paths)
        if Path(resource_paths.rawfiles[0]).stem == "b":
            message = "tile b is broken"
            raise StructuredError(message, ecode=42)

    # When: the middle tile fails after it renamed its invoice
    statuses = _statuses(callback, _config("MultiDataTile", ignore_errors=True))

    # Then: its entry keeps the failure title and error; the others are renamed
    assert [(status["status"], status["title"]) for status in statuses] == [
        ("success", "final-a"),
        ("failed", "Structured Process Failed: MultiDataTile"),
        ("success", "final-c"),
    ]
    assert (statuses[1]["error_code"], statuses[1]["error_message"]) == (42, "Error: tile b is broken")
    assert statuses[1]["target"] == "data/inputdata/b.txt"
    assert _saved_name(root, 1) == "final-b"


@pytest.mark.parametrize("damage", ["missing-name", "invalid-json", "missing-file"])
def test_title_lookup_does_not_hide_invalid_invoice__tc_706_008(root: Path, damage: str) -> None:
    """TC-706-008: an unusable final invoice still fails the run."""
    # Given: a callback that leaves the tile without a valid invoice
    _seed(root)

    def callback(srcpaths: Any, resource_paths: Any) -> None:
        del srcpaths
        path = Path(resource_paths.invoice) / "invoice.json"
        if damage == "missing-file":
            path.unlink()
        elif damage == "invalid-json":
            path.write_text("{", encoding="utf-8")
        else:
            invoice = json.loads(path.read_text(encoding="utf-8"))
            del invoice["basic"]["dataName"]
            path.write_text(json.dumps(invoice), encoding="utf-8")

    # When / Then: validation fails the run instead of a fallback title passing
    with pytest.raises(SystemExit) as exc_info:
        workflows.run(custom_dataset_function=callback, config=_config())
    assert exc_info.value.code == 1
    assert (root / "data" / "job.failed").exists()


def test_empty_name_is_the_title__tc_706_009(root: Path) -> None:
    """TC-706-009: a saved empty name is reported as saved."""
    # Given: a one-tile invoice run
    _seed(root)

    # When: the callback saves an empty name, which the invoice schema accepts
    statuses = _statuses(_rename_to(""), _config())

    # Then: the title is that empty name, not another label
    _assert_titles_are_saved_names(root, statuses, [""])
