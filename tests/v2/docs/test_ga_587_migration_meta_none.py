"""GA587: the #570 ``Meta.assign_vals`` change is an intentional v1 difference.

EP table
| Guide | Partition | Expected | Test ID |
|---|---|---|---|
| ja / en | behavior-differences page | one ``Meta.assign_vals`` ``None`` section citing #570 | GA587-EP-1 |
| ja / en | text after the table | 1.7.1 is the v1 column; no 1.7.x carries the fix yet | GA587-EP-2 |
| public API | ``None`` value / ``None`` unit source | key / unit omitted, file written | GA587-EP-3 |

BV / negative table
| Case | Expected | Test ID |
|---|---|---|
| earlier sections contain prose API references | allowed; no #570 table row is misplaced there | GA587-NEG-1 |
| non-``None`` unconvertible value | ``StructuredError`` with ecode 1, as the row says | GA587-NEG-2 |
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from rdetoolkit.exceptions import StructuredError
from rdetoolkit.rde2util import Meta

DOCS_DIR = Path(__file__).resolve().parents[3] / "docs"
PAGE = Path("(07-migration)") / "04-behavior-differences.mdx"
GUIDES = {"ja": DOCS_DIR / PAGE, "en": DOCS_DIR / "en" / PAGE}


def _guide(language: str) -> Path:
    guide = GUIDES[language]
    if not guide.exists():
        pytest.skip(f"{guide.relative_to(DOCS_DIR)} is not written yet")
    return guide


def _is_570_heading(line: str) -> bool:
    return line.startswith("### ") and "Meta.assign_vals" in line and "#570" in line


def _section(language: str) -> str:
    lines = _guide(language).read_text(encoding="utf-8").splitlines()
    start = next(index for index, line in enumerate(lines) if _is_570_heading(line))
    end = next((index for index in range(start + 1, len(lines)) if lines[index].startswith("#")), len(lines))
    return "\n".join(lines[start:end])


@pytest.mark.parametrize("language", ["ja", "en"])
def test_section_states_both_outcomes__ga587_ep_1(language: str) -> None:
    """GA587-EP-1: the guide has one #570 section stating the v1 and v2 outcomes."""
    # Given: the behavior-differences page of one language
    headings = [line for line in _guide(language).read_text(encoding="utf-8").splitlines() if _is_570_heading(line)]
    section = _section(language)
    # When / Then: exactly one section covers it, with the v1 failure and string forms and the v2 metadata.json
    assert len(headings) == 1
    assert "`None`" in section
    assert "ErrorCode=1" in section
    assert '"None"' in section
    assert "`metadata.json`" in section


@pytest.mark.parametrize("language", ["ja", "en"])
def test_note_states_17_line_status__ga587_ep_2(language: str) -> None:
    """GA587-EP-2: the section pins the v1 behavior to 1.7.1 and states the 1.7.x status."""
    # Given: the #570 section
    section = _section(language)
    # When / Then: it names the oracle release and the unreleased 1.7.x line
    assert "1.7.1" in section
    assert "1.7.x" in section


@pytest.mark.parametrize("language", ["ja", "en"])
def test_row_outside_section_is_not_counted__ga587_neg_1(language: str) -> None:
    """GA587-NEG-1: no table row elsewhere on the page restates the #570 change."""
    # Given: the page with the #570 section removed
    text = _guide(language).read_text(encoding="utf-8").replace(_section(language), "")
    # When: selecting table rows
    rows = [line for line in text.splitlines() if line.startswith("| ")]
    # Then: the change is documented in one place only
    assert not any("Meta.assign_vals" in row and "#570" in row for row in rows)


def test_documented_v2_outcome_holds__ga587_ep_3(tmp_path: Path) -> None:
    """GA587-EP-3: the v2 column matches the public Tier 1 API."""
    # Given: a typed field, a string field and a referenced unit, all receiving None
    definition = tmp_path / "metadata-def.json"
    definition.write_text(
        json.dumps(
            {
                "x": {"schema": {"type": "number"}},
                "s": {"schema": {"type": "string"}},
                "y": {"schema": {"type": "number"}, "unit": "$unit"},
            },
        ),
        encoding="utf-8",
    )
    metadata = Meta(definition)
    # When: assigning and writing
    metadata.assign_vals({"x": None, "s": None, "y": 3, "unit": None})
    destination = tmp_path / "metadata.json"
    metadata.writefile(str(destination))
    # Then: the None keys and the None unit are omitted, the file is written
    assert json.loads(destination.read_text(encoding="utf-8")) == {"constant": {"y": {"value": 3}}, "variable": []}


def test_unconvertible_value_still_fails__ga587_neg_2(tmp_path: Path) -> None:
    """GA587-NEG-2: the row's ErrorCode=1 caveat for non-None values holds."""
    # Given: a numeric definition
    definition = tmp_path / "metadata-def.json"
    definition.write_text('{"x": {"schema": {"type": "number"}}}', encoding="utf-8")
    metadata = Meta(definition)
    # When: assigning a non-None value that cannot be cast
    with pytest.raises(StructuredError) as raised:
        metadata.assign_vals({"x": "abc"})
    # Then: the existing cast error and code remain
    assert raised.value.ecode == 1
    assert re.search(r"failed to cast metaDef value", str(raised.value))
