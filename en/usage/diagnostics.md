---
title: Finding the cause with the diagnostic commands
slug: usage/diagnostics
---

This page explains which command to use to find the cause when a structuring process does not work or fails. It is for readers who want to find problems before a run, who want to know what happened in which tile, which node, and which source line of a failed run, and who want scripts or AI agents to read the results mechanically.

To investigate a failed run, first run the following command.

```bash
rdetoolkit report explain data/logs/run_report_<run_id>.json
```

It shows the phase, tile, node, exception type, source file and line of the failure, and the remediation.

## Which command to use when

| When | Command | What it tells you |
| --- | --- | --- |
| Before a run | `rdetoolkit doctor` | Whether the input files, configuration, mode, invoice, and metadata definition have problems. With `--ref`, also whether the flow arguments can be injected |
| Before a run | `rdetoolkit run REF --validate-only --explain` | Which mode is selected and which files become which tile |
| Before a run | `rdetoolkit nodes lint` | Mistakes in `@node` and `@flow` declarations |
| After a failure | `rdetoolkit report explain` | Why the run failed (phase, tile, node, exception, source line) |
| After a failure | `rdetoolkit report diagnose` | A list of the failed tiles, nodes, error codes, and remediations. `--json` gives a form that is easy to share |
| After a failure | `data/logs/diagnostics_<run_id>.json` | The detailed failure record that `report explain` reads |

[Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports) explains the result summary (`report show`) and the call order (`report trace`). The tutorial [Debugging a failed run](/rdetoolkit/en/tutorials/debugging) walks you through investigating a failed run from start to finish.

## Check before a run

### Check the project with doctor

`doctor` looks for `data/` with the same rules as `rdetoolkit run` and checks the following, in this order.

1. Whether `data/inputdata/`, `data/invoice/invoice.json`, and `data/tasksupport/invoice.schema.json` exist. If one is missing, it reports 4003. If `inputdata/` is empty, it gives the warning `NoInputFiles`; if `metadata-def.json` is missing, it gives the warning `MetadataDefinitionMissing`.
2. Whether the configuration can be loaded (1002 on failure).
3. Whether the JSON can be parsed, and whether the metadata definition and invoice schema are valid definitions (4002 / 4001).
4. It runs the Runner's pre-validation (the same processing as `--validate-only`) on a temporary copy of the input, resolves the mode, and validates the invoice. If file detection overrides the configured mode, it reports W1001.
5. With `--ref`, whether the flow can be imported and whether the Runner can inject every argument.
6. With `--module`, the findings of `nodes lint` for that module.

`doctor` calls neither the flow nor `prepare=`, and writes nothing to the project. However, it imports the modules given by `--ref` and `--module`, so the top-level code of those modules runs.

```bash
rdetoolkit doctor
```

```text
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
```

As the second line says, a passing `doctor` does not guarantee that processing succeeds, because it does not run the flow.

If you forgot a type annotation on a flow argument, `--ref` finds it.

```bash
rdetoolkit doctor --ref modules.bad:needs_threshold
```

```text
doctor: failed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
error: flow.signature: The Runner cannot inject every flow parameter.
  Remediation: Annotate the parameter with one of the reserved types (InputPaths, OutputContext, RdeConfig, InvoiceData, IterationInfo) or give it a default value.
```

If there are only warnings, the exit code is 0. With `--strict`, warnings also count as failures (exit code 1). In CI, add `--strict`.

```bash
rdetoolkit doctor --strict
```

```text
doctor: warning (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
warning: inputs.files [data/inputdata]: inputdata/ contains no file, so the run would process no input data.
  Remediation: Add the input files to inputdata/, or pass --strict in CI to fail on this warning.
```

### See the processing plan with run --validate-only --explain

`--validate-only --explain` explains which mode is selected for the current input and which files become which tile. It does not import your modules, calls neither `prepare=` nor the flow, and writes no files. An output example is in [Using the CLI](/rdetoolkit/en/usage/cli#check-before-you-run). The output of `--format json` is a different format from the shared JSON described on this page.

### Find declaration mistakes with nodes lint

`nodes lint` imports the modules given by `--module` and checks the declarations of the registered nodes and flows. It reports duplicate node ids (2001), unstable ids of nodes defined inside a function (2005), duplicate reserved types (2006), mistakes in processing skeleton declarations (2101 to 2105), arguments without type annotations (`MissingTypeAnnotation`), and more.

```bash
rdetoolkit nodes lint --module modules.bad
```

```text
Missing type annotation: modules.bad.load.path
E2005 unstable node id modules.bad.factory.<locals>.inner. Move the node function to module scope or pass a stable explicit id via @node(id=...).
```

If there are findings, the exit code is 3. `nodes lint` does not find flow arguments that cannot be injected (2003); use `doctor --ref` for that.

## Investigate after a failure

### See the line that caused it with report explain

`report explain` reads the RunReport and, next to it, the failure diagnostics file, the details in `iterations/`, and the event log, and explains why the run failed. It writes no files. Here is an example of a run in which a `ValueError` occurred inside a node.

```bash
rdetoolkit report explain data/logs/run_report_<run_id>.json
```

```text
run_id: 567dca7314fc43e7b42c42f7edc6e1df
status: failed (1 of 1 iterations failed)
mode: invoice
flow: modules.flows.plain

failure 1 of 1 (from the failure diagnostics):
  phase: node_execution
  iteration: 0 (input: sample)
  node: modules.flows.parse
  call_id: modules.flows.parse#1
  error: 3001 NodeExecutionFailed
  exception: ValueError
  location: modules/flows.py:15 in parse
  reason: ValueError: cannot parse sample.csv
  remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.

files:
  run report: data/logs/run_report_567dca7314fc43e7b42c42f7edc6e1df.json
  failure diagnostics: data/logs/diagnostics_567dca7314fc43e7b42c42f7edc6e1df.json (verified)
  iteration 0 detail: data/logs/iterations/iteration_0.json (verified)
  events: data/logs/events_567dca7314fc43e7b42c42f7edc6e1df.jsonl
```

Read it as follows.

- `phase` is the stage of the run that failed (for the values, see [Failure diagnostics file](#failure-diagnostics-file)).
- `iteration` and `node` are the tile and node that failed. For a failure outside a node, such as an exception raised directly in the flow body, it shows `node: not recorded`.
- `location` is the source file and line where the failure started. Lines in your project code are preferred over lines inside rdetoolkit.
- `reason` is the deepest exception in the exception chain and its message.

If the invoice does not match the schema, the run fails before the flow is called, so the output shows `phase: pre_validate`, `iteration: none (the failure belongs to the run)`, and `artifact: invoice/invoice.json`, and `reason` shows the items that do not match the schema.

`--iteration N` explains only tile N, and `--full-traceback` adds every recorded frame (file, line, function). The text output includes the exception message. `--format json` does not copy the exception message.

If there is no diagnostics file (for an old run, or when only the RunReport was copied elsewhere), the command explains from the RunReport alone and says that the diagnostics file is not available. When you move a RunReport, move the files in the same directory with it. The command gives no cause for a successful run.

### List the failures with report diagnose

`report diagnose` shows the failures recorded in the RunReport as tile, node, call id, error code, and catalog remediation. It does not show exception messages or argument values, so the result is easy to hand to other people or scripts.

```bash
rdetoolkit report diagnose data/logs/run_report_<run_id>.json
```

```text
run_id: 567dca7314fc43e7b42c42f7edc6e1df
status: failed
iteration 0: modules.flows.parse#1: NodeExecutionFailed (3001)
  Remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.
```

With `--json`, it prints the [shared JSON](#shared-json-shape) with `failures` and `evidence` added.

```json title="report diagnose --json (excerpt)"
{
  "command": "report diagnose",
  "status": "failed",
  "failures": [
    {
      "iteration_index": 0,
      "node_id": "modules.flows.parse",
      "call_id": "modules.flows.parse#1",
      "code": 3001,
      "name": "NodeExecutionFailed",
      "message": "Node execution failed for call {call_id}: {reason}",
      "remediation": "Inspect the chained original exception (__cause__) and the call-log entry for the failing call; ...",
      "redacted": [],
      "source": "report"
    }
  ],
  "evidence": {
    "events": { "path": "events_<run_id>.jsonl", "flags": [], "verified_records": 9 },
    "iterations": [
      {
        "iteration_index": 0,
        "iteration_detail": { "path": "iterations/iteration_0.json", "state": "verified", "flags": [] }
      }
    ]
  },
  "format": "rdetoolkit.diagnostics",
  "schema_version": "1",
  "truncated": false
}
```

`message` stays as the error catalog template (with placeholders such as `{call_id}` unfilled). `evidence` shows whether the `iterations/` details and the event log next to the RunReport belong to the same run. A `state` of `verified` means they belong to the same run; files from another run give `mismatched`, and missing files give a value such as `missing`.

`report diagnose` exits with code 0 when it can read the report, even if the run failed. To detect failures in CI, add `--fail-on-error`, which exits with code 1 when the report records a failure.

## Failure diagnostics file

For a failed run, the Runner writes `data/logs/diagnostics_<run_id>.json` next to the RunReport. It is a document separate from the RunReport, with `format: "rdetoolkit.failure-diagnostics"` and `schema_version: "1"`. It is not written for a successful run. `report explain` reads this file to build its explanation.

For each failure, the file records the following.

- `phase`: The stage that failed. One of `config_load` (loading the configuration), `mode_resolution` (resolving the mode, including `prepare=`), `pre_validate` (validation before the flow is called), `tile_prepare` (preparing the tile and injecting the flow arguments), `node_execution` (the flow or the v1 callback raised an exception), `node_argument_validation` (strict type checking rejected a node argument), `artifact_publish` (stages such as the raw copy, thumbnails, and the invoice), `post_validate` (validation of the invoice and metadata after the flow), or `finalize` (writing the RunReport and `job.failed`).
- `code`, `name`, `message`: The same error as `error` in the RunReport and in `job.failed`. `category` is one of `config`, `registry`, `execution`, `validation`, or `internal`, from the thousands digit; a `StructuredError` code gives `structured_error`.
- `iteration_index`, `node_id`, `call_id`, `artifact_path`: These have a value only when it is known, and are `null` otherwise. They are never filled in by guessing.
- `location`: The frame (file, line, function) where the failure started.
- `exception` and `causes`: The exception that caused the failure and its `__cause__` / `__context__` chain.

A frame records only `file`, `line`, and `function`. The file does not contain local variables, source lines, argument values, environment variables, or input data. File paths are relative to the project, or relative to `sys.path`, such as `rdetoolkit/...`. On the other hand, exception messages are saved as raised (up to 2000 characters each), so they may contain paths or values that your code or a library put in the message. Check the content of this file before you give it to anyone outside your organization.

The record limits are 200 diagnostics, 64 frames per exception counted from the innermost, and 8 exceptions per chain.

## Find the node that was running

Events such as `node.started` and `node.completed` are written from the call records after a tile finishes. Separately, the Runner writes `node.invocation_started` to the event log `events_<run_id>.jsonl` just before a node body runs, and `node.invocation_finished` when the body returns (or raises an exception). Each line is flushed to disk as it is written.

So even if the process is killed in the middle of a long run or crashes from running out of memory, the log keeps which node was running. A `node.invocation_started` without a `node.invocation_finished` is the last node confirmed to be running. Note that this is not evidence that the node is the cause.

`node.invocation_finished` has `call_id`, `duration_ms`, and `outcome` (`completed` or `failed`), and can be linked to the call records in the RunReport.

## Shared JSON shape

`nodes lint --json`, `doctor --format json`, `report diagnose --json`, `report explain --format json`, and `repro inspect --format json` each write exactly one JSON document of the same shape to standard output. Scripts and AI agents can read the result without parsing text meant for people.

| Key | Content |
| --- | --- |
| `format` | `"rdetoolkit.diagnostics"` |
| `schema_version` | `"1"`. Readers should check this value. They can ignore unknown keys that are added |
| `producer` | The name and version of the rdetoolkit that wrote the output |
| `command` | One of `"nodes lint"`, `"doctor"`, `"report diagnose"`, `"report explain"`, or `"repro inspect"` |
| `status` | `"failed"` if there is an error finding, `"warning"` if there is a warning, and `"passed"` otherwise |
| `diagnostics` | An array of findings. Each element has `code` (a catalog integer, or `null`), `severity` (`error`, `warning`, or `info`), `name`, `message`, `remediation`, `subject`, and, when needed, `location` |
| `truncated` | `true` when an array was cut at its limit |
| `source` | For `report diagnose` and `report explain`, the format of the report that was read (`{"format": "rdetoolkit.run-report", "schema_version": "2"}`) |

Each command adds keys. For example, `doctor` adds `checks` (the `check_id`, `status`, and `path` of each check), `data_root`, `mode`, `config`, `flow_executed` (always `false`), and `strict`. For the definition of each key, see the [Diagnostics JSON reference](/rdetoolkit/en/reference/diagnostics).

This format is designed not to leak research data or credentials.

- No key copies exception messages, tracebacks, local variables, environment variables, argument values, values from the invoice or input files, or configuration values. `message` stays as the catalog template, with placeholders such as `{reason}` unfilled.
- The output contains node, flow, and call ids, module names, run ids, and relative paths. It does not contain absolute paths or input file names.
- `diagnostics`, `failures`, and `evidence.iterations` each keep only their first 200 entries. When an array is cut, `truncated` becomes `true`. `status` and the exit code are based on all findings.

These rules apply only to the JSON on standard output. The text output, the RunReport, the logs, the failure diagnostics file, `job.failed`, and the `repro export` zip contain raw text and paths. Also, ids can sometimes reveal content. No command sends anything over the network. Before you paste the output into an external service, an AI agent, or an issue, read it and decide whether it may leave your organization.

## Exit codes

| Command | 0 | 1 | 3 |
| --- | --- | --- | --- |
| `doctor` | Every check passed (0 even with warnings, without `--strict`) | A check failed. With `--strict`, warnings too | `PROJECT_DIR` is not a directory, or `--format` is invalid |
| `nodes lint` | No findings | — | Findings (including warnings), or a module cannot be imported |
| `report diagnose` | Diagnosis succeeded (0 even if the run failed) | With `--fail-on-error`, a failure is recorded | The report does not exist or cannot be read |
| `report explain` | Explanation succeeded (0 even if the run failed) | — | The report does not exist, `--format` is invalid, or the tile given by `--iteration` does not exist |

Every command exits with code 2 on a command-line error (such as an unknown option).

## Current behavior to know about

The following points describe the current version. Keep them in mind when you read the results.

- The remediation you write in a `ProcessingError` (`remediation`) goes into `job.failed` and into `error.remediation` of the RunReport. `report diagnose` and `report explain` show the general remediation of catalog entry 3007 instead. Read your own remediation in `job.failed` or with `report show`.
- A custom code set with `StructuredError(ecode=...)` appears in `report diagnose` as, for example, `ExecutionError (42)`: the number as is, the name `ExecutionError`, and a general remediation. This is because custom codes can overlap catalog numbers.
- Codes 4011 to 4013 from built-in nodes such as `set_custom_fields()` are also raised internally as `StructuredError`, so `report diagnose` shows them as `ExecutionError (4011)`. The `job.failed` message says which item is wrong and how to fix it.
- When the invoice does not match the schema, `doctor` shows `Invoice schema validation failed: {reason}` with `{reason}` unfilled. To see which item is wrong, use `rdetoolkit run REF --validate-only` or `rdetoolkit validate invoice`.

For the meaning of error codes and how to fix them, see [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling) and the [Error catalog](/rdetoolkit/en/reference/error-catalog).

## Next steps

- [Debugging a failed run](/rdetoolkit/en/tutorials/debugging)
- [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling)
- [Diagnostics JSON reference](/rdetoolkit/en/reference/diagnostics)
- [Compatibility with the traceback feature](/rdetoolkit/en/usage/structured_process/traceback)
