---
title: Accessing directory paths in a structuring process
slug: usage/structured_process/rdepath
sidebar:
  label: Directory path access
---

This page explains how to get the locations of input files and the output paths inside a flow. In v2, you receive the input-side paths as `InputPaths` and the output-side paths as `OutputContext`. For both, you only write a type annotation on a flow argument, and the Runner passes the value for each data tile.

## Basic form

```python title="modules/process.py"
from rdetoolkit import flow
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    for source in paths.rawfiles:
        df = read_csv_with_header(source)
        save_csv(df, out, f"{source.stem}.csv")
```

You can name the arguments as you like, but `paths` and `out` are recommended. The Runner identifies arguments by their type annotations. For how this works, see [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types).

## InputPaths: input-side paths

`InputPaths` is a read-only object that groups the input-side paths of the current data tile (`rdetoolkit.types.InputPaths`).

| Field | Type | Contents |
|---|---|---|
| `inputdata` | `Path` | The input data directory (`data/inputdata`) |
| `invoice` | `Path` | The input-side invoice directory (`data/invoice`) |
| `tasksupport` | `Path` | The directory of support files such as `metadata-def.json` (`data/tasksupport`) |
| `rawfiles` | `tuple[Path, ...]` | The input files to process for the current data tile |
| `smarttable_rawfile` | `Path \| None` | In SmartTable mode, the CSV created from the current row. `None` in other modes |
| `invoice_org` | `Path \| None` | The original invoice as it was when the run started. Its location depends on the mode (see below). It is a read-only input; writing to it during processing is not supported |
| `raw` | `Path \| None` | An auxiliary field set depending on the mode. For input files, use `rawfiles` |

Take the input files to process from `rawfiles` instead of searching `inputdata`. `rawfiles` contains only the files assigned to each tile according to the data registration mode. For example, in MultiDataTile mode, the `rawfiles` of one tile contains just one file.

In SmartTable mode, the CSV created from a row is not included in `rawfiles`. When you need the row's CSV, use `smarttable_rawfile`.

### Location of the original invoice (invoice_org)

In modes that create several tiles, each tile's `invoice.json` is built by adding the row's values to the original invoice. `invoice_org` points to that original, the invoice as it was when the run started.

| Mode | `invoice_org` |
|---|---|
| invoice | `data/invoice/invoice.json` |
| ExcelInvoice, MultiDataTile, RDEFormat | `data/temp/invoice_org.json` (the Runner makes a copy at the start of the run) |
| SmartTable | `data/logs/invoice_org.json` (the Runner makes a copy at the start of the run) |

In SmartTable mode, tile 0 overwrites `data/invoice/invoice.json` with an invoice that includes the row's values. Because the copy is placed in `data/logs/`, later tiles can still read the original invoice. The copy is not placed in `data/temp/` because SmartTable extracts uploaded ZIP files there. In v1, SmartTable passed `data/invoice/invoice.json` and made no copy. This difference is intentional.

The paths in `InputPaths` are relative to the current directory. They are written the same way as in v1, so error messages that contain input paths are also the same as in v1.

### Reading support files

`tasksupport` contains the files registered together with the template.

```python
from rdetoolkit import flow
from rdetoolkit.nodes import build_meta, save_meta
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadef = paths.tasksupport / "metadata-def.json"
    meta = build_meta({"sample_name": "alpha"}, metadef)
    save_meta(meta, out)
```

If you only need to read the invoice's contents, taking `InvoiceData` as an argument is simpler than loading it from a path. `invoice.get_custom_fields()` returns the `custom` values as a dictionary.

## OutputContext: output-side paths

`OutputContext` is a read-only object that groups the output directories of the current data tile (`rdetoolkit.types.OutputContext`). For the second and later tiles in modes that create several tiles, each field points under `data/divided/NNNN/`.

| Field | Directory | Purpose |
|---|---|---|
| `struct` | `structured/` | Structured data |
| `meta` | `meta/` | `metadata.json` |
| `main_image` | `main_image/` | Representative image |
| `other_image` | `other_image/` | Other images |
| `thumbnail` | `thumbnail/` | Thumbnail image |
| `attachment` | `attachment/` | Attachments |
| `nonshared_raw` | `nonshared_raw/` | Raw data that is not shared |
| `raw` | `raw/` | Raw data that is shared |
| `invoice` | `invoice/` | That tile's `invoice.json` |
| `logs` | `logs/` | Logs |

The Runner creates these directories before it calls the flow.

### Saving with built-in nodes

To save CSV, JSON, invoices, metadata, images, graphs, and log files, use the built-in nodes in `rdetoolkit.nodes`. A built-in node takes `out` and a file name without a directory, and writes to a fixed directory. When you save with a built-in node, the save call is kept in the run record.

```python
from rdetoolkit.nodes import save_csv, save_json

save_csv(df, out, "measurement.csv")      # structured/measurement.csv
save_json({"count": 3}, out, "summary.json")  # structured/summary.json
```

For the list of built-in nodes, see [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes).

### Getting a path with path_for

`out.path_for(kind, filename)` returns the path of a file under the directory that `kind` names. For `kind`, pass a field name from the table above (`"struct"`, `"main_image"`, and so on) as a string. It does not create the file; it only returns the path.

When an external library writes a file by itself, pass it the path you got from `path_for`.

```python
import pandas as pd

from rdetoolkit import node
from rdetoolkit.types import OutputContext


@node
def save_excel(df: pd.DataFrame, out: OutputContext, filename: str) -> None:
    df.to_excel(out.path_for("struct", filename), index=False)
```

A function decorated with `@node` does not receive arguments from the Runner. Pass `out` explicitly as an argument from the flow.

### Writing bytes with write_bytes

For formats the built-in nodes do not support, you can write raw bytes with `out.write_bytes(kind, filename, content)`. The return value is the path of the written file.

```python
import json
from pathlib import Path

from rdetoolkit import node
from rdetoolkit.types import OutputContext


@node
def save_json_indent4(content: dict, out: OutputContext, filename: str) -> Path:
    data = json.dumps(content, ensure_ascii=False, indent=4).encode("utf-8")
    return out.write_bytes("struct", filename, data)
```

### File name rules

The `filename` you pass to `path_for`, `write_bytes`, and the built-in nodes must be a file name without a directory. If you pass a file name that contains a directory, such as `../result.csv` or `sub/result.csv`, you get a `ValueError`.

```text
ValueError: filename must be a simple basename without path components: '../a.csv'
```

Passing a `kind` that is not in the table above also raises `ValueError`.

### Temporary files

`OutputContext` has no field that corresponds to v1's `resource_paths.temp`. For working files, use Python's standard `tempfile`.

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp) / "work.dat"
    ...
```

When you leave the `with` block, the temporary directory is deleted.

## Mapping from v1 paths

The fields of `RdeInputDirPaths` (`srcpaths`) and `RdeOutputResourcePath` (`resource_paths`) that v1 callbacks received map to v2 as follows.

| v1 | v2 | Notes |
|---|---|---|
| `srcpaths.inputdata` | `paths.inputdata` | |
| `srcpaths.invoice` | `paths.invoice` | |
| `srcpaths.tasksupport` | `paths.tasksupport` | |
| `srcpaths.config` | Take `config: RdeConfig` as an argument | See [Configuration file](/rdetoolkit/en/user-guide/config) |
| `resource_paths.rawfiles` | `paths.rawfiles` | Moved to the input-side `InputPaths` |
| `resource_paths.smarttable_rawfile` | `paths.smarttable_rawfile` | |
| `resource_paths.invoice_org` | `paths.invoice_org` | |
| `resource_paths.struct` | `out.struct` | |
| `resource_paths.meta` | `out.meta` | |
| `resource_paths.main_image` | `out.main_image` | |
| `resource_paths.other_image` | `out.other_image` | |
| `resource_paths.thumbnail` | `out.thumbnail` | |
| `resource_paths.attachment` | `out.attachment` | |
| `resource_paths.raw` | `out.raw` | |
| `resource_paths.nonshared_raw` | `out.nonshared_raw` | |
| `resource_paths.invoice` | `out.invoice` | |
| `resource_paths.logs` | `out.logs` | |
| `resource_paths.invoice_schema_json` | `paths.tasksupport / "invoice.schema.json"` | |
| `resource_paths.temp` | None | Use `tempfile` |
| `resource_paths.invoice_patch` | None | The directory is created, but there is no field |

A callback that receives v1's `RdeDatasetPaths` works as is with the v1 entry point (`run(custom_dataset_function=...)`). For the full API mapping, see [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping).

## Next steps

- [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes)
- [Supported directory structure](/rdetoolkit/en/usage/structured_process/directory)
- [How to handle errors](/rdetoolkit/en/usage/structured_process/errorhandling)
