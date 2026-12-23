"""Issue #787: ``artifact`` must not produce an empty submission ZIP.

The former built-in exclusion ``.*`` was compiled as a regular expression and
searched against absolute paths, so it matched every file. Built-in exclusions
now match path components inside the source directory; explicit ``--exclude``
values stay regular expressions, searched against the relative path.
"""

from __future__ import annotations

import tarfile
import zipfile
from pathlib import Path

import pytest
from typer.testing import CliRunner

from rdetoolkit.cli.app import app
from rdetoolkit.impl.compressed_controller import get_artifact_archiver

INCLUDED = {
    "Dockerfile": "FROM python:3.12\n",
    "requirements.txt": "rdetoolkit\n",
    "main.py": "print('main')\n",
    "modules/process.py": "VALUE = 1\n",
    "tests/test_x.py": "def test_x(): pass\n",
}
EXCLUDED_BY_DEFAULT = {
    ".env": "SECRET=1\n",
    ".git/config": "[core]\n",
    "modules/.cache/blob": "x\n",
    "venv/lib/a.py": "x\n",
    ".venv/lib/b.py": "x\n",
    "lib/site-packages/c.py": "x\n",
}
ALL_FILES = {**INCLUDED, **EXCLUDED_BY_DEFAULT}


@pytest.fixture(params=["ordinary", ".checkout"], ids=["ordinary-parent", "hidden-parent"])
def container(request: pytest.FixtureRequest, tmp_path: Path) -> Path:
    source = tmp_path / request.param / "container"
    for rel, text in ALL_FILES.items():
        path = source / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
    return source


def _run_artifact(container: Path, *exclude: str, expect_output: str = "") -> dict[str, str]:
    archive = container.parent / "submission.zip"
    args = ["artifact", "-s", str(container), "-o", str(archive)]
    for pattern in exclude:
        args += ["-e", pattern]

    result = CliRunner().invoke(app, args)

    assert result.exit_code == 0, result.output
    assert expect_output in result.output
    with zipfile.ZipFile(archive) as zf:
        return {name: zf.read(name).decode("utf-8") for name in zf.namelist()}


def test_default_exclusions_keep_project_files(container: Path) -> None:
    """Only hidden, ``venv`` and ``site-packages`` components are left out."""
    assert _run_artifact(container) == INCLUDED


@pytest.mark.parametrize(
    ("pattern", "excluded_prefixes"),
    [
        (r"(^|[\\/])\.", (".env", ".git/", ".venv/", "modules/.cache/")),
        (r"^tests", ("tests/",)),
        (r"[\\/]tests[\\/]", ("tests/",)),
        (r"[\\/]tests([\\/]|$)", ("tests/",)),
    ],
    ids=["hidden-components", "anchored", "separator-files", "separator-directory"],
)
def test_explicit_regex_replaces_defaults_and_ignores_parents(
    container: Path,
    pattern: str,
    excluded_prefixes: tuple[str, ...],
) -> None:
    """Explicit regexes replace the defaults and never see parent directories."""
    expected = {name: text for name, text in ALL_FILES.items() if not name.startswith(excluded_prefixes)}

    assert _run_artifact(container, pattern) == expected


def test_targz_archiver_applies_builtin_exclusions(container: Path) -> None:
    """The tar.gz archiver shares the component-based rule."""
    archive = container.parent / "submission.tar.gz"

    archived = get_artifact_archiver("tar.gz", container, [], builtin_exclusions=True).archive(archive)

    with tarfile.open(archive, "r:gz") as tar:
        members = {m.name: tar.extractfile(m).read().decode("utf-8") for m in tar.getmembers()}  # type: ignore[union-attr]
    assert members == INCLUDED
    assert sorted(p.as_posix() for p in archived) == sorted(INCLUDED)


@pytest.mark.parametrize("pattern", [r"^main|[\\/]\.env$", r"(?i)^main|[\\/]\.env$"], ids=["plain", "inline-flag"])
def test_separator_led_alternative_survives_an_anchored_one(container: Path, pattern: str) -> None:
    """An anchored alternative must not disable a separator-led one in the same regex."""
    expected = {k: v for k, v in ALL_FILES.items() if k not in {"main.py", ".env"}}
    assert _run_artifact(container, pattern) == expected


@pytest.mark.parametrize("pattern", [r"^(?!modules)", r"(?i)^(?!modules)", r"\A(?!modules)", r"^(?!modules).+"])
def test_anchored_negative_lookahead_keeps_the_selected_directory(container: Path, pattern: str) -> None:
    """Relative-path anchors never match at the added leading separator."""
    assert _run_artifact(container, pattern) == {k: v for k, v in ALL_FILES.items() if k.startswith("modules/")}


@pytest.mark.parametrize("exclude", [(), ("^tests",)], ids=["default", "explicit"])
def test_file_links_leaving_the_source_directory_are_skipped(container: Path, exclude: tuple[str, ...]) -> None:
    """The bytes of a file outside the source directory never enter the ZIP."""
    outside = container.parent / "outside.txt"
    outside.write_bytes(b"outside-secret")
    try:
        (container / "notes.txt").symlink_to(outside)
        (container / "alias.py").symlink_to(container / "main.py")
    except OSError:
        pytest.skip("symlinks are not available")

    contents = _run_artifact(container, *exclude, expect_output="notes.txt")

    assert "notes.txt" not in contents
    assert "outside-secret" not in contents.values()
    assert contents["alias.py"] == INCLUDED["main.py"]


def test_repeated_run_does_not_archive_its_own_output(container: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The ZIP and its report are left out when they are written inside the source directory."""
    monkeypatch.chdir(container)
    runs = []
    for _ in range(2):
        result = CliRunner().invoke(app, ["artifact", "-s", ".", "-o", "submission.zip"])
        assert result.exit_code == 0, result.output
        with zipfile.ZipFile("submission.zip") as zf:
            assert zf.testzip() is None
            runs.append({name: zf.read(name).decode("utf-8") for name in zf.namelist()})

    assert Path("submission.md").is_file()
    assert runs == [INCLUDED, INCLUDED]
