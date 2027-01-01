---
title: Cases where results differ from v1
slug: migration/differences
---

This page lists the cases where v2 produces different results from v1. Use it when the error codes or outputs of a process upgraded from v1 change, to check whether the change is intended. The baseline for comparison is 1.7.1, the latest release of the v1 series.

The page has four parts.

- What changes when you upgrade to v2 while keeping the v1 entry point `run(custom_dataset_function=...)`
- What changes when you move to the flow entry point (`workflows.run(flow=...)`, `rdetoolkit run <module>:<flow>`). How the registration mode is chosen is also covered here
- What changes in graphs (`csv2graph`, `rdetoolkit plot`, `plot_lines`)
- What changes in how you investigate failures and in repro

## Changes even with the v1 entry point

The v2 Runner performs part of the validation of the inputs and the invoice before calling the callback. So the error codes for invalid inputs, and the outputs left behind on failure, can differ from v1.

| Case | v1 (1.7.1) | v2 |
|---|---|---|
| The callback raises `StructuredError(msg, ecode)` | `ecode` and `msg` in `job.failed` | Same |
| The callback raises a plain exception | `ErrorCode=999`, `Unexpected error in <mode> mode: ...` | `ErrorCode=3001`. The message names the callback and the exception type, and includes the user's exception message (for example, `Dataset callback main.dataset failed (BadZipFile): File is not a zip file Remediation: ...`; #783). A failure inside a node called from the callback is reported with that node call's id |
| `invoice.schema.json` itself is invalid, and the callback also fails | The callback's error code (validation runs after the callback) | `ErrorCode=4001` (with the schema validation reason). The callback is not called |
| Required invoice items are filled in by the row or the callback | Validated after the row is applied and the callback runs | For ExcelInvoice and SmartTable, both entry points skip validating the contents of the original invoice and validate the tile after the row is applied. The v1 entry point defers content validation in every mode, so the callback can fill in required items (#647). The file existence check (4003) and the validation of the schema itself (4001) run first |
| The final invoice violates the schema | A different code per mode. In some modes, the callback has already run and its outputs have been generated | `ErrorCode=4001` from the validation of the final artifacts. Artifacts already created remain. This validation runs after the last tile, so in a multi-tile run every callback has already run (1.7.1 stopped at the first tile with an invalid invoice). For the difference at the flow entry point, see "Pre-validation of the original invoice" below |
| Configuration file discovery (`config=None`) | Loaded from `data/tasksupport` | Same. An invalid configuration file gives `ErrorCode=999`, as in v1 |
| Location of `rdesys_<timestamp>.log` | `data/logs` | Same in the standard layout |
| SIGTERM during a run | The process just exits, leaving neither `job.failed` nor any record | `ErrorCode=3004` (`RunInterrupted`) in `job.failed`. The `RunReport` is also written, and the artifacts of completed tiles remain. The exit code of the public entry point is 1 |
| Two runs on the same data root at the same time | Both runs write to the same tile files. One could fail by reading an invoice the other was rewriting (for example, `ErrorCode=4010`, `4003`, `1`), or the published invoice could mix both runs | The run that started later is rejected with `ErrorCode=3008` (`RunRootBusy`) (#737). See "Concurrent runs on the same data root" below |
| All tiles fail with `multidata_tile.ignore_errors: true` | Only MultiDataTile returns JSON with every tile `failed` and exit code 0. Other modes ignore the flag and stop at the first failure | The v1 entry point matches v1 in every mode. At the flow entry point, all tiles failing gives `failed` and writes `job.failed` |
| Reading the original invoice from `invoice_org` in SmartTable | Later tiles could not read the original invoice | Every tile can read the original invoice (#525). See "SmartTable invoice_org" below |

### Excel invoice with no data rows

An Excel invoice that has only a header and no data rows is detected before any tile runs. The v1 entry point keeps v1's generic error (999). The flow entry point returns the input validation error `EmptyExcelInvoice` (4004) with guidance to add data rows. The handling of existing errors for workbooks with no invoice sheet at all is unchanged.

### Tracebacks when the callback fails

In v1, when the callback fails, `errors.handle_exception` prints a traceback to standard error. The format (`compact` / `python` / `duplex`) is determined by `Config.traceback`, then the `TRACE_*` environment variables if that is absent, then the python format if both are absent.

The v1 entry point in v2 also prints tracebacks with the same formatter, the same settings, and the same precedence, and gives no warning for this setting. There are three differences.

- When the callback raises a plain exception, the outermost exception is a `TileExecutionError` with the [E3001](/rdetoolkit/en/reference/error-catalog#e3001) message, not `StructuredError: Unexpected error in <mode> mode: ...`. The user's exception is chained as its cause.
- Even when `run()` itself is called from inside an `except` block, the exception chain is shown as Python recorded it. In this case, 1.7.1 lost the callback's own implicit chain.
- For failures outside the callback too (configuration, invoice validation, output validation, and so on), it prints the traceback of the error that `job.failed` reports, in the same format.

The flow entry point (`run(flow=...)`, `rdetoolkit run <module>:<flow>`) does not print this traceback. Writing `traceback:` in a v2-format `rdeconfig.yaml` placed directly under the project is a configuration error (1002). For how to investigate failures in v2, see "What changes in investigating failures and in repro" below.

### When `rde2util.Meta.assign_vals` receives `None` (#570)

v1 (1.7.1) converts the value `None` as the string `"None"`.

- Items of type `number` / `integer` / `boolean` raise a `StructuredError` (such as `ERROR: failed to cast metaDef value`). If the callback does not catch it, `ErrorCode=1` is written to `job.failed`, and later outputs such as `metadata.json` are not created.
- Items of type `string` are written with the value `"None"`, and units referenced with `$` are written as `"unit": "None"`.

In v2, that key is not assigned. `metadata.json` is written without that key (or without `unit` for a referenced unit), and the callback's other outputs are created as usual. Values other than `None` that cannot be converted still give `ErrorCode=1`.

This is a bug fix in a Tier 1 API, so it applies to the v1 entry point too. The same bug exists in the 1.7 series, but no 1.7.x release with the fix has been published yet. Rolling back to 1.7.1 brings back the old behavior. If the same fix lands in a future 1.7.x, this difference disappears when comparing with that version.

### Concurrent runs on the same data root (#737)

In v2, the run that started first holds the data root until it finishes writing its report.

- The second run is rejected immediately with `ErrorCode=3008` (`RunRootBusy`) and writes nothing to that root. No `job.failed`, run report, or event log is created (except the `rdesys_<timestamp>.log` that the v1 entry point creates itself).
- The exit code of the v1 entry point and of `rdetoolkit run` is 1. `Runner.run` returns a failed `RunReport`.
- Runs on other data roots are not affected.
- The inter-process lock is a file in the system's temporary directory. The OS releases it when the holding process exits. Processes with different temporary directories do not exclude each other.

To run at the same time, use a separate data root for each run, or start the next run after the previous one finishes.

### Writing to the invoice of the whole run (`invoice_org`) (#603)

v2 does not support a callback or flow writing, during processing, to the invoice of the whole run (`paths.invoice_org`). This file is `data/temp/invoice_org.json` in MultiDataTile, ExcelInvoice, and RDEFormat, and `data/logs/invoice_org.json` in SmartTable.

- In v1 (1.7.1), the invoices of later tiles were built from the rewritten file, so values written by an earlier tile carried over to later tiles in tile order.
- In v2, `paths.invoice_org` is a read-only input. The Runner builds each tile's invoice from the invoice at registration time (ExcelInvoice and SmartTable overwrite it with the tile's row). Compute tile-specific values inside that tile's flow and write them to that tile's `invoice.json` with `save_invoice`.
- In v2 MultiDataTile, we confirmed that a value the first tile writes to `invoice_org` appears in the invoices of the second and later tiles, at both the v1 entry point and the flow entry point. However, v2 does not define whether writes to `invoice_org` reach later tiles. Do not rely on this behavior.

### SmartTable invoice_org (#525)

In v1 SmartTable mode, `invoice_org` was `invoice/invoice.json` itself. Tile 0 overwrote this file with the invoice merged with its row, so tiles processed after the overwrite could not read the original invoice.

v2 backs up the original invoice to `logs/invoice_org.json`. Both the flow's `paths.invoice_org` and the callback's `resource_paths.invoice_org` point to this file. Every tile can read the original invoice, and `${invoice:...}` magic variables also refer to the original invoice. SmartTable extracts the uploaded ZIP into `temp/`, so the backup is not placed in `temp/`, to avoid overwriting a ZIP member named `invoice_org.json`.

## Changes when you move to the flow entry point

From here on, the differences apply when you run with `run(flow=...)` or `rdetoolkit run <module>:<flow>`. They do not apply to the v1 entry point.

### Return value and exit code

| Item | v1 entry point | Flow entry point |
|---|---|---|
| Return value | A JSON string listing each tile's status | `RunReport` (`status` is `success` / `partial` / `failed`) |
| Process on failure | `SystemExit(1)` | By default, it only returns the `RunReport`, and the process ends with 0. With `exit_on_failure=True`, 1 on failure and 2 on partial failure |
| Exit code of the `rdetoolkit run` CLI | `run <module_or_file>::<function>` exits `0` on success and `1` on an exception (v2 still accepts this form; see [CLI command renames](/rdetoolkit/en/migration/cli-renames)) | `0` success / `1` failure / `2` partial failure / `3` usage error |

With `exit_on_failure=True`, the process exits after the RunReport, `job.failed`, and the completed artifacts are finalized. You can get the same value from `RunReport.exit_code`. `exit_code` is derived from `status` and is not written to the run report JSON. In a production `main.py`, write the following so that failures are reflected in the process exit code.

{/* test: ga572-main */}
```python title="main.py(末尾)"
if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

### Continuing or stopping when a tile fails

`on_iteration_error` decides, when a tile fails, whether to continue with the remaining tiles (`continue`) or stop there (`fail_fast`). The v1 entry point keeps the v1 rule (immediate stop). At the flow entry point, the default depends on which configuration file was read.

| Configuration source | Default |
|---|---|
| No configuration file, or a dictionary passed to `run(flow=..., config={...})` | `continue` |
| A v2-format `rdeconfig.yaml` directly under the project | `continue` |
| `data/tasksupport/rdeconfig.yaml` (v1 format) | `fail_fast`. `continue` only when `multidata_tile.ignore_errors: true` |

Real structuring processes often have `data/tasksupport/rdeconfig.yaml`, so if you move to the flow entry point as is, you get the same immediate stop as in v1. This is because the Runner converts v1-format configuration to v2 configuration, and that conversion starts from `fail_fast`.

We checked each case with a flow in which only the second of three files fails in a MultiDataTile run.

| Configuration | Tiles run | `status` |
|---|---|---|
| No configuration file (mode given in the `config=` dictionary) | 3 (success, failure, success) | `partial` |
| `data/tasksupport/rdeconfig.yaml` | 2 (success, then stop at failure) | `failed` |
| `data/tasksupport/rdeconfig.yaml` with `multidata_tile.ignore_errors: true` | 3 | `partial` |
| `rdeconfig.yaml` directly under the project (no `execution` setting) | 3 | `partial` |
| `rdeconfig.yaml` directly under the project with `execution.on_iteration_error: fail_fast` | 2 | `failed` |

We recommend that you state explicitly which behavior you need. The `rdeconfig.yaml` directly under the project is in v2 format, and you can write `execution.on_iteration_error` in it. Keys that exist only in v1 (such as `multidata_tile.ignore_errors`) are unknown keys there and cause a configuration error (1002). The only key you can write in the v2-format `multidata_tile` is `order`.

```yaml title="rdeconfig.yaml (project root)"
execution:
  on_iteration_error: fail_fast
```

### Pre-validation of the original invoice

At the flow entry point, invoice, MultiDataTile, and RDEFormat also validate the original invoice before the tiles. So you cannot fill in missing required items inside the flow. If this early validation fails, the flow is not called and no tile artifacts are created (`job.failed`, logs, and the run report remain). At the v1 entry point, the callback can fill in required items (see the table above).

### Undefined SmartTable mapping columns (#782)

The handling changes when the destination of a SmartTable mapping column (`custom/<key>`, `basic/<key>`, `sample/<key>`) is not defined in `invoice.schema.json`.

- v1 (1.7.1) skips empty cells (NaN, or empty after `strip()`) before looking up the schema, so a column whose rows are all empty is ignored. A non-empty `custom/` cell fails with `ErrorCode=1` (`Field 'custom.<key>' is not defined in invoice.schema.json.`) when processing reaches that row, after the earlier rows have been processed. Non-empty `basic/` / `sample/` cells are written into the tile's invoice as they are.
- The v1 entry point in v2 is the same as v1.
- The flow entry point in v2 checks the whole table before processing any row. A column whose rows are all empty is ignored in the same way, but if even one row has a non-empty cell, the run fails with `ErrorCode=4005` (`unknown_custom_field` / `unknown_invoice_field`) and no row is processed. Malformed mapping headers (duplicates, invalid paths, unknown prefixes, no mapping header) and errors in `meta/` definitions fail with 4005 even if the column is empty.

### Converting custom invoice values (#603)

When you replace v1's `castval` / `_assign_invoice_val` with v2's `set_custom_fields`, the results change in the following ways. How to use it is in the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping).

| Input | v1's `castval` / `_assign_invoice_val` | v2's `set_custom_fields` |
|---|---|---|
| A `string` item with a format such as `uri` / `uuid` / `markdown` | Up to v1.7.1, it tries to parse the value as a date and fails (fixed by #622 in v1.7.2 and v2) | Keeps the value as is. Only `date` / `date-time` / `time` are parsed as dates |
| An unparsable date, or a non-string value for a date format | dateutil's `ValueError` / `TypeError` is raised as is | A `StructuredError` (code 1) with the same type mismatch message as v1. The causing exception is chained |
| `None` | `False` for `boolean`; failure for `integer` / `number` | Stored as `None` for every type. The same applies to NaN, `NaT`, and `pd.NA` (including NumPy's NaN / NaT). NumPy scalars are converted to Python values before type conversion |
| An empty string, or a whitespace-only string | Stores `""` for `string` items and fails for other types | Not applied (#619). `keep_empty_strings=True` gives the v1 behavior |
| A key not in the schema | `KeyError` | A `StructuredError` with code 4011 `InvoiceCustomKeyUndefined` (#621) |
| An integral float (`3.0`) for `integer` | Fails | Becomes `3` |
| A `date` / `datetime` object for a date format | Fails with dateutil's `TypeError` | Accepted |

Except that the #622 fix makes `castval` behave the same as `set_custom_fields`, the v1 functions themselves are unchanged.

### How the registration mode is chosen [#mode-selection]

The registration mode is the rule for how the inputs are split into data tiles for registration (invoice, MultiDataTile, SmartTable, ExcelInvoice, RDEFormat). At the flow entry point, `system.extended_mode` is treated as an explicit choice of the registration unit (#609, #705). The ideas behind this are in [How registration modes work](/rdetoolkit/en/concepts/registration-modes).

The mode names are as follows.

- The canonical names are `invoice`, `multidatatile`, `smarttable`, `excelinvoice`, and `rdeformat`.
- The traditional names `Invoice`, `MultiDataTile`, `SmartTableInvoice`, `ExcelInvoice`, and `RDEFormat` also work as aliases if the spelling matches exactly.
- Any other spelling or difference in case is a configuration error (1002) that lists the valid names.

The relationship between the mode and the inputs is as follows.

- Omitting the setting or setting `null` means automatic selection. The mode is decided from the input files. Detecting SmartTable / ExcelInvoice does not emit W1001.
- An explicit `invoice` is a request for Invoice mode. So it is rejected when it conflicts with SmartTable or ExcelInvoice inputs (1005 `ModeInputConflict`). Remove the conflicting files, or state the mode for that format explicitly.
- When the explicit mode and the detected format disagree, the run is also rejected with 1005 instead of overriding the mode. If you state `smarttable` / `excelinvoice` but there is no input in that format, the error is 1008 `ModeInputMissing`.
- Several files in special formats, or an ambiguous special archive, are rejected before registration (1007 `AmbiguousModeInput`).
- Even with several ordinary files, Invoice gives one tile. To register one file per tile, specify `multidatatile`.

The v1 entry point keeps the traditional file detection precedence and W1001 (`ModeOverriddenByFileDetection`). The same conflicting inputs are a configuration error at the flow entry point. Even if the configuration file is in v1 format, the flow selection rules are v2.

#### Templates that accept more than one mode [#multi-mode-registration]

In v1, some templates set `extended_mode: MultiDataTile` and still accepted SmartTable uploads. They relied on the callback's file detection precedence. At the flow entry point, the same setting rejects every SmartTable upload with 1005. Removing the setting makes several ordinary files a single Invoice tile.

For such a template, remove `system.extended_mode` and declare both modes in the `registration` section of `rdeconfig.yaml` or `data/tasksupport/rdeconfig.yaml`.

{/* test: multi-mode-registration */}
```yaml
registration:
  selection: auto
  supported_modes: [multidatatile, smarttable]
  fallback_mode: multidatatile
```

With this setting, a SmartTable upload registers one tile per table row, and any other upload registers one tile per file. `registration` applies to the v1 entry point as well.

- If `main.py` does not read `config.system.extended_mode`, you do not need to change `main.py`. That value is unset (`None`) even when the run uses MultiDataTile. If you need to branch on the mode, decide from the registration inputs.
- A top-level `registration:` section without `selection` still goes into `custom` as template settings, as before.
- An ExcelInvoice workbook that the template does not declare fails with 1009 (`UnsupportedModeInput`), and a SmartTable table together with an ExcelInvoice workbook fails with 1007.
- Writing both `registration` and `system.extended_mode` fails with 1002. The same applies when one of them comes from a `run --config` override, so set the other to `null` in the override (for example `{registration: null, system: {extended_mode: multidatatile}}`). An overriding `registration` replaces the project's setting whole.
- `selection: fixed` with `mode: <name>` means the same as an explicit `system.extended_mode`.
- A ZIP alone never selects RDEFormat. To register a ZIP with RDEFormat, set `rdeformat` as the `fallback_mode`.

`rdetoolkit run --validate-only --explain` reports the policy under `decision.selection`. All combinations of the 5 modes and their conflicts are listed in [Registration modes](/rdetoolkit/en/concepts/registration-modes#multi-mode-templates).

The spelling `RDEFormat` is kept as is when the configuration is loaded and in repro. At the v1 entry point, `RDEFormat` is treated as Invoice and `rdeformat` as RDEFormat, so their config digests (summary values of the configuration) differ. At the flow entry point, `RDEFormat` is normalized to `rdeformat` at the run boundary. If you rerun with the same entry point after repro, the mode and the number of tiles do not change.

Configuration normalization and new repro archives keep whether `invoice` was stated explicitly. The config digest also distinguishes automatic selection from an explicit `invoice`. Whether the mode was explicit cannot be restored when an earlier export already dropped it.

:::warning[Old repro archives]
Past archives in which the mode was omitted or saved as the default, and archives from versions that gave `RDEFormat` and `rdeformat` the same digest, may not match the config digest when imported with the current version, and the import ends with exit code 3. In that case, import the archive with the RDEToolKit version that created it, write the intended mode in the restored `rdeconfig.yaml`, rerun with the current version, and export a new report and archive. Rewriting only the configuration inside the archive does not fix the digests in the manifest and the report.
:::

#### Check the mode and tiles before the run

`rdetoolkit run pkg.mod:pipeline --validate-only --explain --format json` explains the current inputs read-only. It runs neither the user's prepare nor the flow, and writes no artifacts or reports. You can check the tile groups, their order, their destinations, and the stages for each mode. With `--validate-only` alone, it runs prepare and writes a report as before. If prepare changes the inputs, later runs work on the changed inputs.

#### How each mode builds tiles

After system files are excluded, each mode builds the following registration groups. Tile 0 is written directly under the resolved data root, and tiles 1 and later to `divided/0001/`, `divided/0002/`, and so on. These numbers are output tile indexes and can differ from the directory numbers inside an RDEFormat archive.

| Mode | Groups and order | Number of tiles |
| --- | --- | --- |
| `invoice` | Puts all ordinary files and ZIPs into one group. ZIPs are not extracted and are treated as raw inputs. Ordinary files first, then ZIPs, each in file system order | 1, including empty input |
| `multidatatile` | Makes one group per input file. The default `name` uses file name order; `filesystem` uses directory listing order | The number of files. Empty input gives one empty tile |
| `smarttable` | Groups the files that each data row refers to. The last row is tile 0, and the earlier rows follow in table order. With `save_table_file=true`, the original table is tile 1, and the earlier rows start at tile 2 | The number of data rows, plus 1 if the original table is saved |
| `excelinvoice` | Makes one group per data row of the workbook, in workbook order. Without a ZIP, the raw files are empty. A single folder group can be shared by all rows. To specify files, the file names must be unique within the archive | The number of data rows. A workbook with no data rows is rejected |
| `rdeformat` | Groups members by the first four-digit numeric directory in their ZIP path, and puts members that do not match into group 0. Groups are in numeric order, and members within a group in archive order | The number of groups. An empty ZIP gives one empty tile |

A header-only SmartTable has 0 tiles, but with `save_table_file=true`, the original table alone becomes tile 0. The flow is not called for the original table's tile. This SmartTable indexing follows the RDE convention of registering the root tile last.

v2 RDEFormat orders the groups by numeric directory and keeps archive order within each group, and the preview and the run share that order. The v1 entry point keeps the traditional file system order. With MultiDataTile's `filesystem` setting, the explain output states that the order is not deterministic.

The `datatile_id` and `target` in an RDEFormat report are decided by the first input, as before. v2 uses the first in archive order, so the values can differ from the first in file system order at the v1 entry point. Tile indexes and artifact destinations keep the existing contract. In v2, an invalid layout of a special input can become a planning error before the validation of extraction or missing invoices. The v1 entry point keeps the traditional error precedence and partial artifacts.

#### Matching ExcelInvoice rows to folders

When an ExcelInvoice has files in both a parent folder and its child folders, the parent is grouped first, as before, and then the workbook order is applied. Each file stays paired with the invoice of its row.

When rows are matched by the ZIP's folder structure (when there is no `data_file_names/name` column), v2 uses the same positional rule as v1 (#760). Ambiguous identifiers are not treated as errors either.

1. Make one group per folder that contains files, ordered by path components. Parent folders come before child folders.
2. For the first file in each group, take the components of its relative path inside the archive (folder names and the file name). Check the first column of the workbook from the top row, and give the group the number of the first row that exactly matches (case-sensitive) any of those components. If no row matches, give it a number after every row.
3. Sort the groups stably by that number. Groups with the same number keep the order from step 1.
4. Assign the sorted groups to the workbook rows from the top.

Step 4 is a positional assignment; identifiers are used only to reorder the groups. So a row whose identifier matched is not always assigned that folder.

| State of the identifiers | Result |
| --- | --- |
| Each group's path contains exactly one identifier, and it differs per group | Each row is assigned its matching folder. The same holds if you reverse the order of the workbook rows |
| All identifiers differ, but some identifier also appears in another group's path (an ancestor folder name or a file name) | That group gets the number of the highest row among the identifiers in its path. For example, for `parent/root.txt`, `parent/a/a.txt`, and `parent/b/b.txt` with rows in the order `parent`, `b`, `a`, all three groups get row 1's number and stay in folder order, so row 2 (`b`) is assigned `a/a.txt` and row 3 (`a`) is assigned `b/b.txt` |
| No row matches | Rows are assigned in folder order |
| The same identifier appears in several rows | The groups that match that identifier get the same number and are assigned in folder order |
| The parent folder's name is used as the identifier | The child folders' paths also contain the parent's name, so the parent and children get the same number. If a row with a child's name is above it, that child gets that row's number |
| Only some rows do not match | Matched groups come first, unmatched groups after, and they are assigned by position. For example, for folders `a` and `b` with rows in the order `missing`, `a`, row 1 is assigned `a` and row 2 is assigned `b` |

When the number of folders differs from the number of rows (except when one folder is shared by all rows), it is an input validation error (4006), as before.

There is one difference from v1. v1 also matched against the components of the absolute path of the extraction directory, so an identifier with the same name as that directory, such as `data` or `temp`, matched every group. v2 matches only against the relative path inside the archive, so such an identifier is treated as not matching.

Distinct identifiers alone do not guarantee the correct match. Each row is assigned its matching folder only when the path of each group's first file contains exactly one identifier from the workbook, and that identifier differs per group. To match reliably, place the folder for each row directly under the archive root without nesting, and write that folder's name in the first column of each row. Make sure the folder names do not overlap with other folder names or file names in the archive. You can check the match before the run with each tile's `input_names` and `source_row` in `rdetoolkit run ... --validate-only --explain`. The preview and the run build the same match from the same snapshot of the inputs.

### Other differences

- The flow entry point does not write `data/logs/rdesys_<timestamp>.log`. The run record remains in `data/logs/run_report_<run_id>.json`, `data/logs/events_<run_id>.jsonl`, and `data/logs/iterations/`. We confirmed that a run at the v1 entry point creates `rdesys_*.log` and a run at the flow entry point does not.
- The paths in the `InputPaths` injected into a flow are relative to the working directory, as in v1. User error messages that contain input paths look the same as in v1.
- The flow decorator's `error_code` / `error_message` map exceptions from the flow body and prepare to the code and message you specify. A `StructuredError` raised in the flow body keeps its own code and message, as with v1's `catch_exception_with_message`. For details, see the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping#error-codes).
- MultiDataTile tiles (`data/`, `divided/0001`, ...) are assigned in file name order, as in v1 MultiDataTile. If a v1 structuring process built tiles by listing `inputdata` itself, as in `for f in inputdata.glob("*")`, the order was directory listing order. If you need the same order, set `multidata_tile.order: filesystem` (the default is `name`; #597). The listing order depends on the file system. For how to write the setting, see [What is MultiDataTile mode](/rdetoolkit/en/usage/mode/mode_multidatatile).
- `rdetoolkit report trace` prints the order of calls recorded after the run (the Call Sequence), not a DAG built before the run. Inside a flow, you can use Python syntax such as `if` and `for` as is.

## What changes in graphs (csv2graph / Graph Engine)

Behavior that was changed on purpose at the graph entry points has fixed IDs, IC-1 to IC-16. The tables below are grouped by topic, and the rows in each table are in ID order. For the spec-first API (`render_graph`, `GraphSpec`, custom table readers, and rendering engines), see [Drawing with the graph engine](/rdetoolkit/en/usage/structured_process/graph_engine).

### Request validation

`csv2graph`, `plot_from_dataframe`, and `rdetoolkit plot` validate the request before drawing a figure. The following requests raise `PlotRequestError`. It is a `PlotConfigError` and also a `ValueError`, so existing code that catches `ValueError` keeps working. You can tell the reason apart by the `reason` attribute. The error occurs before any file or directory is created. The CLI treats the same conditions as a usage error with exit code 2.

| ID | Change | v1 | v2 | What to do |
|---|---|---|---|---|
| IC-1 | Passing a `mode` other than `"overlay"` / `"individual"` (including differences in case and `"dual_axis"`) | Drawn as individual graphs | `PlotRequestError` (`reason="invalid_mode"`) | Pass a valid `mode` |
| IC-2 | Specifying `mode="individual"` and `no_individual=True` together (`--mode individual --no-individual` in the CLI) | Exits without output | `PlotRequestError` (`reason="contradictory_switches"`). The CLI exits with code 2 | Remove one of them |

A table with no columns at all is still a `ColumnNotFoundError`, and a table with no y series is still a `ValueError`.

### File names of individual graphs

The file names of individual graphs are reserved for all series before the first figure is drawn, so artifacts never overwrite each other within one run.

| ID | Change | v1 | v2 | What to do |
|---|---|---|---|---|
| IC-3 | Two series whose individual graph file names differ only in case, whitespace, or Unicode normalization (for example, `Voltage` and `voltage`, or `A B` and `A_B`), or a header that contains `/`, `\`, or `..` | The later figure overwrites the earlier one. A dangerous header gives an error after the overlay image is written | Adds a series ID to every colliding series (`plot_voltage_s000.png`, `plot_voltage_s001.png`). Emits a `GraphUserWarning`. Dangerous characters are replaced with `_`. Names that do not collide are unchanged | Rename the columns if you need specific file names |

### Axis ranges, style, and units

Axis ranges are validated with common rules in `csv2graph`, `plot_from_dataframe`, `rdetoolkit plot`, and `GraphSpec` (`AxisSpec.limits`). A `None` side keeps the automatic range, so `xlim=(0, None)` fixes only the lower limit. A reversed range (`min > max`) is accepted as before and inverts the axis. In the CLI, `--xmin`, `--xmax`, `--ymin`, and `--ymax` set one side only. Using them together with `--xlim` / `--ylim` on the same axis is a usage error (exit code 2).

| ID | Change | v1 | v2 | What to do |
|---|---|---|---|---|
| IC-4 | A one-sided `xlim` / `ylim` such as `(0, None)` or `(None, 10)`. Non-finite values, a range with equal limits, or values of 0 or less on a log axis (`logx` / `logy`) | A one-sided setting is ignored (both sides automatic). An invalid range is passed to Matplotlib and ignored with a warning | Applies only the given side and keeps the other side automatic. An invalid range raises `PlotRequestError` (`reason="invalid_axis_limits"`) before anything is written, and the message names the axis and the value. The CLI exits with code 2 | Omit the range if you want the traditional fully automatic range. Pass positive values on a log axis |
| IC-5 | Matplotlib's style and figures after running `csv2graph`, `plot_from_dataframe`, or `rdetoolkit plot` | The graph style (`font.size` 20, inward ticks, and so on) stayed in the process-wide `rcParams` and affected later drawing. All figures stayed open, including when saving failed | The style applies only while the figure is drawn and saved, and `rcParams` is unchanged after the call. A saved figure is closed even if writing fails. A figure returned with `return_fig=True` stays open and is owned by the caller (close it with `plt.close`); its layout is fixed, so saving it at 300 dpi gives the same image as before. The backend is not switched | If later drawing relied on the traditional global style, call `apply_matplotlib_config()` before drawing |
| IC-6 | An overlay from `csv2graph`, `plot_from_dataframe`, or `rdetoolkit plot` that has series with different units (for example, `voltage (V)` and `current (A)`), without `y_label` | The y-axis label was built from the first column only (`Voltage (V)`) and used for the overlay and for every individual graph | The overlay is drawn as before, but a `GraphUserWarning` is emitted and the y-axis label lists all units (`Voltage (V) / Current (A)`). Each individual graph gets a label built from its own column (`Current (A)`). Units are compared as strings and not converted (`mV` and `V` are different units). Columns without a unit are treated as compatible. `render_graph` rejects the same overlay by default with `PlotRequestError` (`reason="unit_mismatch"`), and you can choose `GraphSpec(unit_policy="split")` (one overlay per unit), `"warn"`, or `"allow"` | Pass `y_label=` if you want the same label on every figure. You can also draw each unit separately |
| IC-7 | Drawing a traditional `PlotConfig` that contains `PlotMode.DUAL_AXIS` or `y2_axis` (for example, `collect_render_results(df, config, PlotMode.DUAL_AXIS)`, `MatplotlibRenderer.render_overlay`, `PlotlyRenderer.render_html`, or a rendering strategy) | Passing `PlotMode.DUAL_AXIS` to `collect_render_results` silently drew individual graphs instead. `y2_axis` was ignored. `DualAxisStrategy` raised `PlotConfigError` | Dual-axis plots are not supported. `PlotRequestError` (`reason="dual_axis_unsupported"`; still also a `PlotConfigError`) is raised before any figure or file is created, and no other figure is drawn in its place. The message suggests alternatives. `PlotMode.DUAL_AXIS`, `set_y2_axis`, `y2_axis`, `DualAxisStrategy`, and `DualAxisError` can still be imported, but `DualAxisStrategy` was removed from `rdetoolkit.graph.strategies.__all__`. `mode="dual_axis"` in `csv2graph`, `plot_from_dataframe`, and `rdetoolkit plot` is still an invalid mode (IC-1) | Draw each unit separately. Use `GraphSpec(unit_policy="split")` or `mode="individual"` with `render_graph`, or save a Matplotlib figure built with `Axes.twinx()` with the `save_figure` node |
| IC-10 | Calling `PlotConfigBuilder.set_figure_size(...)` or `set_matplotlib_params(...)` before `build()` and drawing with that configuration in `MatplotlibRenderer` or a rendering strategy. Passing `GraphSpec.style` to `render_graph` | Both settings were ignored, and the figure was always 8.85 x 8 inches with the default graph style | The generated `PlotConfig.style` (`StyleSpec`) sets the figure size and applies the rcParams on top of the default style, only to that call's figure. HTML gets that size only when the size is set explicitly. An invalid size or rcParam raises `PlotRequestError` (`reason="invalid_figure_size"` or `"invalid_rc_param"`) before the figure is created. The configuration methods themselves still accept any value, as before | Do not call the configuration methods if you want the traditional figure |

### Series plan and legend

Matplotlib (PNG / SVG / PDF) and Plotly (HTML) figures are drawn from a single resolved series plan. Column positions, x and y pairing, splitting and filtering by direction, legend entries, and series colors are decided once before drawing, so an invalid column selection gives an error before the figure is created. Legend labels keep their v1 form in each backend (formatted in images, column names as is in HTML).

| ID | Change | v1 | v2 | What to do |
|---|---|---|---|---|
| IC-11 | Selecting two y columns with the same header, by position or by the default selection. Calling `PlotlyRenderer.render_html` directly with fewer `direction_cols` than `y_cols`. Series with equal legend labels | The same header raised `ValueError` ("resolved to a slice"). Plotly raised `ValueError` for a short direction column list. HTML listed every series with an equal label in the legend and gave them the same color | Draws both columns with their own data. A short direction column list is padded, as in images (missing series have no direction column). An equal label appears in the legend only once, and the color is set by the series position in both images and HTML. Selecting a shared header by name raises `PlotRequestError` (`reason="ambiguous_column"`) | No action needed. Rename the columns or labels if you want to tell them apart in the legend |

### Rendering engines and table format detection

Rendering engines are replaceable. If you pass a `RendererRegistry` as `renderers` to `render_graph`, each artifact uses the first rendering engine that declares its format and figure type in `RendererCapabilities`. You can register any object that satisfies the `GraphRenderer` protocol (`capabilities`, `render`, `export`, `close`), without changing rdetoolkit's internals. If you omit it, each call uses a new `builtin_renderers()` (Matplotlib for images, Plotly for overlay HTML). An unsupported format, HTML for individual graphs, or HTML without Plotly installed raises `UnsupportedFormatError` or `RendererUnavailableError` before any file or directory is created. `RendererUnavailableError` is a kind of `ImportError` and suggests `pip install "rdetoolkit[plotly]"`. `html=True` in `csv2graph` and `plot_from_dataframe` also checks for Plotly before drawing starts. Without Plotly, these already failed with `ImportError` before writing files, so code that catches `ImportError` keeps working.

Automatic table format detection (`csv_format="auto"`, `--csv-format auto`, and the default `reader="auto"` of `render_graph`) reads only a limited range at the start of the file (up to 64 KiB and 50 lines), read-only, and returns the grounds for its decision as a `DetectionDecision`. A file it is not confident about gives an error instead of a guess. The default of `csv2graph` and `rdetoolkit plot` is still `standard`. With `rdetoolkit plot --detect`, you can check the detection result (the chosen reading method, the grounds, the column names, and the number of rows) without drawing.

| ID | Change | v1 | v2 | What to do |
|---|---|---|---|---|
| IC-8 | Passing to `ParserFactory.auto_detect` a file whose format cannot be decided, such as a file whose first line is all numbers, or whose first line mixes text and numbers | Guessed the headerless format (`NoHeaderParser`). A file with a header whose first data row is numeric was also read with the header as data | Raises `AmbiguousFormatError`, and the message lists the candidates, the grounds, and what to do (`--csv-format`). A file with a header is read with the header, and transposed, tab-separated, Shift-JIS, and metadata-block files get a matching parser. An empty file raises `InvalidCSVFormatError` | State the format explicitly (`ParserFactory.create(...)`, `csv_format=...`, `--csv-format ...`) |

### Destinations and artifacts

Specify where artifacts go with `OutputSpec(sink=...)` in `render_graph`. `DirectorySink` writes to an ordinary directory, and `OutputContextSink` writes to the directories of an RDE `OutputContext`. The routing is the same as in the traditional csv2graph: overlay images go to `main_image`, individual graph images to the individual graph directory (`other_image` with `OutputContextSink`), and HTML to the HTML directory (`struct` with `OutputContextSink`).

- Images can be PNG, SVG, or PDF for both overlays and individual graphs; HTML is available only for overlays. Any other combination raises `UnsupportedFormatError` before anything is written, and HTML without Plotly raises `RendererUnavailableError`.
- Destinations are checked by both name and real path (including symbolic link targets), and one that points outside the directory raises `OutputPathError` (a `ValueError`).
- Existing files are overwritten by default and recorded in `Artifact.replaced_existing`. With `OutputSpec(on_existing="error")`, `ArtifactCollisionError` is raised before drawing.
- `GraphResult.manifest_json()` lists all artifacts in plan order, by file name only (it also includes the structured table format detection result). The same request gives the same content even with a different destination directory, and the HTML bytes are the same too.

| ID | Change | v1 | v2 | What to do |
|---|---|---|---|---|
| IC-9 | A destination file that is a symbolic link pointing to another directory whose name starts with the same string as the output directory (for example, `out2` for `out`). The `PathValidator` used by `csv2graph`, `plot_from_dataframe`, `rdetoolkit plot`, and `FileWriter` | Judged by string prefix match, so it wrote the file as if it were inside the directory | Judged by path components, and raises `ValueError` ("Security violation"). The traditional saving process checks all destinations before writing the first file | None (security fix) |
| IC-13 | Drawing with `IndividualStrategy` with an image format other than PNG in `OutputConfig.formats` (for example, `["png", "svg"]`) | Individual graphs were always PNG only | Writes one file per series for each format other than HTML (same file name, different extension). If there is no image format at all, PNG as before. The output of `csv2graph` and `plot_from_dataframe` does not change | Specify `formats=["png"]` if you want PNG only |
| IC-14 | Writing HTML with `xlim` / `ylim` (or `AxisSpec.limits`) set (`html=True`, `PlotlyRenderer`, `render_graph`) | HTML ignored the axis range and always used the automatic range | Applies the same range as the image to the HTML axes. A log axis is specified as the base-10 logarithm, and a `None` side stays automatic | Do not specify a range if you want the automatic range |
| IC-15 | Passing to `MatplotlibRenderer.render_individual(df, config, y_col_index)` a `y_col_index` beyond the number of columns in the frame | pandas `IndexError` in the middle of drawing | `PlotRequestError` (`reason="unknown_column"`; a `ValueError`, not an `IndexError`) before the figure is created. A column that is in the frame but not in `config.y_cols` is drawn, as in v1 | Catch `ValueError` or `PlotRequestError` instead of `IndexError` |
| IC-16 | Writing HTML with `invert_x` / `invert_y` (or `AxisSpec.invert`) set (`html=True`, `PlotlyRenderer`, `render_graph`) | The axis was inverted in the image, but HTML ignored the inversion and kept the normal direction | Inverts the HTML axes as in the image. An axis with an automatic range is inverted as is, and a specified range becomes the inverted range (the base-10 logarithm on a log axis). A `None` side stays automatic | Do not specify `invert_x` / `invert_y` if you want the normal direction |

### Built-in nodes `plot_lines` and `plot_scatter`

The built-in nodes `plot_lines` and `plot_scatter` use the same planning and validation as `render_graph` to resolve columns, pairs, multiple frames, and series labels, and to validate axis ranges. The same request gives the same series, labels, and data in both APIs. Node IDs, arguments, call records, destinations, and images do not change, and the csv2graph style is not applied. `save_figure` still saves the caller's figure without closing it. The comparison in this table is against the v2 pre-releases, not v1.

| ID | Change | v2 pre-releases | v2 | What to do |
|---|---|---|---|---|
| IC-12 | Passing to `plot_lines` or `plot_scatter` a column name that does not exist, or one that several columns share. Passing an invalid `xlim` / `ylim` to `plot_lines` (non-finite values, a range with equal limits, or values of 0 or less on a `"log"` axis) | A missing column raised `KeyError`. For a duplicated column name, `plot_lines` drew all matching columns with one label, and `plot_scatter` raised Matplotlib's `ValueError`. An invalid range was passed to Matplotlib and ignored with a warning, or widened automatically | `PlotRequestError` (a kind of `ValueError`) before the figure is created. `reason` is `"unknown_column"`, `"ambiguous_column"`, or `"invalid_axis_limits"` | If you caught `KeyError`, catch `ValueError` or `PlotRequestError`. Make column names unique, and pass positive values on a log axis |

## What changes in investigating failures and in repro

To investigate a failure in v2, use `rdetoolkit report diagnose <run_report.json> --json`, whether or not you use a coding agent. Its versioned output does not include exception messages, local variables, environment variable values, or input file paths. How to use it is in [Finding the cause with the diagnostic commands](/rdetoolkit/en/usage/diagnostics).

The traditional traceback APIs (`handle_exception`, `CompactTraceFormatter`, `SecretsSanitizer`, `Config.traceback`, `TRACE_VERBOSE` / `TRACE_FORMAT`) are unchanged and emit no new deprecation warnings. The `<STACKTRACE>` format is kept for local use at the v1 entry point, but we do not recommend it as the format to give to an agent. Masking by variable name is not anonymization. For details, see the compatibility table in [Compatibility with the legacy traceback feature](/rdetoolkit/en/usage/structured_process/traceback).

`repro export` now produces two kinds of archives. One is a complete archive that contains the raw inputs; check its contents before it leaves your machine. The other is a `--manifest-only` archive that contains only digests and diagnostics and cannot be used for a rerun. `repro export` no longer replaces an existing `-o` file, and `repro import` rejects unsafe or inconsistent archives. Neither uploads anything automatically. How to use the commands is in [Using the CLI](/rdetoolkit/en/usage/cli).

## Next steps

- [Migrating from v1 to v2](/rdetoolkit/en/migration): What still works, what was removed, and how to roll back to v1.
- [How registration modes work](/rdetoolkit/en/concepts/registration-modes): How the mode is decided at the flow entry point.
- [Configuration file specification](/rdetoolkit/en/reference/config): The list of settings, including `execution.on_iteration_error`.
- [Error catalog](/rdetoolkit/en/reference/error-catalog): The meaning of error codes such as 3001, 3008, 4001, and 4005, and what to do about them.
