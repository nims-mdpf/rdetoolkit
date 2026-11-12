"""Executed examples for the v1-to-v2 migration pages.

EP table
========

====================  ======================  =============================  ====================
Example               Partition               Expected                       Test ID
====================  ======================  =============================  ====================
migrate commands      check, dry-run, write,  exit 0, page output, inputs    TC-DOC-MIG-EP-001
                      cross-module apply      left unchanged
``as_node`` bridge    legacy handler method  callable node preserves result TC-DOC-MIG-EP-002
converted flow        CLI and added entry     structured output written      TC-DOC-MIG-EP-003
import and decorator  ``@flow(error_code=)``  Runner accepts the flow        TC-DOC-MIG-EP-004
``load_run_config``   tasksupport + override  override and settings kept     TC-600-DOC-001
custom field cast     label-keyed row         keys resolved, values cast     GA603-DOC
====================  ======================  =============================  ====================

BV table
========

====================  ======================  =============================  ====================
Example               Boundary                Expected                       Test ID
====================  ======================  =============================  ====================
documentation fences  every python/bash fence marked; names = executed set  TC-DOC-MIG-BV-001
prose outside code    ``@`` + letter token     none (GitHub mention hazard)   TC-DOC-MIG-BV-002
language twins        ja vs en fences         identical names and code       TC-DOC-MIG-BV-003
====================  ======================  =============================  ====================

The EP tests run for the Japanese pages and for each English twin once it is
written (Session K4-5), so an example that only runs in one language is caught.
GA572's production entry ``ga572-main`` is executed for every outcome in
``tests/v2/test_ga_572_process_exit.py``.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from rdetoolkit.core import registry
from tests.v2.docs._doc_examples import (
    MIGRATION_PAGES,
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
    "legacy-source",
    "migrate-check",
    "migrate-apply-dry-run",
    "migrate-apply-write",
    "run-converted",
    "converted-entry",
    "cross-module-main",
    "migrate-apply-cross-module",
    "as-node-bridge",
    "v2-imports",
    "error-code-decorator",
    "load-run-config",
    "ga572-main",
    "ga603-custom-fields",
}
V1_CALLBACK = "def dataset(srcpaths, resource_paths):\n    pass\n"
_CODE_RE = re.compile(r"^```.*?^```[ \t]*$|`[^`\n]+`|\{/\*.*?\*/\}", re.DOTALL | re.MULTILINE)
_MENTION_RE = re.compile(r"@[A-Za-z]")


def _doc(language: Language, name: str) -> Fence:
    return example(MIGRATION_PAGES, name, language)


def _shown(fence: Fence, cwd: Path) -> tuple[int, str, str]:
    """Run a documented command; return its exit code, its output and the output the page shows.

    The page shortens absolute paths to paths relative to the working directory.
    """
    result = run_bash(fence.code, cwd)
    output = result.stdout.replace(f"{cwd.resolve()}/", "").replace(f"{cwd}/", "")
    return result.returncode, output.strip(), output_after(fence).strip()


@LANGUAGES
def test_migrate_commands_print_documented_output__tc_doc_mig_ep_001(language: Language, tmp_path: Path) -> None:
    """TC-DOC-MIG-EP-001: each documented migrate command succeeds and prints what the page shows."""
    # Given: the documented legacy source, and a v1 project whose callback lives in modules/
    legacy = tmp_path / "legacy.py"
    legacy.write_text(_doc(language, "legacy-source").code, encoding="utf-8")
    title = _doc(language, "cross-module-main").title
    assert title is not None
    entry = tmp_path / "cross" / title
    (entry.parent / "modules").mkdir(parents=True)
    entry.write_text(_doc(language, "cross-module-main").code, encoding="utf-8")
    (entry.parent / "modules" / "datasets_process.py").write_text(V1_CALLBACK, encoding="utf-8")
    # When: running check, dry-run apply and the written apply on legacy.py, then apply on the project
    runs = [_shown(_doc(language, name), tmp_path) for name in ("migrate-check", "migrate-apply-dry-run", "migrate-apply-write")]
    runs.append(_shown(_doc(language, "migrate-apply-cross-module"), tmp_path / "cross"))
    # Then: every command exits 0 with the page's output, writing only the requested --out copy
    assert [(code, output) for code, output, _ in runs] == [(0, shown) for _, _, shown in runs]
    assert legacy.read_text(encoding="utf-8") == _doc(language, "legacy-source").code
    assert (tmp_path / "converted" / "legacy.py").is_file()
    assert not (tmp_path / "legacy_migrated").exists()
    assert entry.read_text(encoding="utf-8") == _doc(language, "cross-module-main").code
    assert not (tmp_path / "cross" / "container_migrated").exists()


@pytest.fixture
def scratch_node_registry(monkeypatch: pytest.MonkeyPatch) -> None:
    """Give the example a throwaway copy of the node registry.

    The examples register fixed node and flow ids; both language twins run them,
    and a second registration of the same id is E2001 by design.
    """
    for name in ("_node_specs", "_node_wrappers", "_node_functions"):
        monkeypatch.setattr(registry, name, dict(getattr(registry, name)))


@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
def test_as_node_bridge_executes__tc_doc_mig_ep_002(language: Language) -> None:
    """TC-DOC-MIG-EP-002: the migration-only as_node bridge example is executable."""
    # Given: the complete documented bridge example
    namespace: dict[str, object] = {}
    # When: executing it as ordinary Python
    exec(_doc(language, "as-node-bridge").code, namespace)  # noqa: S102
    # Then: the example's own assertion ran and produced the documented value
    assert namespace["result"] == "SAMPLE.TXT"


@LANGUAGES
def test_converted_flow_runs__tc_doc_mig_ep_003(language: Language, tmp_path: Path) -> None:
    """TC-DOC-MIG-EP-003: the converted legacy.py runs from the CLI and with the added entry."""
    # Given: legacy.py converted as documented, placed in an init container with one .txt input
    (tmp_path / "legacy.py").write_text(_doc(language, "legacy-source").code, encoding="utf-8")
    assert run_bash(_doc(language, "migrate-apply-write").code, tmp_path).returncode == 0
    assert run_bash("rdetoolkit init", tmp_path).returncode == 0
    container = tmp_path / "container"
    converted = container / "legacy.py"
    converted.write_text((tmp_path / "converted" / "legacy.py").read_text(encoding="utf-8"), encoding="utf-8")
    (container / "data" / "inputdata" / "sample.txt").write_text("sample", encoding="utf-8")
    structured = container / "data" / "structured" / "structured.txt"
    # When: running the documented CLI command, then python legacy.py after appending the documented entry
    via_cli = run_bash(_doc(language, "run-converted").code, container)
    from_cli = structured.read_text(encoding="utf-8")
    structured.unlink()
    converted.write_text(
        converted.read_text(encoding="utf-8") + "\nfrom rdetoolkit import workflows\n\n" + _doc(language, "converted-entry").code,
        encoding="utf-8",
    )
    via_entry = run_bash("python legacy.py", container)
    # Then: both runs succeed and copy the input to data/structured/structured.txt
    assert (via_cli.returncode, via_entry.returncode) == (0, 0), via_cli.stdout + via_entry.stdout
    assert from_cli == "sample"
    assert structured.read_text(encoding="utf-8") == "sample"


@LANGUAGES
@pytest.mark.usefixtures("scratch_node_registry")
def test_imports_and_error_decorator_run__tc_doc_mig_ep_004(language: Language, tmp_path: Path) -> None:
    """TC-DOC-MIG-EP-004: the documented imports and ``@flow(error_code=...)`` form a runnable flow."""
    from rdetoolkit.testing import run_flow

    # Given: the documented import block followed by the error-code decorator example
    namespace: dict[str, object] = {}
    for name in ("v2-imports", "error-code-decorator"):
        exec(_doc(language, name).code, namespace)  # noqa: S102
    fixture_dir = tmp_path / "fixture"
    fixture_dir.mkdir()
    (fixture_dir / "sample.csv").write_text("a\n1\n", encoding="utf-8")
    # When: running the decorated flow through the Runner
    report = run_flow(namespace["pipeline"], fixture_dir)  # type: ignore[arg-type]
    # Then: the Runner accepts it and the run succeeds
    assert report.status == "success", report.error


@LANGUAGES
def test_load_run_config_example_executes__tc_600_doc_001(language: Language, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """TC-600-DOC-001: the helper example retains tasksupport settings in a real run."""
    from tests.v2.contract.fixtures import _generate

    # Given: valid invoice inputs, legacy settings and the documented example
    _generate.materialize_sut_case("invoice", tmp_path)
    (tmp_path / "data" / "tasksupport" / "rdeconfig.yaml").write_text(
        "system:\n  save_raw: true\ncustom:\n  label: retained\n", encoding="utf-8",
    )
    monkeypatch.chdir(tmp_path)
    namespace: dict[str, object] = {}
    # When: executing the complete example through the public API
    exec(_doc(language, "load-run-config").code, namespace)  # noqa: S102
    # Then: the override and unrelated discovered values reach the successful run
    from rdetoolkit.report.run_report import RunReport
    from rdetoolkit.types import RdeConfig

    config = namespace["config"]
    report = namespace["report"]
    assert isinstance(config, RdeConfig)
    assert isinstance(report, RunReport)
    assert config.system.extended_mode == "MultiDataTile"
    assert "extended_mode" in config.system.model_fields_set
    assert config.system.save_raw is True
    assert config.custom == {"label": "retained"}
    assert report.status == "success"


@LANGUAGES
def test_custom_fields_example_executes__ga603_doc(language: Language) -> None:
    """GA603-DOC: the documented label mapping and schema cast example runs."""
    # Given: the documented set_custom_fields example
    namespace: dict[str, object] = {}
    # When: executing it as ordinary Python
    exec(_doc(language, "ga603-custom-fields").code, namespace)  # noqa: S102
    # Then: its own assertion ran on the cast invoice
    assert namespace["invoice"].raw["custom"] == {"measured_date": "2023-07-19", "cycles": 12}  # type: ignore[attr-defined]


def test_every_migration_fence_is_executed__tc_doc_mig_bv_001() -> None:
    """TC-DOC-MIG-BV-001: no python/bash fence escapes execution, and every test fence is executed."""
    # Given: every written migration page, English twins included once they exist
    pages = written_pages(MIGRATION_PAGES)
    # When: checking the markers and comparing the test names with this suite's executed set
    problems = [problem for path in pages for problem in marker_violations(path)]
    named = set(examples(page_path(page) for page in MIGRATION_PAGES))
    # Then: runnable fences are claimed and every claimed fence is owned by an execution test
    assert problems == []
    assert named == EXECUTED


def test_prose_has_no_mention_tokens__tc_doc_mig_bv_002() -> None:
    """TC-DOC-MIG-BV-002: an ``@``-prefixed token may appear only inside code.

    GitHub does not turn ``@name`` into a mention inside a code span or fence,
    so ``@flow`` stays legal there and is caught everywhere else.
    """
    # Given: each written page with fences, inline code spans and MDX comments removed
    prose = {path: _CODE_RE.sub("", path.read_text(encoding="utf-8")) for path in written_pages(MIGRATION_PAGES)}
    # When: searching the prose and headings for ``@`` followed by a letter
    hits = [f"{path.name}: {line}" for path, text in prose.items() for line in text.splitlines() if _MENTION_RE.search(line)]
    # Then: nothing would render as a GitHub mention
    assert hits == []


@pytest.mark.parametrize("page", MIGRATION_PAGES)
def test_language_twins_carry_identical_examples__tc_doc_mig_bv_003(page: str) -> None:
    """TC-DOC-MIG-BV-003: the Japanese and English pages execute the same code."""
    # Given: the Japanese page and its English twin (skipped until it is written)
    twin = twin_or_skip(page)
    # When: comparing their test fences by marker name
    # Then: names, languages and code are identical, so neither twin drifts
    assert comparable(twin) == comparable(page_path(page))


def test_mention_check_sees_bare_tokens__tc_doc_mig_bv_002_neg() -> None:
    """TC-DOC-MIG-BV-002-NEG: the stripping keeps a bare ``@flow`` in prose visible."""
    # Given: one bare token in prose and the same token in code
    text = "Use @flow here.\n`@flow` and\n```python\n@flow\n```\n"
    # When: removing code the way BV-002 does
    prose = _CODE_RE.sub("", text)
    # Then: only the prose occurrence remains
    assert [line for line in prose.splitlines() if _MENTION_RE.search(line)] == ["Use @flow here."]
