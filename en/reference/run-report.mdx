---
title: RunReport / events schema
slug: reference/run-report
---

This page lists the fields and event names of the RunReport (`schema_version` `"2"`), the per-tile detail files (`schema_version` `"1"`), and the event log (`schema_version` `"1"`) that the Runner writes for each run. Use it when you read the run records with your own scripts, or when you check what a record means. For the concepts of what is recorded where, see [Run records: call log, RunReport, and events](/rdetoolkit/en/concepts/run-records). For the steps to check and reproduce a run, see [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports). The diagnostics file written on failure is described in [Diagnostics schema](/rdetoolkit/en/reference/diagnostics).

## Output files

For each run, the Runner writes the following files to `data/logs/`. `run(flow=...)` and `run(custom_dataset_function=...)` both go through the same Runner, so the files are written for either entry point. `rdetoolkit run REF --validate-only` also writes the RunReport and the event log.

| File | Content |
| --- | --- |
| `run_report_<run_id>.json` | The RunReport for the whole run. Written when the run ends |
| `events_<run_id>.jsonl` | A log of the events during the run, appended one per line |
| `iterations/iteration_<index>.json` | Details for each tile. Written each time a tile finishes |
| `diagnostics_<run_id>.json` | The diagnostics file, written only by a failed run ([Failure diagnostics file](/rdetoolkit/en/reference/diagnostics#failure-diagnostics-file)) |

`run_report_*`, `events_*`, and `diagnostics_*` remain across runs. `iterations/` is emptied before the tile iterations start, so the detail files of an earlier run do not remain.

`run(flow=...)` returns the RunReport as a Python object (`rdetoolkit.report.run_report.RunReport`), and `rdetoolkit run REF` writes the same content as JSON to standard output. The API is in [rdetoolkit.report](/rdetoolkit/en/rdetoolkit/report).

## RunReport

The following example is the RunReport of a run in which the second node call raised `ValueError` (paths and long text are shortened).

```json title="Example of run_report_<run_id>.json"
{
  "schema_version": "2",
  "run_id": "5b5ea49f19784c87822800fe809ef38b",
  "status": "failed",
  "flow_id": "flows.pipeline",
  "mode": "invoice",
  "started_at": "2026-11-21T02:07:42",
  "duration_ms": 5.66,
  "config_digest": "sha256:b8d2bdd4…",
  "iterations": [
    {
      "index": 0,
      "datatile_id": "sample",
      "status": "failed",
      "node_calls": [
        {"call_id": "flows.ok#1", "node_id": "flows.ok", "seq": 1, "status": "completed", "duration_ms": 0.04},
        {"call_id": "flows.parse#2", "node_id": "flows.parse", "seq": 2, "status": "failed", "duration_ms": 0.03}
      ],
      "error": {
        "code": 3001,
        "name": "NodeExecutionFailed",
        "message": "Node execution failed for call flows.parse#2: cannot parse sample Remediation: …",
        "remediation": "Inspect the chained original exception (__cause__) …",
        "call_id": "flows.parse#2"
      },
      "title": "toy dataset",
      "target": "data/inputdata/sample.txt",
      "stacktrace": "Traceback (most recent call last): …"
    }
  ],
  "warnings": [
    {"code": 3001, "message": "1 iteration(s) failed", "failed_count": 1}
  ],
  "error": {
    "code": 3001,
    "name": "NodeExecutionFailed",
    "message": "Node execution failed for call flows.parse#2: cannot parse sample Remediation: …",
    "remediation": "Inspect the chained original exception (__cause__) …",
    "call_id": "flows.parse#2"
  }
}
```

### Top level

| Field | Type | Description |
| --- | --- | --- |
| `schema_version` | str | `"2"` |
| `run_id` | str | The run ID. Also used in the file name |
| `status` | str | One of `success`, `partial`, and `failed` |
| `flow_id` | str | The ID of the flow (or v1 callback) that ran |
| `mode` | str | The determined data registration mode. One of `invoice`, `excelinvoice`, `multidatatile`, `smarttable`, and `rdeformat`, in lowercase |
| `started_at` | str | The start time (ISO 8601) |
| `duration_ms` | float | The run time (milliseconds) |
| `config_digest` | str | The digest of the effective configuration: `sha256:` followed by 64 hexadecimal digits |
| `iterations` | list | A summary per tile. See "Elements of iterations" below |
| `warnings` | list | A summary of warnings |
| `error` | object \| null | The error that ended the run, when `status` is `failed`. Otherwise `null` |

`status` is determined by the following rules.

- `success` if no tile failed.
- With `on_iteration_error` set to `fail_fast`, `failed` if even one tile fails (even when the earlier tiles succeeded).
- With `continue`, `partial` if only some tiles fail. At the flow entry point, `failed` if every tile fails. The v1 entry point keeps the v1 contract and gives `partial` even when every tile fails.
- If the run fails before tile processing (loading the settings, detecting the mode, the invoice pre-validation, and so on), it is `failed` and `iterations` is empty.
- If the run fails in the validation after all tiles are processed (`post_validate`: 4001, 4002, 4003), it is also `failed`, but the summaries of the processed tiles and node calls remain in `iterations`.

`config_digest` is the SHA-256 of a UTF-8 string made by converting the effective configuration to JSON, sorting the keys at every level, and removing whitespace from the separators. For `system.extended_mode` and `system.magic_variable`, it also records whether the value was set explicitly. `rdetoolkit repro export` uses this value to check the configuration.

If any tile failed, `warnings` contains one element with `code` 3001, `message`, and `failed_count`. Warning codes such as W1001 do not go into `warnings`; they appear in the event log and on standard error.

### Elements of iterations

Each element of `iterations` is a dict. When you read it from Python, access it by key, as in `report.iterations[0]["status"]` (attribute access does not work).

| Key | Type | Description |
| --- | --- | --- |
| `index` | int | The tile number (starting at 0) |
| `datatile_id` | str | The data tile ID: the name of the tile's first input file without the extension. If there is no input file, the string form of `index` |
| `status` | str | `completed` or `failed` |
| `node_calls` | list | A summary of the `@node` calls recorded for this tile |
| `error` | object \| null | The error, when the tile failed |
| `title` | str | The title used in the v1-format status |
| `target` | str \| null | The input target used in the v1-format status |
| `stacktrace` | str \| null | The Python traceback, when the tile failed |

Each element of `node_calls` has `call_id`, `node_id`, `seq` (the call order across the whole run), `status` (`completed` or `failed`), and `duration_ms`. `call_id` has the form `<node_id>#<seq>`. Only calls to functions registered with `@node` are recorded. Ordinary function calls inside a flow are not.

### Error object

The top-level `error` and a tile's `error` are objects with the following keys.

| Key | Type | Description |
| --- | --- | --- |
| `code` | int | The error code. A number from the [Error catalog](/rdetoolkit/en/reference/error-catalog), or a code given with `StructuredError` or `@flow(error_code=...)` |
| `name` | str | The error name (such as `NodeExecutionFailed`). For a `StructuredError`, `"StructuredError"` |
| `message` | str | The message. For a catalog error, the remedy is appended after `Remediation:` |
| `remediation` | str | The remedy. Not set for a `StructuredError` |
| `call_id` | str | The ID of the failed `@node` call. `unknown` if it cannot be identified |

An exception raised in a flow is converted as follows.

| Exception raised | `code` and `message` |
| --- | --- |
| `StructuredError(emsg, ecode)` | `ecode` and `emsg` are used as they are |
| `ProcessingError(message, remediation=...)` | 3007 `ProcessingFailed`. `message` is `<message> Remediation: <remediation>`, and `remediation` is that text |
| A catalog error (`RdeError`) | Its code and name |
| Any other exception (with `@flow(error_code=..., error_message=...)`) | The code and message you gave |
| Any other exception | 3001 `NodeExecutionFailed`. Inside a node, `Node execution failed for call <call_id>: <exception text>`; in the flow body, `call unknown`. In the body of a v1 callback, `Dataset callback <module>.<qualname> failed (<exception type>): <exception text>` |

## Per-tile detail files

`iterations/iteration_<index>.json` holds the details written each time a tile finishes. `report diagnose` and `report explain` use this file as evidence only when its `run_id` matches the RunReport.

| Key | Type | Description |
| --- | --- | --- |
| `schema_version` | str | `"1"` |
| `run_id` | str | The ID of the run that wrote this file. It prevents mixing the file up with an older RunReport when a later run overwrites the file with the same number |
| `iteration_index` | int | The tile number |
| `status` | str | `completed` or `failed` |
| `call_records` | list | The records of node calls (table below) |
| `outputs` | list | A summary of the tile's outputs |
| `error` | object \| null | The tile's error (the same shape as the [Error object](#error-object)) |

Each element of `call_records` has the keys of a `node_calls` element plus the following keys.

| Key | Type | Description |
| --- | --- | --- |
| `parent_flow` | str | The ID of the calling flow |
| `iteration_index` | int | The tile number |
| `started_at` | str | The start time (ISO 8601, UTC) |
| `inputs` | object | A type summary per argument name |
| `outputs` | list | A type summary of the return value |
| `error` | object \| null | On failure, `type` (the exception class name) and `message` |

A type summary has `type_name` and `repr_head`. Whether `repr_head` is present, and its length, are set by `provenance.repr_head` and `provenance.repr_head_len` in the configuration ([Configuration file specification](/rdetoolkit/en/reference/config#provenance)).

## Exit codes

`RunReport.exit_code` is the exit code determined by `status`. It is not included in the JSON.

| `status` | `exit_code` |
| --- | --- |
| `success` | 0 |
| `failed` | 1 |
| `partial` | 2 |
| Anything else | 1 |

`rdetoolkit run` returns exit codes with the same mapping ([CLI reference](/rdetoolkit/en/reference/cli#run)).

## Conversion to v1-format statuses

`RunReport.to_legacy_statuses()` converts `iterations` into the shape of the JSON that the v1 entry point returns (`{"statuses": [...]}`). It creates the following element for each tile.

| v1 key | Value |
| --- | --- |
| `run_id` | `index` zero-padded to 4 digits (`"0000"`, `"0001"`, …). Not the `run_id` of the whole run |
| `status` | `success` if `completed`, otherwise `failed` |
| `mode` | `excelinvoice` becomes `Excelinvoice`, `multidatatile` becomes `MultiDataTile`, and `smarttable` becomes `SmartTableInvoice`. Other values are kept as `mode` |
| `title` | For a successful tile, `title` (or `datatile_id` if there is none). For a failed tile, `Structured Process Failed: <mode name>` |
| `error_code` | The tile's `error.code`. If the tile has no `error`, the top-level `error.code` |
| `error_message` | `error.message`, chosen the same way. For a failed tile, it is prefixed with `Error: ` |
| `stacktrace` | `stacktrace` |
| `target` | `target` |

## Event log

The first line of `events_<run_id>.jsonl` is a header line with the run's metadata.

```json title="Header line"
{"schema_version": "1", "type": "run.meta", "run_id": "…", "timestamp": 1795226862.56976}
```

From the second line on, each line is one event. Every event has the following fields.

| Field | Type | Description |
| --- | --- | --- |
| `schema_version` | str | `"1"` |
| `run_id` | str | The run ID |
| `name` | str | The event name |
| `timestamp` | float | Unix time (seconds) |
| `node_id` | str \| null | The node ID for `node.*` events. Otherwise `null` |
| `payload` | object | The content of each event |

### Event names

| `name` | When it is written | `payload` |
| --- | --- | --- |
| `run.started` | The run starts | None |
| `prepare.started` | Just before the `@flow(prepare=...)` function is called | `prepare_id` (the function's `module.qualname`) |
| `prepare.completed` | The prepare function returned normally | `prepare_id`, `duration_ms` |
| `prepare.failed` | The prepare function raised an exception | `prepare_id`, `error_type` (the exception class name), `error_msg` (the exception string) |
| `iteration.started` | A tile starts | `iteration_index` |
| `node.invocation_started` | Just before the node body runs | `invocation_id` (unique within the run), `iteration_index`, `parent_invocation_id` (the outer `invocation_id` for a nested call, otherwise `null`) |
| `node.invocation_finished` | Just after the node body ends | `invocation_id`, `iteration_index`, `outcome` (`completed` or `failed`), `call_id`, `duration_ms`. On failure, also `error_type` |
| `node.argument_rejected` | With `execution.type_check: strict`, a node argument did not match its type annotation and the call was rejected | `iteration_index`, `parameter` (the argument name), `expected_type` (the annotation string), `actual_type` (the type name of the value passed) |
| `node.started` | Written after the tile ends, one call at a time from the call log | `call_id` |
| `node.completed` | Same as above (a successful call) | `call_id`, `duration_ms` |
| `node.failed` | Same as above (a failed call) | `call_id`, `error_type`, `error_msg` |
| `iteration.completed` | A tile ends | `iteration_index`. Events written by the Runner's iteration loop also have `status` |
| `warning` | A warning occurs | `code`, `message` |
| `run.completed` | The run ends | `status` (the final state of the run) |

`node.invocation_started` and `node.invocation_finished` are written on the spot while the node runs. Even if the process is killed, you can tell which node was running when it stopped: its `node.invocation_started` has no matching `finished`. `node.started`, `node.completed`, and `node.failed` are the contents of the call log, rewritten in `seq` order after the tile ends.

The `code` of a `warning` event is the number of the warning code (`1001` for W1001).

### Size limit

The event log is limited to 64 MiB per run. When writing an event whose name starts with `node.` exceeds this, the warning W1002 `EventsLogTruncated` is recorded once, and one line is also written to standard error. After that, no more `node.*` events are written for that run. `run.*`, `prepare.*`, `iteration.*`, and `warning` events continue to be written even past the limit.

The event log is append-only and is flushed after each line. Even if a run is interrupted, the lines written up to that point remain as complete JSON. The RunReport is not built from the event log. It is built from the Runner's internal records.
