"""The CLI reference page stays in step with the real typer command tree.

The page ``docs/(06-reference)/02-cli.mdx`` gives every command a heading whose
text is the command path: ``## init`` for a top-level command, ``## nodes`` for
a group and ``### nodes list`` for its subcommands. Headings with any other text
(``## 終了コード``) are prose. A subcommand's section includes its group's
introduction, so options shared by every subcommand (``validate``) are listed
once there.

EP table
========

====================  ==============================  =====================================  ==================
Item                  Partition                       Expected                               Test ID
====================  ==============================  =====================================  ==================
command headings      every leaf command and group    exactly one heading per command path   TC-DOC-CLI-EP-001
options / arguments   every leaf command              each flag and argument named           TC-DOC-CLI-EP-002
root options          shell completion flags          both named                             TC-DOC-CLI-EP-003
usage fences          every ``bash`` fence line       names an existing command              TC-DOC-CLI-EP-004
====================  ==============================  =====================================  ==================

BV table
========

====================  ==============================  =====================================  ==================
Item                  Boundary                        Expected                               Test ID
====================  ==============================  =====================================  ==================
headings              command removed or renamed      stale heading fails EP-001             TC-DOC-CLI-BV-001
headings              command added, not documented   missing heading fails EP-001           TC-DOC-CLI-BV-002
``graph``             group with no subcommands       documented and checked as a leaf       TC-DOC-CLI-BV-003
shared options        named only in the group intro   counted for each subcommand            TC-DOC-CLI-BV-004
====================  ==============================  =====================================  ==================
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import click
import pytest
import typer

from rdetoolkit.cli.app import app
from tests.v2.docs._doc_examples import DOCS_DIR, fences, page_path, twin_or_skip, written_pages

CLI_PAGE = "(06-reference)/02-cli.mdx"
PAGES = pytest.mark.parametrize(
    "doc",
    written_pages([CLI_PAGE]),
    ids=lambda path: "en" if path.relative_to(DOCS_DIR).parts[0] == "en" else "ja",
)

_HEADING_RE = re.compile(r"^(?P<level>#{2,3}) (?P<text>[^\n]+)$", re.MULTILINE)
_COMMAND_PATH_RE = re.compile(r"[a-z][a-z0-9-]*(?: [a-z][a-z0-9-]*)?")
_PROMPT_PREFIX = "python -m "


@dataclass(frozen=True)
class Section:
    """The text under one command heading, up to the next heading of the same or a higher level."""

    path: str
    body: str


def _command_tree() -> tuple[dict[str, Any], set[str]]:
    """Return the leaf commands by path and the group paths of the real CLI.

    Subcommands are found by duck typing: typer 0.29 builds its commands on a
    vendored click, so ``isinstance(command, click.Group)`` is False for a real
    typer group.
    """
    leaves: dict[str, Any] = {}
    groups: set[str] = set()

    def walk(command: Any, path: tuple[str, ...]) -> None:
        list_commands = getattr(command, "list_commands", None)
        names = list(list_commands(click.Context(command))) if list_commands is not None else []
        if not names:
            leaves[" ".join(path)] = command
            return
        if path:
            groups.add(" ".join(path))
        for name in names:
            child = command.get_command(click.Context(command), name)
            assert child is not None
            walk(child, (*path, name))

    walk(typer.main.get_command(app), ())
    return leaves, groups


def _sections(doc: Path) -> dict[str, Section]:
    text = doc.read_text(encoding="utf-8")
    headings = list(_HEADING_RE.finditer(text))
    sections: dict[str, Section] = {}
    for index, heading in enumerate(headings):
        path = heading["text"].strip()
        if not _COMMAND_PATH_RE.fullmatch(path):
            continue
        level = len(heading["level"])
        end = next((later.start() for later in headings[index + 1 :] if len(later["level"]) <= level), len(text))
        assert path not in sections, f"{doc.name}: two headings for `{path}`"
        sections[path] = Section(path, text[heading.end() : end])
    return sections


def _group_intro(sections: dict[str, Section], group: str) -> str:
    """The group's text before its first subcommand heading."""
    body = sections[group].body
    first_sub = re.search(r"^### ", body, re.MULTILINE)
    return body[: first_sub.start()] if first_sub else body


def _named(token: str, text: str) -> bool:
    return re.search(rf"(?<![\w-]){re.escape(token)}(?![\w-])", text) is not None


def _param_tokens(command: Any) -> list[str]:
    """Every option flag and argument name a reader sees in ``--help``."""
    tokens: list[str] = []
    for param in command.params:
        if getattr(param, "hidden", False) or param.name == "help":
            continue
        if param.param_type_name == "option":
            tokens.extend((*param.opts, *param.secondary_opts))
        else:
            tokens.append(param.metavar or (param.name or "").upper())
    return tokens


@PAGES
def test_every_command_has_exactly_one_heading__tc_doc_cli_ep_001(doc: Path) -> None:
    """TC-DOC-CLI-EP-001 / BV-001 / BV-002 / BV-003: command headings equal the real command paths."""
    leaves, groups = _command_tree()
    assert set(_sections(doc)) == set(leaves) | groups


@PAGES
def test_every_option_and_argument_is_named__tc_doc_cli_ep_002(doc: Path) -> None:
    """TC-DOC-CLI-EP-002 / BV-004: each flag and argument appears in its command's section."""
    sections = _sections(doc)
    leaves, _ = _command_tree()
    missing: list[str] = []
    for path, command in leaves.items():
        text = sections[path].body
        if " " in path:
            text += _group_intro(sections, path.split(" ")[0])
        missing.extend(f"{path} {token}" for token in _param_tokens(command) if not _named(token, text))
    assert missing == []


@PAGES
def test_root_completion_options_are_named__tc_doc_cli_ep_003(doc: Path) -> None:
    """TC-DOC-CLI-EP-003: the root shell-completion flags are documented."""
    text = doc.read_text(encoding="utf-8")
    root_flags = [flag for param in typer.main.get_command(app).params for flag in param.opts]
    assert root_flags == ["--install-completion", "--show-completion"]
    assert [flag for flag in root_flags if f"`{flag}`" not in text] == []


@PAGES
def test_every_usage_line_names_a_real_command__tc_doc_cli_ep_004(doc: Path) -> None:
    """TC-DOC-CLI-EP-004: each line of a ``bash`` fence runs ``rdetoolkit`` with an existing command."""
    leaves, groups = _command_tree()
    stale: list[str] = []
    for fence in fences(doc):
        assert fence.language == "bash", f"{doc.name}:{fence.line}: unexpected fence language {fence.language!r}"
        for line in fence.code.splitlines():
            words = [*line.removeprefix(_PROMPT_PREFIX).split(), ""]
            names_leaf = words[1] in leaves or " ".join(words[1:3]) in leaves
            # ``validate <サブコマンド>``: a group followed by a placeholder, not by an unknown subcommand.
            names_group = words[1] in groups and not _COMMAND_PATH_RE.fullmatch(words[2])
            if words[0] != "rdetoolkit" or not (names_leaf or names_group):
                stale.append(line)
    assert stale == []


def test_language_twins_document_the_same_commands() -> None:
    """The English page, once written, has the same command headings as the Japanese page."""
    twin = twin_or_skip(CLI_PAGE)
    assert _sections(twin).keys() == _sections(page_path(CLI_PAGE)).keys()
