"""Read the code fences of the Blume documentation pages that tests execute.

A fence is claimed by the MDX comment on the line directly above it:

- ``{/* test: name */}`` names a fence that a test executes or writes to disk.
- ``{/* no-test: reason */}`` exempts a ``python``/``bash`` fence, with the reason.

``python`` and ``bash`` fences must carry one of the two. Output and data
languages (``text``, ``console``, ``json``, ``csv``, ``yaml``) may stay unmarked,
and any other language is rejected so that a runnable snippet cannot escape the
rule under an unclassified tag. An unmarked ``text`` fence directly after a test
fence is the output the page shows for it.

English pages live under ``docs/en/`` at the Japanese page's relative path. A
check that needs a twin which is not written yet skips and names the file.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import Literal

import pytest

DOCS_DIR = Path(__file__).resolve().parents[3] / "docs"
TUTORIAL_PAGES = (
    "(03-tutorials)/01-first-flow.mdx",
    "(03-tutorials)/02-test-your-flow.mdx",
    "(03-tutorials)/03-debug-a-failure.mdx",
)
MIGRATION_PAGES = (
    "(07-migration)/01-overview.mdx",
    "(07-migration)/02-api-mapping.mdx",
    "(07-migration)/03-migrate-command.mdx",
    "(07-migration)/04-behavior-differences.mdx",
)
RECIPE_PAGES = (
    "(07-migration)/(06-recipes)/00-index.mdx",
    "(07-migration)/(06-recipes)/01-format-dispatch.mdx",
    "(07-migration)/(06-recipes)/02-register-files.mdx",
    "(07-migration)/(06-recipes)/03-prepare-inputs.mdx",
    "(07-migration)/(06-recipes)/04-measurement-outputs.mdx",
    "(07-migration)/(06-recipes)/05-external-converter.mdx",
    "(07-migration)/(06-recipes)/06-stop-on-unsupported.mdx",
)
MARKED_LANGUAGES = frozenset({"python", "bash"})
UNMARKED_LANGUAGES = frozenset({"text", "console", "json", "csv", "yaml"})

Language = Literal["ja", "en"]

_FENCE_RE = re.compile(
    r"^(?:\{/\* (?P<kind>test|no-test): (?P<label>[^\n]*?) \*/\}\n)?"
    r"```(?P<language>[^\s`]*)(?P<info>[^\n]*)\n(?P<code>.*?)^```[ \t]*$",
    re.DOTALL | re.MULTILINE,
)
_MARKER_RE = re.compile(r"\{/\* (?:test|no-test):")
_TITLE_RE = re.compile(r'title="(?P<title>[^"]+)"')
_NAME_RE = re.compile(r"[\w-]+")


@dataclass(frozen=True)
class Fence:
    path: Path
    line: int
    language: str
    title: str | None
    code: str
    test: str | None
    no_test: str | None


def page_path(page: str, language: Language = "ja") -> Path:
    return DOCS_DIR / page if language == "ja" else DOCS_DIR / "en" / page


def written_pages(pages: Iterable[str]) -> list[Path]:
    """Every Japanese page plus each English twin that exists."""
    return [path for page in pages for path in (page_path(page), page_path(page, "en")) if path.exists()]


def twin_or_skip(page: str) -> Path:
    twin = page_path(page, "en")
    if not twin.exists():
        pytest.skip(f"English twin {twin.relative_to(DOCS_DIR.parent)} is not written yet")
    return twin


def fences(path: Path) -> list[Fence]:
    text = path.read_text(encoding="utf-8")
    result = []
    for match in _FENCE_RE.finditer(text):
        title = _TITLE_RE.search(match["info"])
        result.append(
            Fence(
                path=path,
                line=text.count("\n", 0, match.start("language")) + 1,
                language=match["language"],
                title=title["title"] if title else None,
                code=match["code"],
                test=match["label"] if match["kind"] == "test" else None,
                no_test=match["label"] if match["kind"] == "no-test" else None,
            ),
        )
    return result


def marker_violations(path: Path) -> list[str]:
    """Describe each fence that could bypass execution without saying why."""
    text = path.read_text(encoding="utf-8")
    found = fences(path)
    problems = []
    if text.count("```") != 2 * len(found):
        problems.append(f"{path.name}: a ``` fence is not a top-level fence pair this checker can read")
    if len(_MARKER_RE.findall(text)) != sum(1 for fence in found if fence.test or fence.no_test):
        problems.append(f"{path.name}: a test/no-test marker is not on the line directly above a fence")
    for fence in found:
        where = f"{path.name}:{fence.line}"
        if fence.language not in MARKED_LANGUAGES | UNMARKED_LANGUAGES:
            problems.append(f"{where}: fence language {fence.language!r} is neither runnable nor output-only")
        elif fence.language in MARKED_LANGUAGES and not (fence.test or fence.no_test):
            problems.append(f"{where}: ```{fence.language} needs {{/* test: name */}} or {{/* no-test: reason */}}")
        elif fence.no_test is not None and fence.language not in MARKED_LANGUAGES:
            problems.append(f"{where}: no-test only exempts python/bash fences")
        if fence.test is not None and not _NAME_RE.fullmatch(fence.test):
            problems.append(f"{where}: test name {fence.test!r} must match [\\w-]+")
        if fence.no_test is not None and not fence.no_test.strip():
            problems.append(f"{where}: no-test needs a reason")
    return problems


def examples(paths: Iterable[Path]) -> dict[str, Fence]:
    """The test-marked fences of ``paths`` in page order, keyed by unique name."""
    named: dict[str, Fence] = {}
    for path in paths:
        for fence in fences(path):
            if fence.test is not None:
                assert fence.test not in named, f"test name {fence.test!r} is used twice"
                named[fence.test] = fence
    return named


def example(pages: Iterable[str], name: str, language: Language = "ja") -> Fence:
    """The fence ``name`` from the Japanese pages or, if it is written, the English twin."""
    pages = tuple(pages)
    owner = next((page for page in pages if name in examples([page_path(page)])), None)
    assert owner is not None, f"no page has a fence marked test: {name}"
    path = page_path(owner) if language == "ja" else twin_or_skip(owner)
    return examples([path])[name]


def comparable(path: Path) -> dict[str, tuple[str, str]]:
    """What the language twins must share: each test fence's language and code."""
    return {name: (fence.language, fence.code) for name, fence in examples([path]).items()}


def output_after(fence: Fence) -> str:
    """The unmarked ``text`` fence right after ``fence``: the output the page shows for it."""
    page = fences(fence.path)
    output = page[page.index(fence) + 1]
    assert output.language == "text" and output.test is None, f"{fence.test} is not followed by its output"
    return output.code


def run_bash(code: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    """Run a documented shell fence with this interpreter's ``rdetoolkit`` and ``python`` first on PATH."""
    env = {**os.environ, "PATH": f"{Path(sys.executable).parent}{os.pathsep}{os.environ['PATH']}"}
    return subprocess.run(
        ["bash", "-c", f"set -u\n{code}"],
        cwd=cwd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        timeout=300,
        check=False,
    )
