---
title: How registration modes work
slug: concepts/registration-modes
sidebar:
  label: How registration modes work
search:
  keywords: ["extended_mode", "ExcelInvoice", "SmartTable", "MultiDataTile", "RDEFormat", "--explain"]
---

A data registration mode (mode below) is the rule that decides how many flow calls the input in `inputdata/` is split into. This page explains why modes exist, how the 5 modes split tiles, and how a mode is selected for a v2 flow. For how to use each mode, see [Data registration modes](/rdetoolkit/en/usage/mode/mode).

## Why modes exist

The input of one data registration to RDE takes many shapes. Sometimes you register the full set of input files of one measurement as one data entry. Sometimes you register several measurement files as separate data entries, one file each. Sometimes you list the invoice content for each sample in a table in Excel or CSV and register each row.

A flow is designed so that you can write it as "the processing for one data entry" without thinking about these differences. Splitting the input into one data entry each is the Runner's job, and the mode decides how to split it. Each split entry is called a data tile (tile below), and the Runner calls the flow once for each tile.

## The 5 modes and tiles

| Mode | Value in the configuration | Input marker | What becomes one tile | Number of tiles |
|---|---|---|---|---|
| Invoice | `invoice` | None (the default) | All files in `inputdata/`. ZIP files are not extracted | 1 |
| ExcelInvoice | `excelinvoice` | An `.xls` or `.xlsx` file whose name ends with `_excel_invoice` | One data row of the Excel invoice | Number of data rows |
| MultiDataTile | `multidatatile` | None (selected in the configuration) | One input file | Number of files. 1 if empty |
| SmartTable | `smarttable` | A `.csv`, `.tsv`, or `.xlsx` file whose name starts with `smarttable_` | The files that one data row of the table references | Number of data rows |
| RDEFormat | `rdeformat` | None (selected in the configuration). One ZIP file is required | One folder with a 4-digit number in the ZIP file | Number of folders |

The v1 spellings `invoice`, `MultiDataTile`, `SmartTableInvoice`, `ExcelInvoice`, and `RDEFormat` are also accepted if the spelling and case match exactly. Any other value is [E1002](/rdetoolkit/en/reference/error-catalog#e1002) when the configuration is loaded.

The detailed rules for each mode are as follows:

- In Invoice mode, the input is one tile no matter how many input files there are. To make each file one tile, set `multidatatile` explicitly.
- In MultiDataTile mode, tiles are created in file name order by default (the setting `multidata_tile.order: name`).
- In SmartTable mode, the last data row of the table becomes tile 0, and the rows before it become tiles 1, 2, ... in table order. If you set `smarttable.save_table_file: true`, one more tile is added that saves the original table file. The flow is not called for this tile.
- In ExcelInvoice mode, an Excel invoice with no data rows is [E4004](/rdetoolkit/en/reference/error-catalog#e4004) (`EmptyExcelInvoice`) at the flow entry point and 999 at the v1 entry point. [The Runner and the execution flow](/rdetoolkit/en/concepts/runner#every-entry-point-goes-through-the-same-runner) explains what "the flow entry point" and "the v1 entry point" mean.
- In SmartTable, ExcelInvoice, and RDEFormat modes, two or more ZIP files, or a dangerous path or a duplicate name inside a ZIP file, is [E1007](/rdetoolkit/en/reference/error-catalog#e1007).

The output of tile 0 is written directly under `data/`, and the output of tile 1 and later is written under `divided/`, as in `data/divided/0001/`. The flow does not need to know which tile it is processing. Write the reserved type `IterationInfo` as an argument only when you need it.

## How a mode is selected for a v2 flow

`workflows.run(flow=...)` and `rdetoolkit run <module>:<function>` decide a single mode by the following rules. A value set explicitly in the configuration takes priority, and when it does not match the input files, the Runner does not silently override it. It raises an error.

1. Look for a SmartTable table and an ExcelInvoice invoice directly under `inputdata/`. These two kinds are called "special input files".
2. If there are two or more special input files, stop with E1007 (`AmbiguousModeInput`).
3. If `system.extended_mode` is set explicitly, use that mode. However, if the explicit mode does not match the special input files, the error is [E1005](/rdetoolkit/en/reference/error-catalog#e1005) (`ModeInputConflict`), and if you set `smarttable` or `excelinvoice` explicitly but the matching file is missing, the error is [E1008](/rdetoolkit/en/reference/error-catalog#e1008) (`ModeInputMissing`).
4. If it is not set explicitly, use the mode of the special input file if there is one, and `invoice` if there is none.

| Setting `system.extended_mode` | Contents of `inputdata/` | Result |
|---|---|---|
| Not written, or `null` | Ordinary files only | `invoice` |
| Not written, or `null` | `smarttable_x.csv` and a ZIP file | `smarttable` |
| `multidatatile` | Two ordinary files | `multidatatile` (2 tiles) |
| `invoice` | `smarttable_x.csv` | E1005 |
| `MultiDataTile` (`data/tasksupport/rdeconfig.yaml`) | `smarttable_x.csv` | E1005 |
| Not written | `smarttable_x.csv` and `s_excel_invoice.xlsx` | E1007 |
| `smarttable` | Ordinary files only | E1008 |
| `rdeformat` | No ZIP file | E1008 |
| `Smarttable` | Anything | E1002 (misspelling) |

The E1005 message shows which setting and which file did not match.

```text
Validation failed [1005]: Configured registration mode conflicts with input evidence: system.extended_mode=invoice conflicts with smarttable_x.csv (smarttable) Remediation: Remove the conflicting special input or explicitly request its matching mode. Omit extended_mode for automatic selection.
```

### Not writing it is different from writing `invoice`

If you do not write `extended_mode` (writing `null` in YAML is the same), the mode is selected automatically from the input files. On the other hand, `extended_mode: invoice` means "do not select automatically; use Invoice", so a SmartTable table in the input gives E1005. If you want the mode selected automatically to match the input, do not write `extended_mode`.

This difference also carries over to `config_digest` in the RunReport and to `rdetoolkit repro`. Even if the settings give the same result, not writing the value and writing `invoice` are treated as different configurations.

### The values you can write depend on the configuration file format

You can write all 5 values in v2-style configuration (`rdeconfig.yaml` at the project root, `[tool.rdetoolkit]` in `pyproject.toml`, the file passed to `rdetoolkit run --config`, and `workflows.run(config=...)`). In the v1-style `data/tasksupport/rdeconfig.yaml`, you can write only `MultiDataTile` and `rdeformat`, the same as v1, and any other value fails when the configuration is loaded.

## Templates that accept more than one mode [#multi-mode-templates]

Sometimes one template has to accept both SmartTable uploads and per-file uploads (MultiDataTile). In that case, declare the modes it accepts in a `registration` section instead of `system.extended_mode`. You do not change `main.py` or the configuration between runs.

```yaml title="rdeconfig.yaml"
registration:
  selection: auto
  supported_modes: [multidatatile, smarttable]
  fallback_mode: multidatatile
```

With `selection: auto`, if there is one special input file and its mode is in `supported_modes`, that mode is used. If there is no special input file, `fallback_mode` is used. In the example above, an upload with a SmartTable table registers one tile per table row, and any other upload registers one tile per file.

`selection: fixed` with `mode: <name>` requests exactly one mode. The conflicts with the input are checked by the same rules as an explicit `system.extended_mode`.

`registration` follows these rules:

- Only the canonical mode names (`invoice`, `multidatatile`, `smarttable`, `excelinvoice`, `rdeformat`) are accepted.
- You can write it in `rdeconfig.yaml` at the project root or in `data/tasksupport/rdeconfig.yaml`. A `registration:` section without `selection` still goes into `custom` as template settings, as before.
- When `registration` is declared, both the flow entry point and the v1 callback entry point select the mode by these rules. When it is not declared, neither entry point changes.
- With `registration`, a callback sees `config.system.extended_mode` as unset (`None`). If your code branches on the mode, decide from the registration inputs instead.

These declarations fail with E1002 when the configuration is loaded:

- Writing both `registration` and `system.extended_mode`, because neither may override the other. When you set one of them in a `rdetoolkit run --config` override, set the other to `null` in the same override (for example `{registration: null, system: {extended_mode: multidatatile}}`). An overriding `registration` replaces the project's `registration` whole.
- With `selection: auto`, a `supported_modes` that is empty or lists a mode twice, or a `fallback_mode` that is missing or not in `supported_modes`.
- `smarttable` or `excelinvoice` as the `fallback_mode`, because both need their own input file.
- A mode in `supported_modes` that no input file selects and that is not the `fallback_mode`. Only SmartTable and ExcelInvoice are selected by an input file. Invoice, MultiDataTile, and RDEFormat are selected only as the `fallback_mode`, so a ZIP alone never selects RDEFormat.

At run time, two or more special input files fail with E1007. A detected mode that is not in `supported_modes` fails with [E1009](/rdetoolkit/en/reference/error-catalog#e1009) (`UnsupportedModeInput`) before any output is written. After the mode is selected, its inputs are checked as for an explicit mode (E1007, E1008).

The result of each pair of modes with `selection: auto`:

| `supported_modes` | Can be declared | Selected mode | Errors |
| --- | --- | --- | --- |
| `invoice` + `multidatatile` | No (one of them is never selected) | — | E1002 at load |
| `invoice` + `rdeformat` | No (one of them is never selected) | — | E1002 at load |
| `multidatatile` + `rdeformat` | No (one of them is never selected) | — | E1002 at load |
| `excelinvoice` + `smarttable` | No (neither can be the `fallback_mode`) | — | E1002 at load |
| `invoice` + `smarttable` | Yes (`fallback_mode: invoice`) | SmartTable with a table, else Invoice | A workbook gives E1009; a table and a workbook give E1007 |
| `invoice` + `excelinvoice` | Yes (`fallback_mode: invoice`) | ExcelInvoice with a workbook, else Invoice | A table gives E1009; both give E1007 |
| `multidatatile` + `smarttable` | Yes (`fallback_mode: multidatatile`) | SmartTable with a table, else MultiDataTile | A workbook gives E1009; both give E1007 |
| `multidatatile` + `excelinvoice` | Yes (`fallback_mode: multidatatile`) | ExcelInvoice with a workbook, else MultiDataTile | A table gives E1009; both give E1007 |
| `rdeformat` + `smarttable` | Yes (`fallback_mode: rdeformat`) | SmartTable with a table, else RDEFormat (needs one ZIP, otherwise E1008) | A workbook gives E1009; both give E1007 |
| `rdeformat` + `excelinvoice` | Yes (`fallback_mode: rdeformat`) | ExcelInvoice with a workbook, else RDEFormat (needs one ZIP, otherwise E1008) | A table gives E1009; both give E1007 |

Three or more modes follow the same rule: only one mode that no input file selects is allowed, and it is the `fallback_mode`. Two tables or two workbooks fail with E1007 under every setting. One run never uses more than one mode.

You can check the policy in the `Selection:` line of the `--explain` output and in `decision.selection` of the JSON output (see "Check the mode and tiles before a run" below).

## How a mode is selected for a v1 callback

`workflows.run(custom_dataset_function=...)` and `rdetoolkit run --legacy` decide the mode with the same priority order as v1.

| Order | Condition | Mode |
|----|------|--------|
| 1 | `inputdata/` has a SmartTable table | SmartTable |
| 2 | `inputdata/` has an ExcelInvoice invoice | ExcelInvoice |
| 3 | The setting `system.extended_mode` is `rdeformat` | RDEFormat |
| 4 | The setting `system.extended_mode` is `MultiDataTile` (or `multidatatile`) | MultiDataTile |
| 5 | None of the above | Invoice |

Detection by file (1 and 2) takes priority over the configuration. If you set `system.extended_mode` explicitly but file detection selects a different mode, the Runner does not raise an error. It writes the warning W1001 (`ModeOverriddenByFileDetection`) to standard error and the event log, and continues processing.

```text
ModeOverriddenByFileDetection: Configured mode was overridden by input file detection: smarttable
```

If you write `extended_mode: RDEFormat` in v2-style configuration, it is treated as Invoice at the callback entry point and becomes RDEFormat at the flow entry point. When you move a v1 structuring process to a flow, confirm with the method below that the mode does not change.

## Check the mode and tiles before a run

`rdetoolkit run <module>:<function> --validate-only --explain` decides the mode by the rules of the flow entry point and shows the reasons and the input files of each tile. It does not import your module and writes no files.

```bash
rdetoolkit run main:pipeline --validate-only --explain
```

```text title="Output when the SmartTable table has 3 rows (excerpt)"
Mode: smarttable
Reasons: unique_file_evidence
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 3 (table_registration_order)
  0: f3.zip!/c.csv
  1: f3.zip!/a.csv
  2: f3.zip!/b.csv
```

`Reasons` is the reason the mode was selected. `explicit_mode` means a value set explicitly in the configuration, `unique_file_evidence` means there was one special input file, `default_invoice` means there was nothing, so the default, Invoice, was used, and `fallback_mode` means the `fallback_mode` of `registration` was used. `Selection` is the selection policy: `auto` (select from the input) or `fixed` (one mode), where it was decided (`default`, `system.extended_mode`, or `registration`), the accepted modes, and the `fallback_mode`. At the v1 callback entry point it shows `legacy`. With `--format json`, the same content is output as JSON (`decision.selection`).

## What to read next

- [Data registration modes](/rdetoolkit/en/usage/mode/mode)
- [The Runner and the execution flow](/rdetoolkit/en/concepts/runner)
- [How error codes work](/rdetoolkit/en/concepts/error-codes)
