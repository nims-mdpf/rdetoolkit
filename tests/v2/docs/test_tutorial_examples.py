"""Executed examples for the v2 tutorials (first flow, its tests, then a failure).

The three pages are one session: each continues in the project the first
built. Every ``{/* test: name */}`` fence is replayed in page order in a fresh
directory. ``bash`` fences run as written from the session's working directory
(``pip install`` lines are skipped because the test environment already has
pytest). Fences titled with a project path are written there, a ``(続き)``
title appends to the file and a ``(変更箇所)`` title replaces the lines it shows.
The English twin spells the suffixes `` (continued)`` and `` (changed lines)``.

EP table
========

====================  ======================  ==============================  ====================
Step                  Partition               Expected                        Test ID
====================  ======================  ==============================  ====================
``rdetoolkit init``   new project directory   the documented tree exists      TC-DOC-TUT-EP-001
direct calls          node and plain ``@flow`` page tests pass under pytest   TC-DOC-TUT-EP-002
Runner-backed tests   rde_runner, run_flow    page tests pass under pytest    TC-DOC-TUT-EP-003
shell transcripts     check, run, report,     output equals the page          TC-DOC-TUT-EP-004
                      fail, diagnose, fix
====================  ======================  ==============================  ====================

BV table
========

====================  ======================  ==============================  ====================
Step                  Boundary                Expected                        Test ID
====================  ======================  ==============================  ====================
documentation fences  every python/bash fence test or no-test marker        TC-DOC-TUT-BV-001
language twins        ja vs en fences         same names, code, replay rule   TC-DOC-TUT-BV-002
====================  ======================  ==============================  ====================
"""

from __future__ import annotations

import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import pytest

from tests.v2.docs._doc_examples import (
    TUTORIAL_PAGES,
    Fence,
    comparable,
    examples,
    marker_violations,
    output_after,
    page_path,
    run_bash,
    twin_or_skip,
    written_pages,
)

PROJECT = "my-first-flow"
TRANSCRIPTS = (
    "validate-all",
    "doctor",
    "explain",
    "run-main",
    "report-show",
    "report-trace",
    "nodes-lint",
    "break-input",
    "read-job-failed",
    "report-diagnose",
    "report-explain",
    "explain-own-frames",
    "list-logs",
    "rerun-broken",
    "restore-input",
)
_DOC_RUN_REPORT_RE = re.compile(r"data/logs/run_report_[0-9a-f]{32}\.json")
# Run ids also appear inside file names such as ``events_<run_id>.jsonl``.
_RUN_ID_RE = re.compile(r"(?<![0-9a-f])[0-9a-f]{32}(?![0-9a-f])")
_DURATION_RE = re.compile(r"\b\d+(?:\.\d+)? ms\b")
# The RunReport JSON that ``rdetoolkit run`` prints carries the start time and
# timings of this run; ``report explain`` names the deepest pandas frame, whose
# file, line and function follow the installed pandas version.
_VOLATILE_JSON_RE = re.compile(r'"(?P<key>started_at|duration_ms)": (?:"[^"]*"|[0-9.e+-]+)')
_PANDAS_FRAME_RE = re.compile(r"\bpandas/\S+:\d+ in \S+")
_PASSED_RE = re.compile(r"^PASSED tests/test_pipeline\.py::(?P<name>\w+)$", re.MULTILINE)

Step = Literal["shell", "write", "append", "replace"]
_TITLE_SUFFIXES: dict[str, Step] = {
    "(続き)": "append",
    " (continued)": "append",
    "(変更箇所)": "replace",
    " (changed lines)": "replace",
}


@dataclass(frozen=True)
class Session:
    workdir: Path
    outputs: dict[str, str]
    passed: frozenset[str]


def _tutorial() -> dict[str, Fence]:
    return examples(page_path(page) for page in TUTORIAL_PAGES)


def _step(fence: Fence) -> Step:
    if fence.language == "bash":
        return "shell"
    if fence.title is None:
        message = f"{fence.path.name}:{fence.line}: test fence {fence.test!r} has no replay rule"
        raise AssertionError(message)
    return next((step for suffix, step in _TITLE_SUFFIXES.items() if fence.title.endswith(suffix)), "write")


def _target(fence: Fence) -> str:
    """The project path a titled fence writes to, without its replay suffix."""
    title = fence.title or ""
    return next((title.removesuffix(suffix) for suffix in _TITLE_SUFFIXES if title.endswith(suffix)), title)


def _replay(workdir: Path) -> dict[str, str]:
    project, cwd, cwd_file = workdir / PROJECT, workdir, workdir.parent / "cwd"
    outputs = {}
    for name, fence in _tutorial().items():
        step = _step(fence)
        if step == "shell":
            code = "\n".join(line for line in fence.code.splitlines() if not line.startswith("pip install"))
            code = _DOC_RUN_REPORT_RE.sub('"$(ls -t data/logs/run_report_*.json | head -1)"', code)
            outputs[name] = run_bash(f"{code}\npwd > '{cwd_file}'", cwd).stdout
            cwd = Path(cwd_file.read_text(encoding="utf-8").strip())
            continue
        assert fence.title is not None
        target = project / _target(fence)
        if step == "write":
            target.write_text(fence.code, encoding="utf-8")
        elif step == "append":
            target.write_text(target.read_text(encoding="utf-8") + "\n\n" + fence.code, encoding="utf-8")
        else:
            *decorators, signature = fence.code.splitlines(keepends=True)
            source = target.read_text(encoding="utf-8")
            pattern = re.compile(rf"^@\w[^\n]*\n(?={re.escape(signature)})", re.MULTILINE)
            assert pattern.search(source), f"{name}: no decorated {signature!r} in {target}"
            target.write_text(pattern.sub("".join(decorators), source, count=1), encoding="utf-8")
    return outputs


@pytest.fixture(scope="module")
def session(tmp_path_factory: pytest.TempPathFactory) -> Session:
    """Replay the tutorial pages, then list which of the page's pytest tests passed."""
    workdir = tmp_path_factory.mktemp("tutorial") / "work"
    workdir.mkdir()
    outputs = _replay(workdir)
    verbose = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-rA", "-p", "no:cacheprovider", "tests"],
        cwd=workdir / PROJECT / "container",
        capture_output=True,
        text=True,
        timeout=300,
        check=False,
    )
    return Session(workdir, outputs, frozenset(match["name"] for match in _PASSED_RE.finditer(verbose.stdout)))


def _normalized(output: str, workdir: Path) -> str:
    output = output.replace(str(workdir.resolve()), "/path/to").replace(str(workdir), "/path/to")
    output = _VOLATILE_JSON_RE.sub(r'"\g<key>": <volatile>', output)
    output = _PANDAS_FRAME_RE.sub("<pandas frame>", output)
    return _DURATION_RE.sub("<n> ms", _RUN_ID_RE.sub("<run_id>", output)).strip()


def _tree(listing: str) -> list[Path]:
    """Paths of a ``tree``-style listing whose first line is the root."""
    root, *entries = listing.splitlines()
    stack, paths = [Path(root.rstrip("/"))], []
    for entry in entries:
        name = entry.lstrip("│ ├└─")
        level = (len(entry) - len(name)) // 4
        stack[level:] = [stack[level - 1] / name.rstrip("/")]
        paths.append(stack[level])
    return paths


def test_init_creates_documented_tree__tc_doc_tut_ep_001(session: Session) -> None:
    """TC-DOC-TUT-EP-001: ``rdetoolkit init`` creates every path the tutorial lists."""
    # Given: the tree shown right after the documented init command
    documented = _tree(output_after(_tutorial()["init"]))
    # When: looking for each path in the replayed project
    missing = [path for path in documented if not (session.workdir / path).exists()]
    # Then: the generated project has all of them
    assert len(documented) > 10
    assert missing == []


def test_direct_calls_pass__tc_doc_tut_ep_002(session: Session) -> None:
    """TC-DOC-TUT-EP-002: the page's node and direct ``@flow`` call tests pass."""
    # Given: the replayed project with the documented test file
    # When: pytest ran the file the tutorial wrote
    # Then: the tests that call the node and the flow as plain functions passed
    assert {"test_summarize", "test_pipeline_called_directly", "test_make_input_paths_rejects_escaping_name"} <= session.passed


def test_run_flow_examples_pass__tc_doc_tut_ep_003(session: Session) -> None:
    """TC-DOC-TUT-EP-003: the Runner-backed tests pass and the documented test command succeeds."""
    # Given: the replayed project with the documented test file
    # When: reading the Runner-backed tests and the documented ``rdetoolkit test`` run
    summary = session.outputs["run-pytest"].strip().splitlines()[-1]
    # Then: rde_runner and both run_flow forms passed and the documented command ran all six tests
    runner_backed = {"test_pipeline_with_rde_runner", "test_pipeline_through_runner", "test_fixture_dir_tree_has_no_metadata_def"}
    assert runner_backed <= session.passed
    assert summary.startswith("6 passed"), session.outputs["run-pytest"]


@pytest.mark.parametrize("name", TRANSCRIPTS)
def test_transcript_matches_page__tc_doc_tut_ep_004(session: Session, name: str) -> None:
    """TC-DOC-TUT-EP-004: each shown command output is what the command prints."""
    # Given: the output block the tutorial shows under the command
    documented = output_after(_tutorial()[name])
    # When: normalizing run ids, durations and the working directory in both
    # Then: the replayed command printed the same text
    assert _normalized(session.outputs[name], session.workdir) == _normalized(documented, session.workdir)


def test_every_tutorial_fence_is_claimed__tc_doc_tut_bv_001() -> None:
    """TC-DOC-TUT-BV-001: no python/bash fence can bypass execution unmarked.

    ``session`` replays every test fence of the Japanese pages, and ``_step``
    rejects a fence it has no replay rule for, so a claimed fence is executed.
    """
    # Given: every written tutorial page, English twins included once they exist
    pages = written_pages(TUTORIAL_PAGES)
    # When: checking that each runnable fence carries a test or no-test marker
    problems = [problem for path in pages for problem in marker_violations(path)]
    # Then: no fence is unclaimed, unclassified or detached from its marker
    assert problems == []
    assert all(_step(fence) for fence in _tutorial().values())


@pytest.mark.parametrize("page", TUTORIAL_PAGES)
def test_language_twins_carry_identical_examples__tc_doc_tut_bv_002(page: str) -> None:
    """TC-DOC-TUT-BV-002: the English tutorial replays the same code as the Japanese one."""
    # Given: the Japanese page and its English twin (skipped until it is written)
    twin = twin_or_skip(page)
    # When: comparing their test fences by marker name
    # Then: names, languages and code are identical, and each fence replays the same way
    assert comparable(twin) == comparable(page_path(page))
    replay = {name: (_step(fence), _target(fence)) for name, fence in examples([page_path(page)]).items()}
    assert {name: (_step(fence), _target(fence)) for name, fence in examples([twin]).items()} == replay
