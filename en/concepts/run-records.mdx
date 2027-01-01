---
title: "Run records: call log, RunReport, and events"
slug: concepts/run-records
sidebar:
  label: Run records
---

Each time it runs, the v2 Runner writes "what happened" to files. At the center is the call log, which records each `@node` call one by one, and the RunReport and the event log are built from it. A failed run also writes a failure diagnostics file for investigating the cause. This page explains the content of each record and which record to use for what.

Records do not control the run. Flows and nodes behave the same whether or not there are records.

## Files that are recorded

| File | Contents | Kept across runs |
|----------|------|----------------------|
| `data/logs/run_report_<run_id>.json` | The result of the whole run (RunReport) | Kept |
| `data/logs/events_<run_id>.jsonl` | Events during the run, one per line | Kept |
| `data/logs/iterations/iteration_<n>.json` | All fields of the call log of tile `n` | Removed when the next run starts iterating |
| `data/logs/diagnostics_<run_id>.json` | The failed phase and the exception chain (failure diagnostics file) | Kept. Written only by a failed run |
| `data/job.failed` | The failure notice for the RDE platform | Written only when the run is `failed` |

`<run_id>` is a 32-digit hexadecimal string assigned to each run. `rdetoolkit run` also prints the same RunReport as JSON to standard output. The flow entry point does not write `rdesys_*.log`. The contents of `data/logs/` are outside v1's artifact contract.

```mermaid
flowchart LR
    N["@node call"] --> C["Call log<br/>(CallLogRecorder)"]
    C --> I["iterations/iteration_n.json"]
    C --> R["run_report_run_id.json"]
    C --> E["events_run_id.jsonl"]
    R --> J["job.failed<br/>(only when failed)"]
    R --> G["rdetoolkit report trace"]
    R --> D["diagnostics_run_id.json<br/>(only on failure)"]
```

## Call log (`NodeCallRecord`)

When `@node` is called while the Runner runs, one `NodeCallRecord` is created for each call.

| Field | Contents |
|------------|------|
| `call_id` | The call id in the form `<node id>#<seq>` (for example, `main.normalize#2`) |
| `node_id` | The node id |
| `parent_flow` | The id of the `@flow` that directly encloses the call |
| `seq` | The sequence number across the whole run. It keeps increasing across tiles |
| `iteration_index` | The number of the tile the call belongs to |
| `started_at` | The start time of the call (ISO 8601, UTC) |
| `duration_ms` | The duration (milliseconds) |
| `status` | `completed` or `failed` |
| `inputs` | A type summary for each argument name |
| `outputs` | A type summary of the return value (per element for a tuple) |
| `error` | The exception type name and message on failure |

`seq` is assigned in the order in which calls finish. When a node calls another node, the inner node gets its number first.

For an ordinary flow, `parent_flow` is the same value as `flow_id` in the RunReport. When a flow calls another flow, the `parent_flow` of the nodes called in the inner flow is the id of the inner flow. When a processing skeleton (`ProcessingTemplate`) runs, the `parent_flow` of the slot and hook records is `null` (because `__flow__` does not go through `@flow`; the `flow_id` of the RunReport is the class's `<module name>.<class name>`).

A type summary (each element of `inputs` and `outputs`) has the type name `type_name` and `repr_head`, the beginning of the value's `repr`. By default, `repr_head` keeps the first 80 characters. If you do not want to keep the content of values, you can turn it off in v2-style configuration (such as `rdeconfig.yaml` at the project root). A `provenance` section written in the v1-style `data/tasksupport/rdeconfig.yaml` does not become a Runner setting and goes under `custom`.

```yaml
provenance:
  repr_head: "off"     # on (default) | off
  repr_head_len: 80
```

The call log records only the order of calls, durations, success or failure, and types. It does not track the identity of values, so the record does not show whether the return value of one node became an argument of another node. The setting key is named `provenance`, but it is not a feature that records data lineage.

`iterations/iteration_<n>.json` contains all `NodeCallRecord` entries of the tile with all their fields. The top level of the file has the following fields.

| Field | Contents |
|---|---|
| `schema_version` | The format version of this file. Currently `"1"` |
| `run_id` | The id of the run that wrote this file |
| `iteration_index` | The tile number |
| `status` | `completed` or `failed` |
| `call_records` | The list of `NodeCallRecord` entries |
| `outputs` | The type summary of the flow's return value |
| `error` | The error when the tile failed |

The next run overwrites this file for each tile number. Check whether `run_id` matches the RunReport to see which run the file belongs to. `rdetoolkit report diagnose` also does this check before it uses the details.

```json title="data/logs/iterations/iteration_0.json (excerpt)"
{
  "schema_version": "1",
  "run_id": "<run_id>",
  "iteration_index": 0,
  "status": "completed",
  "call_records": [
    {
      "call_id": "rdetoolkit.nodes.io.read_csv_with_header#1",
      "node_id": "rdetoolkit.nodes.io.read_csv_with_header",
      "parent_flow": "main.pipeline",
      "seq": 1,
      "iteration_index": 0,
      "started_at": "2026-11-11T16:21:15.791909+00:00",
      "duration_ms": 4.49,
      "status": "completed",
      "inputs": {
        "path": {
          "type_name": "pathlib.PosixPath",
          "repr_head": "PosixPath('data/inputdata/s1.csv')"
        }
      },
      "outputs": [
        {
          "type_name": "pandas.core.frame.DataFrame",
          "repr_head": "   x  y\n0  1  2\n1  2 -8"
        }
      ],
      "error": null
    }
  ]
}
```

## RunReport

The RunReport is the result of the whole run. It is the return value of `run(flow=...)` and is also saved to `data/logs/run_report_<run_id>.json`.

| Field | Contents |
|------------|------|
| `schema_version` | The schema version. Currently `"2"` |
| `run_id` | The run id |
| `status` | One of `success`, `partial`, or `failed` |
| `flow_id` | The id of the flow that ran |
| `mode` | The name of the decided mode (lowercase) |
| `started_at` | The start time |
| `duration_ms` | The duration (milliseconds) |
| `config_digest` | The digest of the configuration actually used (`sha256:...`) |
| `iterations` | The list of results for each tile |
| `warnings` | The list of warnings |
| `error` | The error when the whole run is `failed` |

Each element of `iterations` has `index`, `datatile_id`, `status`, `node_calls`, `error`, `title`, `target`, and `stacktrace`. `node_calls` is a summary of the call log and contains only `call_id`, `node_id`, `seq`, `status`, and `duration_ms`. When you need `parent_flow` or the type summaries, read `iterations/iteration_<n>.json`.

`error` has `code`, `name`, `message`, `remediation`, and `call_id`. `code` is the number in the error catalog. For the list, see the [Error catalog](/rdetoolkit/en/reference/error-catalog).

### Exit codes

The exit code is decided by `status`.

| `status` | `exit_code` |
|----------|-------------|
| `success` | 0 |
| `failed` | 1 |
| `partial` | 2 |

`rdetoolkit run` uses this value as its exit code. For a wrong argument or a flow that is not found, it ends with exit code 3 as a usage error.

In the Python API, you can read the same value from `RunReport.exit_code` (it is not included in the JSON). With `run(flow=..., exit_on_failure=True)`, the process ends with the same exit code on `failed` and `partial`.

### `config_digest`

`config_digest` is the sha256 of the configuration actually used, with its keys sorted and serialized as UTF-8 JSON without whitespace. Reordering the keys in YAML does not change the value. The order of lists and the types of values are distinguished.

:::note[Compatibility with 2.0.0rc1]
The calculation of `config_digest` changed in 2.0.1. The digest in a RunReport written by 2.0.0rc1 does not match the value in 2.0.1, so `rdetoolkit repro export` rejects that RunReport (exit code 3). Even with the same configuration, rerun with 2.0.1 to recreate the RunReport.
:::

## Event log

`events_<run_id>.jsonl` is a file that lists what happened during the run as JSON, one event per line. The first line is a `run.meta` line with information about the run, followed by these events:

| Event | When it is written |
|---|---|
| `run.started`, `run.completed` | The start and end of the run |
| `prepare.started`, `prepare.completed`, `prepare.failed` | The start and end of the `@flow(prepare=...)` preprocessing |
| `iteration.started`, `iteration.completed` | The start and end of a tile |
| `node.invocation_started`, `node.invocation_finished` | Just before the node body starts and just after it returns (written during the run) |
| `node.argument_rejected` | When a node argument is rejected with `execution.type_check: strict` |
| `node.started`, `node.completed`, `node.failed` | After the flow returns, one per call from the call log |
| `warning` | When a warning (W1001, W1002, and so on) is raised |

### Events written during the run and events written afterward

`node.invocation_started` is written just before the node body starts and is flushed to the file immediately. When the body returns or raises an exception, the matching `node.invocation_finished` is written. For this reason, even if the process is killed in the middle of a long node, the event log shows which node was running.

```json title="Example payload of node.invocation_finished"
{"invocation_id": "inv-1", "iteration_index": 0, "outcome": "completed", "call_id": "rdetoolkit.nodes.io.read_csv_with_header#1", "duration_ms": 1.60}
```

`invocation_id` is a number unique within the run. When a node calls another node, `parent_invocation_id` points to the outer call. `call_id` is the `call_id` in the call log when the call was recorded.

On the other hand, `node.started`, `node.completed`, and `node.failed` are written from the call log in `seq` order after the flow of each tile returns. The `timestamp` of each line is the time it was written, so check the time a node ran in `started_at` of the call log, not in `node.*`.

`node.argument_rejected` records the id of the node whose argument was rejected by the type check, the argument name, the expected type, and the actual type name. The value itself is not recorded. The body of a node whose argument was rejected is not called, so the node is not recorded in the call log.

### Event log limit

The event log has a limit of 64 MiB per run. When the log is about to exceed the limit, the Runner writes a `warning` for W1002 (`EventsLogTruncated`) once and also prints one line to standard error. After that, events starting with `node.` are not written for that run. Events for `run.*`, `prepare.*`, `iteration.*`, and `warning` are still written, so the overall flow of the run remains.

The RunReport is built not from the event log but from the tile results and the call log that the Runner holds. The event log is an output for observation, and a failure to write it does not change the RunReport.

## Failure diagnostics file

Only a failed run writes `data/logs/diagnostics_<run_id>.json` next to the RunReport. While the RunReport records "what failed", this file records "in which phase, which exception, and on which source line".

| What it records | Example |
|---|---|
| The failed phase (`phase`) | `config_load`, `mode_resolution`, `pre_validate`, `tile_prepare`, `node_execution`, `node_argument_validation`, `artifact_publish`, `post_validate`, `finalize` |
| The published error code | `3001` |
| The exception type, and the exception chain linked by `__cause__` / `__context__` | `KeyError` |
| The source location where the exception occurred | `main.py:10 in pipeline` |
| The tile, node, call, and artifact, when known | `iteration 0`, `main.parse#1` |

Stack frames record only the file, the line number, and the function name. Local variables, argument values, and environment variables are not recorded. Exception messages are recorded, so if you raise an exception with an input value in its message, that value also stays in the file. Files outside the project and `sys.path` are written as `<external>/<file name>`, and absolute paths do not remain.

The `format` of this file is `rdetoolkit.failure-diagnostics`, and it has its own `schema_version: "1"`, separate from the RunReport. Reading it with `rdetoolkit report explain` is easier than reading it directly.

```bash
rdetoolkit report explain data/logs/run_report_<run_id>.json
```

If this file cannot be written, the result of the run does not change. [Diagnostics](/rdetoolkit/en/usage/diagnostics) explains how to use it, and the [Diagnostics JSON schema](/rdetoolkit/en/reference/diagnostics) explains its format.

## `job.failed`

`data/job.failed` is the file that tells the RDE platform that the structuring process failed. It is written only when the whole run is `failed`, and not on `partial` or `success`. It is also not written by a `--validate-only` run. A later successful run does not remove the `job.failed` that a previous run wrote, so check the result in the latest RunReport.

```text title="data/job.failed"
ErrorCode=3001
ErrorMessage=Node execution failed for call main.count_lines#5: cannot parse Remediation: ...
```

The format is the same as v1. `ErrorCode` contains `error.code` of the RunReport. When a flow or a node raises `StructuredError(emsg, ecode)`, its `ecode` and `emsg` go in as they are.

## View the call log

`rdetoolkit report trace` shows the order of calls for each tile from the RunReport. The heading of the output is "Call Sequence", and it is not a data flow graph. You can pass `json` (the default), `mermaid`, or `html` to `--format`.

```bash
rdetoolkit report trace data/logs/run_report_<run_id>.json --format mermaid
```

```text title="Example output"
flowchart TB
    %% Call Sequence
    subgraph tile_0["Tile 0: completed"]
        call_0_0["1. rdetoolkit.nodes.io.read_csv_with_header#1 (rdetoolkit.nodes.io.read_csv_with_header) - completed, 1.952917082235217 ms"]
        call_0_1["2. rdetoolkit.nodes.structured.save_csv#2 (rdetoolkit.nodes.structured.save_csv) - completed, 1.9446669612079859 ms"]
        call_0_0 -->|seq| call_0_1
    end
```

The arrows show the order of calls (`seq`), not the passing of values. For how to read and use the RunReport, see [Using RunReports](/rdetoolkit/en/usage/run-reports). For all fields of the schema, see the [RunReport reference](/rdetoolkit/en/reference/run-report).

## What to read next

- [Using RunReports](/rdetoolkit/en/usage/run-reports)
- [Diagnostics](/rdetoolkit/en/usage/diagnostics)
- [Investigate a failed run](/rdetoolkit/en/tutorials/debugging)
