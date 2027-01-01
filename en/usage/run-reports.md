---
title: Inspecting and reproducing run results
slug: usage/run-reports
---

This page explains how to check the results after you run a structuring process, and how to export a bundle for running again with the same input. It is for readers who want to know whether the run succeeded, which tile failed, and which nodes were called in which order, and for readers who want to reproduce a run in another environment.

The shortest procedure is these two commands.

```bash
rdetoolkit report show data/logs/run_report_<run_id>.json   # see a summary of the result
rdetoolkit report trace data/logs/run_report_<run_id>.json --format mermaid  # see the call order
```

[Finding the cause with the diagnostic commands](/rdetoolkit/en/usage/diagnostics) explains how to find the cause of a failure.

## Files written on every run

On every run, the Runner writes the following files to `data/logs/`. This is the same whether you run with `rdetoolkit run`, `workflows.run(flow=...)`, or the v1-style `workflows.run(custom_dataset_function=...)`.

| File | Content |
| --- | --- |
| `run_report_<run_id>.json` | The result of the whole run (RunReport). This page mainly covers this file |
| `events_<run_id>.jsonl` | A log of the events during the run, one per line |
| `iterations/iteration_<N>.json` | Details of the node calls for each tile (argument and return types, and the head of each value) |
| `diagnostics_<run_id>.json` | The failure diagnostics file. Written only for a failed run (see [Diagnostic commands](/rdetoolkit/en/usage/diagnostics#failure-diagnostics-file)) |
| `rdesys_<timestamp>.log` | A log that only the v1-style entry point writes |

`run_id` changes on every run, so `run_report_*`, `events_*`, and `diagnostics_*` accumulate across runs. `iterations/` is emptied when tile processing starts, so only the files of the last run remain. For what is and is not recorded, see [Run records](/rdetoolkit/en/concepts/run-records).

## Read the RunReport

The RunReport is a JSON document that collects the run status, the result of each tile, and the error when the run fails. `rdetoolkit run` also writes the same content to standard output. Here is an example of a run that failed because of a `ValueError` inside a node (long values are shortened).

```json title="data/logs/run_report_<run_id>.json"
{
  "schema_version": "2",
  "run_id": "567dca7314fc43e7b42c42f7edc6e1df",
  "status": "failed",
  "flow_id": "modules.flows.plain",
  "mode": "invoice",
  "started_at": "2026-11-21T01:58:17",
  "duration_ms": 5.160093307495117,
  "config_digest": "sha256:b8d2bdd4...",
  "iterations": [
    {
      "index": 0,
      "datatile_id": "sample",
      "status": "failed",
      "node_calls": [
        {
          "call_id": "modules.flows.parse#1",
          "node_id": "modules.flows.parse",
          "seq": 1,
          "status": "failed",
          "duration_ms": 0.0438750721514225
        }
      ],
      "error": { "code": 3001, "name": "NodeExecutionFailed", "...": "..." },
      "title": "toy dataset",
      "target": "data/inputdata/sample.csv",
      "stacktrace": "Traceback (most recent call last): ..."
    }
  ],
  "warnings": [
    { "code": 3001, "message": "1 iteration(s) failed", "failed_count": 1 }
  ],
  "error": {
    "code": 3001,
    "name": "NodeExecutionFailed",
    "message": "Node execution failed for call modules.flows.parse#1: cannot parse sample.csv Remediation: ...",
    "remediation": "Inspect the chained original exception (__cause__) and the call-log entry for the failing call; ...",
    "call_id": "modules.flows.parse#1"
  }
}
```

The main fields mean the following.

- `status`: One of `success` (every tile succeeded), `partial` (only some tiles failed), or `failed` (the run failed).
- `iterations`: The result of each tile. Its `status` is `completed` or `failed`. It holds `node_calls`, the records of the nodes called for that tile, and, on failure, `error` and the Python traceback `stacktrace`.
- `error`: The error that failed the run. It holds the error code `code`, the name `name`, the message `message`, the remediation `remediation`, and the `call_id` of the failed node call. `data/job.failed` gets the same `code` and `message`.
- `warnings`: A summary (`failed_count`) when some tiles failed. Warnings such as `W1001` go to standard error and the event log.
- `config_digest`: A digest of the configuration actually used. `repro export` uses it to check that the configuration it exports matches the one used in the run.

`node_calls` lists only calls of functions decorated with `@node`, in the order the calls finished. When a node calls another node, the inner node comes before the outer one. For the definition of each field, see the [RunReport reference](/rdetoolkit/en/reference/run-report). For the meaning of error codes, see [Error codes](/rdetoolkit/en/concepts/error-codes).

## Show the key points with report show

`report show` shows only the status, tile count, failed node call, and error message.

```bash
rdetoolkit report show data/logs/run_report_<run_id>.json
```

```text
run_id: 567dca7314fc43e7b42c42f7edc6e1df
status: failed
iterations: 1
failed call_id: modules.flows.parse#1
error: Node execution failed for call modules.flows.parse#1: cannot parse sample.csv Remediation: ...
```

If the file does not exist or cannot be read as a RunReport, the command exits with code 3.

## Show the node call order with report trace

`report trace` shows the recorded order of node calls (Call Sequence). This is a record of calls made after the run, not a diagram of data dependencies. Here is an example from a flow that calls two nodes in sequence.

```bash
rdetoolkit report trace data/logs/run_report_<run_id>.json --format mermaid
```

```text
flowchart TB
    %% Call Sequence
    subgraph tile_0["Tile 0: completed"]
        call_0_0["1. modules.flows.count_rows#1 (modules.flows.count_rows) - completed, 0.13562501408159733 ms"]
        call_0_1["2. modules.flows.summarize#2 (modules.flows.summarize) - completed, 0.3029580693691969 ms"]
        call_0_0 -->|seq| call_0_1
    end
```

`--format` accepts the following values.

- `json` (default): Prints the call records of each tile as JSON with `"title": "Call Sequence"`.
- `mermaid`: Prints a Mermaid `flowchart TB`. It lists the calls in order inside a `subgraph` per tile and connects them with `seq` arrows. Pasted into Markdown, it renders as a diagram.
- `html`: Prints an HTML page with a numbered list of calls per tile.

The output goes to standard output, so redirect it to save it to a file.

```bash
rdetoolkit report trace data/logs/run_report_<run_id>.json --format html > trace.html
```

## Follow the run in the event log

`events_<run_id>.jsonl` records events such as `run.started`, `iteration.started`, `node.started`, `node.completed`, `iteration.completed`, and `run.completed`, one per line. Each event line has `schema_version`, `run_id`, `name` (the event name), `timestamp`, `node_id`, and `payload`.

Among the events are `node.invocation_started` and `node.invocation_finished`, written just before and just after a node body runs. Each line is flushed to disk as it is written, so even if the process is killed in the middle of a long run, the log keeps which node was running. A `node.invocation_started` without a `node.invocation_finished` is the last node confirmed to be running. It is not evidence that the node caused the failure. For details, see [Diagnostic commands](/rdetoolkit/en/usage/diagnostics#find-the-node-that-was-running).

## Use the result from Python

`workflows.run(flow=...)` returns the RunReport. By default, it raises no exception on failure and does not change the process exit code. `report.exit_code` returns 0 on success, 1 on failure, and 2 on partial failure. Each element of `iterations` is a dictionary, so get values by key.

```python title="main.py"
from rdetoolkit import workflows

from modules.flows import pipeline

report = workflows.run(flow=pipeline)

for iteration in report.iterations:
    print(iteration["index"], iteration["status"])

if report.error is not None:
    print(report.error["code"], report.error["name"])

raise SystemExit(report.exit_code)
```

If you write `workflows.run(flow=pipeline, exit_on_failure=True)`, the process exits after writing the RunReport and `job.failed`, with exit code 1 on failure and 2 on partial failure.

## Reproduce a run with repro

`repro` exports a finished run to a zip so that you can run it again in another directory or on another machine with the same input and configuration. Use it to report a bug, to check a fix with the same input, and to create a regression test.

:::note[RunReports written by 2.0.0rc1]
Because the way `config_digest` is computed changed, `repro export` rejects a RunReport written by 2.0.0rc1 even if the configuration is the same (exit code 3). Run again with 2.0.1 before you export.
:::

### Export to a zip with repro export

```bash
rdetoolkit repro export data/logs/run_report_<run_id>.json -o repro.zip
```

A full zip contains the input of the run (`data/inputdata`, `data/invoice`, `data/tasksupport`), the RunReport, the configuration actually used (`rdeconfig.yaml`), and a content list `repro_manifest.json`. Before exporting, the command prints to standard error the number of files and bytes per directory, and the following warning.

```text
Warning: this archive contains the run's raw input files, invoice, report and effective config. They may hold unpublished research data, personal data or credentials. Review the archive before sharing it; nothing is uploaded. Use --manifest-only for metadata without data.
  data/inputdata/: 1 files, 12 bytes
  data/invoice/: 1 files, 752 bytes
  data/tasksupport/: 2 files, 1338 bytes
  data/logs/run_report_322b255369ea46e2bbe3fca9b6ee6f10.json: 1048 bytes
  rdeconfig.yaml: 3 bytes (effective config)
  total before compression: 3153 bytes
repro.zip
```

The zip may contain unpublished research data or personal information. `repro export` uploads nothing, but always check the content of the zip before you give it to an external service, an issue, or an AI agent.

Export follows these rules.

- If `-o` names an existing file, the command stops with exit code 3 instead of replacing it.
- Symbolic links and special files in the input are rejected without being followed (exit code 3). Copy the data you need into the project.
- The configuration is exported only when it reproduces the `config_digest` of the RunReport. If you ran with the configuration overridden by `rdetoolkit run --config`, pass the same YAML with `--config`. Otherwise, the command stops with exit code 3.
- Processing code (`main.py` and the modules that define the flow) is not included in the zip.
- The input in the zip is the content of `data/inputdata`, `data/invoice`, and `data/tasksupport` at the time you run `repro export`. It is not a copy of the input at run time. If you change the input after a failure and then export, the zip contains the changed input. To keep a failed run as it was, export before you fix the input.

```bash
rdetoolkit repro export data/logs/run_report_<run_id>.json -o repro.zip --config overrides.yaml
```

If you do not want to hand over data, add `--manifest-only`. The zip then contains only `repro_manifest.json`, which records the file sizes and SHA-256 digests, `config_digest`, the recorded environment, and the result of `report diagnose`. It contains neither the input content nor the file names, so `repro import` cannot use it. Note that this is not anonymization: anyone who has the same files can identify them from the digests.

```bash
rdetoolkit repro export data/logs/run_report_<run_id>.json -o meta.zip --manifest-only
```

### Content of repro_manifest.json

`repro_manifest.json` is JSON with `schema_version: "3"` and `format: "rdetoolkit.repro-manifest"`. In a full zip, `archive_kind` is `"full"`, `replayable` is `true`, and `files` lists the `path`, `byte_count`, and `sha256` of every member. In a `--manifest-only` zip, `archive_kind` is `"manifest-only"` and `replayable` is `false`.

Both kinds of zip record, as `provenance`, the environment at the time you ran `repro export`. Note that this is not the environment of the run.

| Item | What it records |
| --- | --- |
| `rdetoolkit` | The version |
| `python` | The implementation and version |
| `platform` | The OS name, release, and machine type |
| `git` | The commit, and whether tracked files have changes, when the project is in a git working tree |
| `lockfile` | The name and SHA-256 of the first one found in the project root among `uv.lock`, `poetry.lock`, `pdm.lock`, `Pipfile.lock`, and `pylock.toml` |
| `source_code` | Always `not_included`. Processing code is not included in the zip |

Each item has a `status` of `known`, `unavailable` (with a reason), or `not_included`. Host names, user names, absolute paths, git remotes, and branch names are not recorded.

### Check the content with repro inspect

`repro inspect` shows, without extracting the zip, whether each file matches the SHA-256 in the manifest, and the recorded environment. `--format json` prints the [JSON shared with the diagnostic commands](/rdetoolkit/en/usage/diagnostics#shared-json-shape).

```bash
rdetoolkit repro inspect repro.zip
```

```text
Archive: full, manifest schema_version 3, replayable
Config digest: sha256:b8d2bdd4a8ca0559e3cd129368e7804417080dad31886d6ef506ad977fb75825
Verified inputs: 6 of 6 files match the manifest's SHA-256 digests
Known provenance (captured at export):
  rdetoolkit: 2.0.1
  python: CPython 3.13.7
  platform: Darwin 25.5.0 arm64
Unknown or unavailable:
  git: the project is not in a git checkout with a commit
  lockfile: unavailable (no readable reason recorded)
  source_code: repro archives never contain the flow's source code; supply it separately at the recorded commit
Note: matching digests show that the archive is intact and consistent; ...
```

If a file in the zip does not match the manifest, the command names the file on a `checksum mismatch:` line and exits with code 3. If only part of the environment is not recorded, the exit code is 0.

### Extract and run again with repro import

`repro import` extracts a full zip into a new (or empty) directory.

```bash
rdetoolkit repro import repro.zip restored
```

```text
Verified 6 archived files against the SHA-256 digests in repro_manifest.json.
restored
```

`repro import` inspects the zip strictly before extracting it.

- It rejects a destination that is not empty or that is a symbolic link. It never overwrites.
- It rejects files outside the layout that `repro export` writes, names that contain absolute paths or `..`, links and special entries, and zips that are too large.
- When the manifest is `"3"`, it checks the SHA-256 of every file. If even one does not match, it stops without creating the destination.
- It extracts into a temporary directory next to the destination and renames it to the destination only when the configuration digest matches the manifest and the RunReport. On failure, the destination stays as it was.
- It rejects a `--manifest-only` zip.

In every case, the exit code is 3. Matching digests only show that the parts of the zip belong together; they do not show who made the zip or whether its data and configuration can be trusted. Check a zip you received from someone else before you run it. Old zips with schema_version `"1"` can also be extracted, but the command prints to standard error that they have no per-file checksums and no environment record.

The zip does not contain processing code, so put the code in the extracted directory before you run it.

```bash
cd restored
rdetoolkit run modules.flows:pipeline
```

:::warning[The invoice is exported in its post-run state]
`repro export` puts `data/invoice` into the zip as it is at export time. If you use magic variable substitution or [automatic description transfer](/rdetoolkit/en/usage/structured_process/feature_description), `invoice/invoice.json` is rewritten during the run. If you run the extracted directory as is, the rewritten invoice becomes the input. To reproduce with the original invoice, replace it with the pre-run `invoice.json` before you run.
:::

### Turn a run into a regression test with repro to-pytest

`repro to-pytest` creates a pytest test file from a full zip that reproduces the run. Use it to keep checking, in later tests, that a fixed bug does not come back. Always specify the flow to run with `--ref`. Specify the input of the case with exactly one of `--project` (such as a directory created by `repro import`) or `--stage-inputs` (extracts into a new directory and uses it).

```bash
rdetoolkit repro to-pytest repro.zip --ref modules.flows:pipeline -o tests/test_regression.py --project ./restored
rdetoolkit test tests/test_regression.py
```

By default, the generated test checks `status == "success"` (the expectation after a fix). It does not take the failure recorded in the zip as the expected value. To expect the failure, add `--expect-status failed` after you check the result. The generated file contains assertion stubs and review steps as comments, so review it before you commit it. `--stage-inputs` copies the measurement data into the test directory, so use it only when that data may be placed there. For how to write tests, see [Testing structuring processes](/rdetoolkit/en/usage/testing).

Each option and exit code is in [repro in the CLI reference](/rdetoolkit/en/reference/cli#repro).

## Next steps

- [Finding the cause with the diagnostic commands](/rdetoolkit/en/usage/diagnostics)
- [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling)
- [Run records](/rdetoolkit/en/concepts/run-records)
- [Using the CLI](/rdetoolkit/en/usage/cli)
