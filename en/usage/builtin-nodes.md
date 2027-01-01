---
title: Reading and writing with built-in nodes
slug: usage/builtin-nodes
---

This page explains how to use the built-in nodes provided by `rdetoolkit.nodes` to read input files and save structured data, invoices, metadata, images, and graphs. Read it when you start writing a flow and want to check whether you need to write a step yourself.

A built-in node is an ordinary function decorated with `@node`. When you call it from a flow, the call is kept in the run record (call log). The save nodes take an `OutputContext` (argument name `out`), which represents the output destination, and a file name without a directory, and write to a fixed directory. You can import all of them with `from rdetoolkit.nodes import ...`.

## List by task

| Task | Nodes | Output destination |
|---|---|---|
| [Read files](#reading-input-files) | `read_text`, `read_lines`, `detect_encoding`, `read_csv_with_header`, `read_json`, `read_key_values`, `read_excel`, `list_excel_sheets`, `read_excel_fills`, `unzip_inputs` | None (`unzip_inputs` writes to the directory you specify) |
| [Save structured data](#saving-structured-data) | `save_csv`, `save_json`, `save_text` | `structured/` (`save_json` and `save_text` can change it with `kind`) |
| [Rewrite the invoice](#rewriting-the-invoice) | `save_invoice`, `set_custom_fields`, `describe_features` (and the function `resolve_custom_key`) | `invoice/invoice.json` |
| [Save metadata](#saving-metadata) | `build_meta`, `parse_invoice_meta`, `save_meta` | `meta/metadata.json` |
| [Save images](#saving-images) | `to_png`, `to_jpeg`, `render_png`, `make_thumbnail`, `save_main_image`, `save_image`, `copy_file`, `copy_raw` | `main_image/`, `other_image/`, `thumbnail/`, and others |
| [Plot graphs](#plotting-graphs) | `plot_lines`, `plot_scatter`, `save_figure`, `save_html_figure` | `main_image/` (can change with `kind`; `save_html_figure` writes to `structured/`) |
| [Replace the raw copies](#replacing-the-raw-copies) | `remove_raw_copy`, `replace_raw_copy` | `raw/`, `nonshared_raw/` |
| [Run external programs](#running-external-programs) | `run_program` (with its result `CompletedProgram` and the function `to_wine_path`) | The program writes its own output |
| [Keep log files](#keeping-log-files) | `artifact_logger` (and `ArtifactLogger`) | `structured/` (can change with `kind`) |
| [Use v1 classes](#turning-v1-classes-into-nodes) | `as_node` | None |

The values you can pass to `kind` are the field names of `OutputContext` (`"struct"`, `"meta"`, `"main_image"`, `"other_image"`, `"thumbnail"`, `"attachment"`, `"nonshared_raw"`, `"raw"`, `"invoice"`, `"logs"`). For the role of each directory, see [Directory path access](/rdetoolkit/en/usage/structured_process/rdepath).

## Reading input files

Take the input files from `paths.rawfiles` instead of searching `inputdata/`. `rawfiles` contains only the files to process for the current data tile.

### Reading text

| Node | Return value |
|---|---|
| `read_text(path, *, encoding=None)` | The whole file as a string |
| `read_lines(path, *, encoding=None, keepends=False)` | A list of lines. Splits on `\n`, `\r\n`, and `\r`, and removes line endings by default |
| `detect_encoding(path)` | The name of the character encoding the built-in nodes use when you do not specify `encoding` (such as `utf-8`, `utf-8-sig`, `cp932`, or `ascii`) |

If you omit `encoding`, the character encoding is detected with the same rules as v1. Shift_JIS is read as `cp932`, and a UTF-8 BOM is removed. If you specify `encoding`, the file is read strictly in that encoding, and any byte that cannot be decoded raises `UnicodeDecodeError`. The file is not read again in another encoding. A short Shift_JIS file that is mostly ASCII can be detected as UTF-8, so specify `encoding="cp932"` for such files.

```python
from rdetoolkit import flow
from rdetoolkit.nodes import detect_encoding, read_lines, read_text
from rdetoolkit.types import InputPaths


@flow
def pipeline(paths: InputPaths) -> None:
    source = paths.rawfiles[0]
    print(detect_encoding(source))
    header = read_lines(source)[:10]
    text = read_text(source, encoding="cp932")
```

### Reading CSV

`read_csv_with_header(path, *, encoding=None, skiprows=None, header="infer", **pandas_kwargs)` returns a CSV as a pandas `DataFrame`. By default, the first row becomes the column names. `skiprows` and `header` mean the same as in `pandas.read_csv`, and you can pass other arguments such as `sep`, `dtype=str`, and `names` as is. Character encodings are handled the same way as in `read_text`.

```python
from rdetoolkit.nodes import read_csv_with_header

df = read_csv_with_header(paths.rawfiles[0])
df = read_csv_with_header(paths.rawfiles[0], skiprows=3, sep="\t", encoding="cp932")
```

If you specify `iterator` or `chunksize`, no `DataFrame` is returned, so it raises `ValueError`.

### Reading JSON and key-value tables

`read_json(path)` detects the character encoding, reads the JSON, and returns the decoded value.

`read_key_values(path, *, key="key", value="value", encoding=None, missing_ok=False)` returns a two-column CSV such as `tasksupport/default_value.csv` as a dictionary. With the default arguments, the result is the same as v1's `rde2util.get_default_values(path)`. All values stay strings. With `missing_ok=True`, it returns an empty dictionary when the file does not exist. It is meant to be passed to `build_meta` together with the measured values.

```python
from rdetoolkit.nodes import build_meta, read_json, read_key_values

invoice = read_json(paths.invoice_org)
defaults = read_key_values(paths.tasksupport / "default_value.csv", missing_ok=True)
meta = build_meta({**defaults, **measured}, paths.tasksupport / "metadata-def.json")
```

### Reading Excel

| Node | What it does |
|---|---|
| `read_excel(path, *, sheet_name=0, header=0, skiprows=None, nrows=None, usecols=None, **pandas_kwargs)` | Returns a worksheet as a `DataFrame`. The arguments mean the same as in `pandas.read_excel` |
| `list_excel_sheets(path)` | Returns the list of sheet names in workbook order, including hidden sheets |
| `read_excel_fills(path, *, column, sheet_name=0, header=0, skiprows=0, nrows=None)` | Returns the fill color of the cells in one column, one for each data row |

For `sheet_name` of `read_excel`, you can pass a sheet name, a zero-based position, a list of these, or `None` (all sheets). For one sheet, it returns a `DataFrame`. For a list or `None`, it returns a dictionary keyed by sheet name (for a list, by the values you passed).

The positions from `list_excel_sheets` can be used as is for `sheet_name` of `read_excel`. This is useful when you look for a sheet by part of its name.

```python
from rdetoolkit.nodes import list_excel_sheets, read_excel

sheet = next(name for name in list_excel_sheets(path) if "raw" in name)
df = read_excel(path, sheet_name=sheet, header=1, usecols="A:D")
sheets = read_excel(path, sheet_name=None)  # {"raw": DataFrame, "summary": DataFrame, ...}
```

Use `read_excel_fills` to select rows by cell color. If you pass the same `sheet_name`, `header`, `skiprows`, and `nrows` as to `read_excel`, it returns as many values as the `DataFrame` has rows, so you can add them as a column directly. A color is an ARGB hex string, `"theme:<n>"` for a theme color, or `None` when there is no fill. For `column`, pass a column letter (`"A"`) or a zero-based position.

```python
from rdetoolkit.nodes import read_excel, read_excel_fills

df = read_excel(path, sheet_name="data")
df["fill"] = read_excel_fills(path, column="A", sheet_name="data")
selected = df[df["fill"] == "FFFFFF00"]
```

### Extracting ZIP and tar archives

`unzip_inputs(src_zip, dst_dir, *, include_dirs=False)` extracts a ZIP or tar archive (including gzip, bzip2, and xz compression) into `dst_dir`, and returns the absolute paths of the extracted files in archive order. The format is detected from the file contents, not the extension.

- In a ZIP, file names without the UTF-8 flag are read as CP932 and restored to their Japanese names.
- Members whose destination would fall outside `dst_dir`, and links and device files in a tar archive, are not extracted, and a warning is issued.
- With `include_dirs=True`, it also returns directory entries, including empty directories.

```python
import tempfile
from pathlib import Path

from rdetoolkit.nodes import unzip_inputs

with tempfile.TemporaryDirectory() as tmp:
    files = unzip_inputs(paths.rawfiles[0], Path(tmp))
```

To register the extracted contents in `raw/` instead, see [Replacing the raw copies](#replacing-the-raw-copies).

## Saving structured data

### CSV

`save_csv(df, out, filename, *, float_format=None, header=True, index=False, preamble=None, blank_line_after_preamble=False, encoding="utf-8", quoting=csv.QUOTE_MINIMAL, lineterminator=None)` saves a `DataFrame` as CSV in `structured/`. A call that omits the arguments writes the same bytes as before the options were added (UTF-8, quotes only when needed, the OS default line ending).

| Argument | Meaning |
|---|---|
| `float_format` | The format of decimal numbers (for example, `"%.3f"`) |
| `header` | Whether to write column names. If you pass a list of column names, those names are written |
| `index` | Whether to write the `DataFrame` index |
| `preamble` | Lines written before the table. A list of fields for each line, or a string written as is |
| `blank_line_after_preamble` | Puts one blank line between `preamble` and the table |
| `encoding` | The character encoding of the whole file, such as `"utf-8-sig"` (with BOM) or `"cp932"` |
| `quoting` | One of `csv.QUOTE_MINIMAL`, `csv.QUOTE_ALL`, `csv.QUOTE_NONNUMERIC`, or `csv.QUOTE_NONE` |
| `lineterminator` | The line ending. `None` means the OS default |

Use `preamble` to write metadata lines that the graph engine reads, such as `#title` and `#dimension`, at the top of the file.

```python
import csv

from rdetoolkit.nodes import save_csv

save_csv(df, out, "measurement.csv")
save_csv(df, out, "measurement_3f.csv", float_format="%.3f", header=["angle", "intensity"])
save_csv(df, out, "signal.csv", preamble=[["#title", "Signal"], ["#dimension", "x", "y"]])
save_csv(df, out, "for_excel.csv", encoding="utf-8-sig", quoting=csv.QUOTE_ALL, lineterminator="\r\n")
```

The third call writes the following file.

```csv
#title,Signal
#dimension,x,y
time,signal
0,1.0
1,1.5
2,1.2
```

A `DataFrame` with multi-level columns (MultiIndex) raises `ValueError`, because the header would span several rows. When an error occurs, no file is written.

### JSON and text

| Node | What it does |
|---|---|
| `save_json(content, out, filename, *, kind="struct", indent=2, ensure_ascii=False)` | Saves a value as UTF-8 JSON. By default, it uses a 2-space indent and does not escape Japanese text. Use `indent=None` to write it on one line |
| `save_text(text, out, filename, *, kind="struct", encoding="utf-8")` | Saves a string |

```python
from rdetoolkit.nodes import save_json, save_text

save_json({"peak": 28.4}, out, "summary.json")
save_json(result, out, "result.json", indent=4, ensure_ascii=True)
save_text("measured by A\n", out, "note.txt", kind="attachment")
```

## Rewriting the invoice

The invoice is the information entered when data is registered (`invoice.json`). If a flow takes `InvoiceData` as an argument, it receives the current tile's invoice.

### Saving a rewritten invoice

`save_invoice(content, out, *, indent=4, drop_none=False)` saves an `InvoiceData` or an invoice dictionary to that tile's `invoice/invoice.json`. By default, as in v1, it uses a 4-space indent and does not escape Japanese text. With `drop_none=True`, items whose value is `None` are removed at every depth before writing (the same as v1's `InvoiceFile.overwrite`). `0`, `False`, and `""` are kept.

```python
from rdetoolkit import flow
from rdetoolkit.nodes import read_json, save_invoice
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    invoice = read_json(paths.invoice_org)
    invoice["basic"]["description"] = "measured at 300 K"
    save_invoice(invoice, out)
```

`save_invoice` writes only the current tile's invoice. Treat the original invoice for the whole run (`paths.invoice_org`) as a read-only input. Writing to `invoice_org` to carry values over to later tiles is not supported. Compute tile-specific values inside that tile's flow.

### Setting custom values to match the schema types

`set_custom_fields(invoice, updates, *, schema=None, cast=True, keep_empty_strings=False)` converts the invoice's `custom` values to match the `type` and `format` in `invoice.schema.json`, and returns a new `InvoiceData`. It is the node that corresponds to v1's `castval` / `_assign_invoice_val`. It does not modify the original `invoice`.

- `integer` turns strings with units, such as `"12 mm"`, and floats with integral values, such as `3.0`, into integers. `number` turns values that read as integers into integers, and other values into floats.
- `boolean` turns the strings `"true"` / `"false"` (ignoring case and surrounding whitespace) into booleans.
- A `string` whose format is `date` / `date-time` / `time` is parsed as a date and written as `2023-07-19` / ISO 8601 / `13:04:05`. Any other `string` value is stored as is.
- `None`, NaN, `NaT`, and `pd.NA` are stored as `None` for every type.
- By default, a string that becomes empty after removing surrounding whitespace is not applied (the item keeps its original value). With `keep_empty_strings=True`, it is converted like any other value.

If you omit `schema`, the `schema` of the `InvoiceData` that the Runner passed is used. In every mode, the Runner passes it with `tasksupport/invoice.schema.json` loaded, so you do not need to pass `schema` for the `invoice` a flow receives.

A key that is not in the schema raises `StructuredError` (code 4011 `InvoiceCustomKeyUndefined`), and a value that does not match its type raises `StructuredError` (code 1) with the same message as v1. With `cast=False`, values are stored as is, and the schema is not read.

`resolve_custom_key(schema, label, *, lang=None)` returns the key of the item whose `label.ja` or `label.en` in the schema matches `label`. Use it to fill values from spreadsheet headings. It is an ordinary function, not a node, so it is not kept in the run record. If no item matches, it raises `StructuredError` (code 4012 `InvoiceCustomLabelUnknown`). If two or more items match, it raises `StructuredError` (code 4013 `InvoiceCustomLabelAmbiguous`).

```python
from rdetoolkit import flow
from rdetoolkit.nodes import resolve_custom_key, save_invoice, set_custom_fields
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    schema = paths.tasksupport / "invoice.schema.json"
    header = {"測定日": "2023/07/19", "Cycles": "12 回"}
    updates = {resolve_custom_key(schema, label): value for label, value in header.items()}
    save_invoice(set_custom_fields(invoice, updates), out)
```

If the schema defines `measured_date` with format `date` and `cycles` as `integer`, the saved `custom` looks like this.

```json
{
    "operator": "Mike",
    "measured_date": "2023-07-19",
    "cycles": 12
}
```

The full list of conversion rules and the differences from v1 are in [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping) and [Cases where results differ from v1](/rdetoolkit/en/migration/differences).

### Adding metadata to the description field

`describe_features(invoice, metadata, metadef_path)` returns a new `InvoiceData` in which the values of the items marked with `_feature` in `metadata-def.json` are appended to the invoice's `basic.description`. The format is the same as the transcription to the description field that the Runner does after the flow. Use it when you build the description field yourself in a flow. For details, see [Automatic transcription to the data tile description](/rdetoolkit/en/usage/structured_process/feature_description#writing-the-description-field-in-a-flow).

## Saving metadata

Metadata are values you extract from measurement files and save to `meta/metadata.json`. `metadata-def.json` decides which values are saved and with which types.

### build_meta and save_meta

`build_meta(values, metadef_path, *, repeated=None, match="both", keep_empty_strings=False)` applies the definitions in `metadata-def.json` to a dictionary of measured values and returns a `Metadata`. `save_meta(metadata, out, *, indent=4)` writes it to `meta/metadata.json`.

```python
from rdetoolkit import flow
from rdetoolkit.nodes import build_meta, save_meta
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    values = {"sample_name": "alpha", "temperature": "300"}
    meta = build_meta(values, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)
```

`build_meta` processes values as follows.

- It takes only the keys defined in `metadata-def.json`, in definition order. Keys that are not defined, and keys without a value, are not included.
- It converts values according to `schema.type` and `schema.format`. For example, `"300"` for a `"number"` item becomes a number.
- It attaches the unit written in the definition's `unit`, including units that refer to another value with `$<key name>`.
- If you pass a scalar value for an item with `"variable": 1`, it becomes one row of repeating metadata.
- A value that does not match its definition raises `StructuredError`.

`save_meta` writes with a 4-space indent, the same as v1's `Meta.writefile`. `Metadata.basic` is not written to `metadata.json`.

### Value keys and originalName

For the keys of `values`, you can use either the definition key or the definition's `originalName`. Choose the matching rule with `match`.

| `match` | Rule |
|---|---|
| `"both"` (default) | Prefer the definition key, and use `originalName` only when the definition key is not in `values`. If the definition key is present with the value `None`, the item is excluded without falling back to `originalName` |
| `"key"` | Use only the definition key |
| `"original_name"` | Use `originalName`. For definitions without `originalName`, use the definition key |

`"both"` is the same rule as v1's `Meta.assign_vals`. Any other value is an error (code 1004).

### Repeating metadata

Pass the values of items with `"variable": 1` to `repeated=` as columns. The columns can have different lengths.

```python
meta = build_meta(
    {"operator": "Mike"},
    metadef_path,
    repeated={"specimen": ["C", "H", "O"], "peak": [120, 58, 190]},
)
```

### Handling empty strings

Strings have leading and trailing whitespace removed before they are checked for emptiness. Empty strings and whitespace-only strings are handled by the following rules.

| Schema type | Default | `keep_empty_strings=True` |
|---|---|---|
| `string` | Exclude the value | Keep `""` when the format allows it |
| `number`, `integer`, `boolean` | Exclude before type conversion | `StructuredError` (code 1) |

### Passing a filtered set of definitions

As the second argument, you can pass a dictionary of definitions instead of the path to `metadata-def.json`. When you want to use only some items from a shared definition, you do not have to create a temporary file.

```python
from rdetoolkit.nodes import build_meta, read_json

definitions = read_json(paths.tasksupport / "metadata-def.json")
selected = {key: value for key, value in definitions.items() if key.startswith("meas_")}
meta = build_meta(values, selected)
```

### Building Metadata directly

You can also build a `Metadata` (`rdetoolkit.types.Metadata`) yourself and pass it to `save_meta`. `custom` holds constant values, `units` holds the units of constants, and `variable` holds repeated rows. `set(key, value, unit=...)` sets a value and its unit together. In this case, no type conversion based on `metadata-def.json` is performed.

### Creating metadata from the invoice

`parse_invoice_meta(invoice, metadef_path)` applies the definitions in `metadata-def.json` to the invoice's `custom` values, puts the invoice's `basic` into `Metadata.basic`, and returns the result.

```python
from rdetoolkit import flow
from rdetoolkit.nodes import parse_invoice_meta, save_meta
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    meta = parse_invoice_meta(invoice, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)
```

## Saving images

In RDE, the image in `main_image/` becomes the representative image on the data detail screen, the images in `other_image/` become the other images, and the image in `thumbnail/` becomes the thumbnail in the list.

| Node | Default output destination | What it does |
|---|---|---|
| `to_png(source_path, out, filename, *, kind="other_image")` | `other_image/` | Converts an image file to PNG |
| `to_jpeg(source_path, out, filename, *, kind="other_image")` | `other_image/` | Converts an image file to an RGB JPEG |
| `render_png(source_path, out, filename, *, kind="main_image", page=1, dpi=350)` | `main_image/` | Turns one page of a PDF, an SVG, or an image file into PNG |
| `make_thumbnail(source_path, out, filename=None)` | `thumbnail/` | Creates a PNG thumbnail that fits in 640×480 while keeping the aspect ratio. If you omit `filename`, the name is `<stem of the original file name>.png` |
| `save_main_image(source_path, out, filename)` | `main_image/` | Copies the image file as is |
| `save_image(image, out, filename, *, kind="other_image", channel_order="rgb")` | `other_image/` | Saves an in-memory image (a Pillow image or a NumPy array) |
| `copy_file(source_path, out, filename, *, kind)` | Set by `kind` | Copies a file byte for byte |
| `copy_raw(source_path, out, filename)` | `raw/` | Copies the file as is |

For `kind` of `to_png`, `to_jpeg`, and `render_png`, pass one of `"main_image"`, `"other_image"`, or `"thumbnail"`. For example, to use an image uploaded as TIFF as the representative image, write `to_png(tiff_path, out, "image.png", kind="main_image")`.

```python
from rdetoolkit.nodes import copy_file, make_thumbnail, save_main_image, to_png

save_main_image(image_path, out, "image.png")
make_thumbnail(image_path, out)
to_png(tiff_path, out, "main.png", kind="main_image")
copy_file(png_path, out, "photo.png", kind="other_image")
```

`render_png` chooses what to do from the file extension. For `.pdf`, it draws the page given by `page` at the `dpi` resolution. For `.svg` / `.svgz`, it draws the image at its own size. Other images are converted in the same way as `to_png`. PDF and SVG need the optional dependency `rdetoolkit[render]`, and SVG also needs the Cairo system library. The defaults (page 1, 350 dpi) match v1's simple registration template.

```bash
pip install "rdetoolkit[render]"
```

Use `save_image` to save overlay images or masks created during analysis. The array shape is `(H, W)` (grayscale), `(H, W, 3)`, or `(H, W, 4)`, and a `bool` array becomes a 1-bit image. Arrays from OpenCV (such as `cv2.imread`) are in BGR order, so with `channel_order="bgr"`, the image is saved with the same colors as `cv2.imwrite`. The format is decided by the file name's extension (such as `.png`, `.jpg`, or `.tif`).

```python
import numpy as np

from rdetoolkit.nodes import save_image

mask = np.zeros((480, 640), dtype=bool)
save_image(mask, out, "mask.png")
save_image(overlay_bgr, out, "overlay.png", channel_order="bgr")
```

If you set `save_thumbnail_image: true` in the configuration file, the Runner creates a thumbnail from the image in `main_image/` after the flow. In that case, you do not need to call `make_thumbnail`.

## Plotting graphs

### plot_lines

`plot_lines(df, out, filename, ...)` draws the columns of a `DataFrame` as a line chart and saves it. The default output destination is `main_image/`.

```python
from rdetoolkit.nodes import plot_lines

plot_lines(
    df, out, "xrd.png",
    x="two_theta", y="intensity",
    title="XRD Pattern", xlabel="2Theta (degrees)", ylabel="Intensity",
    grid=True,
)
```

The main keyword arguments are as follows.

| Argument | Default | Meaning |
|---|---|---|
| `x` | `None` | The column for the horizontal axis. If omitted, the index is used |
| `y` | `None` | The column, or list of columns, for the vertical axis. If omitted, every column other than `x` |
| `pairs` | `None` | Column sets of `(x, y)` or `(x, y, label)` for each series. Cannot be combined with `x` and `y` |
| `labels` | `None` | The legend name for each series. If omitted, the column names in `y` |
| `title`, `xlabel`, `ylabel` | `None` | The title and axis labels |
| `xscale`, `yscale` | `"linear"` | The axis scale (such as `"log"`) |
| `xlim`, `ylim` | `None` | The axis range `(lower, upper)`. If one side is `None`, that side is automatic |
| `legend` | `True` | Whether to show the legend |
| `grid` | `False` | Whether to draw grid lines |
| `label_fontsize` | `None` | The font size of the axis labels. If omitted, follows the matplotlib settings |
| `figsize` | `None` | The figure size (inches) |
| `dpi` | `150` | Resolution |
| `bbox_inches` | `"tight"` | The margin setting passed to `Figure.savefig` |
| `pad_inches` | `None` | The margin when `bbox_inches="tight"` |
| `kind` | `"main_image"` | Output destination |

`xlim=(0, None)` starts the horizontal axis at 0 and leaves the upper limit automatic. A reversed range flips the axis.

With column sets, you can also overlay series that each have their own x column.

```python
plot_lines(
    df, out, "compare.png",
    pairs=[("x1", "y1", "before"), ("x2", "y2", "after")],
)
```

You can also pass a list of `DataFrame` objects as `df`. The column selection (`x` and `y`, or `pairs`) is applied to each `DataFrame`, and the results are overlaid in one figure. The `DataFrame` objects can have different x values and lengths. Series are ordered by `DataFrame`, and within each `DataFrame`, by the order of the column selection.

```python
plot_lines([cycle1, cycle2], out, "cycles.png", x="time", y="voltage", labels=["cycle 1", "cycle 2"])
```

Column names are selected only on an exact match. A column that does not exist raises `PlotRequestError` (`reason="unknown_column"`), several columns with the same name raise `PlotRequestError` (`reason="ambiguous_column"`), and an invalid axis range raises `PlotRequestError` (`reason="invalid_axis_limits"`). All of these happen before the figure is created. `PlotRequestError` is a kind of `ValueError`, so `except ValueError` also catches it.

### plot_scatter

`plot_scatter(df, out, filename, x, y)` saves a scatter plot of the `x` and `y` columns to `main_image/`. Missing columns are handled the same way as in `plot_lines`.

### save_figure

If you build a matplotlib figure yourself, save it with `save_figure(fig, out, filename, *, kind="main_image", dpi=150, bbox_inches="tight", pad_inches=None)`. The file name's extension decides the format. `save_figure` does not close the figure, so call `plt.close(fig)` after saving.

```python
import matplotlib.pyplot as plt

from rdetoolkit import flow
from rdetoolkit.nodes import read_csv_with_header, save_figure
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    df = read_csv_with_header(paths.rawfiles[0])
    fig, ax = plt.subplots()
    ax.plot(df["x"], df["y"])
    save_figure(fig, out, "graph.png")
    plt.close(fig)
```

### save_html_figure

`save_html_figure(fig, out, filename, *, kind="struct", include_plotlyjs="cdn", full_html=True, div_id=None)` saves a plotly figure as interactive HTML. plotly gives the figure's `<div>` a random ID every time, so the file changes on every run even for the same figure. This node derives a fixed ID from the file name, so the same figure produces the same file. Install plotly with the optional dependency `rdetoolkit[plotly]`.

```python
import plotly.graph_objects as go

from rdetoolkit.nodes import save_html_figure

fig = go.Figure(go.Scatter(x=df["x"], y=df["y"]))
save_html_figure(fig, out, "graph.html")
```

### Matching the images v1 produced

By default, `plot_lines` and `save_figure` save with trimmed margins (`bbox_inches="tight"`). To match images written by v1 pixel for pixel, choose the settings that match how v1 saved them.

| How v1 saved | v2 setting |
|---|---|
| `fig.savefig(path)` | `bbox_inches=None` |
| `fig.savefig(path, bbox_inches="tight", pad_inches=0)` | `pad_inches=0` |

If you specified `dpi` in v1, pass the same value to `dpi=`. The default is 150.

To create overlay figures and per-series figures from a CSV in one go, use [csv2graph](/rdetoolkit/en/usage/structured_process/csv2graph). To control in detail what is drawn, use the [graph engine](/rdetoolkit/en/usage/structured_process/graph_engine).

## Replacing the raw copies

Before it calls the flow, the Runner copies the tile's input files to `raw/` or `nonshared_raw/` according to the settings (`system.save_raw`, `system.save_nonshared_raw`). When you register part of the input as a separate output, or want to register the contents of an uploaded ZIP as raw data, remove or replace these copies from the flow.

| Node | What it does |
|---|---|
| `remove_raw_copy(out, config, filename)` | Removes the copy named `filename` from the enabled raw directories |
| `replace_raw_copy(out, config, filename, members)` | In the enabled raw directories, replaces the copy of `filename` with the files in `members` |

Both look at `config` (`RdeConfig`) and act only on the kinds of directories enabled in the settings. If both are disabled, they do nothing and return an empty list. If an enabled directory has no copy of `filename`, they raise `FileNotFoundError` and change nothing. The calls are kept in the run record.

```python
import tempfile
from pathlib import Path

from rdetoolkit import flow
from rdetoolkit.nodes import replace_raw_copy, unzip_inputs
from rdetoolkit.types import InputPaths, OutputContext, RdeConfig


@flow
def pipeline(paths: InputPaths, out: OutputContext, config: RdeConfig) -> None:
    archive = paths.rawfiles[0]
    with tempfile.TemporaryDirectory() as tmp:
        members = unzip_inputs(archive, Path(tmp))
        replace_raw_copy(out, config, archive.name, members)
```

`replace_raw_copy` copies each member into the raw directories under its own name, and then removes the copy of `filename`. The subdirectory layout inside the archive is not kept. Two members with the same name raise `ValueError`, and overwriting another file raises `FileExistsError`.

## Running external programs

Run external programs, such as an instrument manufacturer's conversion program, with `run_program(args, *, cwd=None, timeout=None, env=None, wine=False, error_code=None, error_message=None)`. It waits until the program finishes and returns the result as a `CompletedProgram` (`args`, `returncode`, `stdout`, `stderr`, `duration`).

The program writes its own output, so pass directories such as `out.struct` or `out.logs` as arguments for the output destination.

```python
from rdetoolkit import flow
from rdetoolkit.nodes import run_program
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    result = run_program(
        ["converter", paths.rawfiles[0], out.struct],
        timeout=600,
        error_code=60,
        error_message="変換プログラムが失敗しました",
    )
    print(result.stdout)
```

If the program cannot start, runs longer than `timeout` seconds, or exits with a nonzero code, a `StructuredError` is raised. Its code is `error_code` (1 by default), and `job.failed` also gets this code. It does not become 3001 as a bare exception would. If you omit `error_message`, the message is one line with the command, the exit code, the run time, and the end of the standard error output.

Pass `args` as a list of strings. Passing a single string raises `TypeError`.

### Running Windows programs with wine

`wine=True` runs the program with `wine` and converts `Path` arguments to Windows-style paths. `wine="auto"` does so only when not on Windows. When you embed a path in a string, as in `-OutputFolder:<path>`, convert it with `to_wine_path(path)` before you build the string. When not on Windows, absolute paths go under the `Z:` drive (the host's root), with `\` as the separator.

```python
from rdetoolkit.nodes import run_program, to_wine_path

run_program(
    ["Converter.exe", paths.rawfiles[0], f"-OutputFolder:{to_wine_path(out.struct)}"],
    wine="auto",
    error_code=61,
)
```

## Keeping log files

To register a processing log as a file for each tile, use `artifact_logger(out, filename, *, name=None, kind="struct", fmt=..., level=logging.DEBUG, mode="a", encoding="utf-8")` in a `with` statement. It is the node that corresponds to v1's `rdelogger.get_logger(name, file_path=...)`.

```python
from rdetoolkit import flow
from rdetoolkit.nodes import artifact_logger
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    with artifact_logger(out, "process_log.txt", name="xrd") as logger:
        logger.info("processing %s", paths.rawfiles[0].name)
```

Only the logs recorded inside the `with` block are written to that tile's `structured/process_log.txt`. For details, see [Log output](/rdetoolkit/en/usage/logging#registering-a-log-file-for-each-tile).

## Turning v1 classes into nodes

`as_node(instance, *, method, id=None)` is a migration function that turns a method of a v1 handler class into an ordinary node. Do not use it in new processing. For how to use it, see [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping).

## Inspecting built-in nodes

`rdetoolkit nodes list` lists the IDs of the registered nodes. `rdetoolkit nodes show <ID>` shows a node's arguments, return value, tags, and version.

```bash
rdetoolkit nodes list
rdetoolkit nodes show rdetoolkit.nodes.meta.save_meta
```

```text
id: rdetoolkit.nodes.meta.save_meta
name: save_meta
input_schema: {'metadata': {'type_name': 'rdetoolkit.types.Metadata', 'has_default': False, 'default_repr': None}, 'out': {'type_name': 'rdetoolkit.types.OutputContext', 'has_default': False, 'default_repr': None}, 'indent': {'type_name': 'int | None', 'has_default': True, 'default_repr': '4'}}
output_schema: ('pathlib.Path',)
tags: ('builtin', 'meta')
version: 2.0.0
idempotent: True
source_location: rdetoolkit.nodes.meta:save_meta
```

`nodes list` shows only what is registered with `@node`. `resolve_custom_key`, `to_wine_path`, and `as_node` are ordinary functions, and `CompletedProgram` and `ArtifactLogger` are classes, so they do not appear in the list. Add `--json` to output JSON. To also show nodes defined in your own module, specify the module, as in `--module modules.xrd`.

## When the built-in nodes are not enough

For formats or output destinations the built-in nodes do not cover, write a small `@node` that uses `out.write_bytes(kind, filename, content)` or `out.path_for(kind, filename)`. For how to write one, see [Accessing directory paths in a structuring process](/rdetoolkit/en/usage/structured_process/rdepath).

## Next steps

- [Accessing directory paths in a structuring process](/rdetoolkit/en/usage/structured_process/rdepath)
- [Schema files](/rdetoolkit/en/usage/metadata_definition_file)
- [What is a structuring process](/rdetoolkit/en/user-guide/structured-processing)
- [API reference](/rdetoolkit/en/api)
