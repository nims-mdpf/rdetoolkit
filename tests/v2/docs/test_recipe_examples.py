"""Executed examples for the implementation recipes (``migration/recipes``).

Each recipe page carries one complete flow (``main.py``) and the tasksupport
files and sample inputs it needs. These tests write those fences into a fresh
RDE data root, run the flow through the real Runner (``run_flow(data_root=)``)
and check what a template author looks at: the files written, the metadata and
invoice values, and ``job.failed``. The Japanese page and its English twin are
both executed, so an example that only works in one language is caught.

EP table
========

======================  ==============================  ==================================  ===================
Recipe                  Partition                       Expected                            Test ID
======================  ==============================  ==================================  ===================
format dispatch         mpms / lakeshore setting        same outputs from either reader     TC-DOC-RCP-EP-001
format dispatch         unknown setting, wrong file     3007 with guidance, no outputs      TC-DOC-RCP-EP-002
register files          main_image named / unnamed      chosen image in main_image, rest    TC-DOC-RCP-EP-003
                                                        in other_image, invoice copied
register files          PDF named as main_image         rendered PNG in main_image          TC-DOC-RCP-EP-004
prepare inputs          two-row workbook, run twice     one tile per row, row raw copies    TC-DOC-RCP-EP-005
                                                        removed, same result on rerun
prepare inputs          ``rdetoolkit run main:...``     prepare runs before mode detection  TC-DOC-RCP-EP-006
measurement outputs     measured_date empty / filled    CSV, metadata, graphs; invoice      TC-DOC-RCP-EP-007
                                                        date written only when empty
external converter      converter exits 0               export copied, PDF rendered         TC-DOC-RCP-EP-008
external converter      converter exits 1               job.failed equals the page          TC-DOC-RCP-EP-009
stop on unsupported     .vms / .spe / empty / .csv      success / 3007 with the page's      TC-DOC-RCP-EP-010
                                                        job.failed / 3007 / 3007
======================  ==============================  ==================================  ===================

BV table
========

======================  ==============================  ==================================  ===================
Check                   Boundary                        Expected                            Test ID
======================  ==============================  ==================================  ===================
documentation fences    every python/bash fence marked; names = executed set                TC-DOC-RCP-BV-001
prose outside code      ``@`` + letter token            none (GitHub mention hazard)        TC-DOC-RCP-BV-002
language twins          ja vs en test fences            identical names and code            TC-DOC-RCP-BV-003
======================  ==============================  ==================================  ===================
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

import pandas as pd
import pytest
from PIL import Image

from rdetoolkit.core import registry
from rdetoolkit.report.run_report import RunReport
from rdetoolkit.testing import run_flow
from tests.v2.docs._doc_examples import (
    RECIPE_PAGES,
    Fence,
    Language,
    comparable,
    example,
    examples,
    marker_violations,
    output_after,
    page_path,
    run_bash,
    twin_or_skip,
    written_pages,
)

LANGUAGES = pytest.mark.parametrize("language", ["ja", "en"])
EXECUTED = {
    "format-dispatch-config",
    "format-dispatch-mpms-input",
    "format-dispatch-lakeshore-input",
    "format-dispatch-flow",
    "register-files-flow",
    "prepare-inputs-config",
    "prepare-inputs-flow",
    "measurement-outputs-input",
    "measurement-outputs-metadef",
    "measurement-outputs-flow",
    "external-converter-flow",
    "stop-on-unsupported-flow",
}
needs_pdfium = pytest.mark.skipif(
    importlib.util.find_spec("pypdfium2") is None,
    reason="pypdfium2 (rdetoolkit[render]) is not installed",
)
POSIX_ONLY = pytest.mark.skipif(sys.platform == "win32", reason="the stand-in converter is a POSIX executable script")

# Recipes 1 and 3 name these metadata keys in their prose.
SAMPLE_METADEF = {
    "sample_name": {"name": {"ja": "試料名", "en": "Sample name"}, "schema": {"type": "string"}},
    "temperature": {"name": {"ja": "温度", "en": "Temperature"}, "schema": {"type": "number"}, "unit": "K"},
}
_MAIN_IMAGE_SCHEMA = {"main_image": {"type": "string", "label": {"ja": "代表画像", "en": "Main image"}}}
_INVOICE_SCHEMA = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "https://example.org/recipes/invoice.schema.json",
    "type": "object",
    "required": ["custom", "sample"],
    "properties": {
        "custom": {"type": "object", "label": {"ja": "固有情報", "en": "Custom"}, "required": [], "properties": {}},
        "sample": {"type": "object", "label": {"ja": "試料情報", "en": "Sample"}, "properties": {}},
    },
}
_INVOICE = {
    "datasetId": "3f976089-7b0b-4c66-a035-f48773b018e6",
    "basic": {
        "dateSubmitted": "",
        "dataOwnerId": "7e4792d1a8440bcfa08925d35e9d92b234a963449f03df441234569e",
        "dataName": "recipe",
        "instrumentId": None,
        "experimentId": None,
        "description": None,
    },
    "custom": {},
    "sample": {
        "sampleId": "",
        "names": ["sample"],
        "composition": None,
        "referenceUrl": None,
        "description": None,
        "generalAttributes": [],
        "specificAttributes": [],
        "ownerId": "1234567e4792d1a8440bcfa08925d35e9d92b234a963449f03df449e",
    },
}
# A converter as a template would bundle it: ``converter <input> <outdir>`` writes <stem>.csv and <stem>.pdf.
_CONVERTER = r"""#!{python}
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

source, work = Path(sys.argv[1]), Path(sys.argv[2])
if not source.read_text(encoding="utf-8").startswith("VENDOR"):
    sys.exit("not a vendor file")
(work / f"{source.stem}.csv").write_text("binding_energy,counts\n284.8,1200\n", encoding="utf-8")
fig, ax = plt.subplots()
ax.plot([284.8, 285.0], [1200, 900])
fig.savefig(work / f"{source.stem}.pdf")
"""
_VAMAS = "VAMAS Surface Chemical Analysis Standard Data Transfer Format 1988 May 4\nNIMS\n1 block\n"
_CODE_RE = re.compile(r"^```.*?^```[ \t]*$|`[^`\n]+`|\{/\*.*?\*/\}", re.DOTALL | re.MULTILINE)
_MENTION_RE = re.compile(r"@[A-Za-z]")
_PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


@pytest.fixture
def scratch_node_registry(monkeypatch: pytest.MonkeyPatch) -> None:
    """Give the examples a throwaway copy of the node and flow registries.

    Both language twins define the same node and flow ids; a second
    registration of an id is E2001 / E2007 by design.
    """
    for name in ("_node_specs", "_node_wrappers", "_node_functions", "_flow_specs", "_flow_functions"):
        monkeypatch.setattr(registry, name, dict(getattr(registry, name)))


def _doc(language: Language, name: str) -> Fence:
    return example(RECIPE_PAGES, name, language)


def _pipeline(language: Language, name: str) -> Callable[..., Any]:
    """Execute a documented ``main.py`` as a module (its ``__main__`` block stays off) and return the flow."""
    namespace: dict[str, Any] = {"__name__": f"recipe_{name.replace('-', '_')}"}
    exec(_doc(language, name).code, namespace)  # noqa: S102
    return namespace["pipeline"]


def _data_root(
    root: Path,
    inputs: Mapping[str, str | bytes],
    *,
    rdeconfig: str | None = None,
    metadef: Mapping[str, Any] | str | None = None,
    custom_schema: Mapping[str, Any] | None = None,
    custom: Mapping[str, Any] | None = None,
) -> Path:
    """Build ``root/data`` the way an uploaded run looks, and return the data directory."""
    data = root / "data"
    for directory in ("inputdata", "invoice", "tasksupport"):
        (data / directory).mkdir(parents=True, exist_ok=True)
    for name, content in inputs.items():
        target = data / "inputdata" / name
        if isinstance(content, bytes):
            target.write_bytes(content)
        else:
            target.write_text(content, encoding="utf-8")
    schema = json.loads(json.dumps(_INVOICE_SCHEMA))
    schema["properties"]["custom"]["properties"] = dict(custom_schema or {})
    (data / "tasksupport" / "invoice.schema.json").write_text(json.dumps(schema, ensure_ascii=False), encoding="utf-8")
    metadef_text = metadef if isinstance(metadef, str) else json.dumps(metadef or {}, ensure_ascii=False)
    (data / "tasksupport" / "metadata-def.json").write_text(metadef_text, encoding="utf-8")
    if rdeconfig is not None:
        (data / "tasksupport" / "rdeconfig.yaml").write_text(rdeconfig, encoding="utf-8")
    invoice = {**_INVOICE, "custom": dict(custom or {})}
    (data / "invoice" / "invoice.json").write_text(json.dumps(invoice, ensure_ascii=False, indent=4), encoding="utf-8")
    return data


def _outputs(data: Path) -> set[str]:
    """Files the run produced, as paths relative to the data root (logs and the inputs left out)."""
    skipped = {"logs", "inputdata", "tasksupport", "temp"}
    return {path.relative_to(data).as_posix() for path in data.rglob("*") if path.is_file() and path.relative_to(data).parts[0] not in skipped and path.name != "invoice.json"}


def _metadata(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _image(fmt: str) -> bytes:
    from io import BytesIO

    buffer = BytesIO()
    Image.new("RGB", (8, 8), "red").save(buffer, fmt)
    return buffer.getvalue()


def _assert_failed(report: RunReport, data: Path, code: int) -> str:
    assert report.status == "failed"
    text = (data / "job.failed").read_text(encoding="utf-8")
    assert text.startswith(f"ErrorCode={code}\n"), text
    return text


@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
@pytest.mark.parametrize(
    ("manufacturer", "input_fence", "stem"),
    [("mpms", "format-dispatch-mpms-input", "run1"), ("lakeshore", "format-dispatch-lakeshore-input", "run2")],
)
def test_format_dispatch_reads_the_configured_format__tc_doc_rcp_ep_001(
    language: Language,
    manufacturer: str,
    input_fence: str,
    stem: str,
    tmp_path: Path,
) -> None:
    """TC-DOC-RCP-EP-001: the reader the setting selects feeds one shared set of outputs."""
    # Given: the page's rdeconfig.yaml with the manufacturer set, and the page's sample for that format
    config = _doc(language, "format-dispatch-config").code
    assert "manufacturer: mpms" in config
    sample = _doc(language, input_fence)
    assert sample.title is not None
    data = _data_root(
        tmp_path,
        {sample.title: sample.code},
        rdeconfig=config.replace("manufacturer: mpms", f"manufacturer: {manufacturer}"),
        metadef=SAMPLE_METADEF,
    )
    # When: running the documented flow through the Runner
    report = run_flow(_pipeline(language, "format-dispatch-flow"), data_root=tmp_path)
    # Then: CSV, metadata, graph and the Runner's thumbnail are written from either format
    assert report.status == "success", report.error
    assert _outputs(data) == {
        f"structured/{stem}.csv",
        "meta/metadata.json",
        f"main_image/{stem}.png",
        f"thumbnail/{stem}.png",
        f"nonshared_raw/{sample.title}",
    }
    curve = pd.read_csv(data / "structured" / f"{stem}.csv")
    assert list(curve.columns) == ["field", "moment"]
    assert curve["field"].tolist() == [-1000.0, 0.0, 1000.0]
    constant = _metadata(data / "meta" / "metadata.json")["constant"]
    expected = {"mpms": ("alpha", 300), "lakeshore": ("beta", 10)}[manufacturer]
    assert (constant["sample_name"]["value"], constant["temperature"]["value"]) == expected
    assert constant["temperature"]["unit"] == "K"


@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
@pytest.mark.parametrize(
    ("manufacturer", "upload", "message"),
    [
        ("acme", "run2.txt", "vsm.manufacturer is 'acme'. Remediation: Set vsm.manufacturer in tasksupport/rdeconfig.yaml to one of: mpms, lakeshore."),
        ("mpms", "run2.txt", "No .dat file was uploaded. Remediation: Upload the mpms .dat file."),
    ],
)
def test_format_dispatch_stops_before_writing__tc_doc_rcp_ep_002(
    language: Language,
    manufacturer: str,
    upload: str,
    message: str,
    tmp_path: Path,
) -> None:
    """TC-DOC-RCP-EP-002: an unknown setting or a missing file stops with 3007 and guidance."""
    # Given: a setting the flow cannot serve, or an upload that does not match the setting
    config = _doc(language, "format-dispatch-config").code.replace("manufacturer: mpms", f"manufacturer: {manufacturer}")
    data = _data_root(tmp_path, {upload: _doc(language, "format-dispatch-lakeshore-input").code}, rdeconfig=config, metadef=SAMPLE_METADEF)
    # When: running the documented flow
    report = run_flow(_pipeline(language, "format-dispatch-flow"), data_root=tmp_path)
    # Then: job.failed carries 3007 with the remediation, and no processing output exists
    assert _assert_failed(report, data, 3007) == f"ErrorCode=3007\nErrorMessage={message}\n"
    assert _outputs(data) == {f"nonshared_raw/{upload}", "job.failed"}


@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
@pytest.mark.parametrize(
    ("main_image", "expected_main", "expected_other"),
    [("b.tif", "b.png", "a.png"), (None, "a.png", "b.png")],
)
def test_register_files_publishes_images_and_invoice_copy__tc_doc_rcp_ep_003(
    language: Language,
    main_image: str | None,
    expected_main: str,
    expected_other: str,
    tmp_path: Path,
) -> None:
    """TC-DOC-RCP-EP-003: the named (or first) image becomes the main image; the invoice is copied byte for byte."""
    # Given: a PNG, a TIFF and a non-image, with or without custom.main_image
    png = _image("PNG")
    data = _data_root(
        tmp_path,
        {"a.png": png, "b.tif": _image("TIFF"), "notes.txt": "lab notes"},
        rdeconfig="system:\n  save_thumbnail_image: true\n",
        custom_schema=_MAIN_IMAGE_SCHEMA,
        custom={"main_image": main_image},
    )
    staged_invoice = (data / "invoice" / "invoice.json").read_bytes()
    # When: running the documented flow
    report = run_flow(_pipeline(language, "register-files-flow"), data_root=tmp_path)
    # Then: one main image (and its thumbnail), the rest as other images, empty metadata, the invoice copy
    assert report.status == "success", report.error
    assert _outputs(data) == {
        f"main_image/{expected_main}",
        f"thumbnail/{expected_main}",
        f"other_image/{expected_other}",
        "meta/metadata.json",
        "structured/invoice_org.json",
        "nonshared_raw/a.png",
        "nonshared_raw/b.tif",
        "nonshared_raw/notes.txt",
    }
    copied = data / ("main_image" if expected_main == "a.png" else "other_image") / "a.png"
    assert copied.read_bytes() == png
    converted = data / ("main_image" if expected_main == "b.png" else "other_image") / "b.png"
    assert converted.read_bytes().startswith(_PNG_MAGIC)
    assert _metadata(data / "meta" / "metadata.json") == {"constant": {}, "variable": []}
    assert (data / "structured" / "invoice_org.json").read_bytes() == staged_invoice


@needs_pdfium
@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
def test_register_files_renders_a_pdf_main_image__tc_doc_rcp_ep_004(language: Language, tmp_path: Path) -> None:
    """TC-DOC-RCP-EP-004: a PDF named as the main image is rendered to PNG in main_image."""
    import matplotlib as mpl

    mpl.use("Agg")
    import matplotlib.pyplot as plt

    # Given: a one-page PDF report named in custom.main_image, next to a PNG
    pdf = tmp_path / "report.pdf"
    fig, ax = plt.subplots()
    ax.plot([0, 1], [0, 1])
    fig.savefig(pdf)
    plt.close(fig)
    data = _data_root(
        tmp_path / "run",
        {"report.pdf": pdf.read_bytes(), "a.png": _image("PNG")},
        custom_schema=_MAIN_IMAGE_SCHEMA,
        custom={"main_image": "report.pdf"},
    )
    # When: running the documented flow
    report = run_flow(_pipeline(language, "register-files-flow"), data_root=tmp_path / "run")
    # Then: the PDF's first page is the main image PNG, and the PNG upload is another image
    assert report.status == "success", report.error
    assert (data / "main_image" / "report.png").read_bytes().startswith(_PNG_MAGIC)
    assert (data / "other_image" / "a.png").is_file()


def _workbook(path: Path) -> None:
    with pd.ExcelWriter(path) as writer:
        pd.DataFrame({"sample_name": ["alpha", "beta"], "temperature": [300, None]}).to_excel(writer, sheet_name="data", index=False)


def _assert_one_tile_per_row(data: Path) -> None:
    rows = {directory.name: _metadata(directory / "meta" / "metadata.json")["constant"] for directory in sorted((data / "divided").iterdir())}
    assert rows == {
        "0001": {"sample_name": {"value": "alpha"}, "temperature": {"value": 300, "unit": "K"}},
        "0002": {"sample_name": {"value": "beta"}},
    }
    raw_copies = {path.relative_to(data).as_posix() for path in data.rglob("nonshared_raw/*")}
    assert raw_copies == {"nonshared_raw/notebook.xlsx"}
    assert sorted(path.name for path in (data / "inputdata").iterdir()) == [
        "notebook.xlsx",
        "notebook_row001.json",
        "notebook_row002.json",
    ]


@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
def test_prepare_inputs_makes_one_tile_per_row__tc_doc_rcp_ep_005(language: Language, tmp_path: Path) -> None:
    """TC-DOC-RCP-EP-005: prepare= splits the workbook before mode detection; a rerun gives the same tree."""
    # Given: the page's MultiDataTile setting and a two-row workbook (second row without temperature)
    data = _data_root(tmp_path, {}, rdeconfig=_doc(language, "prepare-inputs-config").code, metadef=SAMPLE_METADEF)
    _workbook(data / "inputdata" / "notebook.xlsx")
    pipeline = _pipeline(language, "prepare-inputs-flow")
    # When: running the documented flow, then running it again on the prepared inputs
    first = run_flow(pipeline, data_root=tmp_path)
    after_first = _outputs(data)
    second = run_flow(pipeline, data_root=tmp_path)
    # Then: the workbook and each row are tiles, row raw copies are removed, and the rerun changes nothing
    assert (first.status, second.status) == ("success", "success"), (first.error, second.error)
    _assert_one_tile_per_row(data)
    assert _outputs(data) == after_first


@LANGUAGES
def test_prepare_inputs_runs_from_the_cli__tc_doc_rcp_ep_006(language: Language, tmp_path: Path) -> None:
    """TC-DOC-RCP-EP-006: ``rdetoolkit run main:pipeline`` also runs prepare= before the tiles are cut."""
    # Given: the documented main.py at the project root, next to data/ with the workbook
    data = _data_root(tmp_path, {}, rdeconfig=_doc(language, "prepare-inputs-config").code, metadef=SAMPLE_METADEF)
    _workbook(data / "inputdata" / "notebook.xlsx")
    (tmp_path / "main.py").write_text(_doc(language, "prepare-inputs-flow").code, encoding="utf-8")
    # When: running the flow with the CLI, as the recipes index says works
    result = run_bash("rdetoolkit run main:pipeline", tmp_path)
    # Then: the run succeeds with one tile per row
    assert result.returncode == 0, result.stdout
    _assert_one_tile_per_row(data)


@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
@pytest.mark.parametrize(("staged_date", "expected_date"), [(None, "2023-07-19"), ("2020-01-01", "2020-01-01")])
def test_measurement_outputs_writes_csv_metadata_graphs__tc_doc_rcp_ep_007(
    language: Language,
    staged_date: str | None,
    expected_date: str,
    tmp_path: Path,
) -> None:
    """TC-DOC-RCP-EP-007: CSV, metadata and both graphs are written; the invoice date is filled only when empty."""
    # Given: the page's sample file and metadata-def.json, and an invoice with or without measured_date
    sample = _doc(language, "measurement-outputs-input")
    assert sample.title == "sample01.ras"
    data = _data_root(
        tmp_path,
        {sample.title: sample.code},
        metadef=_doc(language, "measurement-outputs-metadef").code,
        custom_schema={"measured_date": {"type": "string", "format": "date", "label": {"ja": "測定日", "en": "Measured date"}}},
        custom={"measured_date": staged_date},
    )
    # When: running the documented flow
    report = run_flow(_pipeline(language, "measurement-outputs-flow"), data_root=tmp_path)
    # Then: the outputs the page lists exist with the documented values
    assert report.status == "success", report.error
    assert _outputs(data) == {
        "structured/sample01.csv",
        "meta/metadata.json",
        "main_image/sample01.png",
        "other_image/sample01_log.png",
        "nonshared_raw/sample01.ras",
    }
    scan = pd.read_csv(data / "structured" / "sample01.csv")
    assert list(scan.columns) == ["two_theta", "intensity"]
    assert scan["intensity"].tolist() == [120.0, 135.0, 128.0]
    assert _metadata(data / "meta" / "metadata.json")["constant"] == {
        "sample_name": {"value": "alpha"},
        "tube_voltage": {"value": 40, "unit": "kV"},
    }
    invoice = json.loads((data / "invoice" / "invoice.json").read_text(encoding="utf-8"))
    assert invoice["custom"]["measured_date"] == expected_date


def _converter_project(tmp_path: Path, content: str) -> Path:
    data = _data_root(tmp_path, {"XPS.spe": content})
    converter = data / "tasksupport" / "converter"
    converter.write_text(_CONVERTER.replace("{python}", sys.executable), encoding="utf-8")
    converter.chmod(0o755)
    return data


@needs_pdfium
@POSIX_ONLY
@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
def test_external_converter_registers_its_outputs__tc_doc_rcp_ep_008(language: Language, tmp_path: Path) -> None:
    """TC-DOC-RCP-EP-008: the converter's CSV is registered and its PDF becomes the main image."""
    # Given: a bundled converter that accepts the upload
    data = _converter_project(tmp_path, "VENDOR spectrum")
    # When: running the documented flow
    report = run_flow(_pipeline(language, "external-converter-flow"), data_root=tmp_path)
    # Then: the export is copied unchanged and the PDF is rendered to PNG
    assert report.status == "success", report.error
    assert _outputs(data) == {"structured/XPS.csv", "main_image/XPS.png", "nonshared_raw/XPS.spe"}
    assert (data / "structured" / "XPS.csv").read_text(encoding="utf-8") == "binding_energy,counts\n284.8,1200\n"
    assert (data / "main_image" / "XPS.png").read_bytes().startswith(_PNG_MAGIC)


@POSIX_ONLY
@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
def test_external_converter_failure_writes_the_documented_job_failed__tc_doc_rcp_ep_009(
    language: Language,
    tmp_path: Path,
) -> None:
    """TC-DOC-RCP-EP-009: a converter that exits 1 stops the run with code 60, as the page shows."""
    # Given: a bundled converter that rejects the upload
    data = _converter_project(tmp_path, "not a vendor file")
    fence = _doc(language, "external-converter-flow")
    # When: running the documented flow
    report = run_flow(_pipeline(language, "external-converter-flow"), data_root=tmp_path)
    # Then: job.failed is the text the page shows, and nothing was registered
    assert _assert_failed(report, data, 60) == output_after(fence)
    assert _outputs(data) == {"nonshared_raw/XPS.spe", "job.failed"}


@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
@pytest.mark.parametrize(
    ("upload", "content", "message"),
    [
        ("XPS.spe", "binary", None),
        ("XPS_empty.vms", "", "XPS_empty.vms is not a VAMAS file. Remediation: Export the measurement again as VAMAS (.vms) and upload it."),
        ("XPS.csv", "a,b\n", "XPS.csv: .csv is not a supported file type. Remediation: Upload a VAMAS (.vms) file."),
    ],
)
def test_stop_on_unsupported_fails_with_guidance__tc_doc_rcp_ep_010(
    language: Language,
    upload: str,
    content: str,
    message: str | None,
    tmp_path: Path,
) -> None:
    """TC-DOC-RCP-EP-010: unported, empty and unknown inputs stop with 3007 before any output is written."""
    # Given: an input the flow must not convert
    data = _data_root(tmp_path, {upload: content})
    fence = _doc(language, "stop-on-unsupported-flow")
    # When: running the documented flow
    report = run_flow(_pipeline(language, "stop-on-unsupported-flow"), data_root=tmp_path)
    # Then: job.failed carries 3007 and the remediation (for XPS.spe, exactly the page's text), and no output
    expected = output_after(fence) if message is None else f"ErrorCode=3007\nErrorMessage={message}\n"
    assert _assert_failed(report, data, 3007) == expected
    assert _outputs(data) == {f"nonshared_raw/{upload}", "job.failed"}


@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
def test_stop_on_unsupported_converts_vamas__tc_doc_rcp_ep_010_ok(language: Language, tmp_path: Path) -> None:
    """TC-DOC-RCP-EP-010: a VAMAS file passes the checks and is written to structured/."""
    # Given: a file whose first line is the VAMAS identifier
    data = _data_root(tmp_path, {"XPS.vms": _VAMAS})
    # When: running the documented flow
    report = run_flow(_pipeline(language, "stop-on-unsupported-flow"), data_root=tmp_path)
    # Then: the run succeeds and the text is kept
    assert report.status == "success", report.error
    assert (data / "structured" / "XPS.txt").read_text(encoding="utf-8") == _VAMAS


def test_every_recipe_fence_is_executed__tc_doc_rcp_bv_001() -> None:
    """TC-DOC-RCP-BV-001: no python/bash fence escapes execution, and every test fence is executed."""
    # Given: every written recipe page, English twins included
    pages = written_pages(RECIPE_PAGES)
    # When: checking the markers and comparing the test names with this suite's executed set
    problems = [problem for path in pages for problem in marker_violations(path)]
    named = set(examples(page_path(page) for page in RECIPE_PAGES))
    # Then: runnable fences are claimed and every claimed fence is owned by a test here
    assert problems == []
    assert named == EXECUTED


def test_prose_has_no_mention_tokens__tc_doc_rcp_bv_002() -> None:
    """TC-DOC-RCP-BV-002: an ``@``-prefixed token may appear only inside code."""
    # Given: each written page with fences, inline code spans and MDX comments removed
    prose = {path: _CODE_RE.sub("", path.read_text(encoding="utf-8")) for path in written_pages(RECIPE_PAGES)}
    # When: searching the prose and headings for ``@`` followed by a letter
    hits = [f"{path.name}: {line}" for path, text in prose.items() for line in text.splitlines() if _MENTION_RE.search(line)]
    # Then: nothing would render as a GitHub mention
    assert hits == []


@pytest.mark.parametrize("page", RECIPE_PAGES)
def test_language_twins_carry_identical_examples__tc_doc_rcp_bv_003(page: str) -> None:
    """TC-DOC-RCP-BV-003: the Japanese and English pages execute the same code."""
    # Given: the Japanese page and its English twin (skipped until it is written)
    twin = twin_or_skip(page)
    # When: comparing their test fences by marker name
    # Then: names, languages and code are identical, so neither twin drifts
    assert comparable(twin) == comparable(page_path(page))
