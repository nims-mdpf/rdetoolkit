---
title: How to handle errors
slug: usage/structured_process/errorhandling
sidebar:
  label: Error handling
search:
  keywords: ["ProcessingError", "StructuredError", "exception", "job.failed"]
---

This page explains what RDEToolKit writes when a structuring process fails, how to report a failure from inside a v2 flow, and how a run behaves when it fails partway through several tiles. It is for authors of structuring processes who want to tell the person who registered the data what happened and what to do next.

In short: when you want to tell the user that an input cannot be processed, raise `ProcessingError`.

```python title="modules/flows.py"
from rdetoolkit import flow
from rdetoolkit.exceptions import ProcessingError
from rdetoolkit.types import InputPaths


@flow
def pipeline(paths: InputPaths) -> None:
    csv_files = [src for src in paths.rawfiles if src.suffix == ".csv"]
    if not csv_files:
        raise ProcessingError(
            "No measurement file (.csv) was found.",
            remediation="Put a CSV file in inputdata and register the data again.",
        )
```

```text title="data/job.failed"
ErrorCode=3007
ErrorMessage=No measurement file (.csv) was found. Remediation: Put a CSV file in inputdata and register the data again.
```

The numbering rules for error codes are explained in [How error codes work](/rdetoolkit/en/concepts/error-codes).

## Prerequisites

- Basic use of `@flow` and `@node` functions ([`@node` and `@flow`](/rdetoolkit/en/concepts/node-and-flow))
- Data registration modes and the idea of tiles ([What are data registration modes](/rdetoolkit/en/usage/mode/mode))

## What is written on failure

When a structuring process fails, the Runner writes the following. The Runner writes all of them together at the end, so you do not need to write them inside the flow.

- `data/job.failed`: the file that tells RDE about the failure. The format is the same as in v1: two lines, `ErrorCode=<integer>` and `ErrorMessage=<text>`.
- `data/logs/run_report_<run_id>.json`: the RunReport with the run result. `error` contains the error code, name, message, and remedy (`remediation`), and `iterations[].stacktrace` of the failed tile contains the Python traceback.
- `data/logs/diagnostics_<run_id>.json`: the diagnostics file for the failure. It records the stage that failed, the exception chain, and the source file and line. `rdetoolkit report explain` reads this file.
- `data/logs/iterations/iteration_<N>.json`: the record of node calls for each tile.
- Standard error: the number of failed tiles (such as `1 iteration(s) failed`).

For example, if a node raises `ValueError("cannot parse sample.csv")`, `job.failed` looks like this.

```text title="data/job.failed"
ErrorCode=3001
ErrorMessage=Node execution failed for call modules.flows.parse#1: cannot parse sample.csv Remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.
```

`modules.flows.parse#1` is the id of the failed node call (the call id). For an exception raised outside a node, for example directly in the flow body, it is `call unknown`. For how to find the cause of a failure, see [Find the cause with the diagnostic commands](/rdetoolkit/en/usage/diagnostics).

## Choose how to report a failure

There are four ways to report a failure from inside a flow. If you are unsure, use `ProcessingError`.

| Method | Error code | When to use |
| --- | --- | --- |
| `ProcessingError(message, remediation=...)` | 3007 (fixed) | You want to tell the user what happened and what to do next. Recommended |
| `StructuredError(emsg, ecode=...)` | The code you give | You must return a code of your own that the RDE side decided |
| `@flow(error_code=..., error_message=...)` | The code you give | You want to turn every plain exception in the flow into one code and message |
| A plain exception (`ValueError` and so on) | 3001 | An unexpected failure. The message contains the original exception's text |

### Report what happened and the remedy with ProcessingError

`ProcessingError` is the exception for reporting that an input cannot be processed. Write what happened in `message` and what to do next in `remediation`, both for the person who registers the data. You do not choose an error code. The Runner writes it as 3007 `ProcessingFailed` to the RunReport, the tile record, and `job.failed`. The `job.failed` message has the form `<message> Remediation: <remediation>` (see the first example on this page).

```python title="modules/flows.py"
from pathlib import Path

from rdetoolkit import node
from rdetoolkit.exceptions import ProcessingError


@node
def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ProcessingError(
            f"Cannot read {path.name} as UTF-8.",
            remediation="Save the file as UTF-8 and register it again.",
        ) from exc
```

- `raise ... from exc` keeps the original exception. The kept exception (`UnicodeDecodeError` in this example) and its text appear in the `reason` of `rdetoolkit report explain`.
- If you omit `remediation`, the general remedy of catalog entry 3007 is used.
- Inside a flow with `@flow(error_code=...)`, `ProcessingError` is not converted and stays 3007.
- Raised from a v1 callback (`rdetoolkit run --legacy`), it is also 3007.

### Return a code of your own with StructuredError

When an RDE-side agreement requires an error code of your own, raise `StructuredError`, as in v1. The code and message go into `job.failed` and the RunReport `error` unchanged.

```python title="modules/flows.py"
from rdetoolkit import flow
from rdetoolkit.exceptions import StructuredError
from rdetoolkit.types import InputPaths


@flow
def pipeline(paths: InputPaths) -> None:
    raise StructuredError("No CSV file found", ecode=42)
```

```text title="data/job.failed"
ErrorCode=42
ErrorMessage=No CSV file found
```

If you omit `ecode`, it is 1. The RunReport `error.name` is `StructuredError`, and `remediation` is not set. A code of your own can overlap a catalog number, so `rdetoolkit report diagnose` shows the name as `ExecutionError`.

### A plain exception becomes 3001

If a flow raises an exception other than `ProcessingError` or `StructuredError` (`ValueError`, `KeyError`, and so on), the error code is 3001 `NodeExecutionFailed`. The message contains the original exception's text. In v1, this case gave 999.

### Convert errors in one place with @flow(error_code=, error_message=)

If you give `@flow` an `error_code` and an `error_message`, a plain exception raised from the flow body is converted to the code and message you gave. In `error_message`, `{error}` is replaced with the exception's text and `{error_type}` with the exception's class name. Other braces are left as they are.

```python title="modules/flows.py"
from rdetoolkit import flow
from rdetoolkit.types import InputPaths


@flow(error_code=7, error_message="Cannot read the sample data: {error} ({error_type})")
def pipeline(paths: InputPaths) -> None:
    raise ValueError("cannot parse bad.dat")
```

```text title="data/job.failed"
ErrorCode=7
ErrorMessage=Cannot read the sample data: cannot parse bad.dat (ValueError)
```

The combinations behave as follows.

| What you set | Error code | Message |
| --- | --- | --- |
| `error_code` and `error_message` | The code you set | The message you set |
| `error_code` only | The code you set | The original exception's text |
| `error_message` only | 3001 | The message you set |
| The body raises `StructuredError` | The `StructuredError` code | The `StructuredError` message |
| The body raises `ProcessingError` | 3007 | The `ProcessingError` message and remedy |

This conversion happens only when the Runner runs the flow. If you call `pipeline(...)` directly, for example in a test, the original exception is raised as is. A stop during the run (SIGTERM, 3004) is not converted either.

### When prepare= fails

If the input preparation function you gave with `@flow(prepare=fn)` fails, the run fails before it processes any tile. For a plain exception the error code is 3001, and the message has the form `Input preparation <function> failed (<exception type>): <exception text>`. `error_code` and `error_message` apply to a failure of the preparation function in the same way as to the body.

```text title="data/job.failed (ValueError in prepare=)"
ErrorCode=3001
ErrorMessage=Input preparation modules.flows.broken_prepare failed (ValueError): cannot split the instrument file. Remediation: Inspect the chained original exception (__cause__) and the prepare.failed run event; fix the preparation function or the files in inputdata. Preparations are plain functions - reproduce directly with pytest.
```

### v1 catch_exception_with_message is deprecated

The v1 decorator `rdetoolkit.errors.catch_exception_with_message` is deprecated. Applying it emits a `DeprecationWarning`. Its behavior does not change, and there is no plan to remove it in v2. In new code, raise `ProcessingError`. The decorator does not convert `ProcessingError`; it passes it through.

The v1 decorator turned a plain exception into a `StructuredError` with code 1 and put `Error: ` at the start of the message. When you replace the decorator with `@flow` arguments, set `error_code=1` explicitly. If you move only `error_message`, the code becomes 3001, and the `ErrorCode` in `job.failed` changes from v1.

| v1 `catch_exception_with_message` arguments | `@flow` arguments |
| --- | --- |
| `error_message="m"` | `error_code=1, error_message="Error: m"` |
| None | `error_code=1, error_message="Error: {error}"` |
| `error_code=c, error_message="m"` | `error_code=c, error_message="Error: m"` |
| `error_code=c` | `error_code=c, error_message="Error: {error}"` |

In every row, a plain exception from the body writes the same `ErrorCode` and `ErrorMessage` to `job.failed` as the v1 decorator did. If you do not need the `Error: ` prefix, you can remove it.

## Error code system

The errors that RDEToolKit itself raises are numbered in a single error catalog. The thousands digit gives the category, and every code comes with a remedy. `job.failed` and the RunReport `error.code` contain only the number.

| Range | Category | Main codes |
| --- | --- | --- |
| 1xxx | Mistakes in settings or invocation | 1001 `RunArgumentUsageError`, 1002 `ConfigLoadFailed`, 1005 `ModeInputConflict`, 1007 `AmbiguousModeInput`, 1008 `ModeInputMissing` |
| 2xxx | Mistakes in registration or declaration | 2001 `DuplicateNodeId`, 2003 `UnresolvableFlowParam`, 2005 `UnstableNodeId`, 2007 `DuplicateFlowId`, 2101 to 2105 processing skeleton validation |
| 3xxx | Failures during the run | 3001 `NodeExecutionFailed`, 3002 `NodeTypeMismatch`, 3004 `RunInterrupted`, 3005 `ArtifactPublicationFailed`, 3006 `InvoiceArtifactFailed`, 3007 `ProcessingFailed`, 3008 `RunRootBusy` |
| 4xxx | Validation failures | 4001 `InvoiceSchemaInvalid`, 4002 `MetadataDefinitionInvalid`, 4003 `RequiredArtifactMissing`, 4004 `EmptyExcelInvoice`, 4005 `SmartTableMappingInvalid`, 4007 to 4010 magic variables, 4011 to 4013 invoice custom fields |
| 5xxx | Bugs in RDEToolKit itself | 5001 `InternalInvariantViolation` |
| W1xxx | Warnings (the run does not stop) | W1001 `ModeOverriddenByFileDetection`, W1002 `EventsLogTruncated`, W1101 `TemplateSelfStateUsage`, W1102 `InterpolationDiagnostic` |

The form with an `E` prefix, such as `E2001`, is used in output for people (such as the output of `nodes lint`). The warning `W1001` and the error 1001 are different codes. The messages and remedies for every code are in the [Error catalog](/rdetoolkit/en/reference/error-catalog).

Validation errors happen before and after the flow. At the flow entry point, if the invoice does not match the invoice schema (`invoice.schema.json`), the run stops with 4001 before the flow is called, and no tile artifacts are created. After the flow, the files it wrote, such as `metadata.json`, are validated, and a problem gives 4002 or 4003.

## When a run fails partway through several tiles

ExcelInvoice, SmartTable, MultiDataTile, and RDEFormat modes process several tiles in one run. At the flow entry point, `execution.on_iteration_error` decides what happens when a middle tile fails.

- `continue`: records the failed tile and processes the remaining tiles. A run in which only some tiles fail is `partial`, and `job.failed` is not written.
- `fail_fast`: stops the run at the first failed tile. The run is `failed`, and `job.failed` is written.

At the flow entry point, the default is `continue`. However, if the v1-style `data/tasksupport/rdeconfig.yaml` is loaded, it starts from `fail_fast` (`continue` only with `multidata_tile.ignore_errors: true`). Most real structuring processes have `data/tasksupport/rdeconfig.yaml`, so in many cases the effective value is `fail_fast`.

You can write `execution.on_iteration_error` in the v2-style `rdeconfig.yaml` at the project root, or in a mapping passed to `workflows.run(flow=..., config={...})`. Writing `execution:` in the v1-style `data/tasksupport/rdeconfig.yaml` has no effect.

```yaml title="rdeconfig.yaml (project root, v2 format)"
system:
  extended_mode: MultiDataTile
execution:
  on_iteration_error: continue
```

If you run, with this setting, a flow that fails on one of two input files, the exit code is 2 (`partial`) and `job.failed` is not written. With `fail_fast`, the exit code is 1 and `job.failed` is written. For setting examples and what happens when every tile fails, see [What is MultiDataTile mode](/rdetoolkit/en/usage/mode/mode_multidatatile).

## Run results and exit codes

At the flow entry point, the run result is one of three `RunReport.status` values.

| `status` | Meaning | `job.failed` | Exit code of `rdetoolkit run` |
| --- | --- | --- | --- |
| `success` | Every tile succeeded | Not written | 0 |
| `partial` | Some tiles failed with `continue` | Not written | 2 |
| `failed` | Failure (a failure with `fail_fast`, every tile failed, a settings or validation error, and so on) | Written | 1 |

When `REF` is invalid and the flow cannot be loaded, `rdetoolkit run` ends with exit code 3. The exit code and the error code in `job.failed` (such as 3001) are different things.

When you call `workflows.run(flow=...)` from Python, a failure or a partial failure does not raise an exception, and a RunReport is returned. To reflect the result in the process exit code, pass `exit_on_failure=True` or use `report.exit_code`.

```python title="main.py"
from rdetoolkit import workflows

from modules.flows import pipeline

if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

With `exit_on_failure=True`, the run writes the RunReport, `job.failed`, and the completed artifacts, and then ends the process with 1 on failure and 2 on partial failure.

### When the run is stopped or runs concurrently

If the process is stopped with SIGTERM during a run, `job.failed` gets `ErrorCode=3004` (`RunInterrupted`), and the RunReport is written too. The artifacts of completed tiles remain. In v1, the process simply ended, leaving neither `job.failed` nor any record.

If you start two runs on the same `data/` at the same time, the run that starts later stops with 3008 (`RunRootBusy`) without writing anything. Wait for the first run to finish, or use a different `data/`.

## What changes and what stays the same with a v1 callback

When you run a v1-style callback with `workflows.run(custom_dataset_function=...)` or `rdetoolkit run --legacy`, the v1 failure contract is kept.

- On failure, the run writes `data/job.failed` and then ends with exit code 1.
- With several tiles, the run stops at the first failure. Only MultiDataTile mode with `multidata_tile.ignore_errors: true` skips failed tiles and continues.
- The code and message of `StructuredError(emsg, ecode)` go into `job.failed` as they are.
- The traceback written to standard error and the `traceback:` setting are available only with the v1 entry point ([Compatibility with the legacy traceback feature](/rdetoolkit/en/usage/structured_process/traceback)).
- `data/logs/rdesys_<timestamp>.log` is written.

The results differ from v1 in the following points.

- If the callback raises a plain exception, the error code is 3001 instead of 999. The message has the form `Dataset callback <module>.<function> failed (<exception type>): <exception text>`, followed by the remedy.
- The invoice contents are validated after the callback is called, so that the callback can fill in required invoice fields. If the invoice still does not match the schema, the run fails with 4001 after the callback. The check that the files exist (4003) and the validation of the schema itself (4001) still happen first.

In ExcelInvoice and SmartTable modes, the contents of the uploaded invoice are not validated first at the flow entry point either, because the row values fill in the invoice. Other differences are collected in [Cases where results differ from v1](/rdetoolkit/en/migration/differences).

## Checking the result

After you fix the error, check in this order.

```bash
rdetoolkit doctor --ref modules.flows:pipeline           # check the inputs, the configuration, and the flow arguments
rdetoolkit run modules.flows:pipeline --validate-only    # check that the run passes invoice validation
rdetoolkit run modules.flows:pipeline                    # run it
rdetoolkit report explain data/logs/run_report_<run_id>.json  # if it fails, see the cause
```

The run succeeded if `rdetoolkit run` ends with exit code 0 and `data/job.failed` does not exist.

## Troubleshooting checklist

### Before running

- [ ] `inputdata`, `invoice`, and `tasksupport` have the files they need (you can check with `rdetoolkit doctor`)
- [ ] The settings file has no mistyped keys (unknown keys give 1002)
- [ ] `invoice.json` matches `invoice.schema.json` (you can check with `rdetoolkit run REF --validate-only` or `rdetoolkit validate invoice`)
- [ ] The flow parameters have reserved-type annotations (you can check with `rdetoolkit doctor --ref`)

### When an error occurs

- [ ] Look up the error code in `data/job.failed` in the [Error catalog](/rdetoolkit/en/reference/error-catalog) and read the remedy
- [ ] Use `rdetoolkit report explain` to see the failed tile, node, and source line
- [ ] In modes with several tiles, use `rdetoolkit report diagnose` to check which tile failed

## Next steps

- [Find the cause with the diagnostic commands](/rdetoolkit/en/usage/diagnostics)
- [How error codes work](/rdetoolkit/en/concepts/error-codes)
- [Error catalog](/rdetoolkit/en/reference/error-catalog)
- [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports)
- [What is MultiDataTile mode](/rdetoolkit/en/usage/mode/mode_multidatatile)
