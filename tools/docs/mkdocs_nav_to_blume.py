"""Restructure the post-codemod MkDocs tree into Blume's i18n and navigation layout.

Run once, after ``mkdocs-codemod.mjs --write docs`` and before ``mkdocs.yml`` is
deleted, from the repository root::

    python tools/docs/mkdocs_nav_to_blume.py            # dry run: print the plan
    python tools/docs/mkdocs_nav_to_blume.py --write    # apply

What it does, in terms of the reader-visible contract:

* Every page keeps its MkDocs URL. Pages move into ``(NN-group)/`` folders that
  mirror the ``mkdocs-static-i18n`` nav, and each page pins its old route with
  ``slug``, so the folder layout no longer has to match the URL layout.
* Japanese (the default locale) lives at the content root and English under
  ``en/``. Unsuffixed pages were shared by both navs in MkDocs; they stay in
  the Japanese tree and Blume serves them under ``/en/`` as fallback pages.
* Each nav group gets a ``meta.ts`` per locale, because Blume's explicit
  ``navigation.sidebar`` labels cannot be localized.
* Relative page links become root-relative routes (Blume moves them into the
  reader's locale), relative asset links are re-based onto the moved page, and
  mkdocstrings ``::: module.Object`` lines become ``<include>`` statements for
  the partials that ``tools/docs/gen_api_docs.py`` generates.
"""

# ruff: noqa: T201, INP001  (a one-shot CLI lever, deleted with mkdocs.yml)
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import quote, unquote

import yaml

DOCS = Path("docs")
CONTENT_EXT = (".md", ".mdx")
SKIP_DIRS = {"node_modules", "overrides", "dist", ".blume", "public", "_api"}
LOCALES = ("ja", "en")
DEFAULT_LOCALE = "ja"
UNLISTED_GROUP = "(99-unlisted)"


@dataclass
class Page:
    """One content file and where it goes."""

    src: Path
    locale: str
    route: str
    title: str | None
    dest: Path | None = None
    labels: dict[str, str] = field(default_factory=dict)
    hidden: bool = False

    def require_dest(self) -> Path:
        """Return the planned destination; ``place`` assigns one to every page."""
        if self.dest is None:
            msg = f"{self.src} has no destination"
            raise SystemExit(msg)
        return self.dest


@dataclass
class Group:
    """One nav section, with its label per locale."""

    folder: str
    labels: dict[str, str]


def _ignore_tags_loader() -> type[yaml.SafeLoader]:
    class Loader(yaml.SafeLoader):
        pass

    Loader.add_multi_constructor("", lambda loader, suffix, node: None)
    return Loader


def load_navs(config: Path) -> dict[str, list]:
    """Return the static-i18n nav for each locale."""
    data = yaml.load(config.read_text(encoding="utf-8"), Loader=_ignore_tags_loader())  # noqa: S506 - SafeLoader subclass
    for plugin in data["plugins"]:
        if isinstance(plugin, dict) and "i18n" in plugin:
            return {lang["locale"]: lang["nav"] for lang in plugin["i18n"]["languages"]}
    msg = "mkdocs.yml has no i18n plugin nav"
    raise SystemExit(msg)


def split_locale(rel: Path) -> tuple[str, Path]:
    """Return (locale, path without the locale suffix) for a content file."""
    stem = rel.stem
    for code in LOCALES:
        if stem.endswith(f".{code}"):
            return code, rel.with_name(stem[: -len(code) - 1] + rel.suffix)
    return "shared", rel


def route_of(base: Path) -> str:
    """Return the MkDocs route of a suffix-free content path, without slashes."""
    parts = list(base.with_suffix("").parts)
    if parts[-1] == "index":
        parts.pop()
    return "/".join(parts)


def read_title(text: str) -> str | None:
    """Return the frontmatter title, if any."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    meta = yaml.safe_load(match.group(1)) or {}
    return meta.get("title")


def inventory() -> dict[Path, Page]:
    """List every published content file under ``docs/``."""
    pages: dict[Path, Page] = {}
    seen: dict[tuple[str, str], Path] = {}
    for path in sorted(DOCS.rglob("*")):
        rel = path.relative_to(DOCS)
        if path.suffix not in CONTENT_EXT or SKIP_DIRS & set(rel.parts):
            continue
        locale, base = split_locale(rel)
        route = route_of(base)
        bucket = "en" if locale == "en" else DEFAULT_LOCALE
        if (bucket, route) in seen:
            msg = f"two {bucket} pages claim /{route}: {seen[bucket, route]} and {rel}"
            raise SystemExit(msg)
        seen[bucket, route] = rel
        pages[rel] = Page(rel, locale, route, read_title(path.read_text(encoding="utf-8")))
    return pages


def resolve_nav_ref(ref: str, locale: str, pages: dict[Path, Page]) -> Page:
    """Find the file a nav entry names for ``locale``, as static-i18n does."""
    ref_path = Path(ref)
    _, base = split_locale(ref_path)
    stem = base.with_suffix("")
    order = [f".{locale}", ""]
    for suffix in order:
        for ext in CONTENT_EXT:
            candidate = stem.with_name(stem.name + suffix + ext)
            if candidate in pages:
                return pages[candidate]
    msg = f"{locale} nav entry {ref!r} matches no file"
    raise SystemExit(msg)


def folder_slug(label: str) -> str:
    """Return an ASCII folder name for a nav label."""
    return re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")


def place(navs: dict[str, list], pages: dict[Path, Page]) -> list[tuple[Path, Group]]:
    """Assign each nav page its destination; return every nav group with its folder path."""
    groups: list[tuple[Path, Group]] = []

    def walk(items: dict[str, list], folder: Path) -> None:
        width = len(items[DEFAULT_LOCALE])
        for index in range(width):
            entry = {code: items[code][index] for code in LOCALES}
            ((label_ja, value_ja),) = entry["ja"].items()
            ((label_en, value_en),) = entry["en"].items()
            labels = {"ja": label_ja, "en": label_en}
            prefix = f"{index + 1:02d}"
            if isinstance(value_ja, list):
                sub = folder / f"({prefix}-{folder_slug(label_en)})"
                groups.append((sub, Group(sub.name, labels)))
                walk({"ja": value_ja, "en": value_en}, sub)
                continue
            for code, ref in (("ja", value_ja), ("en", value_en)):
                page = resolve_nav_ref(ref, code, pages)
                page.labels.setdefault(code, labels[code])
                if page.dest is not None:
                    continue
                if page.route == "":
                    page.dest = Path("en" if page.locale == "en" else "") / f"index{page.src.suffix}"
                    continue
                name = page.route.rsplit("/", 1)[-1]
                tree = Path("en") if page.locale == "en" else Path()
                page.dest = tree / folder / f"{prefix}-{name}{page.src.suffix}"

    walk(navs, Path())
    for page in pages.values():
        if page.dest is None:
            tree = Path("en") if page.locale == "en" else Path()
            page.dest = tree / UNLISTED_GROUP / f"{page.route.replace('/', '--') or 'index'}{page.src.suffix}"
            page.hidden = True
    return groups


FENCE = re.compile(r"^(\s*)(`{3,}|~{3,})")


def is_closing_fence(line: str, opener: str) -> bool:
    """Return whether ``line`` closes a fence opened with ``opener`` (CommonMark: no info string)."""
    stripped = line.strip()
    run = len(stripped) - len(stripped.lstrip(opener[0]))
    return run >= len(opener) and not stripped[run:].strip()


INLINE_CODE = re.compile(r"(`+)(?:(?!\1).)+?\1")
LINK = re.compile(
    r"(?P<lead>!?\[(?:[^\[\]]|\[[^\]]*\])*\]\()"
    r"(?P<target><[^>\n]*>|[^()\s]+(?:\([^()\s]*\)[^()\s]*)*)"
    r"(?P<tail>(?:\s+\"[^\"]*\")?\))",
)
HTML_ATTR = re.compile(r"(?P<lead>\b(?:src|href)=\")(?P<target>[^\"]+)(?P<tail>\")")
REFDEF = re.compile(r"^(?P<lead>\s{0,3}\[[^\]]+\]:\s*)(?P<target>\S+)(?P<tail>.*)$")
MKDOCSTRINGS = re.compile(r"^:::\s+(?P<ident>[\w.]+)\s*$")


@dataclass
class Rewriter:
    """Rewrites links and mkdocstrings blocks in one page body."""

    pages: dict[Path, Page]
    by_route: dict[tuple[str, str], Page]
    problems: list[str] = field(default_factory=list)
    api_idents: set[str] = field(default_factory=set)

    def route_link(self, source: Page, target: Page, fragment: str) -> str:
        """Return a root-relative route that Blume moves into the reader's locale."""
        route = "/" + target.route
        if target.locale == "en" and source.locale != "en":
            route = "/en" + ("" if route == "/" else route)
        return route + fragment

    def rewrite_target(self, source: Page, raw: str) -> str:
        """Rewrite one link destination."""
        bracketed = raw.startswith("<") and raw.endswith(">")
        target = raw[1:-1] if bracketed else raw
        if re.match(r"^[a-z][a-z0-9+.-]*:|^#|^/|^\{", target, re.I) or not target:
            return raw
        path_part, hash_mark, fragment = target.partition("#")
        fragment = hash_mark + fragment
        decoded = unquote(path_part)
        old = Path(os.path.normpath(source.src.parent / decoded))
        if old in self.pages:
            return self.route_link(source, self.pages[old], fragment)
        if not (DOCS / old).exists() or (DOCS / old).is_dir():
            mkdocs_route = old.as_posix().strip("/")
            mkdocs_route = "" if mkdocs_route == "." else mkdocs_route
            bucket = "en" if source.locale == "en" else DEFAULT_LOCALE
            page = self.by_route.get((bucket, mkdocs_route)) or self.by_route.get((DEFAULT_LOCALE, mkdocs_route))
            if page is not None:
                return self.route_link(source, page, fragment)
            self.problems.append(f"{source.src}: unresolved link {raw}")
            return raw
        rebased = os.path.relpath(old, source.require_dest().parent).replace(os.sep, "/")
        if "%" in path_part or " " in decoded:
            rebased = quote(rebased, safe="/()._-~")
        rebased += fragment
        return f"<{rebased}>" if bracketed else rebased

    def rewrite_line(self, source: Page, line: str) -> str:
        """Rewrite the links on one line outside code fences."""
        api = MKDOCSTRINGS.match(line)
        if api:
            ident = api.group("ident")
            self.api_idents.add(ident)
            return f"<include>/_api/{ident}.md</include>"
        ref = REFDEF.match(line)
        if ref:
            return ref.group("lead") + self.rewrite_target(source, ref.group("target")) + ref.group("tail")
        code_spans: dict[str, str] = {}

        def stash(match: re.Match[str]) -> str:
            key = f"\0{len(code_spans)}\0"
            code_spans[key] = match.group(0)
            return key

        masked = INLINE_CODE.sub(stash, line)
        for pattern in (LINK, HTML_ATTR):
            masked = pattern.sub(
                lambda m: m.group("lead") + self.rewrite_target(source, m.group("target")) + m.group("tail"),
                masked,
            )
        for key, value in code_spans.items():
            masked = masked.replace(key, value)
        return masked

    def rewrite_body(self, source: Page, body: str) -> str:
        """Rewrite a page body, leaving fenced code untouched."""
        out, fence = [], None
        for line in body.split("\n"):
            opener = FENCE.match(line)
            if fence is None and opener:
                fence = opener.group(2)[0] * len(opener.group(2))
                out.append(line)
                continue
            if fence is not None:
                if is_closing_fence(line, fence):
                    fence = None
                out.append(line)
                continue
            out.append(self.rewrite_line(source, line))
        return "\n".join(out)


def yaml_str(value: str) -> str:
    """Render a scalar as a one-line YAML (and TypeScript-safe) string."""
    return yaml.safe_dump(value, allow_unicode=True, default_style=None, width=1000).strip().removesuffix("...").strip()


JAPANESE = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")
JAPANESE_SHARE = 0.2


def is_japanese(text: str) -> bool:
    """Return whether prose is mostly Japanese, ignoring fenced code."""
    prose = re.sub(r"```.*?```", "", text, flags=re.S)
    letters = sum(ch.isalpha() for ch in prose)
    return letters > 0 and len(JAPANESE.findall(prose)) / letters > JAPANESE_SHARE


def with_frontmatter(text: str, page: Page) -> str:
    """Add ``slug`` and ``sidebar`` keys, and a title for pages that had none."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    lines = match.group(1).split("\n") if match else []
    body = text[match.end() :] if match else text
    title = page.title
    label = page.labels.get("en" if page.locale == "en" else DEFAULT_LOCALE)
    if title is None:
        title = label or page.route.rsplit("/", 1)[-1]
        lines.insert(0, f"title: {yaml_str(title)}")
    if page.locale == "shared" and len(set(page.labels.values())) > 1 and not is_japanese(body):
        # One file serves both locales and a sidebar label cannot vary by locale,
        # so an English page (the API reference) is labeled by its English title.
        label = None
    if page.route:
        lines.append(f"slug: {yaml_str(page.route)}")
    sidebar = []
    if label and label != title:
        sidebar.append(f"  label: {yaml_str(label)}")
    if page.hidden:
        sidebar.append("  hidden: true")
    if sidebar:
        lines.append("sidebar:")
        lines.extend(sidebar)
    return "---\n" + "\n".join(lines) + "\n---\n" + body


def meta_ts(title: str) -> str:
    """Render a folder ``meta.ts`` that sets the sidebar group title."""
    return f'import {{ defineMeta }} from "blume";\n\nexport default defineMeta({{ title: {json.dumps(title, ensure_ascii=False)} }});\n'


def plan(config: Path) -> tuple[dict[Path, Page], dict[Path, str], Rewriter]:
    """Compute every output file without touching the tree."""
    navs = load_navs(config)
    pages = inventory()
    groups = place(navs, pages)
    by_route = {("en" if p.locale == "en" else DEFAULT_LOCALE, p.route): p for p in pages.values()}
    rewriter = Rewriter(pages, by_route)

    outputs: dict[Path, str] = {}
    for page in pages.values():
        dest = page.require_dest()
        text = with_frontmatter((DOCS / page.src).read_text(encoding="utf-8"), page)
        head, sep, body = text.partition("\n---\n")
        outputs[dest] = head + sep + rewriter.rewrite_body(page, body)
    if len(outputs) != len(pages):
        msg = "two pages map to the same destination"
        raise SystemExit(msg)
    for folder, group in groups:
        outputs[folder / "meta.ts"] = meta_ts(group.labels["ja"])
        outputs[Path("en") / folder / "meta.ts"] = meta_ts(group.labels["en"])
    return pages, outputs, rewriter


def report(pages: dict[Path, Page], outputs: dict[Path, str], rewriter: Rewriter) -> None:
    """Print the move table and every link the lever could not resolve."""
    for page in sorted(pages.values(), key=lambda p: str(p.dest)):
        flag = " (hidden)" if page.hidden else ""
        print(f"{page.src} -> {page.dest}  /{page.route}{flag}")
    for problem in rewriter.problems:
        print(f"! {problem}", file=sys.stderr)
    metas = sum(1 for rel in outputs if rel.name == "meta.ts")
    print(
        f"{len(pages)} pages, {metas} meta.ts, {len(rewriter.api_idents)} API objects, {len(rewriter.problems)} unresolved link(s)",
        file=sys.stderr,
    )


def apply(pages: dict[Path, Page], outputs: dict[Path, str]) -> None:
    """Replace the source pages with the planned outputs and prune empty folders."""
    for page in pages.values():
        (DOCS / page.src).unlink()
    for rel, content in outputs.items():
        target = DOCS / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    for directory in sorted({p for p in DOCS.rglob("*") if p.is_dir()}, key=lambda p: -len(p.parts)):
        if not SKIP_DIRS & set(directory.relative_to(DOCS).parts) and not any(directory.iterdir()):
            directory.rmdir()


def main() -> int:
    """Entry point."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("--write", action="store_true", help="apply the plan (default: dry run)")
    parser.add_argument("--config", default="mkdocs.yml", type=Path)
    args = parser.parse_args()
    pages, outputs, rewriter = plan(args.config)
    report(pages, outputs, rewriter)
    if args.write:
        apply(pages, outputs)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
