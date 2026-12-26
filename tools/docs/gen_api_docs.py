"""Generate the API reference partials that the docs pages include.

Each API page in ``docs/`` names the objects it documents with an include::

    <include>/_api/src.rdetoolkit.rde2util.Meta.md</include>

This script collects those names, loads ``src/rdetoolkit`` with griffe (static
analysis, nothing is imported), and writes one Markdown partial per name to
``docs/_api/``. The partials are build output: ``docs/_api/`` is gitignored and
CI regenerates it before ``blume build``.

The output follows the options the MkDocs site used for mkdocstrings
(``docstring_style: google``, ``merge_init_into_class``,
``show_if_no_docstring``, ``show_root_heading``, source hidden), and pins every
heading to the id mkdocstrings gave it, so deep links keep working.

Usage, from the repository root::

    uv run --frozen --only-group docs python tools/docs/gen_api_docs.py
    uv run --frozen --only-group docs python tools/docs/gen_api_docs.py --check
"""

# ruff: noqa: T201, INP001
from __future__ import annotations

import argparse
import logging
import re
import sys
from collections.abc import Iterator
from pathlib import Path

import griffe

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
OUT = DOCS / "_api"
SEARCH_PATH = ROOT / "src"
PACKAGE = "rdetoolkit"
INCLUDE = re.compile(r"<include>/_api/(?P<ident>[\w.]+)\.md</include>")
SKIP_DIRS = {"node_modules", ".blume", "dist", "_api"}
MAX_HEADING = 6
CATEGORY_ORDER = (griffe.Kind.ATTRIBUTE, griffe.Kind.CLASS, griffe.Kind.FUNCTION, griffe.Kind.MODULE)
SIGNATURE_WIDTH = 80

_FENCE = re.compile(r"^(\s*)(`{3,}|~{3,})")


def is_closing_fence(line: str, opener: str) -> bool:
    """Return whether ``line`` closes a fence opened with ``opener`` (CommonMark: no info string)."""
    stripped = line.strip()
    run = len(stripped) - len(stripped.lstrip(opener[0]))
    return run >= len(opener) and not stripped[run:].strip()


_CODE_SPAN = re.compile(r"(`+)(?:(?!\1).)+?\1")
_MDX_SPECIAL = re.compile(r"([{}<>])")


def escape_prose(text: str) -> str:
    """Escape what MDX would read as JSX, outside code fences and code spans.

    The partials are included by both ``.md`` and ``.mdx`` pages, and a
    backslash escape renders the bare character in either.
    """
    out: list[str] = []
    fence: str | None = None
    for line in text.split("\n"):
        opener = _FENCE.match(line)
        if fence is None and opener:
            fence = opener.group(2)
            out.append(line)
            continue
        if fence is not None:
            if is_closing_fence(line, fence):
                fence = None
            out.append(line)
            continue
        pieces, start = [], 0
        for match in _CODE_SPAN.finditer(line):
            pieces.append(_MDX_SPECIAL.sub(r"\\\1", line[start : match.start()]))
            pieces.append(match.group(0))
            start = match.end()
        pieces.append(_MDX_SPECIAL.sub(r"\\\1", line[start:]))
        out.append("".join(pieces))
    return "\n".join(out)


def cell(text: str | None) -> str:
    """Render text for one Markdown table cell."""
    if not text:
        return ""
    return escape_prose(" ".join(text.split())).replace("|", "\\|")


def shown(annotation: object) -> object:
    """Hide stubgen's ``Incomplete`` placeholder, which the merged ``.pyi`` stubs carry."""
    return None if annotation is None or str(annotation) == "Incomplete" else annotation


def code_cell(text: object) -> str:
    """Render an annotation or default value as inline code in a table cell."""
    value = "" if text is None else str(text)
    return f"`{value}`".replace("|", "\\|") if value else ""


def collect_idents() -> list[str]:
    """Return every API object the docs pages include, sorted."""
    idents: set[str] = set()
    for path in DOCS.rglob("*.md*"):
        if path.suffix in {".md", ".mdx"} and not SKIP_DIRS & set(path.relative_to(DOCS).parts):
            idents.update(m.group("ident") for m in INCLUDE.finditer(path.read_text(encoding="utf-8")))
    return sorted(idents)


def resolve(package: griffe.Module, ident: str) -> griffe.Object:
    """Find the object an include names, following re-exports."""
    path = ident.removeprefix("src.")
    if path == PACKAGE:
        return package
    obj = package[path.removeprefix(f"{PACKAGE}.")]
    return obj.final_target if obj.is_alias else obj


def heading(level: int, text: str, anchor: str) -> str:
    """Render a heading pinned to ``anchor``."""
    return f"{'#' * min(level, MAX_HEADING)} {text} [#{anchor}]"


def labels(obj: griffe.Object) -> str:
    """Render the mkdocstrings-style labels (property, classmethod, ...)."""
    shown = sorted(label for label in obj.labels if label in {"property", "classmethod", "staticmethod", "abstractmethod", "async", "dataclass"})
    return "".join(f" *{label}*" for label in shown)


def format_parameters(parameters: griffe.Parameters, *, drop_self: bool) -> list[str]:
    """Render each parameter as it appears in a signature."""
    rendered: list[str] = []
    seen_kw_only = False
    for parameter in parameters:
        if drop_self and parameter.name in {"self", "cls"} and not rendered:
            continue
        kind = parameter.kind
        if kind is griffe.ParameterKind.keyword_only and not seen_kw_only:
            rendered.append("*")
        seen_kw_only = seen_kw_only or kind in {griffe.ParameterKind.keyword_only, griffe.ParameterKind.var_positional}
        name = {griffe.ParameterKind.var_positional: "*", griffe.ParameterKind.var_keyword: "**"}.get(kind, "") + parameter.name
        if shown(parameter.annotation) is not None:
            name += f": {parameter.annotation}"
        if parameter.default is not None:
            name += f" = {parameter.default}" if shown(parameter.annotation) is not None else f"={parameter.default}"
        rendered.append(name)
    return rendered


def signature(obj: griffe.Object) -> str | None:
    """Render a Python signature block, or ``None`` for modules."""
    if isinstance(obj, griffe.Function):
        params = format_parameters(obj.parameters, drop_self=False)
        returns = f" -> {obj.returns}" if shown(obj.returns) is not None else ""
        head = f"{'async ' if 'async' in obj.labels else ''}def {obj.name}"
    elif isinstance(obj, griffe.Class):
        init = obj.members.get("__init__")
        params = format_parameters(init.parameters, drop_self=True) if isinstance(init, griffe.Function) else []
        returns = ""
        head = f"class {obj.name}"
    elif isinstance(obj, griffe.Attribute):
        annotation = f": {obj.annotation}" if shown(obj.annotation) is not None else ""
        value = f" = {obj.value}" if obj.value is not None else ""
        line = f"{obj.name}{annotation}{value}"
        return f"```python\n{line if len(line) <= SIGNATURE_WIDTH * 2 else line[: SIGNATURE_WIDTH * 2] + ' ...'}\n```"
    else:
        return None
    one_line = f"{head}({', '.join(params)}){returns}"
    if len(one_line) <= SIGNATURE_WIDTH or not params:
        return f"```python\n{one_line}\n```"
    body = "".join(f"    {param},\n" for param in params)
    return f"```python\n{head}(\n{body}){returns}\n```"


def render_section(section: griffe.DocstringSection) -> Iterator[str]:
    """Render one parsed Google-style docstring section."""
    kind = section.kind
    if kind is griffe.DocstringSectionKind.text:
        yield escape_prose(section.value)
    elif kind is griffe.DocstringSectionKind.parameters:
        rows = "\n".join(f"| `{p.name}` | {code_cell(shown(p.annotation))} | {cell(p.description)} | {code_cell(p.value) or '*required*'} |" for p in section.value)
        yield f"**Parameters:**\n\n| Name | Type | Description | Default |\n| --- | --- | --- | --- |\n{rows}"
    elif kind in {griffe.DocstringSectionKind.returns, griffe.DocstringSectionKind.yields}:
        title = "Returns" if kind is griffe.DocstringSectionKind.returns else "Yields"
        rows = "\n".join(f"| {code_cell(shown(r.annotation))} | {cell(r.description)} |" for r in section.value)
        yield f"**{title}:**\n\n| Type | Description |\n| --- | --- |\n{rows}"
    elif kind is griffe.DocstringSectionKind.raises:
        rows = "\n".join(f"| {code_cell(shown(r.annotation))} | {cell(r.description)} |" for r in section.value)
        yield f"**Raises:**\n\n| Type | Description |\n| --- | --- |\n{rows}"
    elif kind in {griffe.DocstringSectionKind.attributes, griffe.DocstringSectionKind.other_parameters}:
        title = "Attributes" if kind is griffe.DocstringSectionKind.attributes else "Other Parameters"
        rows = "\n".join(f"| `{a.name}` | {code_cell(shown(a.annotation))} | {cell(a.description)} |" for a in section.value)
        yield f"**{title}:**\n\n| Name | Type | Description |\n| --- | --- | --- |\n{rows}"
    elif kind is griffe.DocstringSectionKind.examples:
        yield "**Examples:**"
        for sub_kind, text in section.value:
            is_code = sub_kind is griffe.DocstringSectionKind.examples
            yield f"```python\n{text}\n```" if is_code else escape_prose(text)
    elif kind is griffe.DocstringSectionKind.admonition:
        title = section.title or str(section.value.annotation).capitalize()
        yield f"**{escape_prose(title)}:**\n\n{escape_prose(section.value.description)}"
    else:
        yield escape_prose(str(section.value))


def is_public(name: str) -> bool:
    """Apply mkdocstrings' default member filter (``!^_[^_]``)."""
    return not re.match(r"^_[^_]", name)


def members(obj: griffe.Object) -> list[griffe.Object]:
    """Return the members mkdocstrings would render, grouped by category, alphabetical."""
    if not isinstance(obj, (griffe.Class, griffe.Module)):
        return []
    picked: list[griffe.Object] = [member for name, member in obj.members.items() if isinstance(member, griffe.Object) and is_public(name) and not (name == "__init__" and isinstance(obj, griffe.Class))]
    return sorted(picked, key=lambda m: (CATEGORY_ORDER.index(m.kind) if m.kind in CATEGORY_ORDER else len(CATEGORY_ORDER), m.name))


def render(obj: griffe.Object, anchor: str, level: int) -> Iterator[str]:
    """Render an object, then its members one heading level deeper."""
    yield heading(level, f"`{obj.name}`{labels(obj)}", anchor)
    block = signature(obj)
    if block:
        yield block
    if obj.docstring is not None:
        for section in obj.docstring.parsed:
            yield from render_section(section)
    for member in members(obj):
        yield from render(member, f"{anchor}.{member.name}", level + 1)


def generate(idents: list[str], package: griffe.Module) -> tuple[dict[str, str], list[str]]:
    """Render every partial; return the outputs and the names that resolve to nothing."""
    outputs: dict[str, str] = {}
    missing: list[str] = []
    for ident in idents:
        try:
            obj = resolve(package, ident)
        except (KeyError, griffe.AliasResolutionError):
            missing.append(ident)
            continue
        outputs[ident] = "\n\n".join(render(obj, ident, 2)) + "\n"
    return outputs, missing


def main() -> int:
    """Entry point."""
    parser = argparse.ArgumentParser(description=(__doc__ or "").split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="only report includes that resolve to nothing")
    args = parser.parse_args()

    logging.getLogger("griffe").setLevel(logging.ERROR)
    idents = collect_idents()
    package = griffe.load(PACKAGE, search_paths=[SEARCH_PATH], docstring_parser="google", resolve_aliases=True)
    if not isinstance(package, griffe.Module):
        msg = f"{PACKAGE} did not load as a module"
        raise SystemExit(msg)
    outputs, missing = generate(idents, package)
    for ident in missing:
        print(f"error: <include>/_api/{ident}.md</include> names no object in {SEARCH_PATH}", file=sys.stderr)
    if args.check:
        return 1 if missing else 0

    OUT.mkdir(exist_ok=True)
    for stale in OUT.glob("*.md"):
        if stale.stem not in outputs:
            stale.unlink()
    for ident, text in outputs.items():
        (OUT / f"{ident}.md").write_text(text, encoding="utf-8")
    print(f"wrote {len(outputs)} API partial(s) to {OUT.relative_to(ROOT)}", file=sys.stderr)
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
