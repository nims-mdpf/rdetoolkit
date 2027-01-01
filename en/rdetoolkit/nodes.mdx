---
title: rdetoolkit.nodes
slug: rdetoolkit/nodes
search:
  boost: 0.5
---

`rdetoolkit.nodes` provides the built-in nodes that you call from a flow. Built-in nodes package tasks that every structuring process needs, such as reading input and saving outputs. Every node is an ordinary function registered with `@node`, so you can test it by calling it directly outside a flow. For usage, see [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes).

Built-in nodes are always registered, so `rdetoolkit nodes list` lists them without `--module`. Names marked "not a node" in the table are ordinary functions or classes whose calls are not recorded in the call log.

| Purpose | Names |
| --- | --- |
| Reading input | `read_text`, `read_lines`, `detect_encoding`, `read_json`, `read_csv_with_header`, `read_excel`, `read_excel_fills`, `list_excel_sheets`, `read_key_values`, `unzip_inputs` |
| Saving structured files and the invoice | `save_csv`, `save_json`, `save_text`, `save_invoice` |
| Invoice custom values and description | `set_custom_fields`, `describe_features`, `resolve_custom_key` (not a node) |
| Metadata | `parse_invoice_meta`, `build_meta`, `save_meta` |
| Images | `to_png`, `to_jpeg`, `render_png`, `make_thumbnail`, `save_main_image`, `save_image`, `copy_file` |
| Copying to the raw directories | `copy_raw`, `remove_raw_copy`, `replace_raw_copy` |
| Graphs | `plot_lines`, `plot_scatter`, `save_figure`, `save_html_figure` |
| Running external programs | `run_program`, its return type `CompletedProgram` (not a node), `to_wine_path` (not a node) |
| Log file outputs | `artifact_logger`, its helper class `ArtifactLogger` (not a node) |
| Migration aid | `as_node` (not a node; registers a method of an existing class as a node) |

To convert PDF or SVG with `render_png`, you need an extra package (`pip install "rdetoolkit[render]"`). `save_html_figure` needs plotly (`pip install "rdetoolkit[plotly]"`).

The specification-driven API that draws graphs from CSV (`render_graph`) is not a built-in node. It is in [rdetoolkit.graph](</rdetoolkit/en/rdetoolkit/graph>).

---

## `read_text` [#src.rdetoolkit.nodes.read_text]

```python
def read_text(path: Path, *, encoding: str | None = None) -> str
```

Read a text file using a detected or an explicit character encoding.

Without ``encoding`` the legacy encoding preference is used while
retaining primary CP932 detection; a UTF-8 BOM is detected as
``utf-8-sig`` and stripped. An explicit ``encoding`` is applied as given
with strict error handling: bytes it cannot decode raise instead of being
decoded with another codec. Pass ``"utf-8-sig"`` rather than ``"utf-8"``
to strip a BOM.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Path` | Text file to read. | *required* |
| `encoding` | `str \| None` | Codec name, or None to detect it. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | Decoded text content. |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If the file does not exist. |
| `LookupError` | If ``encoding`` names no known codec. |
| `UnicodeDecodeError` | If the file is not valid in ``encoding``. |

---

## `read_lines` [#src.rdetoolkit.nodes.read_lines]

```python
def read_lines(
    path: Path,
    *,
    encoding: str | None = None,
    keepends: bool = False,
) -> list[str]
```

Read a text file as a list of lines.

The text is decoded exactly as by ``read_text`` and split as text-mode
``open(...).readlines()`` splits it: ``\n``, ``\r\n`` and ``\r`` end a
line and are read as ``\n``; other Unicode line separators do not split.
Without ``keepends`` the line endings are removed, as by
``f.read().splitlines()`` on an ordinary file, so a final line ending adds
no empty line.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Path` | Text file to read. | *required* |
| `encoding` | `str \| None` | Codec name, or None to detect it like ``read_text``. | `None` |
| `keepends` | `bool` | Whether each line keeps its ``"\n"``. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `list[str]` | The lines in file order; an empty file gives an empty list. |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If the file does not exist. |
| `LookupError` | If ``encoding`` names no known codec. |
| `UnicodeDecodeError` | If the file is not valid in ``encoding``. |

---

## `detect_encoding` [#src.rdetoolkit.nodes.detect_encoding]

```python
def detect_encoding(path: Path) -> str
```

Return the text encoding the builtin readers use when none is given.

This is the rule of v1 ``CharDecEncoding.detect_text_file_encoding``,
which ``read_text``, ``read_csv_with_header`` and ``read_json`` apply
without ``encoding``: a codec outside the usual set (ASCII, Shift-JIS,
UTF-8, UTF-8 with BOM, EUC-JP) is re-detected, and Shift-JIS is reported
as ``cp932``. Unlike v1, a primary CP932 detection is kept: v1 could
re-detect such a file as ``MacCyrillic``. The name is Python's canonical
codec name (``codecs.lookup(name).name``), such as ``utf-8``,
``utf-8-sig`` for a UTF-8 BOM, ``cp932`` or ``ascii``; an empty file gives
``utf-8``. It can be passed to ``open`` or to the readers' ``encoding=``.
As with the readers, a short, mostly ASCII CP932 text can be detected as
UTF-8; pass the encoding explicitly for such files.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Path` | File to inspect. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | Canonical codec name. |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If the file does not exist. |

---

## `read_json` [#src.rdetoolkit.nodes.read_json]

```python
def read_json(path: Path) -> Any
```

Read JSON using legacy encoding preferences with primary CP932 support.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Path` | JSON file to read. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Any` | The decoded JSON value. |

**Raises:**

| Type | Description |
| --- | --- |
| `OSError` | If the source cannot be read. |
| `json.JSONDecodeError` | If the source is not valid JSON. |

---

## `read_csv_with_header` [#src.rdetoolkit.nodes.read_csv_with_header]

```python
def read_csv_with_header(
    path: Path,
    *,
    encoding: str | None = None,
    skiprows: int | list[int] | Callable[[int], bool] | None = None,
    header: int | list[int] | Literal['infer'] | None = 'infer',
    **pandas_kwargs: object = {},
) -> pd.DataFrame
```

Read a CSV into a data frame, by default with its first row as the header.

Without options this reads the first row as the column names, as before.
``skiprows`` and ``header`` have their ``pandas.read_csv`` meaning: with
the default ``header="infer"`` the first row after ``skiprows`` is the
header unless ``names`` is given, in which case every row is data. Other
``pandas.read_csv`` options such as ``sep``, ``dtype=str``,
``keep_default_na=False`` or ``names`` are passed through unchanged.

Without ``encoding`` the legacy encoding preference is used while
retaining primary CP932 detection; an explicit ``encoding`` is used as
given and a decoding error is raised, never replaced by another codec.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Path` | CSV file to read. | *required* |
| `encoding` | `str \| None` | Codec name, or None to detect it. | `None` |
| `skiprows` | `int \| list[int] \| Callable[[int], bool] \| None` | Leading rows to skip, row positions, or a row predicate. | `None` |
| `header` | `int \| list[int] \| Literal['infer'] \| None` | Header row positions, ``"infer"``, or None for no header row. | `'infer'` |
| `pandas_kwargs` | `object` | Further ``pandas.read_csv`` options. | `{}` |

**Returns:**

| Type | Description |
| --- | --- |
| `pd.DataFrame` | Parsed data frame. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If ``iterator`` or ``chunksize`` is set, since pandas then returns a ``TextFileReader`` instead of a data frame. |
| `TypeError` | If ``pandas_kwargs`` names a second source with ``filepath_or_buffer``. |
| `LookupError` | If ``encoding`` names no known codec. |
| `UnicodeDecodeError` | If the file is not valid in the codec. |

---

## `read_excel` [#src.rdetoolkit.nodes.read_excel]

```python
def read_excel(
    path: Path,
    *,
    sheet_name: str | int | list[str] | list[int] | list[str | int] | None = 0,
    header: int | list[int] | None = 0,
    skiprows: int | list[int] | None = None,
    nrows: int | None = None,
    usecols: str | list[int] | list[str] | None = None,
    **pandas_kwargs: object = {},
) -> pd.DataFrame | dict[str, pd.DataFrame] | dict[int, pd.DataFrame] | dict[str | int, pd.DataFrame]
```

Read one, several or all worksheets using pandas row and column options.

This is the node form of the pandas-backed Excel reads used by v1 RDE
processing code. One sheet, selected by name or position, is returned as
a data frame. ``sheet_name=None`` returns every sheet in a dict keyed by
sheet name; a list returns the listed sheets in a dict keyed by the list
items as given, so ``["raw", 0]`` gives the keys ``"raw"`` and ``0``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Path` | Excel workbook to read. | *required* |
| `sheet_name` | `str \| int \| list[str] \| list[int] \| list[str \| int] \| None` | Worksheet name or zero-based position, a list of them, or None for all worksheets. | `0` |
| `header` | `int \| list[int] \| None` | Header row positions, or None for unlabelled source data. | `0` |
| `skiprows` | `int \| list[int] \| None` | Number or positions of rows to skip. | `None` |
| `nrows` | `int \| None` | Maximum number of data rows to read. | `None` |
| `usecols` | `str \| list[int] \| list[str] \| None` | pandas column selection. | `None` |
| `pandas_kwargs` | `object` | Additional pandas Excel reader options. | `{}` |

**Returns:**

| Type | Description |
| --- | --- |
| `pd.DataFrame \| dict[str, pd.DataFrame] \| dict[int, pd.DataFrame] \| dict[str \| int, pd.DataFrame]` | A data frame for one sheet, or a dict of data frames for None or a list. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If a selected sheet does not exist, the list is empty, or the file is not a recognisable workbook. |
| `zipfile.BadZipFile` | If an ``.xlsx`` container is corrupt. |

---

## `read_excel_fills` [#src.rdetoolkit.nodes.read_excel_fills]

```python
def read_excel_fills(
    path: Path,
    *,
    column: str | int,
    sheet_name: str | int = 0,
    header: int | None = 0,
    skiprows: int = 0,
    nrows: int | None = None,
) -> list[str | None]
```

Read the fill colour of one column for every data row of a worksheet.

Templates that select rows by cell colour combine this with
``read_excel``: called with the same ``sheet_name``, ``header``,
``skiprows`` and ``nrows``, the result has one entry per data-frame row,
so it can be assigned as a column. As in pandas, trailing rows without
values are not data rows, even when they are filled.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Path` | Excel workbook to read. | *required* |
| `column` | `str \| int` | Column letter (``"A"``) or zero-based position. | *required* |
| `sheet_name` | `str \| int` | Worksheet name or zero-based position. | `0` |
| `header` | `int \| None` | Zero-based header row after ``skiprows``, or None for no header. | `0` |
| `skiprows` | `int` | Number of leading worksheet rows to skip. | `0` |
| `nrows` | `int \| None` | Maximum number of data rows to read. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `list[str \| None]` | One entry per data row: the ARGB hex string of an RGB or indexed fill, |
| `list[str \| None]` | ``"theme:<n>"`` for a theme colour, or None for an unfilled cell. |

**Raises:**

| Type | Description |
| --- | --- |
| `KeyError` | If the named worksheet does not exist. |
| `IndexError` | If the worksheet position does not exist. |
| `ValueError` | If the column or row selection is invalid. |

---

## `list_excel_sheets` [#src.rdetoolkit.nodes.list_excel_sheets]

```python
def list_excel_sheets(path: Path) -> list[str]
```

Return the worksheet names of a workbook in workbook order.

The position of a name in the list is the ``sheet_name`` position
``read_excel`` accepts, so a sheet can be found by part of its name, for
example ``next(name for name in list_excel_sheets(path) if "raw" in name)``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Path` | Excel workbook to inspect. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[str]` | Worksheet names, including hidden sheets. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If the file is not a recognisable workbook. |
| `zipfile.BadZipFile` | If an ``.xlsx`` container is corrupt. |

---

## `read_key_values` [#src.rdetoolkit.nodes.read_key_values]

```python
def read_key_values(
    path: Path,
    *,
    key: str = 'key',
    value: str = 'value',
    encoding: str | None = None,
    missing_ok: bool = False,
) -> dict[str, str]
```

Read a two-column CSV such as ``tasksupport/default_value.csv`` into a dict.

With the default options the result equals v1
``rde2util.get_default_values(path)``: the encoding is detected with
chardet, rows are read with ``csv.DictReader`` and every value stays a
string. chardet can misdetect a short, mostly ASCII Shift-JIS file, as
in v1; pass ``encoding="cp932"`` for such files. The
result can be merged with measured values for ``build_meta``, as in
``build_meta({**defaults, **measured}, metadef)``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Path` | CSV file whose header row names the key and value columns. | *required* |
| `key` | `str` | Header of the key column. | `'key'` |
| `value` | `str` | Header of the value column. | `'value'` |
| `encoding` | `str \| None` | Text encoding, or None to detect it with chardet like v1. | `None` |
| `missing_ok` | `bool` | Whether a missing file returns an empty dict. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, str]` | One entry per data row; a repeated key keeps its last value. |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If the file does not exist and ``missing_ok`` is false. |
| `ValueError` | If a column is missing from the header, or a row has no cell for it. |

---

## `unzip_inputs` [#src.rdetoolkit.nodes.unzip_inputs]

```python
def unzip_inputs(
    src_zip: Path,
    dst_dir: Path,
    *,
    include_dirs: bool = False,
) -> list[Path]
```

Extract a ZIP or tar archive, repairing Shift-JIS ZIP member names.

The archive type is read from the file content, not its suffix: ZIP, and
tar uncompressed or compressed with gzip, bzip2 or xz (``.tar``,
``.tar.gz`` / ``.tgz``, ``.tar.bz2``, ``.tar.xz`` / ``.txz``).

ZIP extraction is ported from ``rde2util.unzip_japanese_zip`` and its
filename decoder: a member name without the UTF-8 flag is decoded as
CP932, so ``2θ_θ.TXT`` is restored from its cp437 mojibake. This differs
from v1 code that called ``ZipFile.extractall`` directly, which kept the
cp437 names. Tar member names are used as stored.

Each member's destination is resolved -- symlinks already present in
``dst_dir`` included -- and a member that would land outside ``dst_dir``
is skipped with a warning, the containment policy of
``impl._zip_encoding.extract_zip_with_encoding``. Without it a member named
like a pre-existing outward link overwrote the file behind the link.
Tar links, devices and FIFOs are also skipped with a warning, so only
regular files and directories are extracted.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_zip` | `Path` | ZIP or tar archive to extract. | *required* |
| `dst_dir` | `Path` | Destination directory. | *required* |
| `include_dirs` | `bool` | Whether directory entries of the archive, including empty directories, are returned as well. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `list[Path]` | Extracted file paths in archive order, including repeated members. |
| `list[Path]` | Directory entries are included only with ``include_dirs``; unsafe |
| `list[Path]` | and skipped entries are always excluded. Paths are absolute, matching |
| `list[Path]` | the resolved extraction directory. |

**Raises:**

| Type | Description |
| --- | --- |
| `zipfile.BadZipFile` | If the file is neither a ZIP nor a tar archive. |
| `tarfile.TarError` | If a tar archive is corrupt. |

---

## `save_csv` [#src.rdetoolkit.nodes.save_csv]

```python
def save_csv(
    df: pd.DataFrame,
    out: OutputContext,
    filename: str,
    *,
    float_format: str | None = None,
    header: bool | list[str] = True,
    index: bool = False,
    preamble: Sequence[Sequence[object]] | str | None = None,
    blank_line_after_preamble: bool = False,
    encoding: str = 'utf-8',
    quoting: int = csv.QUOTE_MINIMAL,
    lineterminator: str | None = None,
) -> Path
```

Save a data frame as CSV with optional headers, numeric formatting and dialect.

Migrated from ``retired/outputcontext_save_methods_v20.py::save_csv``.
Multi-level columns are rejected because they serialize as multiple
header rows, violating the v2 structured-data contract.

A ``preamble`` writes a block of lines before the table, such as the
``#title`` / ``#legend`` metadata header that ``rdetoolkit.graph`` parses.
Rows may have different numbers of fields and are written with the same
``quoting`` and ``lineterminator`` as the table. The preamble and the
table are encoded together once, so ``encoding="utf-8-sig"`` writes a
single byte order mark at the start of the file.

The defaults write the same bytes as before these options existed:
UTF-8, ``csv.QUOTE_MINIMAL`` and the platform line ending.

Nothing is written when an error below is raised.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `df` | `pd.DataFrame` | Data frame with a flat column index. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple output filename. | *required* |
| `float_format` | `str \| None` | Optional pandas floating-point format string. | `None` |
| `header` | `bool \| list[str]` | Whether to write headers, or explicit column aliases. | `True` |
| `index` | `bool` | Whether to write the data frame's index. | `False` |
| `preamble` | `Sequence[Sequence[object]] \| str \| None` | Rows written before the table, or a str written verbatim (it should end with its own line ending; ``quoting`` and ``lineterminator`` do not change it). | `None` |
| `blank_line_after_preamble` | `bool` | Write one empty line, using ``lineterminator``, between a non-empty preamble and the table. | `False` |
| `encoding` | `str` | Codec used for the whole file, for example ``"utf-8-sig"`` or ``"cp932"``. | `'utf-8'` |
| `quoting` | `int` | ``csv.QUOTE_MINIMAL``, ``csv.QUOTE_ALL``, ``csv.QUOTE_NONNUMERIC`` or ``csv.QUOTE_NONE``, applied to preamble rows and the table. A missing value (``None`` in a row, ``None`` or NaN in the table) is an empty field, quoted only where the mode quotes strings. ``QUOTE_STRINGS`` and ``QUOTE_NOTNULL`` are rejected because pandas and ``csv`` write missing values differently under them. The table follows ``DataFrame.to_csv``: values formatted by ``float_format`` are text, so ``QUOTE_NONNUMERIC`` quotes them. | `csv.QUOTE_MINIMAL` |
| `lineterminator` | `str \| None` | Line ending for preamble rows and the table; ``None`` uses ``os.linesep``. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the CSV under ``out.struct``. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If the data frame would require multiple header rows, ``quoting`` is not one of the four supported constants, or ``lineterminator`` is empty. |
| `TypeError` | If a preamble row is a single string instead of a sequence of fields, ``quoting`` is not an int, or ``lineterminator`` is not a str. |
| `LookupError` | If ``encoding`` is not a known text codec. |
| `UnicodeEncodeError` | If the text contains a character ``encoding`` cannot represent. |
| `csv.Error` | If a field cannot be written with ``quoting``, such as a delimiter under ``csv.QUOTE_NONE``. |

---

## `save_json` [#src.rdetoolkit.nodes.save_json]

```python
def save_json(
    content: object,
    out: OutputContext,
    filename: str,
    *,
    kind: OutputKind = 'struct',
    indent: int | None = 2,
    ensure_ascii: bool = False,
) -> Path
```

Save JSON-serializable content as UTF-8 under a selected output directory.

Migrated from ``retired/outputcontext_save_methods_v20.py::save_bytes``
with canonical JSON encoding added at the node boundary. The defaults
write two-space indentation with non-ASCII characters preserved.

Nothing is written when an error below is raised.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `content` | `object` | JSON-serializable value. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple output filename. | *required* |
| `kind` | `OutputKind` | Output directory kind, defaulting to structured data. | `'struct'` |
| `indent` | `int \| None` | Spaces per indentation level; ``None`` writes the whole value on one line with the ``json`` module's default separators. | `2` |
| `ensure_ascii` | `bool` | Escape non-ASCII characters as ``\uXXXX``. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the JSON file under the selected directory. |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If ``indent`` is not an int or ``None`` (a bool is rejected), ``ensure_ascii`` is not a bool, or ``content`` is not JSON-serializable. |
| `ValueError` | If ``indent`` is negative. |
| `UnicodeEncodeError` | If ``content`` holds a lone surrogate and ``ensure_ascii`` is false. |

---

## `save_text` [#src.rdetoolkit.nodes.save_text]

```python
def save_text(
    text: str,
    out: OutputContext,
    filename: str,
    *,
    kind: OutputKind = 'struct',
    encoding: str = 'utf-8',
) -> Path
```

Save a text artifact in a selected output directory.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `text` | `str` | Text to encode and save. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple output filename. | *required* |
| `kind` | `OutputKind` | Output directory kind. | `'struct'` |
| `encoding` | `str` | Character encoding used for the text bytes. | `'utf-8'` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the saved text file. |

---

## `save_invoice` [#src.rdetoolkit.nodes.save_invoice]

```python
def save_invoice(
    content: InvoiceData | Mapping[str, Any],
    out: OutputContext,
    *,
    indent: int | None = 4,
    drop_none: bool = False,
) -> Path
```

Save an edited invoice using the v1 JSON formatting contract.

This writes only the current tile's ``invoice.json``. The run-level
``InputPaths.invoice_org`` is read-only input: writing it so that later
tiles inherit a value is not supported (#603). Compute tile-specific
values in the tile's flow, for example with ``set_custom_fields``.

With ``drop_none=True`` the written JSON omits every ``None`` value of a
mapping and every ``None`` item of a list or tuple, at any depth, as v1
``InvoiceFile.overwrite`` sanitised invoices. ``0``, ``False``, ``""``
and containers left empty are kept. The removal works on a copy:
``InvoiceData.raw`` and the given mapping are not modified.

Nothing is written when an error below is raised.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `content` | `InvoiceData \| Mapping[str, Any]` | Parsed invoice or its raw JSON object. | *required* |
| `out` | `OutputContext` | Output resource context for the current tile. | *required* |
| `indent` | `int \| None` | Spaces per indentation level; ``None`` writes one line. | `4` |
| `drop_none` | `bool` | Omit ``None`` entries recursively from the written JSON. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the tile's invoice.json, UTF-8 with non-ASCII characters |
| `Path` | preserved and four-space indentation by default. |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If ``indent`` is not an int or ``None`` (a bool is rejected), ``drop_none`` is not a bool, or the invoice holds a value that is not JSON-serializable. |
| `ValueError` | If ``indent`` is negative. |

---

## `set_custom_fields` [#src.rdetoolkit.nodes.set_custom_fields]

```python
def set_custom_fields(
    invoice: InvoiceData,
    updates: Mapping[str, Any],
    *,
    schema: Mapping[str, Any] | Path | None = None,
    cast: bool = True,
    keep_empty_strings: bool = False,
) -> InvoiceData
```

Return a copy of the invoice with ``custom`` values cast by the invoice schema.

This is the v2 form of the v1 ``invoicefile._assign_invoice_val`` /
``rde2util.castval`` update of ``invoice.custom``. Each value is cast by
its ``properties.custom.properties.<key>`` ``type`` and ``format``:

- ``None``, NaN, NaT or ``pandas.NA`` (in any pandas / NumPy form, as
  in a frame read with ``dtype_backend="numpy_nullable"``) is stored as
  ``None`` for every type; filter such values out beforehand to keep
  the old value. Other NumPy scalars are cast as their Python value.
- ``boolean``: the strings ``"true"`` / ``"false"`` (case-insensitive,
  surrounding spaces ignored); any other value by Python truthiness.
- ``integer``: digits with an optional trailing unit (``"12 mm"`` -\> 12)
  or an integral float (``3.0`` -\> 3).
- ``number``: as ``integer`` when the text is integral, else a float.
- ``string`` with format ``date`` / ``date-time`` / ``time``: parsed by
  dateutil and written as ``YYYY-MM-DD`` / ISO 8601 / ``HH:MM:SS``;
  ``datetime.date`` and ``datetime.datetime`` values are accepted.
  Any other string format, or none, keeps the value unchanged,
  including a non-string value (v1 ``castval``). Such a value then
  fails the invoice validation after processing (``1.5 is not of
  type 'string'``, ErrorCode 4001), so convert it deliberately. To
  keep the digits as entered (``1.50``), read the cell as text
  (``read_excel(..., dtype=str)``): ``str(1.5)`` cannot restore them.

A string that is empty after stripping whitespace is not applied by
default, for every type: the key keeps its current value in
``custom``, or stays absent, as ``build_meta`` omits empty strings.
With ``keep_empty_strings=True`` the string is cast like any other
value: stored unchanged for a ``string`` field without a date format,
a type mismatch for ``integer`` / ``number`` / ``boolean`` and the
date formats. An undeclared key is rejected even with an empty value.

Keys keep their position in ``custom``; new keys are appended. The input
invoice is never modified.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoice` | `InvoiceData` | Parsed invoice to update. | *required* |
| `updates` | `Mapping[str, Any]` | New values keyed by custom field key. Use ``resolve_custom_key`` to translate schema labels. | *required* |
| `schema` | `Mapping[str, Any] \| Path \| None` | ``invoice.schema.json`` as a mapping or a path. Defaults to ``invoice.schema``, which the Runner fills with ``tasksupport/invoice.schema.json`` in every mode. | `None` |
| `cast` | `bool` | When false, values are stored as given and the schema is not read, so undeclared keys are accepted. Empty strings are then stored as well. | `True` |
| `keep_empty_strings` | `bool` | Cast empty and whitespace-only strings instead of skipping them. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `InvoiceData` | A new ``InvoiceData`` with the same mode and schema. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If a key is not declared in the schema (code 4011 ``InvoiceCustomKeyUndefined``), or a value does not match its declared type (the v1 message, code 1). |
| `ValueError` | If casting is requested and no schema is available. |

---

## `resolve_custom_key` [#src.rdetoolkit.nodes.resolve_custom_key]

```python
def resolve_custom_key(
    schema: Mapping[str, Any] | Path,
    label: str,
    *,
    lang: Literal['ja', 'en'] | None = None,
) -> str
```

Return the custom field key whose schema ``label`` equals ``label``.

Labels are compared exactly after stripping surrounding whitespace,
against ``label.ja`` and ``label.en`` or only the language given by
``lang``. A field whose ja and en labels are equal matches once.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `schema` | `Mapping[str, Any] \| Path` | ``invoice.schema.json`` as a mapping or a path. | *required* |
| `label` | `str` | Label text, such as a spreadsheet header cell. | *required* |
| `lang` | `Literal['ja', 'en'] \| None` | Restrict matching to one label language. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The key under ``properties.custom.properties``. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If no field has the label (code 4012 ``InvoiceCustomLabelUnknown``), or more than one field has it (code 4013 ``InvoiceCustomLabelAmbiguous``). |

---

## `describe_features` [#src.rdetoolkit.nodes.describe_features]

```python
def describe_features(
    invoice: InvoiceData,
    metadata: Metadata | Mapping[str, Any],
    metadef_path: Path | Mapping[str, Any],
) -> InvoiceData
```

Return a copy of the invoice with ``_feature`` metadata in its description.

This is the formatting the Runner applies after the flow when
``system.feature_description`` is enabled (v1
``update_description_with_features``), for programs that build or edit
the description themselves. For each ``metadata-def.json`` definition
marked ``_feature``, in definition order, one line
``<name.ja>(<unit>):<value>`` is appended to ``basic.description``; a
variable field gives its single value, or ``[A,B]`` for several rows,
and a field without a value adds nothing.

The Runner still appends the same lines to the saved ``invoice.json``
unless ``system.feature_description`` is false, so set it to false in
``rdeconfig.yaml`` when a flow saves the result of this node.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoice` | `InvoiceData` | Parsed invoice to update; it is not modified. | *required* |
| `metadata` | `Metadata \| Mapping[str, Any]` | Metadata as built by ``build_meta``, or ``metadata.json`` content with ``constant`` and ``variable`` sections. | *required* |
| `metadef_path` | `Path \| Mapping[str, Any]` | Path to ``metadata-def.json`` or its content. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `InvoiceData` | A new ``InvoiceData`` with the same mode and schema. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If the invoice has no ``basic`` object. |
| `StructuredError` | If the definition file cannot be read. |
| `KeyError` | If a ``_feature`` definition has no ``name.ja``. |

---

## `parse_invoice_meta` [#src.rdetoolkit.nodes.parse_invoice_meta]

```python
def parse_invoice_meta(invoice: InvoiceData, metadef_path: Path) -> Metadata
```

Validate invoice fields against a metadata definition.

This is the v2 node form of ``rde2util.Meta.__init__`` and
``Meta.assign_vals``. Its ``StructuredError`` validation failures are
intentionally preserved for migration parity.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoice` | `InvoiceData` | Parsed invoice data. | *required* |
| `metadef_path` | `Path` | Path to ``metadata-def.json``. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Metadata` | Metadata containing definition-assigned custom fields. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If a field violates the v1 metadata definition. |
| `OSError` | If the metadata definition cannot be read. |

---

## `build_meta` [#src.rdetoolkit.nodes.build_meta]

```python
def build_meta(
    values: Mapping[str, Any],
    metadef_path: Path | Mapping[str, Any],
    *,
    repeated: Mapping[str, Sequence[Any]] | None = None,
    match: Literal['key', 'original_name', 'both'] = 'both',
    keep_empty_strings: bool = False,
) -> Metadata
```

Build metadata by applying the RDE metadata definition to measured values.

Undefined keys and absent values are excluded. Values are converted using
``schema.type`` and ``schema.format``; literal units and ``$Key`` references
are resolved in definition order. Scalar values declared variable become a
single repeated row. The shared conversion engine keeps v1 output parity
without requiring v1 objects or adapters in user flows.

By default, source keys follow v1 ``Meta.assign_vals``: each definition reads the
value stored under its own definition key and falls back to its
``originalName`` only when the definition key is absent from the input.
The definition key therefore wins when both spellings are present, and
a definition key present with a None value is excluded without falling
back. ``match="key"`` disables alias matching; ``match="original_name"``
uses only the alias where one is declared, or the definition key when
``originalName`` is absent or None. An explicit empty-string alias is kept.
Strings are stripped before the emptiness check. By default, empty strings
are omitted before conversion for every schema type, including number,
integer and boolean. With ``keep_empty_strings=True``, they reach schema
conversion: string fields retain them where the format permits, whereas
number, integer and boolean fields raise ``StructuredError`` (ecode 1).
These rules also apply to variable cells and preserve their row positions.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `values` | `Mapping[str, Any]` | Measured values keyed by definition key or ``originalName``, including optional unit-reference sources. | *required* |
| `metadef_path` | `Path \| Mapping[str, Any]` | Path to ``metadata-def.json`` or a definition Mapping. Pass a filtered Mapping to select definitions without a temporary file. | *required* |
| `repeated` | `Mapping[str, Sequence[Any]] \| None` | Columns of repeated values for variable definitions. These override same-named entries in ``values`` and may differ in length. | `None` |
| `match` | `Literal['key', 'original_name', 'both']` | Source matching mode: ``key``, ``original_name`` or ``both``. The default ``both`` gives definition keys precedence. | `'both'` |
| `keep_empty_strings` | `bool` | Retain stripped empty strings instead of omitting them. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `Metadata` | Metadata ready for ``save_meta`` with typed values, units and rows. |

**Raises:**

| Type | Description |
| --- | --- |
| `RdeConfigError` | With code 1004 if ``match`` is unsupported. |
| `StructuredError` | If a value violates the metadata definition. |
| `OSError` | If the definition cannot be read. |
| `json.JSONDecodeError` | If the definition is not valid JSON. |

---

## `save_meta` [#src.rdetoolkit.nodes.save_meta]

```python
def save_meta(
    metadata: Metadata,
    out: OutputContext,
    *,
    indent: int | None = 4,
) -> Path
```

Save v2 metadata as the RDE ``metadata.json`` contract.

Constant custom values carry the corresponding ``metadata.units`` entry,
when present. Repeated cells come from ``metadata.variable`` and retain
their per-row units. The resulting shape matches the v1 metadata contract,
and the default four-space indentation matches v1 ``Meta.writefile``
byte for byte.

``metadata.basic`` is deliberately not written: ``metadata.json`` has no
slot for invoice basic information, and v1 never wrote it there.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `metadata` | `Metadata` | Metadata to serialize. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `indent` | `int \| None` | JSON indentation, as for ``json.dumps``. | `4` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to ``metadata.json`` under ``out.meta``. |

---

## `to_png` [#src.rdetoolkit.nodes.to_png]

```python
def to_png(
    source_path: Path,
    out: OutputContext,
    filename: str,
    *,
    kind: RenderKind = 'other_image',
) -> Path
```

Convert an image to PNG, by default under ``out.other_image``.

This pure-Pillow implementation ports the format-conversion requirement
from the v1 thumbnail pipeline without using its compiled resize path.
Pass ``kind="main_image"`` to make, for example, a TIFF upload the
representative image.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source_path` | `Path` | Source image. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple PNG output filename. | *required* |
| `kind` | `RenderKind` | Output directory: ``other_image`` (default), ``main_image``, or ``thumbnail``. | `'other_image'` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the converted PNG. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If ``kind`` is not an image directory. |

---

## `to_jpeg` [#src.rdetoolkit.nodes.to_jpeg]

```python
def to_jpeg(
    source_path: Path,
    out: OutputContext,
    filename: str,
    *,
    kind: RenderKind = 'other_image',
) -> Path
```

Convert an image to RGB JPEG, by default under ``out.other_image``.

This pure-Pillow implementation ports the format-conversion requirement
from the v1 thumbnail pipeline without using its compiled resize path.
Pass ``kind="main_image"`` to make, for example, a TIFF upload the
representative image.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source_path` | `Path` | Source image. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple JPEG output filename. | *required* |
| `kind` | `RenderKind` | Output directory: ``other_image`` (default), ``main_image``, or ``thumbnail``. | `'other_image'` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the converted JPEG. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If ``kind`` is not an image directory. |

---

## `render_png` [#src.rdetoolkit.nodes.render_png]

```python
def render_png(
    source_path: Path,
    out: OutputContext,
    filename: str,
    *,
    kind: RenderKind = 'main_image',
    page: int = 1,
    dpi: int = 350,
) -> Path
```

Render an image, a PDF page, or an SVG drawing to PNG.

The file type is chosen by suffix: ``.pdf`` renders one page with
pypdfium2 at ``dpi``; ``.svg`` / ``.svgz`` is rasterized with cairosvg at
its own size; any other file is converted like ``to_png``. PDF and SVG
need the optional ``render`` extra (``pip install 'rdetoolkit[render]'``);
SVG also needs the Cairo system library. ``page`` and ``dpi`` apply to PDF
input only. The defaults (page 1, 350 dpi) match the v1
simple-registration template.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source_path` | `Path` | Source image, PDF, or SVG file. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple PNG output filename. | *required* |
| `kind` | `RenderKind` | Output directory: ``main_image`` (default), ``other_image``, or ``thumbnail``. | `'main_image'` |
| `page` | `int` | 1-based PDF page number. | `1` |
| `dpi` | `int` | PDF rendering resolution in dots per inch. | `350` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the rendered PNG. |

**Raises:**

| Type | Description |
| --- | --- |
| `ImportError` | If the PDF or SVG backend is not installed. |
| `ValueError` | If ``kind``, ``page`` or ``dpi`` is invalid. |

---

## `make_thumbnail` [#src.rdetoolkit.nodes.make_thumbnail]

```python
def make_thumbnail(
    source_path: Path,
    out: OutputContext,
    filename: str | None = None,
) -> Path
```

Create an aspect-preserving thumbnail within a 640×480 box.

The bounding box matches the defaults in v1 ``img2thumb.resize_image``;
resizing itself is implemented with Pillow for the v2 node surface.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source_path` | `Path` | Source image. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str \| None` | Optional simple output filename. Defaults to ``<stem>.png``. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the PNG thumbnail under ``out.thumbnail``. |

---

## `save_main_image` [#src.rdetoolkit.nodes.save_main_image]

```python
def save_main_image(
    source_path: Path,
    out: OutputContext,
    filename: str,
) -> Path
```

Copy image bytes to the canonical main-image directory.

Migrated from
``retired/outputcontext_save_methods_v20.py::save_main_image``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source_path` | `Path` | Source image. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple destination filename. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the copied main image. |

---

## `save_image` [#src.rdetoolkit.nodes.save_image]

```python
def save_image(
    image: npt.NDArray[Any] | Image.Image,
    out: OutputContext,
    filename: str,
    *,
    kind: OutputKind = 'other_image',
    channel_order: Literal['rgb', 'bgr'] = 'rgb',
) -> Path
```

Save an in-memory image, such as an analysis overlay or a mask.

``image`` is a Pillow image or a NumPy array as accepted by
``PIL.Image.fromarray``: ``(H, W)`` grayscale, or ``(H, W, 3)`` /
``(H, W, 4)`` colour, usually ``uint8``; a ``bool`` mask is saved as a
1-bit image. Arrays from OpenCV (``cv2.imread``, ``cv2.cvtColor``) are BGR
or BGRA: pass ``channel_order="bgr"`` and they are written like
``cv2.imwrite``. The file format follows the filename suffix
(``.png``, ``.jpg``, ``.tif``, ...). The input is not modified.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `image` | `npt.NDArray[Any] \| Image.Image` | Image to save. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple output filename whose suffix selects the format. | *required* |
| `kind` | `OutputKind` | Output directory, ``other_image`` by default. | `'other_image'` |
| `channel_order` | `Literal['rgb', 'bgr']` | Channel order of a colour array, ``"rgb"`` or ``"bgr"``. Ignored for grayscale arrays and Pillow images. | `'rgb'` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the saved image. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If ``kind``, ``channel_order`` or the filename suffix is invalid. Nothing is written. |
| `TypeError` | If Pillow cannot interpret the array's shape or dtype. |
| `OSError` | If the format cannot store the image mode, for example RGBA as JPEG. |

---

## `copy_file` [#src.rdetoolkit.nodes.copy_file]

```python
def copy_file(
    source_path: Path,
    out: OutputContext,
    filename: str,
    *,
    kind: OutputKind,
) -> Path
```

Copy a file byte for byte into any output directory.

Use this for images and attachments that are registered unchanged, for
example an uploaded PNG copied to ``other_image`` or a converter result
copied to ``struct``. Only the bytes are copied, as by
``shutil.copyfile``; permissions and timestamps are not.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source_path` | `Path` | Source file. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple destination filename. | *required* |
| `kind` | `OutputKind` | Output directory, such as ``other_image``, ``struct``, ``thumbnail`` or ``attachment``. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the copy. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If ``kind`` is unknown or ``filename`` is not a simple filename. Nothing is copied. |
| `FileNotFoundError` | If ``source_path`` does not exist. |
| `shutil.SameFileError` | If the destination is the source file itself. |

---

## `copy_raw` [#src.rdetoolkit.nodes.copy_raw]

```python
def copy_raw(source_path: Path, out: OutputContext, filename: str) -> Path
```

Copy source bytes to the run-shared raw-data directory.

Migrated from ``retired/outputcontext_save_methods_v20.py::copy_raw``.
The ``raw`` kind is used because this operation preserves shared source
assets; tile-local assets should be written explicitly as
``nonshared_raw`` through the low-level context API.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source_path` | `Path` | Source file. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple destination filename. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the copied raw file. |

---

## `remove_raw_copy` [#src.rdetoolkit.nodes.remove_raw_copy]

```python
def remove_raw_copy(
    out: OutputContext,
    config: RdeConfig,
    filename: str,
) -> list[Path]
```

Remove the Runner's copy of an input from the enabled raw directories.

The Runner copies the tile's inputs into ``raw/`` (``system.save_raw``)
and ``nonshared_raw/`` (``system.save_nonshared_raw``) before the flow
runs. Use this node when an input becomes another artifact, for example
an uploaded ``*_meta.json`` saved as ``meta/metadata.json``, and must not
be stored as raw data. A disabled kind is not touched. A directory copy is
removed with its contents.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `out` | `OutputContext` | Output resource context of the tile. | *required* |
| `config` | `RdeConfig` | Run configuration that selects the enabled raw kinds. | *required* |
| `filename` | `str` | Simple filename of the copy, the input's own name. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[Path]` | The removed paths, ``raw`` before ``nonshared_raw``. Empty when both |
| `list[Path]` | kinds are disabled. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If ``filename`` is not a simple filename. |
| `FileNotFoundError` | If an enabled kind has no copy named ``filename``. Nothing is removed. |

---

## `replace_raw_copy` [#src.rdetoolkit.nodes.replace_raw_copy]

```python
def replace_raw_copy(
    out: OutputContext,
    config: RdeConfig,
    filename: str,
    members: Sequence[Path],
) -> list[Path]
```

Replace the Runner's copy of an input with other files.

Use this node when the stored raw data is the content of an uploaded
archive rather than the archive itself::

    members = unzip_inputs(archive, Path(tmp))
    replace_raw_copy(out, config, archive.name, members)

In each enabled raw directory (see :func:`remove_raw_copy`) every member
is copied by its name, as the Runner copies inputs (file metadata kept,
directories with their contents), and the copy named ``filename`` is then
removed. A member named ``filename`` replaces that copy in place. Archive
subdirectories are not kept; pass a directory member to keep a tree.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `out` | `OutputContext` | Output resource context of the tile. | *required* |
| `config` | `RdeConfig` | Run configuration that selects the enabled raw kinds. | *required* |
| `filename` | `str` | Simple filename of the copy to replace. | *required* |
| `members` | `Sequence[Path]` | Files or directories to store instead. A path given more than once is copied once. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[Path]` | The copied member paths, all members for ``raw`` before those for |
| `list[Path]` | ``nonshared_raw``. Empty when both kinds are disabled. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If ``filename`` is not a simple filename, two different members have the same name, or a member is one of the copies being replaced or lies inside one. |
| `FileNotFoundError` | If an enabled kind has no copy named ``filename`` or a member does not exist. |
| `FileExistsError` | If a member would overwrite another file in a raw directory. |

---

## `plot_lines` [#src.rdetoolkit.nodes.plot_lines]

```python
def plot_lines(
    df: pd.DataFrame | Sequence[pd.DataFrame],
    out: OutputContext,
    filename: str,
    *,
    x: str | None = None,
    y: str | Sequence[str] | None = None,
    pairs: Sequence[LinePair] | None = None,
    labels: Sequence[str] | None = None,
    title: str | None = None,
    xlabel: str | None = None,
    ylabel: str | None = None,
    xscale: str = 'linear',
    yscale: str = 'linear',
    xlim: AxisLimits | None = None,
    ylim: AxisLimits | None = None,
    legend: bool = True,
    grid: bool = False,
    label_fontsize: float | str | None = None,
    figsize: tuple[float, float] | None = None,
    dpi: float = _DPI,
    bbox_inches: str | None = 'tight',
    pad_inches: float | None = None,
    kind: OutputKind = 'main_image',
) -> Path
```

Plot selected columns or independent x/y pairs of one or more frames.

The scientific-plot defaults are a headless Agg renderer, 150 DPI and a
tight bounding box. Axis-label font sizes follow matplotlib rcParams
unless ``label_fontsize`` is given. Output is canonical under
``out.main_image``, as in
``retired/outputcontext_save_methods_v20.py::save_graph``. Columns are
resolved by the Graph Engine planner, so a column is addressed by its
exact label and a label carried by several columns is ambiguous.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `df` | `pd.DataFrame \| Sequence[pd.DataFrame]` | Data frame whose columns become line series, or a sequence of frames drawn in one image. The selection (x and y, or pairs) applies to each frame, so frames keep their own x values and length; the series follow frame order, then selection order. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple raster-image filename. | *required* |
| `x` | `str \| None` | Horizontal coordinate column; omitted to use the index. | `None` |
| `y` | `str \| Sequence[str] \| None` | Measurement column or columns; omitted to use columns other than x. | `None` |
| `pairs` | `Sequence[LinePair] \| None` | Independent ``(x, y)`` or ``(x, y, label)`` column pairs, mutually exclusive with x and y. A pair without a label is labelled with its y column. | `None` |
| `labels` | `Sequence[str] \| None` | Legend label of each series, in series order (across all frames). Defaults to the y column names. Cannot be combined with labelled pairs. | `None` |
| `title` | `str \| None` | Optional plot title. | `None` |
| `xlabel` | `str \| None` | Optional horizontal axis label. Defaults to the x column, or the index name (``index`` when unnamed) without an x column. | `None` |
| `ylabel` | `str \| None` | Optional vertical axis label. Defaults to the y column names, each named once. | `None` |
| `xscale` | `str` | Matplotlib horizontal axis scale. | `'linear'` |
| `yscale` | `str` | Matplotlib vertical axis scale. | `'linear'` |
| `xlim` | `AxisLimits \| None` | Horizontal axis range ``(lower, upper)``, applied after the scale; a None bound keeps the automatic limit, so ``(0, None)`` starts the axis at 0. None keeps both automatic. Reversed bounds invert the axis. | `None` |
| `ylim` | `AxisLimits \| None` | Vertical axis range, with the same rules as ``xlim``. | `None` |
| `legend` | `bool` | Whether to show series labels. | `True` |
| `grid` | `bool` | Whether to draw the major grid lines. | `False` |
| `label_fontsize` | `float \| str \| None` | Axis-label font size; None follows rcParams ``axes.labelsize``. | `None` |
| `figsize` | `tuple[float, float] \| None` | Figure dimensions in inches. | `None` |
| `dpi` | `float` | Raster resolution in dots per inch. | `_DPI` |
| `bbox_inches` | `str \| None` | Passed to ``Figure.savefig``; None writes the whole canvas like a plain v1 ``fig.savefig(path)``. | `'tight'` |
| `pad_inches` | `float \| None` | Padding around a tight bounding box; None uses rcParams ``savefig.pad_inches``. | `None` |
| `kind` | `OutputKind` | Output directory kind. | `'main_image'` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the rendered plot. |

**Raises:**

| Type | Description |
| --- | --- |
| `PlotRequestError` | ``reason="unknown_column"`` or ``"ambiguous_column"`` for a column matching no or several columns, and ``reason="invalid_axis_limits"`` for a non-finite bound, equal bounds or a bound ``<= 0`` on a ``"log"`` axis; raised before any figure exists. It is a ``ValueError``. |
| `ValueError` | If no frame is given, a frame has no columns or contributes no series, or the series, pairs or labels are inconsistent. |

---

## `plot_scatter` [#src.rdetoolkit.nodes.plot_scatter]

```python
def plot_scatter(
    df: pd.DataFrame,
    out: OutputContext,
    filename: str,
    x: str,
    y: str,
) -> Path
```

Render a scatter plot for named x and y columns.

The scientific-plot defaults are a headless Agg renderer, 150 DPI, and
10-point labels. Output is written under ``out.main_image``. The columns
are resolved by the Graph Engine planner.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `df` | `pd.DataFrame` | Source data frame. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple raster-image filename. | *required* |
| `x` | `str` | Column used for horizontal coordinates and label. | *required* |
| `y` | `str` | Column used for vertical coordinates and label. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the rendered plot. |

**Raises:**

| Type | Description |
| --- | --- |
| `PlotRequestError` | ``reason="unknown_column"`` if either named column is absent, ``reason="ambiguous_column"`` if several columns carry the name; raised before any figure exists. It is a ``ValueError``. |

---

## `save_figure` [#src.rdetoolkit.nodes.save_figure]

```python
def save_figure(
    fig: Figure,
    out: OutputContext,
    filename: str,
    *,
    kind: OutputKind = 'main_image',
    dpi: float = _DPI,
    bbox_inches: str | None = 'tight',
    pad_inches: float | None = None,
) -> Path
```

Save a caller-owned matplotlib figure without closing it.

The bounding-box options are passed to ``Figure.savefig`` unchanged, so a
v1 ``fig.savefig(path)`` is reproduced with ``bbox_inches=None`` and
``savefig(path, bbox_inches="tight", pad_inches=0)`` with those values.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `fig` | `Figure` | Figure created and managed by the caller. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple image filename, whose suffix selects the format. | *required* |
| `kind` | `OutputKind` | Output directory kind. | `'main_image'` |
| `dpi` | `float` | Raster resolution in dots per inch. | `_DPI` |
| `bbox_inches` | `str \| None` | Bounding box; None writes the whole canvas. | `'tight'` |
| `pad_inches` | `float \| None` | Padding around a tight bounding box; None uses rcParams ``savefig.pad_inches``. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the rendered figure. |

---

## `save_html_figure` [#src.rdetoolkit.nodes.save_html_figure]

```python
def save_html_figure(
    fig: Any,
    out: OutputContext,
    filename: str,
    *,
    kind: OutputKind = 'struct',
    include_plotlyjs: str | bool = 'cdn',
    full_html: bool = True,
    div_id: str | None = None,
) -> Path
```

Save a plotly figure as an interactive HTML file.

The HTML is ``plotly.io.to_html`` output. Plotly gives the chart ``<div>``
a random id, so the same figure would produce a different file on every
run; this node derives a stable id from ``filename`` instead (``chart.html``
becomes ``plotly-chart-<digest>``), making the artifact reproducible. plotly is
imported only when the node runs, from the optional ``rdetoolkit[plotly]``
extra.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `fig` | `Any` | ``plotly.graph_objects.Figure``, or its dict form, created and managed by the caller. | *required* |
| `out` | `OutputContext` | Output resource context. | *required* |
| `filename` | `str` | Simple output filename, normally ending in ``.html``. | *required* |
| `kind` | `OutputKind` | Output directory kind. | `'struct'` |
| `include_plotlyjs` | `str \| bool` | How plotly.js is included, as for ``plotly.io.to_html``: ``"cdn"`` references the CDN, True embeds the library, False omits it. | `'cdn'` |
| `full_html` | `bool` | Whether to write a complete HTML page; False writes only the ``<div>`` fragment. | `True` |
| `div_id` | `str \| None` | Id of the chart ``<div>``; None derives ``plotly-<stem>-<digest>`` from ``filename``: the stem with characters other than ASCII letters, digits, ``_`` and ``-`` collapsed to ``-`` (``figure`` when nothing is left), then the first 8 hex digits of the SHA-256 of ``filename``, so different filenames give different ids. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the saved HTML file. |

**Raises:**

| Type | Description |
| --- | --- |
| `ImportError` | If plotly is not installed. |

---

## `run_program` [#src.rdetoolkit.nodes.run_program]

```python
def run_program(
    args: Sequence[str | Path],
    *,
    cwd: Path | None = None,
    timeout: float | None = None,
    env: Mapping[str, str] | None = None,
    wine: bool | Literal['auto'] = False,
    error_code: int | None = None,
    error_message: str | None = None,
) -> CompletedProgram
```

Run an external program, such as a vendor converter, and wait for it.

The program writes its outputs itself; pass output directories from
``OutputContext`` (``out.struct``, ``out.logs``) as arguments. Output
streams are captured. Every failure is a ``StructuredError``, so it
reaches ``RunReport.error`` and ``job.failed`` with ``error_code``
instead of ErrorCode 3001. Its default message is one line naming the
command, the exit code, the run time and the end of stderr; the command
line and the outcome are also logged.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `args` | `Sequence[str \| Path]` | Program and its arguments. ``Path`` arguments are converted for wine; text arguments are passed unchanged. | *required* |
| `cwd` | `Path \| None` | Working directory of the program. | `None` |
| `timeout` | `float \| None` | Seconds to wait before the program, and the processes it started, are killed. Processes that leave its process group (POSIX) or process tree (Windows) are not tracked. | `None` |
| `env` | `Mapping[str, str] \| None` | Variables added to, or overriding, the inherited environment. | `None` |
| `wine` | `bool \| Literal['auto']` | ``True`` runs the program with ``wine`` and converts ``Path`` arguments with ``to_wine_path``; ``"auto"`` does so only outside Windows. | `False` |
| `error_code` | `int \| None` | ``StructuredError`` code for failures. Defaults to 1. | `None` |
| `error_message` | `str \| None` | Message for failures, used verbatim. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `CompletedProgram` | The executed command line, exit code, output streams and run time. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If the program cannot be started, times out, or exits with a non-zero code. For a non-zero exit, ``eobj`` is the ``CompletedProgram``. |
| `TypeError` | If ``args`` is a single string. |
| `ValueError` | If ``args`` is empty. |

---

## `CompletedProgram` *dataclass* [#src.rdetoolkit.nodes.CompletedProgram]

```python
class CompletedProgram(
    args: tuple[str, ...],
    returncode: int,
    stdout: str,
    stderr: str,
    duration: float,
)
```

Result of a finished ``run_program`` call.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `args` | `tuple[str, ...]` | Command line as executed, including a ``wine`` prefix and converted paths. |
| `returncode` | `int` | Exit code of the program. |
| `stdout` | `str` | Standard output, decoded as UTF-8 with replacement. |
| `stderr` | `str` | Standard error, decoded as UTF-8 with replacement. |
| `duration` | `float` | Wall-clock run time in seconds. |

### `args` [#src.rdetoolkit.nodes.CompletedProgram.args]

```python
args: tuple[str, ...]
```

### `duration` [#src.rdetoolkit.nodes.CompletedProgram.duration]

```python
duration: float
```

### `returncode` [#src.rdetoolkit.nodes.CompletedProgram.returncode]

```python
returncode: int
```

### `stderr` [#src.rdetoolkit.nodes.CompletedProgram.stderr]

```python
stderr: str
```

### `stdout` [#src.rdetoolkit.nodes.CompletedProgram.stdout]

```python
stdout: str
```

---

## `to_wine_path` [#src.rdetoolkit.nodes.to_wine_path]

```python
def to_wine_path(path: str | Path) -> str
```

Write a host path the way a Windows program sees it under ``wine="auto"``.

Outside Windows, an absolute path is placed on wine's default ``Z:`` drive
(the host root) and separators become backslashes; a relative path only has
its separators changed. On Windows the path is returned unchanged. Use this
for paths embedded in option strings such as ``-OutputFolder:<path>``;
``run_program`` converts ``Path`` arguments itself.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str \| Path` | Host path. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The path as text for the Windows program. |

---

## `artifact_logger` [#src.rdetoolkit.nodes.artifact_logger]

```python
def artifact_logger(
    out: OutputContext,
    filename: str,
    *,
    name: str | None = None,
    kind: OutputKind = 'struct',
    fmt: str = DEFAULT_LOG_FORMAT,
    level: int = logging.DEBUG,
    mode: Literal['a', 'w'] = 'a',
    encoding: str = 'utf-8',
) -> ArtifactLogger
```

Declare a log file artifact that a logger streams into during a tile.

The v2 counterpart of v1 ``rdelogger.get_logger(name, file_path=...)``.
Use the result as a context manager; it yields the logger with a file
handler attached until the block ends::

    with artifact_logger(out, "structured_log.txt", name="eis") as logger:
        logger.info("processing")

The call is recorded in the call log like any node call; the file itself
is written by the records logged inside the block.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `out` | `OutputContext` | Output resource context of the tile. | *required* |
| `filename` | `str` | Simple output filename. | *required* |
| `name` | `str \| None` | Logger name. Defaults to the filename without its suffix. | `None` |
| `kind` | `OutputKind` | Output directory kind, defaulting to structured data. | `'struct'` |
| `fmt` | `str` | ``logging.Formatter`` format of each line. The default matches v1 ``rdelogger.get_logger``. | `DEFAULT_LOG_FORMAT` |
| `level` | `int` | Lowest level written to the file. The logger's own level is lowered to it for the block when needed and restored once the last active block on the logger ends. | `logging.DEBUG` |
| `mode` | `Literal['a', 'w']` | ``"a"`` appends to an existing file (v1 behavior); ``"w"`` truncates it at the first record. | `'a'` |
| `encoding` | `str` | Character encoding of the file. | `'utf-8'` |

**Returns:**

| Type | Description |
| --- | --- |
| `ArtifactLogger` | Context manager that attaches the file handler while it is active. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If the filename, kind or mode is invalid. |

---

## `ArtifactLogger` [#src.rdetoolkit.nodes.ArtifactLogger]

```python
class ArtifactLogger(
    logger: logging.Logger,
    path: Path,
    *,
    fmt: str,
    level: int,
    mode: str,
    encoding: str,
)
```

Attach a file handler to one logger for the duration of a ``with`` block.

Returned by the ``artifact_logger`` node. Entering the block adds a
``logging.FileHandler`` for the artifact path to the logger and returns
the logger; leaving it removes and closes that handler, also when the
block raises. Records logged inside the block, including an ERROR record
logged while handling the exception, are in the file; records logged
after it are not, so a logger shared by several tiles never writes into
another tile's file.

Which records reach the file:

- A record logged in the context that entered the block (the tile's own
  code and the nodes it calls) is written to this file only, also when
  another run uses the same logger concurrently.
- A record logged in a context that is inside no artifact log block, such
  as a worker thread started inside the block, is written to every block
  active on that logger.
- A record logged by another process is never written, also by a worker
  forked inside the block that keeps running after it.

The logger's level is lowered for the block when needed and restored to
its level before the first active block once the last one ends, in
whatever order overlapping blocks end.

### `__slots__` [#src.rdetoolkit.nodes.ArtifactLogger.__slots__]

```python
__slots__ = ('_encoding', '_fmt', '_handler', '_level', '_logger', '_mode', '_owner_pid', '_path')
```

### `logger` *property* [#src.rdetoolkit.nodes.ArtifactLogger.logger]

```python
logger: logging.Logger
```

Logger the file handler is attached to.

### `path` *property* [#src.rdetoolkit.nodes.ArtifactLogger.path]

```python
path: Path
```

Path of the log file artifact.

### `__enter__` [#src.rdetoolkit.nodes.ArtifactLogger.__enter__]

```python
def __enter__(self) -> logging.Logger
```

### `__exit__` [#src.rdetoolkit.nodes.ArtifactLogger.__exit__]

```python
def __exit__(
    self,
    exc_type: type[BaseException] | None,
    exc: BaseException | None,
    tb: TracebackType | None,
) -> None
```

### `__repr__` [#src.rdetoolkit.nodes.ArtifactLogger.__repr__]

```python
def __repr__(self) -> str
```

---

## `as_node` [#src.rdetoolkit.nodes.as_node]

```python
def as_node(
    instance: Any,
    *,
    method: str,
    id: str | None = None,
) -> Callable[..., Any]
```

Adapt a bound method from a class-based asset into an ordinary node.

This migration helper uses the same decorator and registry path as every
user-defined node. It grants no special registration or execution
behavior.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `instance` | `Any` | Object that owns the method. | *required* |
| `method` | `str` | Name of the method to adapt. | *required* |
| `id` | `str \| None` | Optional explicit node id. Defaults to ``module.Class.method``. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Callable[..., Any]` | The registered node callable wrapping the bound method. |

**Raises:**

| Type | Description |
| --- | --- |
| `AttributeError` | If the named method does not exist. |
| `TypeError` | If the named attribute is not callable. |
