"""Issue #787: ``package`` / ``artifact`` must not produce an empty submission ZIP.

The former built-in exclusion ``.*`` was compiled as a regular expression and
searched against absolute paths, so it matched every file. Built-in exclusions
now match path *components inside the source directory*; explicit ``--exclude``
values stay regular expressions but are matched against the path relative to
the source directory, so a hidden parent such as ``.checkout/`` no longer leaks
into the decision.

| ID | Target | Condition | Expected |
|----|--------|-----------|----------|
| TC-787-001 | ``package`` | default exclusions, ordinary / hidden parent | exact members and contents |
| TC-787-002 | ``artifact`` (deprecated alias) | default exclusions, ordinary / hidden parent | same members as ``package`` |
| TC-787-003 | ``package -e`` | hidden-component regex, hidden parent | regex sees only the relative path |
| TC-787-004 | ``package -e`` | regex anchored with ``^`` | anchored to the source directory |
| TC-787-005 | ``package -e`` | explicit regex given | built-in defaults are replaced (v1-compatible) |
| TC-787-006 | tar.gz compressor | built-in exclusions, hidden parent | exact members |
| TC-787-007 | ``package -e`` | regex starting with a path separator | top-level entries still match (v1-compatible) |
| TC-787-008 | ``package -e`` | ``^`` / ``\\A`` with a negative lookahead | relative path only, no leading separator |
| TC-787-009 | ``package -e`` | anchored and separator-led alternatives in one regex | both alternatives apply |
| TC-787-010 | ``package`` | file symlink to a target outside the source directory | skipped with a warning |
| TC-787-011 | ``package`` | same command twice, output inside the source directory | identical members and contents |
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


def _make_container(parent: Path) -> Path:
    container = parent / "container"
    for rel, text in {**INCLUDED, **EXCLUDED_BY_DEFAULT}.items():
        path = container / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(text.encode("utf-8"))
    return container


def _zip_contents(archive: Path) -> dict[str, str]:
    with zipfile.ZipFile(archive) as zf:
        return {name: zf.read(name).decode("utf-8") for name in zf.namelist()}


def _run_package(container: Path, *exclude: str, expect_output: str = "") -> dict[str, str]:
    archive = container.parent / "submission.zip"
    args = ["package", "-s", str(container), "-o", str(archive)]
    for pattern in exclude:
        args += ["-e", pattern]

    result = CliRunner().invoke(app, args)

    assert result.exit_code == 0, result.output
    assert expect_output in result.output
    return _zip_contents(archive)


@pytest.fixture(params=["ordinary", ".checkout"], ids=["ordinary-parent", "hidden-parent"])
def container(request: pytest.FixtureRequest, tmp_path: Path) -> Path:
    return _make_container(tmp_path / request.param)


@pytest.mark.parametrize(
    ("command", "output_flag"),
    [("package", "--output"), ("artifact", "--output-archive")],
    ids=["package", "artifact-alias"],
)
def test_default_exclusions_keep_project_files(container: Path, command: str, output_flag: str) -> None:
    """TC-787-001/002: defaults exclude only hidden/venv/site-packages components."""
    archive = container.parent / "submission.zip"

    result = CliRunner().invoke(app, [command, "-s", str(container), output_flag, str(archive)])

    assert result.exit_code == 0, result.output
    assert _zip_contents(archive) == INCLUDED


def test_explicit_regex_is_matched_against_relative_path(tmp_path: Path) -> None:
    """TC-787-003: a hidden-component regex must not match the hidden parent ``.checkout``."""
    container = _make_container(tmp_path / ".checkout")
    archive = tmp_path / "submission.zip"

    result = CliRunner().invoke(app, ["package", "-s", str(container), "-o", str(archive), "-e", r"(^|[\\/])\."])

    assert result.exit_code == 0, result.output
    expected = {**INCLUDED, "venv/lib/a.py": "x\n", "lib/site-packages/c.py": "x\n"}
    assert _zip_contents(archive) == expected


def test_explicit_exclude_replaces_builtin_defaults(tmp_path: Path) -> None:
    """TC-787-004/005: ``^tests`` is anchored to the source dir; ``-e`` replaces the defaults (v1-compatible)."""
    container = _make_container(tmp_path / "ordinary")
    (container / "modules" / "tests").mkdir()
    (container / "modules" / "tests" / "keep.py").write_bytes(b"k\n")
    archive = tmp_path / "submission.zip"

    result = CliRunner().invoke(app, ["package", "-s", str(container), "-o", str(archive), "-e", "^tests"])

    assert result.exit_code == 0, result.output
    expected = {k: v for k, v in {**INCLUDED, **EXCLUDED_BY_DEFAULT}.items() if not k.startswith("tests/")}
    expected["modules/tests/keep.py"] = "k\n"
    assert _zip_contents(archive) == expected


@pytest.mark.parametrize("pattern", [r"[\\/]tests[\\/]", r"[\\/]tests([\\/]|$)"], ids=["files", "directory"])
def test_separator_led_regex_still_matches_top_level_entries(tmp_path: Path, pattern: str) -> None:
    """TC-787-007: patterns written for absolute paths keep excluding top-level entries."""
    container = _make_container(tmp_path / "ordinary")
    archive = tmp_path / "submission.zip"

    result = CliRunner().invoke(app, ["package", "-s", str(container), "-o", str(archive), "-e", pattern])

    assert result.exit_code == 0, result.output
    expected = {k: v for k, v in {**INCLUDED, **EXCLUDED_BY_DEFAULT}.items() if not k.startswith("tests/")}
    assert _zip_contents(archive) == expected


def test_targz_compressor_builtin_exclusions_under_hidden_parent(tmp_path: Path) -> None:
    """TC-787-006: the tar.gz compressor shares the component-based built-in rule."""
    container = _make_container(tmp_path / ".checkout")
    archive = tmp_path / "submission.tar.gz"

    archiver = get_artifact_archiver("tar.gz", container, [], builtin_exclusions=True)
    archived = archiver.archive(archive)

    with tarfile.open(archive, "r:gz") as tar:
        members = {m.name: tar.extractfile(m).read().decode("utf-8") for m in tar.getmembers() if m.isfile()}  # type: ignore[union-attr]
    assert members == INCLUDED
    assert sorted(p.as_posix() for p in archived) == sorted(INCLUDED)


@pytest.mark.parametrize("pattern", [r"^main|[\\/]\.env$", r"(?i)^main|[\\/]\.env$"], ids=["plain", "inline-flag"])
def test_separator_led_alternative_survives_an_anchored_one(container: Path, pattern: str) -> None:
    """An anchored alternative must not disable a separator-led one in the same regex."""
    expected = {k: v for k, v in ALL_FILES.items() if k not in {"main.py", ".env"}}
    assert _run_package(container, pattern) == expected


@pytest.mark.parametrize("pattern", [r"^(?!modules)", r"(?i)^(?!modules)", r"\A(?!modules)", r"^(?!modules).+"])
def test_anchored_negative_lookahead_keeps_the_selected_directory(container: Path, pattern: str) -> None:
    """Relative-path anchors never match at the added leading separator."""
    assert _run_package(container, pattern) == {k: v for k, v in ALL_FILES.items() if k.startswith("modules/")}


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

    contents = _run_package(container, *exclude, expect_output="notes.txt")

    assert "notes.txt" not in contents
    assert "outside-secret" not in contents.values()
    assert contents["alias.py"] == INCLUDED["main.py"]


def test_repeated_run_does_not_archive_its_own_output(container: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The ZIP and its report are left out when they are written inside the source directory."""
    monkeypatch.chdir(container)
    runs = []
    for _ in range(2):
        result = CliRunner().invoke(app, ["package", "-s", ".", "-o", "submission.zip"])
        assert result.exit_code == 0, result.output
        with zipfile.ZipFile("submission.zip") as zf:
            assert zf.testzip() is None
            runs.append({name: zf.read(name).decode("utf-8") for name in zf.namelist()})

    assert Path("submission.md").is_file()
    assert runs == [INCLUDED, INCLUDED]
