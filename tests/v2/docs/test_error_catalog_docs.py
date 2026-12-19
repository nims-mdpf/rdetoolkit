"""Documentation guards for the generated v2 error catalog.

EP table
========

=================  ==================  ============================  ====================
Input              Partition           Expected                      Test ID
=================  ==================  ============================  ====================
generated catalog  required v2 codes   E2101-E2105 and W1101 present TC-DOC-ERR-EP-001
reference page     ja and en locales   catalog included per locale   TC-DOC-ERR-EP-002
=================  ==================  ============================  ====================

BV table
========

=================  ==================  ============================  ====================
Input              Boundary            Expected                      Test ID
=================  ==================  ============================  ====================
other docs pages   zero catalog copies no handwritten catalog table TC-DOC-ERR-BV-001
=================  ==================  ============================  ====================
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).parents[3]
DOCS = ROOT / "docs"
CATALOG = DOCS / "_partials" / "error_catalog.md"
CATALOG_PAGE = Path("(06-reference)") / "03-error-catalog.mdx"
INCLUDE = "<include>/_partials/error_catalog.md</include>"
NOT_HANDWRITTEN = {"node_modules", "dist", ".blume", ".blume-verify", "_api", "v1"}


def test_generated_catalog_contains_template_codes__tc_doc_err_ep_001() -> None:
    """TC-DOC-ERR-EP-001: generated docs expose every Phase F template code."""
    # Given: the generated catalog page
    text = CATALOG.read_text(encoding="utf-8")
    # When: checking the required Phase F entries
    required = {'<a id="e2101"></a>E2101 |', '<a id="e2102"></a>E2102 |', '<a id="e2103"></a>E2103 |', '<a id="e2104"></a>E2104 |', '<a id="e2105"></a>E2105 |', '<a id="w1101"></a>W1101 |'}
    # Then: all entries are present in the generated source
    assert all(entry in text for entry in required)


def test_catalog_is_included_by_each_locale_page__tc_doc_err_ep_002() -> None:
    """TC-DOC-ERR-EP-002: the reference page of each written locale includes the generated catalog."""
    # Given: the Japanese catalog page and its English twin when one has been written
    pages = [DOCS / CATALOG_PAGE] + [page for page in [DOCS / "en" / CATALOG_PAGE] if page.exists()]
    # When: reading each page
    texts = [page.read_text(encoding="utf-8") for page in pages]
    # Then: every page renders the generated catalog instead of a copy
    assert all(INCLUDE in text for text in texts)


def test_no_handwritten_catalog_table_exists__tc_doc_err_bv_001() -> None:
    """TC-DOC-ERR-BV-001: catalog tables only exist in the generated partial (the frozen v1 tree has none)."""
    # Given: every handwritten Markdown page under docs
    pages = [
        path
        for path in DOCS.rglob("*.md*")
        if path.suffix in {".md", ".mdx"} and path != CATALOG and not NOT_HANDWRITTEN & set(path.relative_to(DOCS).parts)
    ]
    # When: looking for the generated catalog table's canonical header
    copies = [path for path in pages if "| Code | Name | Message template |" in path.read_text(encoding="utf-8")]
    # Then: no handwritten duplicate can drift from ERROR_CATALOG
    assert copies == []
