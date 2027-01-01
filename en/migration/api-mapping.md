---
title: v1 → v2 API mapping
slug: migration/api-mapping
---

This page is a mapping table: for each API you used in a v1 structuring process, look up how to write it in a v2 flow. If you keep using the v1 entry point `run(custom_dataset_function=...)`, you do not need the rewrites in this table.

v1 APIs that are not in this table (such as `rdetoolkit.img2thumb`, `rdetoolkit.storage.minio.MinIOStorage`, and `rdetoolkit.rdelogger`) can still be imported from the same modules in v2, and you can call them from a flow as you did in v1. The ones that can no longer be used are listed under "Removed" in [Migrating from v1 to v2](/rdetoolkit/en/migration). For their v1 arguments and return values, see the [v1 API reference](/rdetoolkit/en/v1/api).

## Entry point and callback

| v1 | v2 | Notes |
|---|---|---|
| `workflows.run(custom_dataset_function=dataset)` | `workflows.run(flow=pipeline)` | Returns a `RunReport`. The process ends with 0 even on failure |
| (v1 raises `SystemExit(1)` on failure) | `workflows.run(flow=pipeline, exit_on_failure=True)` | After post-processing finishes, exits with 1 on failure and 2 on partial failure |
| `def dataset(srcpaths, resource_paths)` | `def pipeline(paths: InputPaths, out: OutputContext)` with the flow decorator | Arguments are injected by type annotation. Argument names are free |
| `def dataset(paths: RdeDatasetPaths)` | Same as above | |
| Rewriting `data/inputdata/` in `main.py` before `run()` | `@flow(prepare=prepare_inputs)` | See "Prepare inputs before the run" below |
| `@catch_exception_with_message(error_code=..., error_message=...)` | `@flow(error_code=..., error_message=...)`, or raise `ProcessingError` | `catch_exception_with_message` is deprecated. See "Specifying error codes" below |
| Handler class (`process(self, srcpaths, resource_paths)`) | `as_node(instance, method="...")` during migration, finally a flow function or a node function | [How to migrate](/rdetoolkit/en/migration) |
| `Pipeline` / `Processor` / `ProcessingContext` in `rdetoolkit.processing` | None | The whole package was removed. The Runner handles validation, iteration, and artifact creation |
| Per-mode functions such as `workflows.invoice_mode_process` | None | Removed. The Runner decides the mode |
| The returned JSON (a list of `WorkflowExecutionStatus`) | `status`, `iterations`, and `error` of `RunReport` | `report.to_legacy_statuses()` gives JSON in the same shape as v1 |

The imports are as follows.

{/* test: v2-imports */}
```python
from rdetoolkit import flow, node, workflows
from rdetoolkit.types import InputPaths, InvoiceData, IterationInfo, OutputContext, RdeConfig
```

Five types can be injected into a flow: `InputPaths`, `OutputContext`, `RdeConfig`, `InvoiceData`, and `IterationInfo`. Injection applies only to the flow's arguments, not to node functions. Pass values to nodes explicitly from the flow. The detailed rules are in [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types).

### Prepare inputs before the run: `prepare=`

Some v1 `main.py` files rewrite `data/inputdata/` before they call `run()`: for example, they split concatenated instrument files or build a SmartTable CSV or ZIP. In v2, you declare this processing as `prepare=prepare_inputs` on the flow decorator (#573). The signature is `def prepare_inputs(inputdata: Path, config: RdeConfig) -> None`.

- The Runner calls it once, after it loads the configuration and before it decides the mode. So with both `workflows.run(flow=...)` and `rdetoolkit run <pkg.mod:flow>`, the mode is decided from the prepared inputs. Without the declaration, `rdetoolkit run` decides the mode from the files before preparation.
- It also runs with `--validate-only`. The pre-check validates with the same mode as the real run, but it can change `inputdata/`.
- On a rerun and with `rdetoolkit repro`, it is called again on the already prepared inputs. Write it so that the result does not change no matter how many times it is called.
- The configuration passed to it is a copy, so changing it does not affect the run.
- The call is recorded as the events `prepare.started` / `prepare.completed` / `prepare.failed`.
- The flow's `error_code` / `error_message` apply to prepare failures as they do to the body. Without them, an ordinary exception fails with 3001 before tile processing. A `StructuredError` keeps its code and message.
- prepare runs only for the flow that the Runner runs. The `prepare` of a nested flow does not run, and it does not run when you call the flow directly.

## Input paths: `RdeInputDirPaths` and `rawfiles`

| v1 | v2 | Notes |
|---|---|---|
| `srcpaths.inputdata` | `paths.inputdata` | |
| `srcpaths.invoice` | `paths.invoice` | |
| `srcpaths.tasksupport` | `paths.tasksupport` | |
| `srcpaths.config` | The argument `config: RdeConfig` | See "Configuration" below |
| `resource_paths.rawfiles` | `paths.rawfiles` | The input files of that data tile. They are on `InputPaths`, not `OutputContext` |
| `resource_paths.smarttable_rawfile` | `paths.smarttable_rawfile` | The SmartTable row CSV. `None` in other modes |
| `resource_paths.invoice_org` | `paths.invoice_org` | The original invoice of the whole run. `data/temp/invoice_org.json` in MultiDataTile, ExcelInvoice, and RDEFormat, and `data/logs/invoice_org.json` in SmartTable (#525). Read-only; writing to it is not supported (#603) |
| `resource_paths.invoice_schema_json` | `paths.tasksupport / "invoice.schema.json"` | There is no dedicated field |
| `resource_paths.smarttable_row_data` | None | Not passed to the flow |

The paths in `InputPaths` are relative to the working directory, as in v1.

## Output destinations: `RdeOutputResourcePath` → `OutputContext`

`OutputContext` has the following 10 of v1's output directories, under the same names.

`struct`, `meta`, `main_image`, `other_image`, `thumbnail`, `raw`, `nonshared_raw`, `logs`, `invoice`, `attachment`

The following exist in v1 but not in `OutputContext`.

| v1 | v2 | Notes |
|---|---|---|
| `resource_paths.temp` | `tempfile.TemporaryDirectory()` | Put working files in a temporary directory from the standard library. It is deleted when you leave the block |
| `resource_paths.invoice_patch` | None | |
| Input-side items such as `resource_paths.rawfiles` | `InputPaths` | See the table above |

Write output files with the built-in nodes from `rdetoolkit.nodes` where possible. For formats the built-in nodes do not handle, get a path with `out.path_for(kind, filename)` and write the file yourself, or write bytes with `out.write_bytes(kind, filename, content)`. Pass one of the 10 names above as a string for `kind`. `filename` must be a file name without directories.

You cannot construct an `OutputContext` directly. In tests, use `rdetoolkit.testing.make_output_context(tmp_path)` or the fixture `rde_out`.

## Reading and writing files

### Reading

| What you often wrote in v1 | v2 built-in node | Notes |
|---|---|---|
| `pd.read_csv(path)` | `read_csv_with_header(path)` | Detects the character encoding with the same rules as v1. Accepts `encoding=`, `skiprows=`, `header=`, and pandas arguments |
| `pd.read_excel(path, ...)` | `read_excel(path, sheet_name=, header=, skiprows=, nrows=, usecols=)` | |
| `pd.ExcelFile(path).sheet_names` | `list_excel_sheets(path)` | Lets you find "the sheet whose name contains X" and pass it to `read_excel(path, sheet_name=...)` |
| Selecting rows by cell fill color | `read_excel_fills(path, column="A", ...)` | With the same sheet and row selection as `read_excel`, returns each row's fill color (an ARGB hex string, `theme:<n>`, or `None`) |
| Reading text | `read_text(path)` | Detects the character encoding and reads. Accepts `encoding=` |
| `f.read().splitlines()` | `read_lines(path)` | Same encoding detection as `read_text`. `keepends=True` keeps line endings |
| Calling v1's encoding detection helper directly | `rdetoolkit.nodes.detect_encoding(path)` | Detects with the same rules as the built-in reading nodes |
| Reading JSON | `read_json(path)` | Detects the character encoding and reads |
| Reading `default_value.csv` with `rde2util.get_default_values(path)` | `read_key_values(path)` | See "Read a defaults file" below |
| Extracting a ZIP | `unzip_inputs(src_zip, dst_dir)` | Returns the list of extracted files. Also supports tar |

`unzip_inputs` returns the absolute paths of the extracted files in archive order. It leaves out directory entries and unsafe destinations, and when members with the same name overlap, it returns the overlapping path. With `include_dirs=True`, it also returns directory entries, including empty directories. It also extracts tar (`.tar`, `.tar.gz`, `.tar.bz2`, `.tar.xz`) in addition to ZIP. ZIP member names without the UTF-8 flag are restored as CP932, so file names can differ from v1 code that extracted them as cp437 with `ZipFile.extractall`.

### Read a defaults file: `read_key_values`

Read `tasksupport/default_value.csv` (two columns, `key,value`), which v1 read with `rde2util.get_default_values`, with `read_key_values(path)` (#629). By default, it detects the character encoding with chardet as v1 did and returns every value as a string. So the result matches `get_default_values`. Pass it to `build_meta` together with the measured values.

{/* test: read-key-values */}
```python
from rdetoolkit.nodes import build_meta, read_key_values

defaults = read_key_values(paths.tasksupport / "default_value.csv", missing_ok=True)
metadata = build_meta({**defaults, **measured}, paths.tasksupport / "metadata-def.json")
```

You can specify the column names with `key=` / `value=` and the character encoding with `encoding=`. For a short Shift-JIS file that is mostly ASCII, chardet can misdetect another encoding, as in v1. In that case, specify `encoding="cp932"`. A missing file raises `FileNotFoundError`; with `missing_ok=True`, it returns an empty dict.

### Writing

| What you often wrote in v1 | v2 built-in node | Notes |
|---|---|---|
| `df.to_csv(resource_paths.struct / name, index=False)` | `save_csv(df, out, name)` | Defaults to `index=False`. Accepts `float_format=`, `header=`, `encoding=`, `quoting=`, `lineterminator=`, and `preamble=` |
| Writing to `struct/` with `json.dump(obj, ...)` | `save_json(obj, out, name)` | Accepts `kind=`, `indent=`, and `ensure_ascii=` |
| Writing a text file | `save_text(text, out, name)` | `kind=` selects the destination |
| Editing and saving invoice.json | `save_invoice(content, out)` | Writes to the tile's `invoice/invoice.json`. Accepts `indent=` and `drop_none=` |
| Updating `invoice.custom` with `castval` / `_assign_invoice_val` | `set_custom_fields(invoice, updates)` | See "Custom invoice values" below |
| Writing metadata with `_feature` into the description yourself | `describe_features(invoice, metadata, metadef_path)` | See the note below |
| Running an external converter with `subprocess.run` | `run_program(args, ...)` | See "Run an external converter" below |
| Writing a processing log to a file with `rdelogger.get_logger(name, file_path=...)` | `with artifact_logger(out, filename, name=...):` | See "Make the processing log a tile artifact" below |
| Deleting or replacing files in `raw/` / `nonshared_raw/` that the Runner copied | `remove_raw_copy` / `replace_raw_copy` | See "Remove or replace the Runner's raw copies" below |

Pass to `save_csv`'s `preamble=` the header lines, such as `#title` / `#legend`, that go before the table. Each header line can have a different number of fields, and they are written in the same CSV format as the table. You can also pass strings to write as is. `blank_line_after_preamble=True` puts one blank line between the header lines and the table.

:::note[`describe_features` and the Runner's description append]
`describe_features(invoice, metadata, metadef_path)` returns an invoice with lines appended to `basic.description` in the same format as the Runner's `feature_description`. If you save that result with `save_invoice`, set `system.feature_description` in `rdeconfig.yaml` to `false` so that the same lines are not appended twice.
:::

### Images and figures

| What you often wrote in v1 | v2 built-in node | Notes |
|---|---|---|
| `shutil.copy(src, resource_paths.main_image)` | `save_main_image(src, out, name)` | |
| `shutil.copy(src, resource_paths.raw)` | `copy_raw(src, out, name)` | |
| `shutil.copy(src, <another destination>)` | `copy_file(src, out, name, kind=...)` | Copies byte for byte to any destination, such as `struct`, `other_image`, `thumbnail`, or `attachment` |
| Converting an image to PNG / JPEG | `to_png(src, out, name)` / `to_jpeg(src, out, name)` | The default destination is `other_image`. To turn a TIF into the representative PNG image, use `kind="main_image"` |
| Making a representative image from a PDF or SVG | `render_png(src, out, name, page=1, dpi=350)` | See the note below |
| Saving a NumPy array or Pillow image (`cv2.imwrite` and so on) | `save_image(image, out, name)` | The format is set by the file name's extension. The default destination is `other_image`. For OpenCV arrays, use `channel_order="bgr"` |
| `fig.savefig(path)` | `save_figure(fig, out, name)` | Defaults to `bbox_inches="tight"`. See the note below |
| Drawing and saving a line graph | `plot_lines(df, out, name, x=..., y=...)` | |
| `ax.set_xlim` / `ax.set_ylim`, `csv2graph(..., xlim=..., ylim=...)` | `plot_lines(..., xlim=..., ylim=..., xscale=...)` | Setting one side to `None` keeps that side automatic. `ylim=(0, None)` starts the axis at 0 |
| Overlaying several series of different lengths in one figure | `plot_lines([df1, df2], ...)` | Accepts a list of data frames. You do not need to combine them with `pd.concat(axis=1)` |
| Writing plotly's `fig.to_html()` to a file | `save_html_figure(fig, out, name)` | See the note below |

`plot_lines` accepts x/y columns or pairs of columns. A pair of columns can also be given as `(x, y, label)`, and `labels=` sets the legend names of all series. When you pass a list of data frames, the x/y selection applies to each data frame, and `labels=` names all series in data frame order. `grid=True` draws a grid. Unless you set `label_fontsize`, the font size of the axis labels follows matplotlib's rcParams.

:::warning[If you want the same images as v1]
`plot_lines` and `save_figure` save images with a tight bounding box (trimmed margins) by default. To get the same image as v1's `fig.savefig(path)`, pass `bbox_inches=None`; to get the same image as `savefig(path, bbox_inches="tight", pad_inches=0)`, pass `pad_inches=0`.
:::

`render_png` renders the page at `dpi` if the extension is `.pdf`, and renders at the SVG's own size if it is `.svg` / `.svgz`. Anything else is converted to PNG with Pillow, as with `to_png`. The default destination is `main_image`, and the defaults (page 1, 350 dpi) are the same as in the v1 simple-registration template. PDF and SVG need `pip install 'rdetoolkit[render]'`, and SVG also needs the Cairo system library. Without them, you get an `ImportError` that names the extra and library you need. PDF rendering uses pypdfium2 instead of v1's pdf2image (poppler), so the pixels may not match v1 exactly.

`save_html_figure(fig, out, "chart.html")` writes a plotly Figure with `plotly.io.to_html`. The default destination is `structured/`, and plotly.js is loaded from a CDN by default (you can change this with `include_plotlyjs=`, `full_html=`, and `kind=`). The id of the figure's `<div>` is not plotly's random value; it comes from the alphanumeric part of the file name and a short hash of the file name (for example, `plotly-chart-3e67baf8`). So each run produces the same file, and the ids do not collide when you put fragments from different files (`full_html=False`) on one page. You can also set it with `div_id=`. Install plotly with the optional `rdetoolkit[plotly]`; it is imported only when the node runs.

The list of built-in nodes and their arguments is in [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes).

### Run an external converter: `run_program`

To run an external converter, which v1 templates did with `subprocess.run`, use `run_program(args, ...)` (#630).

- The converter writes to the directories you pass as arguments, such as `out.struct` or `out.logs`.
- Standard output and standard error are captured and returned as a `CompletedProgram` (`args`, `returncode`, `stdout`, `stderr`, and `duration` in seconds).
- A non-zero exit code, a program that cannot start, or exceeding `timeout` becomes a `StructuredError` with `error_code` (default 1), not ErrorCode 3001. The default message includes the command line, the exit code, the run time, and the last lines of standard error; `error_message` replaces it.
- The command line and the result are also written to the log. `env` is added to the inherited environment variables.
- For a Windows converter, `wine="auto"` prefixes `wine` on systems other than Windows and converts `Path` arguments to Windows form (`/data/structured` becomes `Z:\data\structured`). Convert paths embedded in option strings with `to_wine_path` (for example, `f"-OutputFolder:{to_wine_path(out.struct)}"`). String arguments are passed as is.

{/* test: ga630-run-program */}
```python
import sys
import tempfile
from pathlib import Path

from rdetoolkit.nodes import run_program

with tempfile.TemporaryDirectory() as struct:
    export = Path(struct) / "export.txt"
    code = "import sys; open(sys.argv[1], 'w', encoding='utf-8').write('exported')"
    result = run_program([sys.executable, "-c", code, export], error_code=51, error_message="Converter failed")
    assert result.returncode == 0
    assert export.read_text(encoding="utf-8") == "exported"
```

### Make the processing log a tile artifact: `artifact_logger`

To write a processing log as a tile artifact, as v1 did with `rdelogger.get_logger(name, file_path=Path(resource_paths.struct, "structured_log.txt"))`, use `artifact_logger(out, filename, name=..., kind="struct")` with `with` (#631). It adds a file handler to the `name` logger only for the duration of the block and removes it at the end, whether or not an exception occurred. Only the lines recorded inside the block go into the file, so even with a logger shared across a module, lines do not spill into the next tile's file. The call is recorded as a node call in the call log and in the RunReport's `node_calls`.

{/* test: ga631-artifact-logger */}
```python
import logging
import tempfile
from pathlib import Path

from rdetoolkit import flow
from rdetoolkit.nodes import artifact_logger
from rdetoolkit.testing import make_output_context
from rdetoolkit.types import OutputContext

logger = logging.getLogger("eis")


def fit() -> None:
    logger.info("fitting started")
    logger.warning("baseline drift")


@flow
def pipeline(out: OutputContext) -> None:
    with artifact_logger(out, "structured_log.txt", name="eis"):
        try:
            fit()
        except Exception:
            logger.exception("fitting failed")
            raise


with tempfile.TemporaryDirectory() as tmp:
    out = make_output_context(Path(tmp))
    pipeline(out)
    lines = (out.struct / "structured_log.txt").read_text(encoding="utf-8").splitlines()
    assert [line.split(" - ", 1)[1] for line in lines] == ["[eis](INFO) - fitting started", "[eis](WARNING) - baseline drift"]
```

What stays the same as v1, and what v2 decides, is as follows.

- The line format is `%(asctime)s - [%(name)s](%(levelname)s) - %(message)s`, the same as v1, and you can change it with `fmt=`.
- It appends to an existing file (`mode="a"`, as in v1). `mode="w"` truncates the file when it writes the first line.
- If no line is recorded, no file is created (as in v1).
- Lines below `level=` (default `DEBUG`) are not written. If the logger's own level is higher, it is lowered only for the duration of the block and restored at the end.
- To keep an ERROR line on failure, record it with `logger.exception(...)` inside the block and then re-raise.
- Lines recorded in the context that entered the block (the tile's code and the nodes it calls) are written only to that block's file. Even if Runners that use the same logger run concurrently in the same process, the lines do not mix.
- Lines from a context that has not entered any block (such as a worker thread started inside a block) are written to the files of every active block on that logger.
- Lines from another process are not written. The same applies when a worker forked inside the block keeps running after the block.
- Even when blocks overlap, the logger's level returns to its value before the first block when the last block ends.
- If you omit `name`, the logger named after the file name without its extension is used.

### Remove or replace the Runner's raw copies: `remove_raw_copy` / `replace_raw_copy`

Before it runs the flow, the Runner copies the tile's input files to `raw/` if `system.save_raw` is enabled, and to `nonshared_raw/` if `system.save_nonshared_raw` is enabled. This is the same as v1 copying them before the dataset function. For processing in v1 templates that deleted or replaced these copies, use `remove_raw_copy(out, config, filename)` and `replace_raw_copy(out, config, filename, members)` (#623).

- To save an uploaded `*_meta.json` to `meta/` without keeping it as raw data, use `remove_raw_copy`.
- To save the extracted files as raw data instead of the ZIP, use `replace_raw_copy(out, config, archive.name, unzip_inputs(archive, tmp))`.
- Both operate only on the enabled kinds and leave disabled kinds alone. The calls are recorded in the call log.
- `replace_raw_copy` copies the members by file name (without keeping subdirectories inside the archive), then deletes the original copy.
- If there is no copy, if two members have the same name, if a member would overwrite another input's copy, or if you pass the copy being replaced, or a file inside it, as a member, it changes nothing and raises an exception.

Replace code that deletes copies directly, such as `out.path_for("nonshared_raw", name).unlink()`, with these.

{/* test: ga623-raw-copy */}
```python
import tempfile
import zipfile
from pathlib import Path

from rdetoolkit.nodes import remove_raw_copy, replace_raw_copy, unzip_inputs
from rdetoolkit.testing import make_output_context
from rdetoolkit.types import RdeConfig

config = RdeConfig.model_validate({"system": {"save_raw": True, "save_nonshared_raw": True}})
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    archive = root / "upload.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("image.tif", b"tif")
    out = make_output_context(root / "data")
    for directory in (out.raw, out.nonshared_raw):  # what the Runner copied before the flow
        (directory / "upload.zip").write_bytes(archive.read_bytes())
        (directory / "sample_meta.json").write_text("{}", encoding="utf-8")
    replace_raw_copy(out, config, "upload.zip", unzip_inputs(archive, root / "extracted"))
    remove_raw_copy(out, config, "sample_meta.json")
    stored = sorted(path.name for path in out.nonshared_raw.iterdir())
    assert stored == ["image.tif"]
```

## Metadata: `rde2util.Meta` → `build_meta` / `save_meta`

| v1 | v2 |
|---|---|
| `Meta(metadef_path)` + `assign_vals(values)` + `writefile(path)` | `save_meta(build_meta(values, metadef_path), out)` |
| `assign_vals` for repeated values (variable) | `build_meta(values, metadef_path, repeated={key: [...]})` |
| Adding defaults read with `get_default_values` | `build_meta({**read_key_values(...), **measured}, metadef_path)` |
| Validating the invoice's `custom` against metadata-def | `parse_invoice_meta(invoice, metadef_path)` |

`build_meta` follows metadata-def.json to filter keys, convert types, reorder items into definition order, and attach units (including references by `$Key`). `save_meta` writes `meta/metadata.json` with the same 4-space indentation as v1's `Meta.writefile` (you can change it with `indent=`).

The keys of the values can be either definition keys or `originalName`. As in v1's `Meta.assign_vals`, when both are present the definition key takes precedence, and `originalName` is consulted only when the definition key is absent. When the definition key is present with the value `None`, the item is excluded without consulting `originalName`. You can change this rule with the `match=` argument.

- `match="both"` (default): the precedence rule above.
- `match="key"`: uses only the definition key and does not match aliases.
- `match="original_name"`: uses only the declared `originalName`. Definitions whose `originalName` is unspecified or `null` use the definition key.

As the second argument, you can also pass a dictionary of definitions (a Mapping) instead of a file path. You can filter a shared definition in memory and pass it, so no temporary file is needed.

Empty strings are handled differently from v1. `build_meta` strips leading and trailing whitespace from a string before checking whether it is empty, and treats empty values as follows.

| Schema type | Default | `keep_empty_strings=True` |
|---|---|---|
| `string` | Excludes the value | Keeps `""` if the format allows it |
| `number`, `integer`, `boolean` | Excludes the value before type conversion | `StructuredError` (`ecode=1`) |

The same rules apply to repeated values, and row positions are preserved. A non-empty invalid value is a type conversion error under either setting. The rules of v1's `Meta.assign_vals` and `parse_invoice_meta` are unchanged: whitespace-only numbers, integers, and booleans are still type conversion errors.

## Custom invoice values: `castval` → `set_custom_fields`

To update `invoice.custom` the way v1's `castval` / `_assign_invoice_val` did, use `set_custom_fields(invoice, updates)` (#603). It returns a new `InvoiceData` without changing the input invoice, and converts each value according to the `type` and `format` in `invoice.schema.json`.

| Schema | Accepted values | Stored value |
|---|---|---|
| `integer` | A numeric string (including one with a unit, such as `"12 mm"`), an integral float (`3.0`) | `int` |
| `number` | A numeric string (a unit is allowed) | `int` if integral, otherwise `float` |
| `boolean` | The strings `"true"` / `"false"` (case and surrounding whitespace are ignored). A non-string value is evaluated as a Python truth value | `bool` |
| `string` + `date` / `date-time` / `time` | A string dateutil can parse, a `date` / `datetime` object | A string in the form `2023-07-19` / ISO 8601 / `13:04:05` |
| `string` (another format, or no format) | Anything | As is |
| Every type | `None`, NaN, `NaT`, `pd.NA` (including NumPy's NaN / NaT) | `None` |
| Every type | `""` or a whitespace-only string | Not applied. The key keeps its original value (#619) |

Empty cells read with `dtype_backend="numpy_nullable"` (`pd.NA`) also become `None`. To keep an old value, remove the empty value from `updates` before passing it. NumPy scalars (such as `np.int64`) are converted as the corresponding Python values, so you can save the result with `save_invoice` as is. Existing keys in `custom` keep their order, and new keys are appended at the end.

Empty strings and whitespace-only strings (such as empty cells read with `read_excel(..., dtype=str, keep_default_na=False)`) are not applied. The key keeps its current value in `custom`, or stays absent. This is the same treatment as `build_meta` omitting empty strings. With `keep_empty_strings=True`, they are converted like any other value: a `string` item without a date format stores them as is, and `integer` / `number` / `boolean` and date formats give a type mismatch.

For a `string` item without a format, a non-string value is also kept as is, as with v1's `castval`. That value fails the invoice validation after processing (`1.5 is not of type 'string'`, ErrorCode 4001), so convert it on purpose. To keep the digits as entered (`1.50`), read the cells as strings (`read_excel(..., dtype=str)` / `read_csv(..., dtype=str)`). `str(1.5)` gives `1.5`.

Where the schema comes from, and the errors, are as follows.

- The invoice injected into a flow carries `tasksupport/invoice.schema.json` in every mode (#620). So you can omit `schema=`, and pass a dictionary or path only when you convert with a different schema. An invoice without a schema raises a `ValueError`.
- A key that is not in the schema raises a `StructuredError` with code 4011 (`InvoiceCustomKeyUndefined`) (#621).
- A value that does not fit the type (including a string other than `"true"` / `"false"` passed to `boolean`) raises a `StructuredError` (code 1) with the same message as v1.
- With `cast=False`, values are stored without conversion and the schema is not read (keys not in the schema are accepted too).
- Save the result to the tile's `invoice.json` with `save_invoice(invoice, out)`.

To fill values from spreadsheet columns, `resolve_custom_key(schema, label)` returns the key of the item whose `label.ja` or `label.en` matches. Labels are compared by exact match after stripping surrounding whitespace. `lang="ja"` / `"en"` limits matching to one language. A label that matches no item raises a `StructuredError` with code 4012 (`InvoiceCustomLabelUnknown`), and a label that matches two or more items raises one with code 4013 (`InvoiceCustomLabelAmbiguous`). The messages of 4011 to 4013 include how to fix the problem, and their codes are not replaced even when the flow declares `error_code=`.

{/* test: ga603-custom-fields */}
```python
from rdetoolkit.nodes import resolve_custom_key, set_custom_fields
from rdetoolkit.types import InvoiceData

schema = {"properties": {"custom": {"properties": {
    "measured_date": {"type": "string", "format": "date", "label": {"ja": "測定日", "en": "Measured date"}},
    "cycles": {"type": "integer", "label": {"ja": "サイクル数", "en": "Cycles"}},
}}}}
invoice = InvoiceData(raw={"custom": {"measured_date": None, "cycles": None}}, schema=schema)
row = {"測定日": "2023/07/19", "Cycles": "12"}
updates = {resolve_custom_key(schema, label): value for label, value in row.items()}
invoice = set_custom_fields(invoice, updates)
assert invoice.raw["custom"] == {"measured_date": "2023-07-19", "cycles": 12}
```

Detailed differences from the v1 functions (items with a format such as `uri`, the handling of `None`, and so on) are in [Cases where results differ from v1](/rdetoolkit/en/migration/differences).

## Configuration: `Config` → `RdeConfig`

A flow receives the v2 configuration model `rdetoolkit.types.RdeConfig`. It is a separate model from v1's `rdetoolkit.models.config.Config` and does not accept unknown keys.

| v1 (`Config`) | v2 (`RdeConfig`) | Notes |
|---|---|---|
| `srcpaths.config.system.<key>` | `config.system.<key>` | `extended_mode`, `save_raw`, `save_nonshared_raw`, `save_thumbnail_image`, `magic_variable`, `save_invoice_to_structured`, `feature_description` |
| `system.extended_mode` | `config.system.extended_mode` | The values you can write, and how a mismatch with the input is handled, differ from v1. See the note below |
| `multidata_tile.ignore_errors` | `execution.on_iteration_error` (`continue` / `fail_fast`) | For the difference in default values, see [Cases where results differ from v1](/rdetoolkit/en/migration/differences) |
| `multidata_tile.order` | `multidata_tile.order` (`name` / `filesystem`) | The order in which tiles are assigned. Defaults to `name` (#597) |
| `smarttable.save_table_file` | `smarttable.save_table_file` | |
| `srcpaths.config.custom` or custom sections of the configuration file | `config.custom` | See "Template-specific settings" below |
| `traceback` | None | The flow entry point does not use the traceback setting |

`data/tasksupport/rdeconfig.yaml` is read in its v1 form, and the Runner converts it to `RdeConfig`. The type and default value of each field are in the [Configuration file specification](/rdetoolkit/en/reference/config).

:::note[How to write `system.extended_mode`]
The canonical v2 mode names are `invoice`, `multidatatile`, `smarttable`, `excelinvoice`, and `rdeformat`. The v1 names `Invoice`, `MultiDataTile`, `SmartTableInvoice`, `ExcelInvoice`, and `RDEFormat` also work if the spelling matches exactly. Any other spelling or difference in case is a configuration error (1002) that lists the valid names. Omitting the key or setting `null` means automatic selection. At the flow entry point, if the explicit mode and the input disagree, the run fails with an error instead of overriding the mode. For details, see [Changes to how the registration mode is chosen](/rdetoolkit/en/migration/differences#mode-selection).

After validation, `config.system.extended_mode` is always a `str`. To leave the mode unspecified in typed Python code, omit the argument instead of writing `V2SystemSettings(extended_mode=None)`. You can pass `None` only through a mapping (`load_run_config(overrides=...)` or `RdeConfig.model_validate(...)`) or YAML `null`; type checkers report `extended_mode=None` as an `arg-type` error.
:::

### Template-specific settings

In v2, settings that the template itself uses, rather than rdetoolkit, go under `custom:`. Many v1 templates put them in a top-level section next to `system:` in `tasksupport/rdeconfig.yaml`. v2 reads such a section as `config.custom["<section-name>"]` without a warning, so the template works without changes (#624). The following example is a v1-style `tasksupport/rdeconfig.yaml`.

{/* test: template-settings-v1 */}
```yaml
system:
  extended_mode: null
sem:
  magnification_key: Mag
  thumbnail: true
```

From the flow, refer to it as `config.custom["sem"]["magnification_key"]`.

- If the same name is both in such a section and under `custom:`, `custom:` takes precedence.
- A top-level value that is not a mapping (for example, `vendor: acme`) is also kept in `custom`, but it emits a warning that asks you to move it under `custom:`.
- A section whose name is close to a v1 section name, such as `sytem:`, emits a warning that names the similar section. That setting is kept in `custom` and is not applied.
- As in v1, the callback of the v1 entry point receives the `custom:` section as `srcpaths.config.custom`, and custom top-level keys as attributes of `srcpaths.config` as they are (#586).

`rdeconfig.yaml` directly under the project and `[tool.rdetoolkit]` in `pyproject.toml` use the v2 form, and an unknown top-level section there is a configuration error (1002). So a typo such as `sytem:` fails there. In `rdeconfig.yaml` directly under the project, write the same settings under `custom:`.

{/* test: template-settings-v2 */}
```yaml
custom:
  sem:
    magnification_key: Mag
    thumbnail: true
```

### Load the configuration in main.py and change part of it

To load the configuration in `main.py`, change part of it, and run, use `rdetoolkit.runner.load_run_config`. It searches for configuration files in the same order as the Runner and returns an `RdeConfig` with `overrides` merged recursively. The following example changes only the mode while keeping the other tasksupport values.

{/* test: load-run-config */}
```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.runner import load_run_config
from rdetoolkit.types import RdeConfig


@flow
def pipeline(config: RdeConfig) -> None:
    print(config.system.extended_mode)


config = load_run_config(overrides={"system": {"extended_mode": "MultiDataTile"}})
report = workflows.run(flow=pipeline, config=config)
if report.status != "success":
    raise SystemExit(1)
```

Pass the project root or the data root as `root` of `load_run_config(root=None, *, overrides=None)` (it defaults to the current directory). The search order is `rdeconfig.yaml` and `pyproject.toml` directly under the project, then `rdeconfig.yaml`, `rdeconfig.yml`, and `pyproject.toml` in the data root's `tasksupport/`. If you pass an `RdeConfig` object to `run(flow=..., config=...)`, that whole object is used as the configuration and no configuration file is read. If you pass a dictionary, it is merged on top of the configuration file that was found.

## Specifying error codes [#error-codes]

There are two ways to move v1's `@catch_exception_with_message(error_code=..., error_message=...)`.

- If you need to keep the `ErrorCode` in `job.failed` the same as in v1, rewrite it as `@flow(error_code=..., error_message=...)`.
- If you do not, raise the failures you want to tell users about as `ProcessingError` and remove the decorator.

### `error_code` / `error_message` on the flow decorator

{/* test: error-code-decorator */}
```python
@flow(error_code=50, error_message="入力 CSV を処理できません ({error_type}: {error})")
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    ...
```

- An exception raised in the flow body (and in prepare) is written to `job.failed` and `RunReport.error` with the code and message you specified. This is the same for both v2 entry points (`workflows.run(flow=...)` and `rdetoolkit run`).
- If you specify only `error_code`, the message of the original exception is used. If you specify only `error_message`, the code is 3001.
- In `error_message`, `{error}` is replaced by the exception's message and `{error_type}` by the exception's class name. Other braces are left as they are.
- A `StructuredError` raised in the flow body keeps its own code and message, as with v1's `catch_exception_with_message`. `ProcessingError` and codes 4011 to 4013 are not replaced either.
- This replacement happens only when the Runner runs the flow. If a test or other code calls the flow directly, the original exception is raised as is. Process-control exceptions such as `KeyboardInterrupt` and `SystemExit` are not converted.

When you rewrite v1's `catch_exception_with_message`, pass `error_code=1` explicitly (#596). The v1 decorator turns a plain exception into a `StructuredError` with code 1 and a message prefixed with `Error: `. If you move only `error_message`, the code becomes 3001, and the `ErrorCode` in `job.failed` changes from 1. To get the same `job.failed` as v1, map the arguments as follows.

| Arguments of v1's `catch_exception_with_message` | Arguments of the flow decorator |
|---|---|
| `error_message="m"` | `error_code=1, error_message="Error: m"` |
| None | `error_code=1, error_message="Error: {error}"` |
| `error_code=c, error_message="m"` | `error_code=c, error_message="Error: m"` |
| `error_code=c` | `error_code=c, error_message="Error: {error}"` |

If you do not need the `Error: ` prefix, `error_code=1, error_message="m"` is enough, or just `error_code=1` when there are no arguments. The code is the same, and the message is `m` or the exception's string, respectively.

### Tell users about a failure with `ProcessingError`

`catch_exception_with_message` is deprecated. Applying the decorator emits a `DeprecationWarning`. Its behavior does not change, and v2 does not remove it.

If you do not need to keep the `ErrorCode` the same as in v1, raise the failures you want to tell users about as `ProcessingError(message, remediation=...)`. Do not specify an error code. The Runner writes it as 3007 (`ProcessingFailed`) to the `RunReport`, the iteration log, and `job.failed`, and appends `Remediation: <remediation>` after the message. If you omit `remediation`, the catalog's default text is used. `raise ... from exc` keeps the original exception. Ordinary exceptions such as `ValueError` are still 3001. The following example replaces the `FileNotFoundError` raised when a file is missing with a `ProcessingError`.

{/* test: processing-error */}
```python
from pathlib import Path

from rdetoolkit.exceptions import ProcessingError


def read_sample(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise ProcessingError(
            "Input file was not found.",
            remediation="Check that the file is in inputdata.",
        ) from exc


try:
    read_sample(Path("missing.csv"))
except ProcessingError as error:
    caught = error

assert caught.code == 3007
assert isinstance(caught.__cause__, FileNotFoundError)
```

`ProcessingError` is not converted by the flow's `error_code` / `error_message` or by `catch_exception_with_message`; it keeps 3007 and its remediation. For the overall picture of error codes, see [How error codes work](/rdetoolkit/en/concepts/error-codes).

## Next steps

- [Find what to migrate with migrate check](/rdetoolkit/en/migration/migrate-command): Lists the places in your source that this table helps you rewrite.
- [Cases where results differ from v1](/rdetoolkit/en/migration/differences): After the rewrite, check the cases where the output or error codes differ from v1.
- [Implementation recipes](/rdetoolkit/en/migration/recipes): Runnable flows that combine the APIs in this table.
- [Rewriting the public templates](/rdetoolkit/en/migration/cases): Mapping tables for each published template, and the results of comparing with v1 output.
- [Build a structuring process from scratch with v2](/rdetoolkit/en/tutorials/first-flow): Try a process that uses a flow, built-in nodes, and `build_meta` from start to finish.
