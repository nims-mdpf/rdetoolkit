---
title: What are data registration modes
slug: usage/mode/mode
sidebar:
  label: Overview
---

Data registration modes (modes) decide how many data tiles the files you put in `inputdata/` are split into when they are registered in RDE. This page explains the differences between the five modes, how to choose one, how to specify the mode, and how to check the mode and tiles before you run. [How registration modes work](/rdetoolkit/en/concepts/registration-modes) explains the reasoning behind the rules that decide the mode.

A data tile (tile) is one item of data registered in RDE. The Runner calls the `@flow` function once per tile. You write the `@flow` function the same way in every mode. The Runner decides the mode and splits the input into tiles.

## The five modes

| Mode | When to use it | How to enable it | Number of tiles |
| --- | --- | --- | --- |
| Invoice (`invoice`) | Register one item at a time from the invoice (the registration screen on the web) | Default. No setting needed | 1 |
| ExcelInvoice (`excelinvoice`) | Register many items with different samples or conditions at once with an Excel invoice | Put a `*_excel_invoice.xlsx` in `inputdata/` | Number of data rows in the Excel file |
| SmartTable (`smarttable`) | Create an invoice from each row of a table (Excel / CSV / TSV) and register many items at once | Put a `smarttable_*.xlsx` / `.csv` / `.tsv` in `inputdata/` | Number of data rows in the table |
| MultiDataTile (`multidatatile`) | Register many files one by one with the same invoice content | `system.extended_mode: multidatatile` (`MultiDataTile` in the v1-style settings) | Number of files in `inputdata/` |
| RDEFormat (`rdeformat`) | Register data that is already in the RDE registration format, packed in a zip, as is | `system.extended_mode: rdeformat` | Number of 4-digit numbered folders in the zip (1 if there are none) |

The names in parentheses are the canonical names that you write in the v2-style settings file. The former name of SmartTable mode is SmartTableInvoice, which this manual also uses in page names.

## Which mode to choose

If you are new, start with Invoice mode. It needs no settings, and you can try it with a single data item. The way you write the `@flow` function is the same in the other modes, so if you switch to another mode later, you can keep the processing code as is.

To register many data items at once, choose by the nature of the data.

- If the sample information, data owner, or experimental conditions differ for each data item and you want to adjust each item in detail, choose ExcelInvoice mode.
- If only some invoice fields change for each data item, or if you want to register several files in one tile, choose SmartTable mode.
- If you measured the same sample with several methods or conditions and want to register the data with the same invoice content, choose MultiDataTile mode.

If your data is already in the RDE registration format and you want to register it as is, use RDEFormat mode. It suits integration with another system and creating sample datasets (mocks) from prepared data.

:::caution[In Invoice mode, several files become one tile]
In Invoice mode, if you put several files in `inputdata/`, they all go into the same single tile. A zip is not extracted either. It is treated as one input file as is. To register each file as one item, specify `multidatatile`.
:::

## How the mode is decided

With the flow entry point (`rdetoolkit run REF`, `run(flow=...)`), the Runner looks at both the files directly under `inputdata/` and `system.extended_mode`, and decides the mode as follows.

| Situation | Result |
| --- | --- |
| `extended_mode` is not set, or is `null` | Chosen automatically. If there is exactly one SmartTable table or ExcelInvoice Excel file, that mode. Otherwise Invoice |
| `extended_mode` is set and does not conflict with the input files | The mode you wrote |
| `extended_mode` is set, but the input contains a special file of another mode (for example, you wrote `invoice` and there is a `smarttable_*.csv`) | Error 1005 (`ModeInputConflict`). The mode is not replaced |
| There are two or more SmartTable tables or ExcelInvoice Excel files | Error 1007 (`AmbiguousModeInput`) |
| You wrote `smarttable` / `excelinvoice` and the matching file is missing, or you wrote `rdeformat` and there is no zip | Error 1008 (`ModeInputMissing`) |

Special files are identified as follows.

- A `.xlsx` / `.csv` / `.tsv` whose name starts with `smarttable_` is a SmartTable table.
- A `.xlsx` / `.xls` whose name without the extension ends with `_excel_invoice` is an ExcelInvoice Excel file.

Writing `extended_mode: invoice` means "do not choose automatically; register in Invoice mode". If a SmartTable table is mixed in, you get 1005. To let the files decide the mode automatically, do not write `extended_mode`.

If one template has to accept more than one mode, for example SmartTable when there is a SmartTable table and MultiDataTile otherwise, declare the accepted modes in `registration` instead of `extended_mode`. The declaration applies to the v1 callback entry point as well.

```yaml title="rdeconfig.yaml"
registration:
  selection: auto
  supported_modes: [multidatatile, smarttable]
  fallback_mode: multidatatile
```

A special file of a mode that is not declared (in this example, an ExcelInvoice Excel file) fails with 1009 (`UnsupportedModeInput`). For the combinations you can declare, see [Registration modes](/rdetoolkit/en/concepts/registration-modes#multi-mode-templates).

The v1 callback entry point uses different rules. See [the section below](#how-the-mode-is-decided-with-the-v1-callback-entry-point).

## Values for extended_mode

The values you can write depend on the style of the settings file. Values are case-sensitive.

| Settings file | Values you can write | Any other value |
| --- | --- | --- |
| `rdeconfig.yaml` at the project root, `[tool.rdetoolkit]` in `pyproject.toml` (v2 style) | The canonical names `invoice`, `excelinvoice`, `multidatatile`, `smarttable`, `rdeformat`. The former names `Invoice`, `ExcelInvoice`, `MultiDataTile`, `SmartTableInvoice`, `RDEFormat` also work if they match exactly | Settings error 1002 |
| `data/tasksupport/rdeconfig.yaml` (v1 style) | Only `MultiDataTile` and `rdeformat` | Settings error 1002 with the flow entry point, error 999 with the v1 callback entry point |

In the v2 style, if you misspell a value, such as `Multidatatile`, the run stops with the following error.

```text title="data/job.failed"
ErrorCode=1002
ErrorMessage=Invalid system.extended_mode. Valid names: invoice, excelinvoice, multidatatile, smarttable, rdeformat. Legacy aliases: Invoice, MultiDataTile, SmartTableInvoice, ExcelInvoice, RDEFormat.
```

With the flow entry point, the former name `RDEFormat` means the same as `rdeformat`. To use RDEFormat mode with the v1 callback entry point, write the lowercase `rdeformat`. The two spellings also produce different settings digests (the value that `repro` uses to check that settings are identical).

For where to put the settings file and how to write it, see [Configuration file](/rdetoolkit/en/user-guide/config).

## Check the mode and tiles before you run

`rdetoolkit run REF --validate-only --explain` shows the mode decision and how the input is split into tiles, without writing files or calling the flow. Before you register, you can check that you get the mode you expect and that the files go into the tiles you expect.

```bash
rdetoolkit run modules.processing:pipeline --validate-only --explain
```

When the SmartTable table has three data rows, the output looks like this (excerpt).

```text
Mode: smarttable
Reasons: unique_file_evidence
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 3 (table_registration_order)
  0: in.zip!/c.txt
  1: in.zip!/a.txt
  2: in.zip!/b.txt
```

`Reasons` is why the mode was chosen. It is one of `default_invoice` (no special file, so Invoice), `unique_file_evidence` (exactly one special file was found), or `explicit_mode` (as specified by `extended_mode`). If the mode cannot be decided, the output shows the error code, as in `Validation failed [1005]: ...`, and the command exits with code 1. Add `--format json` to also get, as JSON, each tile's input files (`input_names`), the source row for ExcelInvoice and SmartTable (`source_row`), the output location, and the post-processing stages.

## Modes as seen from the flow

You can write a `@flow` function without thinking about the mode. The Runner calls the `@flow` function once per tile. It passes that tile's input files in `InputPaths.rawfiles` and that tile's output location in `OutputContext`. To know which tile you are on or which mode is running, declare an argument of type `IterationInfo`.

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.types import InputPaths, IterationInfo, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, info: IterationInfo) -> None:
    print(f"{info.mode}: tile {info.index + 1} / {info.total}")
    for src in paths.rawfiles:
        out.write_bytes("struct", f"{src.stem}.txt", src.read_bytes())


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

`IterationInfo.mode` holds the canonical name (`invoice`, `excelinvoice`, `multidatatile`, `smarttable`, `rdeformat`). After the run, check `RunReport.mode` to see the mode that was actually used.

`IterationInfo.index` starts at 0. The output location follows these rules.

- The first tile (`index` is 0) writes to `structured/`, `meta/`, `raw/`, and so on directly under `data/`.
- The second and later tiles (`index` is 1 or more) write under `data/divided/0001/`, `data/divided/0002/`, and so on.

`out.struct`, `out.meta`, and the other `OutputContext` attributes point to the tile directory that the Runner chose with these rules. You do not need to build paths inside the `@flow` function.

## How each mode splits tiles

| Mode | Content of one tile | Tile order |
| --- | --- | --- |
| Invoice | All files in `inputdata/` (a zip is not extracted) | One tile only |
| ExcelInvoice | The files for one Excel row (extracted from the zip) | Order of the Excel rows |
| SmartTable | The files named in one table row's `inputdataN` columns | The last row is tile 0. The earlier rows become tile 1 and later, in table order |
| MultiDataTile | One file in `inputdata/` | By default, string order of the paths (you can change it with `multidata_tile.order`) |
| RDEFormat | One 4-digit numbered folder in the zip | Ascending number |

Each mode's page covers the details.

## How the mode is decided with the v1 callback entry point

When you run a v1-style callback with `workflows.run(custom_dataset_function=...)` or `rdetoolkit run --legacy`, the mode is decided with the same priority order as in v1.

1. If `inputdata/` has a SmartTable table, SmartTable
2. If it has an ExcelInvoice Excel file, ExcelInvoice
3. If `system.extended_mode` in `data/tasksupport/rdeconfig.yaml` is `MultiDataTile`, MultiDataTile. If it is `rdeformat`, RDEFormat
4. If none of these apply, Invoice

```mermaid
flowchart TD
    A[Check inputdata] --> B{smarttable_* exists}
    B -->|Yes| ST[SmartTable]
    B -->|No| C{*_excel_invoice.xlsx exists}
    C -->|Yes| EX[ExcelInvoice]
    C -->|No| D{system.extended_mode}
    D -->|MultiDataTile| MD[MultiDataTile]
    D -->|rdeformat| RF[RDEFormat]
    D -->|Not set| IV[Invoice]
```

Detection by file takes priority over the setting. If you set `extended_mode` explicitly but the Runner finds a SmartTable table or an ExcelInvoice Excel file and replaces the mode, the Runner writes the warning `W1001 ModeOverriddenByFileDetection` to standard error and to the event log, and continues. If you do not write `extended_mode`, or if it is `null`, W1001 is not emitted.

```text
ModeOverriddenByFileDetection: Configured mode was overridden by input file detection: smarttable
```

With the flow entry point, the same input causes error 1005. When you rewrite v1 processing as a flow, check that the settings and the input files do not conflict.

The tile split, the output directory layout, and the order of post-processing are the same for both entry points. The callback receives `(srcpaths, resource_paths)` as before, and the tile's input is in `resource_paths.rawfiles`. The default handling of a failure in a middle tile differs between the entry points. For details, see [MultiDataTile mode](/rdetoolkit/en/usage/mode/mode_multidatatile#when-some-files-fail) and [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling).

## Next steps

- [Invoice mode](/rdetoolkit/en/usage/mode/mode_invoice)
- [ExcelInvoice mode](/rdetoolkit/en/usage/mode/mode_excelinvoice)
- [SmartTable mode](/rdetoolkit/en/usage/mode/mode_smarttableinvoice)
- [MultiDataTile mode](/rdetoolkit/en/usage/mode/mode_multidatatile)
- [RDEFormat mode](/rdetoolkit/en/usage/mode/mode_rdeformat)
- Learn the background of the rules in [How registration modes work](/rdetoolkit/en/concepts/registration-modes)
- [The Runner and the execution flow](/rdetoolkit/en/concepts/runner)
