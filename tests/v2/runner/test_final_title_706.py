"""Issue #706: title rules that the public callback entry cannot reach.

``tests/v2/test_workflows_final_title_706.py`` holds the parity cases. There,
validation fails a run whose final invoice is unusable, so the fallback label
is only observable on the executor's own result.

| API | Partition | Input | Expected title | Test ID |
|-----|-----------|-------|----------------|---------|
| ``TileExecutor.execute`` | EP invalid | final invoice missing, unreadable or nameless | ``<v1 mode> Mode Process`` | TC-706-101 |
| ``TileExecutor.execute`` | BV | each of the five modes | v1's own mode label | TC-706-102 |
| ``TileExecutor.execute`` | EP invalid | run interrupted while the title is read | 3004 propagates | TC-706-103 |
| ``Runner.run`` | EP valid | a flow renames its invoice | the name the flow was given | TC-706-104 |
| ``RunReport.to_legacy_statuses`` | BV | title absent / empty | tile id / empty | TC-706-105 |
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from rdetoolkit.api.request import LegacyCallbackTarget
from rdetoolkit.core.flow import flow
from rdetoolkit.errors import ERROR_CATALOG, RdeExecutionError
from rdetoolkit.report.events import MemoryEventSink
from rdetoolkit.report.run_report import RunReport
from rdetoolkit.runner import executor as executor_module
from rdetoolkit.runner.execute import ExecutionResult
from rdetoolkit.runner.executor import TileExecutor
from rdetoolkit.runner.lifecycle import Runner
from rdetoolkit.runner.mode_resolver import ModeKind
from rdetoolkit.runner.paths import resolve_tile_paths
from rdetoolkit.runner.planner import ExecutionPlan, TilePlan
from rdetoolkit.types import InputPaths, InvoiceData, IterationInfo, OutputContext, RdeConfig
from tests.v2.contract.fixtures import _generate


class _Callback:
    """Invoker that leaves ``final_invoice`` as the tile's saved invoice."""

    def __init__(self, final_invoice: str | None) -> None:
        self.final_invoice = final_invoice

    def invoke(self, target: Any, context: Any, **kwargs: Any) -> ExecutionResult:
        del target, kwargs
        path = context.out.invoice / "invoice.json"
        path.unlink(missing_ok=True)
        if self.final_invoice is not None:
            path.write_text(self.final_invoice, encoding="utf-8")
        return ExecutionResult(iteration_index=0, status="completed", call_records=(), outputs=(), datatile_id="tile-id")


def _execute(tmp_path: Path, final_invoice: str | None, mode: ModeKind = ModeKind.invoice) -> ExecutionResult:
    """Run one callback tile whose invoice was named ``before`` at preparation."""
    data = tmp_path / "data"
    out = OutputContext.from_resource_paths(resolve_tile_paths(data, 0))
    out.invoice.mkdir(parents=True)
    rawfile = data / "inputdata" / "a.txt"
    tile = TilePlan(
        iteration=IterationInfo(index=0, total=1, mode=mode.value),
        paths=InputPaths(
            inputdata=rawfile.parent,
            invoice=out.invoice,
            tasksupport=data / "tasksupport",
            raw=rawfile,
            rawfiles=(rawfile,),
        ),
        out=out,
        invoice=InvoiceData(raw={"basic": {"dataName": "before"}}),
    )
    plan = ExecutionPlan(
        run_id="title-run",
        target=LegacyCallbackTarget(function=None),
        mode=mode,
        config=RdeConfig(system={"save_invoice_to_structured": False, "magic_variable": False}),
        root=tmp_path,
        data_root=data,
        invoice_source=out.invoice / "invoice.json",
        error_policy="continue",
        tiles=(tile,),
    )
    return TileExecutor(event_sink=MemoryEventSink(), flow_invoker=_Callback(final_invoice)).execute(plan, tile)


@pytest.mark.parametrize(
    "final_invoice",
    [
        pytest.param(None, id="missing-file"),
        pytest.param("{", id="invalid-json"),
        pytest.param("[]", id="not-an-object"),
        pytest.param('{"basic": null}', id="null-basic"),
        pytest.param('{"basic": {}}', id="no-name"),
        pytest.param('{"basic": {"dataName": null}}', id="null-name"),
    ],
)
def test_unusable_final_invoice_uses_v1_label__tc_706_101(tmp_path: Path, final_invoice: str | None) -> None:
    """TC-706-101: neither the stale name nor an exception replaces v1's label."""
    # Given / When: a completed tile whose final invoice has no usable name
    result = _execute(tmp_path, final_invoice)

    # Then: the tile stays completed, under v1's default title
    assert result.status == "completed"
    assert result.error is None
    assert result.title == "invoice Mode Process"


@pytest.mark.parametrize(
    ("mode", "label"),
    [
        (ModeKind.invoice, "invoice"),
        (ModeKind.excelinvoice, "Excelinvoice"),
        (ModeKind.multidatatile, "MultiDataTile"),
        (ModeKind.rdeformat, "rdeformat"),
        (ModeKind.smarttable, "SmartTableInvoice"),
    ],
)
def test_fallback_names_the_v1_mode__tc_706_102(tmp_path: Path, mode: ModeKind, label: str) -> None:
    """TC-706-102: the label spells each mode as v1's ``mode_name`` did."""
    # Given / When: a nameless final invoice in each mode
    result = _execute(tmp_path, '{"basic": {}}', mode)

    # Then: the label is v1's, not the v2 mode value
    assert result.title == f"{label} Mode Process"


def test_interruption_during_title_read_propagates__tc_706_103(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """TC-706-103: the fallback never swallows a stopped run."""
    # Given: SIGTERM's catalogued error raised while the invoice is read
    error_def = ERROR_CATALOG[3004]
    interrupted = RdeExecutionError(code=3004, name=error_def.name, message=error_def.message_template)

    def interrupt(path: Path) -> dict[str, Any]:
        raise interrupted

    monkeypatch.setattr(executor_module, "readf_json", interrupt)

    # When / Then: the interruption leaves the executor unchanged
    with pytest.raises(RdeExecutionError) as exc_info:
        _execute(tmp_path, '{"basic": {"dataName": "after"}}')
    assert exc_info.value is interrupted
    assert exc_info.value.code == 3004


def test_flow_title_is_unchanged__tc_706_104(tmp_path: Path) -> None:
    """TC-706-104: a native flow run keeps the title of its input invoice."""
    # Given: the committed invoice case and a flow that renames its invoice
    _generate.materialize_sut_case("invoice", tmp_path)
    source = json.loads((tmp_path / "data" / "invoice" / "invoice.json").read_text(encoding="utf-8"))

    @flow
    def rename(out: OutputContext) -> None:
        path = out.invoice / "invoice.json"
        invoice = json.loads(path.read_text(encoding="utf-8"))
        invoice["basic"]["dataName"] = "renamed-by-flow"
        path.write_text(json.dumps(invoice), encoding="utf-8")

    # When: running it natively
    report = Runner(root=tmp_path).run(rename)

    # Then: the report title is still the name the flow was given
    assert report.status == "success"
    assert [iteration["title"] for iteration in report.iterations] == [source["basic"]["dataName"]]
    saved = json.loads((tmp_path / "data" / "invoice" / "invoice.json").read_text(encoding="utf-8"))
    assert saved["basic"]["dataName"] == "renamed-by-flow"


@pytest.mark.parametrize(
    ("iteration", "expected"),
    [
        pytest.param({"title": ""}, "", id="empty"),
        pytest.param({"title": None}, "tile-id", id="null"),
        pytest.param({}, "tile-id", id="absent"),
    ],
)
def test_serialized_title_boundary__tc_706_105(iteration: dict[str, Any], expected: str) -> None:
    """TC-706-105: only a missing title falls back to the tile id."""
    # Given: a completed iteration at the title boundary
    report = RunReport(
        run_id="run",
        status="success",
        flow_id="callback",
        mode="invoice",
        started_at="2026-12-23T00:00:00+00:00",
        duration_ms=0.0,
        config_digest="digest",
        iterations=[{"index": 0, "datatile_id": "tile-id", "status": "completed", **iteration}],
        warnings=[],
    )

    # When: serializing it to the v1 shape
    status = json.loads(report.to_legacy_statuses())["statuses"][0]

    # Then: an empty name is not mistaken for a missing one
    assert status["title"] == expected
