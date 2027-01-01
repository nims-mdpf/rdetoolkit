---
title: "RDE_ELN: preprocessing before mode detection, and consuming the input"
slug: migration/cases/eln
sidebar:
  label: RDE_ELN
---

This case rewrites, for v2, a template that splits an electronic lab notebook (ELN) Excel workbook into one tile per row and registers them. It shows where to put processing that reworks the input before the Runner detects the mode, and how to carry over v1's behavior of "moving" the input away. The v1 template is at [nims-mdpf/RDE_ELN](https://github.com/nims-mdpf/RDE_ELN).

:::caution[Check the source repository first]
This page rewrites the template at commit [`78e1c38`](https://github.com/nims-mdpf/RDE_ELN/tree/78e1c3891e4f60d88998ee3a9ee2c2aa6d58079f) (2026-08-25) of [nims-mdpf/RDE_ELN](https://github.com/nims-mdpf/RDE_ELN), and stays at that point in time. Once the source repository supports v2, use that repository instead of this page. When you migrate the template, always check the latest state of the source repository first.
:::

:::note[Recorded version and later fixes]
The comparison used rdetoolkit 1.7.1 for v1 and a 2.0.0rc1-series pre-release for v2. After the record, the default indent of `save_meta` changed from 2 to 4 ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). In this case the indent difference shows up in the comparison result, so the affected places describe the current behavior. The comparison was not rerun.
:::

## About this template

- Target data: an Excel workbook (`.xlsx`) written as an electronic lab notebook. It is not instrument data but a table in which each row is one experiment record. The workbook has two sheets.
  - The settings sheet `RDEconfig`: holds the data sheet name, the number of columns to read, the number of rows to skip, where values are copied in the invoice, and the repeated items.
  - The data sheet: the body of the experiment records.
- Supported modes: MultiDataTile. `rdeconfig.yaml` sets `extended_mode: 'MultiDataTile'` and enables `save_nonshared_raw`, `magic_variable`, and `save_thumbnail_image`.
- v1 structure:
  - Before `run()`, `main.py` splits the workbook into one JSON per row with `eln.divide_excel.ExcelDivider`. Then it calls `workflows.run(custom_dataset_function=datasets_process.dataset)`.
  - The per-tile processing is in `modules/datasets_process.py` and `eln/` (`inputfile_handler.py`, `meta_handler.py`, `interfaces.py`).
  - About 590 lines in total.
- What this case teaches:
  - Where to put, in v2, processing that reworks the input before the Runner detects the mode. The recorded version had no preprocessing hook.
  - How to reproduce in v2 v1's behavior of "moving" input files away.
  - When to write metadata.json as is, without `build_meta`.

## Inventory of the v1 processing

| Step | v1 code | Output | Conditions and errors |
|---|---|---|---|
| Find the workbook | `ExcelDivider.get_files`: takes the first match of `**/*.xlsx` under `inputdata` (no sorting) | None | If none is found, `StructuredError` (ErrorCode 1). This is before `run()`, so job.failed is not written |
| Build the invoice mapping table | Writes the rows of the `RDEconfig` sheet with `category == "invoice"` with `to_csv(index=False)` | `tasksupport/invoicemeta.csv` | Every exception is wrapped in `StructuredError("failed to analyze. ...")` |
| Read the data sheet | `pd.read_excel(..., usecols=range(usecols))` with `sheet_name` / `usecols` / `skiprows` from `RDEconfig` | DataFrame | Same as above |
| Normalize dates | `convert_dates`: tries 11 formats and turns columns that became dates into `YYYY-MM-DD` strings | DataFrame | Values that cannot be converted are left as they are |
| Turn rows into JSON | Pairs up the `repeated-meta` columns (`item`, `item.1`, ...) into `variable` and puts the rest into `constant`. Empty cells become `""` | `inputdata/rde_temp_<Excel row number>_meta.json` (`indent=2`) | If a row fails midway, the files written before it remain |
| Classify the tile | `datasets_process.eln_module`: checks whether the name of `rawfiles[0]` ends with `_meta.json` | None | The whole tile processing is wrapped in `try/except Exception` and turned into `StructuredError` (ErrorCode 1) |
| Metadata of a row tile | `MetaParser.save_empty_meta`: moves the row JSON to `meta/metadata.json` with `shutil.move`, and deletes the copy in `nonshared_raw/` with `os.remove` | `meta/metadata.json` (the row JSON as is) | The definitions in metadata-def.json are not used (no units are added) |
| Invoice of a row tile | `FileReader.overwrite_invoice`: sets `invoice[section][field] = constant[column]["value"]` according to the mapping table, and puts the workbook name into `custom.eln_filename` | `invoice/invoice.json` (`indent=4`) | If the mapping table points to a repeated item or a column that does not exist, KeyError (ErrorCode 1) |
| Tile for the workbook | Copies `empty_metadata.json` and sets `basic.dataName = "${filename}"` | `meta/metadata.json` (empty), `invoice/invoice.json` | `${filename}` is replaced by the magic variable |
| Check prerequisites | `FileReader.check`: checks that `tasksupport/metadata-def.json` exists | None | If it is missing, `StructuredError` |

The sample workbook (2 data rows) produces 3 tiles. The workbook itself becomes the root tile, and the 2 rows become `divided/0001` and `divided/0002`.

## Design in v2

The shape of the flow:

```text
main.py
  prepare_inputs(Path("data"))          … before run(). workbook → invoicemeta.csv + rde_temp_<n>_meta.json
  workflows.run(flow=pipeline, exit_on_failure=True)
    └ pipeline(paths, out)               … called once per tile
        require_metadata_def → read_csv_with_header → invoice_mappings → read_json(invoice_org)
        ├ row tile:      read_json(row) → row_metadata → save_meta
        │                → consume_row_input → workbook_name → row_invoice → save_invoice
        └ workbook tile: save_meta(Metadata()) → workbook_invoice → save_invoice
```

Built-in nodes:

- `read_csv_with_header`: reads invoicemeta.csv.
- `read_json`: reads invoice_org and the row JSON.
- `save_meta`: writes metadata.json.
- `save_invoice`: writes invoice.json. The indent is 4 spaces, and non-ASCII characters are written as they are.

Custom nodes:

- `require_metadata_def`: checks that metadata-def.json exists.
- `invoice_mappings`: turns the CSV rows into `InvoiceMapping(section, field, column)`.
- `is_row_tile`: checks whether the input name ends with `_meta.json`.
- `row_metadata`: turns the row JSON into `Metadata(custom, variable)`.
- `consume_row_input`: deletes the input and the nonshared_raw copy that the Runner made.
- `workbook_name`: returns the workbook name.
- `row_invoice`: assembles the invoice of a row tile.
- `workbook_invoice`: sets `dataName = "${filename}"`.

The preprocessing (`prepare.py`) is kept as plain functions, not `@node`. It runs outside the Runner, before `run()`.

ProcessingTemplate was not used, for two reasons.

- The core of the processing is the preprocessing, which is outside the flow.
- Inside a tile, the processing is a short procedure with two branches, so fitting it into a fixed frame gains little.

Error codes:

- v1 used no decorator. It wrapped the tile processing in `try/except Exception` and turned it into `StructuredError` (default ErrorCode 1). In v2 this was replaced with `@flow(id=..., error_code=1)`.
- `error_message` is not set. Without it, the cause's text goes into job.failed as is.
- A preprocessing failure happens before `run()`. So, as in v1, it raises `StructuredError(msg, 1)` and stops with exit code 1. job.failed is not written.

## Replacement map

| v1 | v2 | Notes |
|---|---|---|
| `ExcelDivider(...).divide()` at the top of `main.py` | Call `prepare_inputs(Path("data"))` in `main.py`, then `workflows.run(...)` | At the time of the record, there was no preprocessing hook that ran before mode detection ([#573](https://github.com/nims-mdpf/rdetoolkit/issues/573)). Now [`@flow(prepare=...)`](/rdetoolkit/en/concepts/node-and-flow#declare-input-preprocessing) declares it |
| `pd.read_excel(first_file, sheet_name=..., usecols=range(usecols), skiprows=...)` | `rdetoolkit.nodes.read_excel(workbook, sheet_name=..., usecols=list(range(usecols)), skiprows=...)` | Pass `usecols` as `str` / `list[int]` / `list[str]` |
| `workflows.run(custom_dataset_function=dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | Exit codes are success 0 / failure 1 / partial failure 2 |
| `srcpaths.tasksupport`, `resource_paths.rawfiles[0]` | `paths.tasksupport`, `paths.rawfiles[0]` (`InputPaths`) | |
| Read `resource_paths.invoice_org` with `json.load` | `read_json(paths.invoice_org)` | In MultiDataTile this is `data/temp/invoice_org.json` |
| `pd.read_csv(srcpaths.tasksupport / "invoicemeta.csv")` | `read_csv_with_header(paths.tasksupport / INVOICE_MAP_NAME)` | |
| Move the row JSON to `meta/metadata.json` with `shutil.move` | `save_meta(row_metadata(row), out)` and `consume_row_input(rawfile, out)` | The move was split into "write" and "delete" |
| `shutil.copy(empty_metadata.json, meta/metadata.json)` | `save_meta(Metadata(), out)` | Same content. For the indent, see "Pitfalls" |
| `json.dump(invoice_obj, f, indent=4, ensure_ascii=False)` | `save_invoice(content, out)` | Same format |
| `try/except Exception` → `StructuredError(msg)` | `@flow(error_code=1)` | |

Imports used in the excerpts (`nodes` is the module of custom nodes written for the rewrite):

```python
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from rdetoolkit import flow, node, workflows
from rdetoolkit.nodes import read_csv_with_header, read_json, save_invoice, save_meta
from rdetoolkit.types import InputPaths, Metadata, OutputContext

from elnrow_v2 import nodes
```

Where the preprocessing goes (v1 → v2):

```python
# v1 main.py
divider = ExcelDivider(file_path=Path("data/inputdata"), output_dir=Path("data"))

divider.divide()
rdetoolkit.workflows.run(custom_dataset_function=datasets_process.dataset)
```

```python
# v2 main.py
if __name__ == "__main__":
    # Must run before the Runner resolves the tiles: the recorded v2 had no pre-discovery hook (#573).
    prepare_inputs(Path("data"))
    workflows.run(flow=pipeline, exit_on_failure=True)
```

Metadata of a row tile (v1 → v2):

```python
# v1 eln/meta_handler.py
if str(rawfile).endswith("_meta.json"):
    shutil.move(
        str(resource_paths.rawfiles[0]), str(resource_paths.meta) + "/metadata.json",
    )
    os.remove(resource_paths.nonshared_raw / rawfile.name)
else:
    shutil.copy(empty_meta_path, str(resource_paths.meta) + "/metadata.json")
```

```python
# v2 elnrow_v2/nodes.py
@node(id="elnrow_v2.row_metadata")
def row_metadata(row: Mapping[str, Any]) -> Metadata:
    """metadata.json of a row tile = the split row as is (v1 moved the file; no metadata-def, no units)."""
    return Metadata(
        custom={key: cell["value"] for key, cell in row["constant"].items()},
        variable=[dict(cells) for cells in row["variable"]],
    )


@node(id="elnrow_v2.consume_row_input")
def consume_row_input(rawfile: Path, out: OutputContext) -> None:
    ...
    Path(rawfile).unlink()
    out.path_for("nonshared_raw", Path(rawfile).name).unlink()
```

The tile processing (v2):

```python
@flow(id="elnrow_v2.pipeline", error_code=1)
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    nodes.require_metadata_def(paths.tasksupport)
    mappings = nodes.invoice_mappings(read_csv_with_header(paths.tasksupport / INVOICE_MAP_NAME))
    rawfile = paths.rawfiles[0]
    invoice_org = read_json(paths.invoice_org)
    if nodes.is_row_tile(rawfile):
        row = read_json(rawfile)
        save_meta(nodes.row_metadata(row), out)
        nodes.consume_row_input(rawfile, out)
        save_invoice(nodes.row_invoice(invoice_org, mappings, row, nodes.workbook_name(paths.inputdata)), out)
    else:
        save_meta(Metadata(), out)  # v1 copied empty_metadata.json ({"constant": {}, "variable": []})
        save_invoice(nodes.workbook_invoice(invoice_org), out)
```

v1 modified the loaded invoice dictionary in place. In v2 these became pure nodes (`row_invoice`, `workbook_invoice`) that copy the dictionary with `copy.deepcopy` before modifying it. This lets each node be tested on its own, and the original invoice_org is not modified.

## Rewrite steps

1. Inventory: built the inventory table and listed the factors that determine the output.
   - The preprocessing adds files to `inputdata/`.
   - The number of tiles is "1 workbook + the number of data rows".
   - In row tiles, the input is consumed.
   - Ran v1 once and confirmed that only the workbook is left in `inputdata/` and that `divided/*/nonshared_raw/` is empty.
2. Package creation: left v1's `eln/` untouched and created a new package.
   - `prepare.py`: the preprocessing.
   - `nodes.py`: the custom nodes.
   - `pipeline.py`: the flow.
3. Porting the preprocessing: dropped the `ExcelDivider` class in favor of plain functions (`find_workbook`, `convert_dates`, `row_documents`, `prepare_inputs`). Only the Excel reading was replaced with the built-in `read_excel`. The following were kept the same as v1.
   - The list of date formats.
   - Turning empty cells into `""`.
   - `indent=2`.
   - How row numbers are counted (starting from `skiprows + 2`).
4. Nodes: split the tile processing into nodes for classification, conversion, and saving. The invoice mapping table is represented by the data class `InvoiceMapping`.
5. main.py: calls `prepare_inputs`, then `workflows.run(flow=pipeline, exit_on_failure=True)`.
6. Tests: wrote unit tests with `rdetoolkit.testing.make_output_context`, and a test that goes from the preprocessing through the real MultiDataTile Runner (13 tests in total). The end-to-end test checks the following.
   - Only the workbook is left in `inputdata/`.
   - `divided/` has two entries, `0001` and `0002`.
   - nonshared_raw is empty.
   - The root invoice's `dataName` is replaced with the workbook name.
7. Comparison: compared against the v1 (1.7.1) run. The targets were the file set, invoice, metadata, invoicemeta.csv, the exit code, and job.failed.
8. Resolving differences: in the first comparison, the row JSON files remained in `inputdata/` and `nonshared_raw/`, so the file sets differed. Adding `consume_row_input` fixed this.

## Pitfalls

- Processing that reworks the input before mode detection:
  - The Runner in the recorded version had no hook that ran before mode detection ([#573](https://github.com/nims-mdpf/rdetoolkit/issues/573)). If the preprocessing is written inside `@flow`, the row JSON files are not counted as tiles.
  - So it was called in `main.py` before `run()`.
  - In this case, a preprocessing failure happens outside the Runner, so job.failed is not written and only exit code 1 remains. This is the same behavior as v1.
  - After the record, `prepare=` was added to the flow decorator (#573). The Runner calls it once, after it reads the config and before it decides the mode, so the mode is decided on the prepared input even when you run with `rdetoolkit run`. Unlike the approach above, a prepare failure is written to job.failed. Comparisons with the preprocessing moved to `prepare=` were not rerun. For usage, see the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping).
- "Moving" the input:
  - v1 moved the row JSON into `meta/` and also deleted the `nonshared_raw/` copy that the Runner had made. This behavior shows up in the output file set.
  - In the recorded version, `OutputContext` was for writing output. There was no public API to delete the input or the Runner's copies.
  - The location was obtained with `out.path_for("nonshared_raw", name)` and deleted with `Path.unlink()`.
  - After the record, a built-in node `remove_raw_copy(out, config, filename)` that deletes the Runner's copy was added ([#623](https://github.com/nims-mdpf/rdetoolkit/issues/623)). It deletes only the kinds enabled by `save_raw` / `save_nonshared_raw`, and the call is kept in the call log. Comparisons with it swapped in were not rerun. There is no API to delete files on the `inputdata/` side of the input.
- When not to use `build_meta`:
  - v1 used the row JSON as metadata.json as is. It did no type conversion, reordering, or unit assignment through metadata-def.json.
  - With `build_meta`, columns not in the definition are dropped and units are added, so the result changes.
  - To keep the original behavior, `Metadata(custom=..., variable=...)` is built directly and passed to `save_meta`.
- `usecols` of `read_excel`: v1 passed `range(n)`. With the built-in `read_excel`, use `list(range(n))`.
- Indentation:
  - The `empty_metadata.json` that v1 copied for the workbook tile uses 4 spaces. The row JSON that v1 moved for row tiles uses 2 spaces.
  - In the recorded version, `save_meta` was fixed at 2 spaces. So row tiles matched byte for byte, and the root metadata.json matched only as JSON.
  - The current `save_meta` writes 4 spaces by default and accepts `indent=` ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). Reading the code, with the flow above unchanged, the root would match and row tiles would differ only in indentation. To make both byte-identical, write row tiles with `save_meta(..., indent=2)`. This combination has not been compared again.
- `@flow(error_code=...)` and an inner `StructuredError`: a `StructuredError` raised in the body keeps its own code and message even when `@flow(error_code=)` is set (fixed after the record in [#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)). `error_code` applies to other exceptions. In this template all inner codes are 1, so the result is the same in both versions.
- Reproducing the original template's behavior:
  - The workbook is the first match in `glob` order, with no sorting. Any other `.xlsx` becomes an independent tile with empty metadata.
  - If the mapping table points to a repeated item or a column that does not exist, the result is KeyError (ErrorCode 1).
  - `custom.eln_filename` gets the workbook name found by searching the input directory again for each tile.

## Verification

Comparison environment: rdetoolkit 1.7.1 for v1, and a 2.0.0rc1-series pre-release for v2. Both used the same Python environment, with pandas 3.1.1 / openpyxl 3.1.5. The template pins pandas 2.2.3 / numpy 1.26.4, but both entry points were compared on the same versions.

Comparison criteria:

- The output file set (including the layout of `inputdata/`, `nonshared_raw/`, and `divided/`)
- invoice.json (root and each tile)
- constant / variable in metadata.json
- `tasksupport/invoicemeta.csv`
- The exit code
- Whether job.failed exists, and its ErrorCode

All inputs were the template's samples. There is only one set of success-case samples, so no second success case was tried.

| Case | Input | Result |
|---|---|---|
| Success (sample) | `ELNtest_variable_sample.xlsx` (2 data rows, repeated items `item` / `val1` / `val2`) + `invoice.json` + the bundled tasksupport | Match. 3 tiles (root + `divided/0001`, `0002`). The file sets are the same (`inputdata/` has only the workbook, `nonshared_raw/` is empty). Each tile's metadata.json and invoice.json, invoicemeta.csv, and the root invoice.json match byte for byte. The root metadata.json matches as JSON |
| Failure (broken workbook) | A text file named `.xlsx` | Match. `StructuredError` in the preprocessing, exit code 1, no job.failed (same in v1) |

Accepted difference: the indent of the root metadata.json (4 in v1, 2 in the recorded v2). The content is the same, `{"constant": {}, "variable": []}`. For what changes in the current version, see the indentation item in "Pitfalls".

Not verified:

- Failures inside the tile processing (such as a KeyError from the mapping table) were not tried with real input. In v2, `@flow(error_code=1)` is expected to write a job.failed with ErrorCode 1, but no case compared this.
- Input with more than one workbook was not tried.

## Applying this to other templates

- Put the preprocessing before `run()`. Processing that builds the input before the Runner detects the mode (splitting, extracting, generating) is called in `main.py` before `run()`. Failures in that processing get no job.failed. Check first whether v1 behaved the same way.
- Compare changes to the input directories too. If v1 moves or deletes input, the output file set changes. When comparing, look not only at the output but also at the contents of `inputdata/` and `nonshared_raw/`.
- Let v1's approach decide whether to use `build_meta`. If v1 wrote metadata.json without going through metadata-def.json, do not use `build_meta`. Build `Metadata(...)` directly instead. This keeps the units, types, and order as they were in v1.
- Separate plain functions from `@node`. Make processing that runs outside the Runner, such as preprocessing, a plain function. Make processing inside a tile a `@node` that takes values and returns values. Both become easier to test on their own.
- Check built-in node arguments against v1.
  - When replacing a `pandas` call with a built-in node, check the argument types. For example, pass a list, not a `range`, to `usecols`.
  - The JSON indent that v1 wrote can differ from file to file. Set `indent=` of `save_meta` to match each file.
- Check inner error codes. A `StructuredError` keeps its own code even with `@flow(error_code=)`, so compare failure cases to see whether v1 handled them the same way.
