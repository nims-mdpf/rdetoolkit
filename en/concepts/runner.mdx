---
title: The Runner and the execution flow
slug: concepts/runner
sidebar:
  label: The Runner and the execution flow
---

The Runner handles every procedure that an RDE structuring process needs: loading the configuration, deciding the mode, validation, iterating over tiles, writing `job.failed`, and so on. Your flow is a function that the Runner calls once for each tile as one of those steps. This page explains what the Runner does in one run and in what order, and how the result of the run is decided.

## Every entry point goes through the same Runner

There are three entry points for running a structuring process, and all of them go through the same Runner.

| Entry point | How to write it |
|---|---|
| Run a flow from Python | `workflows.run(flow=pipeline)` |
| Run a flow from the command line | `rdetoolkit run main:pipeline` (`<module>:<function>`) |
| Run a v1 callback | `workflows.run(custom_dataset_function=dataset)`, `rdetoolkit run --legacy main.py::dataset` |

A run has exactly one entry point. If you pass both `flow` and `custom_dataset_function` to `run()`, the Runner does not start, writes nothing, and raises [E1001](/rdetoolkit/en/reference/error-catalog#e1001) (`RunArgumentUsageError`).

In this manual, the entry points that take an `@flow` function (rows 1 and 2 of the table) are together called "the flow entry point". The entry point that takes a v1 callback function (row 3 of the table) is called "the v1 entry point" or "the callback entry point". The flow entry point and the v1 entry point differ in how they select the registration mode and in the default behavior when a tile fails. For the rules specific to the v1 entry point, see [How registration modes work](/rdetoolkit/en/concepts/registration-modes) and [Cases where results differ from v1](/rdetoolkit/en/migration/differences).

## The flow of one run

```mermaid
flowchart TD
    S1["1. Load configuration"] --> S2["2. Preprocess input<br/>(when @flow(prepare=...) is set)"]
    S2 --> S3["3. Decide registration mode"]
    S3 --> S4["4. Pre-validation"]
    S4 -->|"--validate-only"| S7
    S4 --> S5["5. Iterate over tiles<br/>(call the flow for each tile)"]
    S5 --> S6["6. Post-validation"]
    S6 --> S7["7. Finalize<br/>RunReport and job.failed"]
```

1. Load configuration: finds and loads the configuration file and normalizes it into `RdeConfig`. The search order is `rdeconfig.yaml` at the project root, `[tool.rdetoolkit]` in `pyproject.toml` at the project root, and then `rdeconfig.yaml`, `rdeconfig.yml`, and `pyproject.toml` in `data/tasksupport/` (v1 style). If none exists, the defaults are used. For how to write it, see [Configuration file](/rdetoolkit/en/user-guide/config).
2. Preprocess input: if the flow declares `@flow(prepare=fn)`, calls `fn(inputdata, config)` once. The files that the preprocessing writes to `inputdata/` are used to decide the mode and to split the tiles in the next steps. For details, see [`@node` and `@flow`](/rdetoolkit/en/concepts/node-and-flow#declare-input-preprocessing).
3. Decide registration mode: decides a single data registration mode from the input files and the configuration. [How registration modes work](/rdetoolkit/en/concepts/registration-modes) explains how it is decided.
4. Pre-validation: checks that `invoice/invoice.json` and `tasksupport/invoice.schema.json` exist, and validates the schema itself. If either file is missing, the error is [E4003](/rdetoolkit/en/reference/error-catalog#e4003) (`RequiredArtifactMissing`). In invoice, MultiDataTile, and RDEFormat modes at the flow entry point, the content of the invoice is also checked against the schema here (a violation is [E4001](/rdetoolkit/en/reference/error-catalog#e4001)).
5. Iterate over tiles: splits the input into tiles according to the mode and calls the flow for each tile. It empties `data/logs/iterations/` at the start.
6. Post-validation: for each tile that succeeded, validates the tile's `invoice.json` against the schema, and, if `metadata.json` exists, validates it against the `metadata.json` format.
7. Finalize: writes `data/logs/run_report_<run_id>.json`, and writes `data/job.failed` if the whole run is `failed`. A failed run also writes the failure diagnostics file `data/logs/diagnostics_<run_id>.json`.

If the run fails anywhere in steps 1 to 6, step 7 still writes the failed RunReport and `job.failed`. The failed phase is recorded in `phase` of the failure diagnostics file (`config_load`, `mode_resolution`, `pre_validate`, `node_execution`, `post_validate`, and so on), and you can check it with `rdetoolkit report explain`.

In ExcelInvoice and SmartTable, the rows of the table can fill in the content of the invoice, so step 4 does not check the content, and step 6 validates the invoice of each tile. At the v1 entry point, the content check is deferred to step 6 in every mode, so that the callback can fill in required fields.

### Check before a run with `--validate-only`

With `rdetoolkit run main:pipeline --validate-only`, the run goes from step 4 to step 7 without creating tiles. The flow is not called. The RunReport and the event log are written, but outputs and `job.failed` are not. The preprocessing (step 2) runs even with `--validate-only`, so `inputdata/` can be rewritten.

To check the mode and the tiles without writing anything, use `--validate-only --explain`. This check calls neither the preprocessing nor the flow.

## What happens inside one tile

A tile is the unit for one flow call. For each tile, the Runner creates `InputPaths` and `OutputContext` for that tile and passes them in, so you can write the flow as "the processing for one tile". Write an `IterationInfo` argument only when you need to know which tile it is.

```mermaid
flowchart TD
    P["Prepare the tile's invoice"] --> R["Copy raw"]
    R --> Q{"Tile that does not call the flow?<br/>(SmartTable original table)"}
    Q -->|Yes| V["Validate invoice and metadata"]
    V --> OK["completed"]
    Q -->|No| I["Decide injected values from type annotations"]
    I -->|"E2003 / E2006"| NG["failed"]
    I --> F["Call the flow<br/>(record @node calls)"]
    F -->|Exception| NG
    F --> A["Per-mode output processing"]
    A -->|Failure| NG
    A --> OK
```

The raw copy happens before the flow. For this reason, even for a tile whose flow failed, the input remains in `raw/` and `nonshared_raw/`. This is the same order as v1.

### Output processing that the Runner does after the flow

For each tile whose flow finished normally, the Runner does the following processing in a fixed order for each mode. It does not do this for a tile whose flow failed.

| Processing | What it does | Setting that enables it |
|------|------|----------------|
| thumbnail | Copies the image in `main_image/` to `thumbnail/` | `system.save_thumbnail_image` |
| structured | Copies the invoice to `structured/` | `system.save_invoice_to_structured` |
| magic | Expands the magic variables in the invoice ([details](/rdetoolkit/en/usage/config/magic_variable)) | `system.magic_variable` |
| description | Copies metadata items to the data tile description field ([details](/rdetoolkit/en/usage/structured_process/feature_description)) | `system.feature_description` |

| Mode | Order |
|--------|------|
| invoice, SmartTable | thumbnail → structured → magic → description |
| MultiDataTile, ExcelInvoice | magic → thumbnail → structured → description |
| RDEFormat | thumbnail → description |

The order is the same as v1's per-mode processing. This order also decides which outputs remain when a step in the middle fails.

### Output directories for each tile

The output of tile 0 is written directly under `data/` (such as `data/structured/`), and the output of tile 1 and later is written under `divided/`, as in `data/divided/0001/structured/`. The directory layout is the same as v1's `RdeOutputResourcePath`. For details, see [Directory structure](/rdetoolkit/en/usage/structured_process/directory).

As in v1, the Runner also creates `temp/` and `invoice_patch/` for each tile. However, these two are not fields of `OutputContext`.

## When a tile fails

What happens after a tile fails is decided by the setting `execution.on_iteration_error`.

| Value | Behavior | Result of the whole run |
|----|------|----------------|
| `continue` | Continues processing the remaining tiles | `partial` if some fail, `failed` if all fail |
| `fail_fast` | Stops iterating at the first failure | `failed` |

If even one tile fails, the Runner prints `N iteration(s) failed` to standard error and also puts the number of failed tiles in `warnings` of the RunReport.

:::warning[The default depends on the entry point and the configuration file format]
At the flow entry point, the default of `on_iteration_error` is `continue`. However, if the configuration is loaded from the v1-style `data/tasksupport/rdeconfig.yaml` (or `rdeconfig.yml` or `pyproject.toml`), normalization starts from `fail_fast`. In that case, the value is `continue` only when you write the v1 setting `multidata_tile.ignore_errors: true`.

You can write the `execution` section only in v2-style configuration. An `execution` section written in a v1-style tasksupport configuration file does not become a Runner setting and goes under `custom`. To set it reliably, use a v2-style `rdeconfig.yaml` at the project root, or `run(flow=..., config={"execution": {"on_iteration_error": "fail_fast"}})`.

The v1 entry point `run(custom_dataset_function=...)` stops at the first failure, the same as v1.
:::

## The result of a run and exit codes

The result of the whole run (`RunReport.status`) is one of three values.

| `status` | Meaning | `RunReport.exit_code` | `job.failed` |
|---|---|---|---|
| `success` | All tiles succeeded | 0 | Not written |
| `partial` | With `continue`, only some tiles failed | 2 | Not written |
| `failed` | All tiles failed, iteration stopped with `fail_fast`, or a phase before or after iteration failed | 1 | Written |

`rdetoolkit run` uses `exit_code` as its exit code as is. A usage error, such as when the flow reference (`main:pipeline`) is not found, gives exit code 3.

When you call `workflows.run(flow=...)` from Python, by default the process does not exit even on failure, and a `RunReport` is returned. In a production `main.py`, write `workflows.run(flow=pipeline, exit_on_failure=True)`. The process then exits with `exit_code` after the RunReport and the outputs are finalized.

### When `job.failed` is written

`data/job.failed` is the file that tells the RDE platform that the structuring process failed. It has the same two-line format as v1 and contains the error code and the message.

- It is written only when the `status` of the whole run is `failed`. With `partial`, it is not written even if some tiles failed, and the failures remain only in the RunReport and the failure diagnostics file.
- It is not written by a `--validate-only` run.
- A later successful run does not remove the `job.failed` that a previous run wrote. This is the same behavior as v1. Check the result in the latest RunReport, not by whether `job.failed` exists.

The Runner does not delete the outputs of failed tiles. After you fix the input or the code, run again on the same data root without deleting anything. The rerun gets a new run id, and the invoices, outputs, and `iterations/iteration_<n>.json` of the tiles it runs are rewritten. Write the files that your flow writes so that they overwrite the same paths each time.

## Do not run concurrently on the same data root

A run occupies its data root (usually `data/`) from its start until it finishes writing the RunReport. If you start another run on the same data root, the run that started later is rejected immediately with [E3008](/rdetoolkit/en/reference/error-catalog#e3008) (`RunRootBusy`) and writes nothing to that data root. Neither the RunReport file nor `job.failed` is written, and `rdetoolkit run` prints the RunReport of the rejection to standard output and ends with exit code 1.

```text title="error.message of the rejected run"
The run was refused before writing anything: another run is using the data root 'data'. Remediation: Wait for the other run on this data root to finish, or give each concurrent run its own data root. Nothing of the refused run was written.
```

This applies both within the same process and from another process. To run in parallel, prepare a separate data root for each run.

## What to read next

- [How registration modes work](/rdetoolkit/en/concepts/registration-modes)
- [How error codes work](/rdetoolkit/en/concepts/error-codes)
- [Run records](/rdetoolkit/en/concepts/run-records)
