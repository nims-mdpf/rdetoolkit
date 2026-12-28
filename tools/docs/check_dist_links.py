"""Check that every internal link in the built docs site resolves to a file.

`blume validate` trusts links that already start with the deploy base, so a
source link like `/rdetoolkit/workflows` (meant as the API page
`/rdetoolkit/rdetoolkit/workflows`) passes validation and 404s in production.
This walks the static output instead and fails on any same-site href or src
that has no file behind it.

Usage: python tools/docs/check_dist_links.py [docs/dist] [--base /rdetoolkit]
"""

# ruff: noqa: T201, INP001
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ATTR = re.compile(r'\s(?:href|src)="([^"]+)"')
SHOWN_PAGES = 3


def resolves(dist: Path, path: str) -> bool:
    """Whether a site path maps to a file, a directory index, or an ``.html`` page."""
    target = dist / path.lstrip("/")
    return target.is_file() or (target / "index.html").is_file() or target.with_suffix(".html").is_file()


def broken_links(dist: Path, base: str) -> dict[str, set[str]]:
    """Map each unresolved same-site URL path to the pages that link to it."""
    broken: dict[str, set[str]] = {}
    prefix = base.rstrip("/") + "/"
    for page in dist.rglob("*.html"):
        for url in ATTR.findall(page.read_text(encoding="utf-8", errors="replace")):
            parts = urlsplit(url)
            if parts.scheme or parts.netloc or not parts.path.startswith(prefix):
                continue
            path = unquote(parts.path[len(prefix) - 1 :])
            if path.startswith("/_image") or resolves(dist, path):
                continue
            broken.setdefault(parts.path, set()).add(str(page.relative_to(dist)))
    return broken


def main() -> int:
    """Print broken internal links and return 1 when any exist."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("dist", nargs="?", default="docs/dist", type=Path)
    parser.add_argument("--base", default="/rdetoolkit")
    args = parser.parse_args()
    broken = broken_links(args.dist, args.base)
    for url, pages in sorted(broken.items()):
        shown = ", ".join(sorted(pages)[:SHOWN_PAGES])
        if len(pages) > SHOWN_PAGES:
            shown += f" (+{len(pages) - SHOWN_PAGES} more)"
        print(f"broken: {url}  <- {shown}")
    print(f"{len(broken)} broken internal link target(s)")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
