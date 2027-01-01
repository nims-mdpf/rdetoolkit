---
title: What's new in v2
slug: whats-new
sidebar:
  label: Feature list
---

This page lists, by area, what v2 adds compared with v1. It is for users who have v1 structuring processes and for users who want to know first what v2 can do. Each item links to a detailed explanation. How v2 works (eager execution, `@node` and `@flow`, reserved types, the Runner, registration modes, error codes, run records, and processing skeletons) is explained on the pages listed under this page in the sidebar.

v1's `workflows.run(custom_dataset_function=...)` runs while keeping the v1 contract. You can run existing structuring processes on v2 without rewriting them.

## Upgrading from 2.0.0rc1

This manual describes rdetoolkit 2.0.1. If you use 2.0.0rc1, upgrade with `pip install -U rdetoolkit`. The [Release notes](/rdetoolkit/en/releases) list the changes since 2.0.0rc1.

## Writing processing

### `@flow` runs as written

In v1, you wrote a callback function that received the input and output paths. In v2, you write a function decorated with `@flow` and receive the values you need through type annotations.

```python title="v1 style"
import pandas as pd
from rdetoolkit import workflows


def dataset(srcpaths, resource_paths):
    for src in resource_paths.rawfiles:
        df = pd.read_csv(src)
        df.to_csv(resource_paths.struct / f"{src.stem}.csv", index=False)


if __name__ == "__main__":
    workflows.run(custom_dataset_function=dataset)
```

```python title="v2 style"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    for src in paths.rawfiles:
        df = read_csv_with_header(src)
        save_csv(df, out, f"{src.stem}.csv")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

A flow function runs as plain Python (eager execution). There is no stage that builds a graph before the run. [The v2 design and eager execution](/rdetoolkit/en/concepts/eager-execution) explains why.

- `@node`: registers a function and records its calls while the Runner runs. The function body does not change, and you can call it directly from pytest. [`@node` and `@flow`](/rdetoolkit/en/concepts/node-and-flow)
- Reserved types: the 5 types `InputPaths`, `OutputContext`, `RdeConfig`, `InvoiceData`, and `IterationInfo`. When you write one of these type annotations on an argument, the Runner passes a value for each tile. [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types)
- `@flow(prepare=fn)`: declares input preprocessing, such as splitting a concatenated instrument file. The Runner calls `fn(inputdata, config)` before it detects the mode, so the files that the preprocessing creates decide the mode and the tiles. [`@node` and `@flow`](/rdetoolkit/en/concepts/node-and-flow#declare-input-preprocessing)
- `@flow(error_code=, error_message=)`: wraps exceptions from the flow body in the error code and message you specify. [`@node` and `@flow`](/rdetoolkit/en/concepts/node-and-flow#error-code-and-message-on-failure)
- `workflows.run(flow=..., exit_on_failure=True)`: ends the process with exit code 1 on failure and 2 when only some tiles fail. [Runner and the execution flow](/rdetoolkit/en/concepts/runner)
- Processing skeletons (`ProcessingTemplate`): a domain package owns the frame, and you write only the slots. [Processing skeletons and step-by-step writing](/rdetoolkit/en/concepts/templates)

### More built-in nodes

The parts for reading, saving, images, graphs, and metadata are collected in `rdetoolkit.nodes`. v2 adds `read_lines`, `read_key_values`, `list_excel_sheets`, `detect_encoding`, `save_html_figure`, `render_png`, `copy_file`, `remove_raw_copy`, `replace_raw_copy`, `save_image`, `run_program` (runs an external conversion program), `artifact_logger`, `describe_features`, and more, and `save_csv` and `read_csv_with_header` gain options for the character encoding and the format. Run `rdetoolkit nodes list` to see the list. [Built-in nodes](/rdetoolkit/en/usage/builtin-nodes)

## How execution works

### Every entry point goes through a single Runner

`run(flow=...)`, `rdetoolkit run <module>:<function>`, and v1's `run(custom_dataset_function=...)` run on the same Runner. The Runner handles everything from loading the configuration to writing `job.failed`, and calls the flow once for each tile. [Runner and the execution flow](/rdetoolkit/en/concepts/runner)

The v1 entry point keeps the following contract the same as v1.7.1:

- The callback signature `(srcpaths, resource_paths)`
- The return value JSON (the list of statuses for each tile)
- `SystemExit(1)` on failure, and stopping at the first failure
- The format of `data/job.failed`
- The output directory layout (`raw/`, `structured/`, `divided/NNNN/`, and so on)
- `data/logs/rdesys_<timestamp>.log`

[Cases where results differ from v1](/rdetoolkit/en/migration/differences) lists the cases where results differ from v1.

### Registration mode selection is stricter

At the v2 flow entry point, if the mode you set explicitly in `system.extended_mode` does not match the input files, the Runner does not silently override it. It raises an error ([E1005](/rdetoolkit/en/reference/error-catalog#e1005)). If there are two or more special input files, the error is [E1007](/rdetoolkit/en/reference/error-catalog#e1007). If the input for the explicit mode is missing, the error is [E1008](/rdetoolkit/en/reference/error-catalog#e1008). If you do not write `extended_mode`, the mode is selected automatically from the input files. The v1 entry point keeps the existing priority order and the warning W1001. [Registration modes](/rdetoolkit/en/concepts/registration-modes)

If one template has to accept more than one mode, declare the accepted modes in a `registration` section. For example, an upload can be registered with SmartTable when it has a SmartTable table and with MultiDataTile otherwise. Input of a mode that is not declared fails with [E1009](/rdetoolkit/en/reference/error-catalog#e1009). The declaration applies to the v1 entry point as well. [Templates that accept more than one mode](/rdetoolkit/en/concepts/registration-modes#multi-mode-templates)

### Concurrent runs on the same data root are rejected

If you start two runs on the same `data/` at the same time, the run that started later stops with [E3008](/rdetoolkit/en/reference/error-catalog#e3008) (`RunRootBusy`) without writing anything. [Runner and the execution flow](/rdetoolkit/en/concepts/runner#do-not-run-concurrently-on-the-same-data-root)

### Default behavior when a tile fails

The setting `execution.on_iteration_error` decides whether the remaining tiles continue (`continue`) or the run stops there (`fail_fast`) when a tile fails.

:::warning[The default depends on where the configuration file is]
The default at the flow entry point is `continue`. However, when the Runner loads a v1-style configuration file, `data/tasksupport/rdeconfig.yaml`, it starts from `fail_fast`, the same as v1. In that case, the value is `continue` only when you set `multidata_tile.ignore_errors: true`.

Most existing RDE structuring processes have a configuration file in `data/tasksupport/`, so in practice they often run with `fail_fast`. Decide which behavior you need and set it explicitly in the configuration.
:::

### The v2 specification of interpolation (magic variables)

At the flow entry point, variables such as `${filename}` that you write in fields like `basic.dataName` of the invoice are expanded strictly by fixed rules. If you omit `system.magic_variable`, the fields that can be expanded are expanded automatically. A missing reference is an error by default, and an invoice whose expansion fails is not rewritten. The v1 entry point keeps the existing behavior. [Magic variables](/rdetoolkit/en/usage/config/magic_variable)

## Records and diagnostics

### The call log and RunReport

Each `@node` call is recorded as one entry in the call log. The flow entry point returns a `RunReport` and writes the same content to `data/logs/run_report_<run_id>.json` (`schema_version` is `"2"`). `report.status` is one of `success`, `partial`, or `failed`. [Run records](/rdetoolkit/en/concepts/run-records)

### Ways to investigate the cause of a failure

You can investigate the cause of a failure with the following:

- `rdetoolkit doctor`: checks the input, the configuration, the mode, and the invoice and metadata definitions before a run. It does not call the flow.
- `rdetoolkit run <REF> --validate-only --explain`: shows which mode is selected and which tiles are created, without writing anything.
- `rdetoolkit report explain`: shows the failed phase, tile, node, exception, source line, and remediation.
- `rdetoolkit report diagnose`: shows a failure as the tile, node, error code, and remediation. With `--json`, you can pass the result to agents or scripts.
- The failure diagnostics file `data/logs/diagnostics_<run_id>.json`: written only by a failed run. It records the failed phase and the exception chain, and does not record variable values.
- The events `node.invocation_started` / `node.invocation_finished`: written while a node runs, so even if the process is killed, the record shows which node it stopped in.

[Diagnostics](/rdetoolkit/en/usage/diagnostics) explains when to use which, and [Investigate a failed run](/rdetoolkit/en/tutorials/debugging) explains the steps. The JSON formats are in [Diagnostics JSON schema](/rdetoolkit/en/reference/diagnostics).

## Error codes

Each v2 error has a 4-digit integer code, and all codes are managed in one catalog. The thousands digit shows the category: 1xxx is configuration, 2xxx is registration and declaration, 3xxx is execution, 4xxx is validation, and 5xxx is an internal RDEToolKit error. Every error comes with a remediation. [Error codes](/rdetoolkit/en/concepts/error-codes)

There are also the following:

- `ProcessingError(message, remediation=...)`: an exception for reporting a failure you want to tell the user about, without choosing a code. The code is always 3007, and `@flow(error_code=)` does not convert it. [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling)
- New codes: 2007 (duplicate flow id), 3007 (`ProcessingFailed`), 3008 (concurrent runs on the same data root), 4005 to 4013 (SmartTable mapping, input grouping, interpolation, helpers for the invoice `custom` fields), and more. [Error catalog](/rdetoolkit/en/reference/error-catalog)
- `rdetoolkit.errors.catch_exception_with_message` is deprecated and emits a `DeprecationWarning` when used. Use `ProcessingError` instead.

## Testing and reproduction

### Test kit

`rdetoolkit.testing` is a pytest plugin that provides fixtures such as `rde_paths`, `rde_out`, `rde_config`, and `rde_invoice`. It also provides the following:

- `rde_runner`: copies the project to a temporary directory, runs it with the real Runner, and returns the result.
- `rde_case`: a marker for writing integration tests by declaring the input and the expected result.
- Artifact assertions (`assert_status`, `assert_csv_rows`, `assert_metadata_valid`, and more), the snapshot comparison `assert_snapshot`, and the reusable checks `rde_check`.
- `rdetoolkit test`: a command that runs pytest. Install pytest with `pip install "rdetoolkit[testing]"`.

[Testing your flow (tutorial)](/rdetoolkit/en/tutorials/testing) and [Testing](/rdetoolkit/en/usage/testing) explain them.

### Reproducing a run

`rdetoolkit repro export` packs the RunReport, input, and configuration of a run into a ZIP file, and `rdetoolkit repro import` extracts it in another location so that you can run it again. v2 also adds strict checks before extraction, manifest version `"3"`, which records the checksums of all files and the run environment, `repro inspect`, which checks the contents without extracting them, and `repro to-pytest`, which generates a regression test. [Using RunReports](/rdetoolkit/en/usage/run-reports)

## Drawing graphs

The feature that draws graphs from CSV files is rebuilt as the graph engine. You declare the drawing specification with `render_graph(frames, GraphSpec(...))`, and you can replace the reader that detects the file format and the drawing engine. The command is `rdetoolkit plot`. [Graph engine](/rdetoolkit/en/usage/structured_process/graph_engine), [Draw graphs from CSV](/rdetoolkit/en/usage/structured_process/csv2graph)

## CLI

### The `<noun> <verb>` structure

In v2, the CLI follows the form `rdetoolkit <noun> <verb>`, and `rdetoolkit --help` lists the commands by stage of work. The `--help` of each command shows the input, output, examples, and exit codes.

| Command | Purpose |
|---|---|
| `init` | Create the skeleton of a structuring process project |
| `new config` / `invoice` / `excelinvoice` / `processing` | Generate a configuration file, an invoice, an Excel invoice, or code from a processing skeleton |
| `plot` | Draw graphs from CSV |
| `validate` / `doctor` | Validate files / check that a run can start |
| `run` | Run a flow (`<module>:<function>`) with the Runner. Use `--legacy` for a v1 function |
| `test` | Run the project's tests with pytest |
| `report show` / `trace` / `diagnose` / `explain` | Summarize a RunReport / show the call order / diagnose a failure / explain the cause |
| `nodes` / `flows` / `skeletons` / `formats` | Inspect the registered nodes, flows, processing skeletons, and file formats |
| `package` / `repro` | Create a ZIP file for submission to RDE / reproduce a run |
| `migrate check` / `apply` | Find what needs migration in v1 code and rewrite it as a flow |

[CLI](/rdetoolkit/en/usage/cli) and the [CLI reference](/rdetoolkit/en/reference/cli) explain each command. The mapping from the v1 and 2.0.0rc1 command names is in [CLI command renames](/rdetoolkit/en/migration/cli-renames). The old names inherited from v1 (such as `gen-config`) still work with a warning and will be removed in v2.1.

Even in v2, `rdetoolkit init` generates a v1-style `main.py`. To write a flow, rewrite the generated `main.py` by hand. The [Quick start](/rdetoolkit/en/quick-start) shows the steps.

## Working with AI agents

The Agent Skills that teach coding agents such as Claude Code and Codex how to write v2 are distributed as the pack `rdetoolkit-skills-<version>.zip`, which contains 5 skills. You download it from the GitHub Release, separately from the package. The `agent-guide` command and `rdetoolkit.get_agent_guide()` from 2.0.0rc1 are removed, and the package contains no replacement. [Install the Agent Skills](/rdetoolkit/en/usage/agent_skills)

## Removed modules and APIs

2.0.0rc1 removed the following modules and functions:

- `rdetoolkit.modeproc`
- The `rdetoolkit.processing` package (`Pipeline`, `ProcessingContext`, `Processor`, and its subclasses)
- The per-mode functions of `rdetoolkit.workflows` (`invoice_mode_process`, `excel_invoice_mode_process`, `multifile_mode_process`, `rdeformat_mode_process`, `smarttable_invoice_mode_process`)
- The public exposure of `impl` and `interfaces` from the `rdetoolkit` package (they remain as internal implementation of the Runner)

If your code imports these directly, go back to calling through `run(custom_dataset_function=...)`, or migrate to a flow function. `rdetoolkit.errors.handle_and_exit_on_structured_error` and `rdetoolkit.models.result.WorkflowResultManager` are deprecated APIs kept only for compatibility.

v2 also removes the string error codes (such as E001 of `ErrorCode`) and unused exception classes such as `RdeGraphError`, `RdeCompileError`, and `RdeIOError`, so errors use only the integer catalog.

## Versions

- The version number `2.0.0` cannot be used on PyPI, so it is skipped, and the general availability release of v2 is `2.0.1`.
- If you run into problems with v2, you can go back by pinning the latest v1 release, `rdetoolkit==1.7.1`.

The changes in each version are in the [Release notes](/rdetoolkit/en/releases).

## Next steps

- [Installation](/rdetoolkit/en/installation)
- [Quick start](/rdetoolkit/en/quick-start)
- [Migrating from v1 to v2](/rdetoolkit/en/migration)
- [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping)
