"""Executed example for the XRD worked-example tutorial (``tutorials/examples/xrd``).

The page builds a structuring process for ``XRD_RIGAKU.ras`` from the
M-DaC_XRD repository (commit 1a5c1ef). That sample data is published under the
repository's own terms of use, so rdetoolkit does not redistribute it. The page
is replayed twice in fresh directories, fence by fence in page order:

- ``synthetic``: a small RAS file written by this module (made-up values, the
  same header keys and layout). It always runs, so the page's code, commands
  and data-independent transcripts are checked in every environment.
- ``mdac``: the real file, named by the environment variable
  ``RDETOOLKIT_MDAC_XRD_RAS``. Without it these cases skip. With it, every
  output the page shows must equal what the commands print.

EP table
========

======================  ==============================  ==================================  ===================
Step                    Partition                       Expected                            Test ID
======================  ==============================  ==================================  ===================
replayed page           synthetic / mdac input          run succeeds; documented files      TC-DOC-XRD-EP-001
                                                        exist; CSV header; 19 metadata keys
fragments               meta / csv / plot excerpts      each appears verbatim in main.py    TC-DOC-XRD-EP-002
invoice write           measurement_date null           filled with the scan start date     TC-DOC-XRD-EP-003
data-independent        validate, config, doctor        output equals the page              TC-DOC-XRD-EP-004
transcripts
real-data transcripts   mdac input                      every shown output equals the page  TC-DOC-XRD-EP-005
parse_ras unit test     the page's pytest file          pytest reports 1 passed             TC-DOC-XRD-EP-006
======================  ==============================  ==================================  ===================

BV table
========

======================  ==============================  ==================================  ===================
Check                   Boundary                        Expected                            Test ID
======================  ==============================  ==================================  ===================
documentation fences    every python/bash fence marked; names = replayed set                TC-DOC-XRD-BV-001
language twins          ja vs en test fences            identical names and code            TC-DOC-XRD-BV-002
======================  ==============================  ==================================  ===================
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import textwrap
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

from tests.v2.docs._doc_examples import (
    Fence,
    comparable,
    examples,
    fences,
    marker_violations,
    output_after,
    page_path,
    run_bash,
    twin_or_skip,
)

PAGE = "(03-tutorials)/(04-examples)/01-xrd.mdx"
PROJECT = "xrd-tutorial"
RAS_ENV = "RDETOOLKIT_MDAC_XRD_RAS"
RAS_SHA256 = "2e78f5daf944b30656172c5d1dbd90e7a0fe17b23fad721ee4d99e92a7f115d3"
RAS_NAME = "XRD_RIGAKU.ras"

# Fences replayed in page order: (name, how, where). ``where`` is the working
# directory of a shell fence or the file a written fence becomes, relative to
# the project; ``None`` runs in the directory that contains the project.
REPLAY: tuple[tuple[str, str, str | None], ...] = (
    ("init", "shell", None),
    ("metadata-def", "write", "container/data/tasksupport/metadata-def.json"),
    ("invoice-schema", "write", "container/data/tasksupport/invoice.schema.json"),
    ("invoice", "write", "container/data/invoice/invoice.json"),
    ("copy-templates", "shell", "."),
    ("validate-all", "shell", "."),
    ("new-config", "shell", "."),
    ("ras-module", "write", "container/modules/ras.py"),
    ("check-ras-script", "write", "container/check_ras.py"),
    ("check-ras", "shell", "container"),
    ("test-ras", "write", "container/tests/test_ras.py"),
    ("pytest-ras", "shell", "container"),
    ("main-basic", "write", "container/main.py"),
    ("doctor", "shell", "container"),
    ("run-main", "shell", "container"),
    ("csv-head", "shell", "container"),
    ("main-invoice", "write", "container/main.py"),
    ("run-invoice", "shell", "container"),
)
FRAGMENTS = ("fragment-meta", "fragment-csv", "fragment-plot")
DATA_INDEPENDENT = ("validate-all", "new-config", "doctor")
DATA_DEPENDENT = ("check-ras", "run-main", "csv-head", "run-invoice")

_RUN_ID_RE = re.compile(r"(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])")
_VOLATILE_JSON_RE = re.compile(r'"(?P<key>started_at|duration_ms)": (?:"[^"]*"|[0-9.e+-]+)')

# A RAS file with the layout and header keys the page relies on. The values are
# made up for this test; they are not measurement data.
_SYNTHETIC_HEADER = {
    "FILE_COMMENT": "synthetic",
    "FILE_MEMO": "written by the docs test",
    "FILE_OPERATOR": "tester",
    "FILE_SAMPLE": "Synthetic Sample",
    "FILE_USERGROUP": "docs",
    "FILE_VERSION": "1",
    "HW_XG_CURRENT_UNIT": "mA",
    "HW_XG_TARGET_NAME": "Cu",
    "HW_XG_VOLTAGE_UNIT": "kV",
    "HW_XG_WAVE_LENGTH_ALPHA1": "1.5",
    "HW_XG_WAVE_LENGTH_ALPHA2": "1.6",
    "HW_XG_WAVE_LENGTH_UNIT": "Angstrom",
    "MEAS_COND_XG_CURRENT": "10",
    "MEAS_COND_XG_VOLTAGE": "20",
    "MEAS_DATA_COUNT": "5",
    "MEAS_SCAN_END_TIME": "01/02/2020 10:05:00",
    "MEAS_SCAN_MODE": "CONTINUOUS",
    "MEAS_SCAN_SPEED": "1.0000",
    "MEAS_SCAN_SPEED_UNIT": "deg/min",
    "MEAS_SCAN_START": "10.0000",
    "MEAS_SCAN_START_TIME": "01/02/2020 10:00:00",
    "MEAS_SCAN_STEP": "0.5000",
    "MEAS_SCAN_STOP": "12.0000",
    "MEAS_SCAN_UNIT_X": "deg",
    "MEAS_SCAN_UNIT_Y": "counts",
}
_SYNTHETIC_ROWS = ("10.0000 5.0000 1.0000", "10.5000 8.0000 1.0000", "11.0000 40.0000 2.0000", "11.5000 9.0000 1.0000", "12.0000 4.0000 1.0000")


@dataclass(frozen=True)
class Session:
    project: Path
    outputs: dict[str, str]
    after_run: frozenset[str]
    metadata: dict[str, Any]
    csv_text: str


def _page() -> dict[str, Fence]:
    return examples([page_path(PAGE)])


def _synthetic_ras(path: Path) -> None:
    lines = ["*RAS_DATA_START", "*RAS_HEADER_START"]
    lines += [f'*{key} "{value}"' for key, value in _SYNTHETIC_HEADER.items()]
    lines += ["*RAS_HEADER_END", "*RAS_INT_START", *_SYNTHETIC_ROWS, "*RAS_INT_END", "*RAS_DATA_END"]
    path.write_bytes(("\r\n".join(lines) + "\r\n").encode("ascii"))


def _mdac_ras() -> Path:
    named = os.environ.get(RAS_ENV)
    if not named:
        pytest.skip(f"set {RAS_ENV} to M-DaC_XRD's source/{RAS_NAME} (commit 1a5c1ef) to replay the page on the real data")
    path = Path(named)
    assert path.is_file(), f"{RAS_ENV} names a missing file: {path}"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == RAS_SHA256, f"{path} is not the file the page documents"
    return path


def _files(root: Path) -> frozenset[str]:
    return frozenset(path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file())


def _replay(workdir: Path, place_input: Callable[[Path], object]) -> Session:
    page = _page()
    project = workdir / PROJECT
    outputs: dict[str, str] = {}
    after_run: frozenset[str] = frozenset()
    metadata: dict[str, Any] = {}
    csv_text = ""
    for name, how, where in REPLAY:
        fence = page[name]
        if how == "write":
            assert where is not None
            (project / where).parent.mkdir(parents=True, exist_ok=True)
            (project / where).write_text(fence.code, encoding="utf-8")
        else:
            cwd = workdir if where is None else project / where
            outputs[name] = run_bash(fence.code, cwd).stdout
        if name == "init":
            target = project / "container" / "data" / "inputdata" / RAS_NAME
            place_input(target)
        if name == "run-main":
            data = project / "container" / "data"
            after_run = _files(data)
            metadata = json.loads((data / "meta" / "metadata.json").read_text(encoding="utf-8"))
            csv_text = (data / "structured" / "XRD_RIGAKU.csv").read_text(encoding="utf-8")
    return Session(project, outputs, after_run, metadata, csv_text)


@pytest.fixture(scope="module")
def synthetic(tmp_path_factory: pytest.TempPathFactory) -> Session:
    """Replay the page on the synthetic RAS file written by this module."""
    workdir = tmp_path_factory.mktemp("xrd-synthetic")
    return _replay(workdir, _synthetic_ras)


@pytest.fixture(scope="module")
def mdac(tmp_path_factory: pytest.TempPathFactory) -> Session:
    """Replay the page on the real M-DaC_XRD file, or skip when it is not given."""
    source = _mdac_ras()
    workdir = tmp_path_factory.mktemp("xrd-mdac")
    return _replay(workdir, lambda target: shutil.copyfile(source, target))


@pytest.fixture(params=["synthetic", "mdac"])
def session(request: pytest.FixtureRequest) -> Session:
    """Each replay in turn: the synthetic one always, the real-data one when available."""
    return request.getfixturevalue(request.param)


def _normalized(output: str, project: Path) -> str:
    for root in (project.parent.resolve(), project.parent):
        output = output.replace(str(root), "/path/to")
    output = _VOLATILE_JSON_RE.sub(r'"\g<key>": <volatile>', output)
    return _RUN_ID_RE.sub("<run_id>", output).strip()


def _documented_tree() -> list[str]:
    """Paths of the output tree the page lists under ``data/``, as glob patterns."""
    tree = next(fence for fence in fences(page_path(PAGE)) if fence.language == "text" and fence.code.startswith("data/\n"))
    stack: list[str] = []
    paths = []
    for entry in tree.code.splitlines()[1:]:
        name = entry.lstrip("│ ├└─")
        depth = (len(entry) - len(name)) // 4 - 1
        stack[depth:] = [name.rstrip("/")]
        if not name.endswith("/"):
            paths.append("/".join(stack).replace("<run_id>", "*"))
    return paths


def test_replayed_page_writes_documented_outputs__tc_doc_xrd_ep_001(session: Session) -> None:
    """TC-DOC-XRD-EP-001: the page's flow succeeds and writes what the page lists."""
    # Given: the page replayed on a RAS file
    data = session.project / "container" / "data"
    definitions = json.loads((data / "tasksupport" / "metadata-def.json").read_text(encoding="utf-8"))
    # When: reading the run's exit code and the files it left
    missing = [pattern for pattern in _documented_tree() if not list(data.glob(pattern))]
    # Then: the run succeeded and the outputs a user checks are there
    assert session.outputs["run-main"].strip().endswith("\n0"), session.outputs["run-main"]
    assert missing == []
    assert session.csv_text.splitlines()[0] == "2theta (deg),intensity (counts)"
    assert list(session.metadata["constant"]) == list(definitions)
    assert {"main_image/XRD_RIGAKU.png", "thumbnail/XRD_RIGAKU.png", "nonshared_raw/XRD_RIGAKU.ras"} <= session.after_run


def test_fragments_appear_in_main__tc_doc_xrd_ep_002() -> None:
    """TC-DOC-XRD-EP-002: each excerpt the page explains is part of both full main.py versions."""
    # Given: the excerpts and the two full main.py fences
    page = _page()
    # When: indenting each excerpt to the flow body
    excerpts = [textwrap.indent(page[name].code, "    ") for name in FRAGMENTS]
    # Then: every excerpt appears verbatim in both versions
    for main in ("main-basic", "main-invoice"):
        assert [excerpt for excerpt in excerpts if excerpt not in page[main].code] == [], main


def test_invoice_gets_scan_date__tc_doc_xrd_ep_003(session: Session) -> None:
    """TC-DOC-XRD-EP-003: the extended flow fills the empty measurement date from the RAS header."""
    # Given: the documented invoice with measurement_date null, then the second run
    invoice = json.loads((session.project / "container" / "data" / "invoice" / "invoice.json").read_text(encoding="utf-8"))
    # When: reading the custom fields after the run
    # Then: the date comes from MEAS_SCAN_START_TIME and the other field is kept
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", invoice["custom"]["measurement_date"])
    assert invoice["custom"]["measurement_temperature"] == 25.0


def test_parse_ras_unit_test_passes__tc_doc_xrd_ep_006(synthetic: Session) -> None:
    """TC-DOC-XRD-EP-006: the page's parse_ras test runs under pytest and passes, as the page shows."""
    # Given: the pytest run replayed from the page
    output = synthetic.outputs["pytest-ras"]
    # When: reading pytest's summary line
    # Then: one test passed, the same count the page shows
    assert re.search(r"^1 passed\b", output, re.MULTILINE), output
    assert re.search(r"^1 passed\b", output_after(_page()["pytest-ras"]), re.MULTILINE)


@pytest.mark.parametrize("name", DATA_INDEPENDENT)
def test_data_independent_transcripts__tc_doc_xrd_ep_004(synthetic: Session, name: str) -> None:
    """TC-DOC-XRD-EP-004: commands whose output does not depend on the data print what the page shows."""
    # Given: the output block the page shows under the command
    documented = output_after(_page()[name])
    # When: normalizing the working directory
    # Then: the replayed command printed the same text
    assert _normalized(synthetic.outputs[name], synthetic.project) == _normalized(documented, synthetic.project)


@pytest.mark.parametrize("name", DATA_DEPENDENT)
def test_real_data_transcripts__tc_doc_xrd_ep_005(mdac: Session, name: str) -> None:
    """TC-DOC-XRD-EP-005: on the real file, every shown output equals what the command prints."""
    # Given: the output block the page shows under the command
    documented = output_after(_page()[name])
    # When: normalizing run ids, timings and the working directory
    # Then: the replayed command printed the same text
    assert _normalized(mdac.outputs[name], mdac.project) == _normalized(documented, mdac.project)


def test_real_data_metadata_and_csv__tc_doc_xrd_ep_005(mdac: Session) -> None:
    """TC-DOC-XRD-EP-005: on the real file, metadata.json equals the page and the CSV has 3501 rows."""
    # Given: the metadata.json fence the page shows
    shown = next(fence for fence in fences(page_path(PAGE)) if fence.title == "data/meta/metadata.json")
    # When: comparing it with the file the run wrote
    # Then: they are equal, and the CSV has the header plus 3501 data rows
    assert mdac.metadata == json.loads(shown.code)
    assert len(mdac.csv_text.splitlines()) == 1 + 3501


def test_every_fence_is_claimed_and_replayed__tc_doc_xrd_bv_001() -> None:
    """TC-DOC-XRD-BV-001: no python/bash fence escapes; every test fence is replayed or checked."""
    # Given: the Japanese page and its English twin when written
    pages = [page_path(PAGE)] + [path for path in [page_path(PAGE, "en")] if path.exists()]
    # When: checking markers and the set of test fence names
    problems = [problem for path in pages for problem in marker_violations(path)]
    # Then: every fence is claimed and every test fence is used by this module
    assert problems == []
    assert set(_page()) == {name for name, _, _ in REPLAY} | set(FRAGMENTS)


def test_language_twins_carry_identical_examples__tc_doc_xrd_bv_002() -> None:
    """TC-DOC-XRD-BV-002: the English page replays the same code as the Japanese one."""
    # Given: the Japanese page and its English twin (skipped until it is written)
    twin = twin_or_skip(PAGE)
    # When: comparing their test fences by marker name
    # Then: names, languages and code are identical
    assert comparable(twin) == comparable(page_path(PAGE))
