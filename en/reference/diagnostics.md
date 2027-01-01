---
title: Diagnostics schema
slug: reference/diagnostics
sidebar:
  order: 5.5
---

This page describes the JSON that the rdetoolkit diagnostic commands print and the format of the diagnostics file that a failed run writes. Use it when you read diagnostic results in scripts, CI, or coding agents. For when to use each command and how to read the results, see [Diagnostic commands](/rdetoolkit/en/usage/diagnostics) and [Find the cause of a failed run](/rdetoolkit/en/tutorials/debugging).

This page covers three formats.

| Format | Written by | `format` / `$id` | JSON Schema |
| --- | --- | --- | --- |
| The common diagnostics format (diagnostics envelope) | `nodes lint --json`, `doctor --format json`, `report diagnose --json`, `report explain --format json`, `repro inspect --format json` | `rdetoolkit.diagnostics` | [`docs/usage/diagnostics.schema.json`](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/docs/usage/diagnostics.schema.json); the whole `report diagnose` output is [`docs/usage/diagnostics-report.schema.json`](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/docs/usage/diagnostics-report.schema.json) |
| The failure diagnostics file | The Runner of a failed run (`data/logs/diagnostics_<run_id>.json`) | `rdetoolkit.failure-diagnostics` | None (the tables on this page) |
| The registration explanation | `run REF --validate-only --explain --format json` | `https://nims-mdpf.github.io/rdetoolkit/schemas/registration-explain-v1.json` | [`src/rdetoolkit/static/registration-explain.schema.json`](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/src/rdetoolkit/static/registration-explain.schema.json) |

In every format, `schema_version` is `"1"`. When you read the output, check `schema_version` and `format` first. If unknown keys appear within the same version, you can ignore them.

## Common diagnostics format

The common diagnostics format is JSON in which a command returns what it checked as an array of findings. Standard output gets exactly one UTF-8 JSON object. Strings printed by the project modules that the command imports go to standard error.

```json title="Output of report diagnose --json (excerpt)"
{
  "schema_version": "1",
  "format": "rdetoolkit.diagnostics",
  "producer": {"name": "rdetoolkit", "version": "2.0.1"},
  "command": "report diagnose",
  "status": "failed",
  "diagnostics": [
    {
      "code": 3001,
      "severity": "error",
      "name": "NodeExecutionFailed",
      "message": "Node execution failed for call {call_id}: {reason}",
      "remediation": "Inspect the chained original exception (__cause__) …",
      "subject": "flows.parse#2"
    }
  ],
  "truncated": false,
  "source": {"format": "rdetoolkit.run-report", "schema_version": "2"}
}
```

### Common keys

| Key | Type | Required | Description |
| --- | --- | --- | --- |
| `schema_version` | str | Yes | `"1"` |
| `format` | str | Yes | `"rdetoolkit.diagnostics"` |
| `producer` | object | Yes | The tool that wrote the output: `name` (`"rdetoolkit"`) and `version` (the installed version) |
| `command` | str | Yes | The command that printed the output: `"nodes lint"`, `"doctor"`, `"report diagnose"`, `"report explain"`, or `"repro inspect"` |
| `status` | str | Yes | `"failed"` if there is at least one error finding, `"warning"` if there is a warning, otherwise `"passed"`. This is the diagnostic result; each command decides its own exit code ([CLI reference](/rdetoolkit/en/reference/cli)) |
| `diagnostics` | list | Yes | The array of findings (table below), sorted by `subject`, then `name`. At most 200 |
| `truncated` | bool | Yes | `true` when the array was cut at the output limit |
| `source` | object | No | Present only when `report diagnose` and `report explain` could read the report: `{"format": "rdetoolkit.run-report", "schema_version": "2"}` |

The `command` enumeration in the published JSON Schema has four values; it excludes `repro inspect`. `repro inspect --format json` has the same common keys, but this schema cannot validate it.

### Findings (elements of diagnostics)

| Key | Type | Required | Description |
| --- | --- | --- | --- |
| `code` | int \| null | Yes | The number in the [Error catalog](/rdetoolkit/en/reference/error-catalog) (for a warning, the number without W). `null` for a finding from a check that is not in the catalog |
| `severity` | str | Yes | One of `error`, `warning`, and `info` |
| `name` | str | Yes | The name of the finding. A finding whose `code` is `null` also has a fixed name, such as `ModuleImportFailed` or `MissingTypeAnnotation` |
| `message` | str | Yes | A fixed text or the catalog's message template. `{reason}` and `{call_id}` are printed as they are, not filled with run-time values |
| `remediation` | str | Yes | The remedy |
| `subject` | str | Yes | What the finding is about (a node ID, a call ID, a file, and so on) |
| `location` | object | No | The location: `path` for a file, `pointer` for a position inside JSON. For `nodes lint`, `source` (the function's `module:qualname`) |

### Information that is not printed

The common-format JSON does not copy exception messages, tracebacks, local variables, environment variables, argument previews (`repr`), values from the invoice or input files, or setting values, because they can contain research data or credentials. There is no option to print them either.

What it prints are node, flow, and call IDs, module names, the run ID, and paths relative to the project or the report. The contents of a project can sometimes be inferred from these, so check the output before you share it outside your organization. No command sends anything over the network.

### Limits

| Target | Rule |
| --- | --- |
| IDs read from files | `report diagnose` prints a `node_id` or `call_id` from the report only if it has a form that rdetoolkit can write (it starts with a word character, contains only word characters, `.`, `<`, `>`, `#`, and `-`, and is at most 200 characters). Otherwise it prints `null` and puts the field name in the failure's `redacted` |
| Paths | Only relative paths in POSIX form are printed. No command prints absolute paths or input file names |
| Input size | `report diagnose` reads a report of up to 16 MiB (exit code 3 if it is larger). Detail files and event logs over 64 MiB are not read and get the `truncated` flag |
| Output size | `diagnostics`, `failures`, and `evidence.iterations` each keep only the first 200 items. When they are cut, `truncated` is `true`. `status` and the exit code are decided from all findings |

These rules apply only to the JSON on standard output. Standard error, the text output of `report show`, `report trace`, and `report explain`, the RunReport and logs (including the failure diagnostics file), `job.failed`, and `repro export` archives contain raw text and paths.

### Keys added by each command

In addition to the common keys, each command adds the following keys.

| Command | Added keys |
| --- | --- |
| `nodes lint --json` | None. A parameter without a type annotation gives `MissingTypeAnnotation`, and a module that could not be imported gives `ModuleImportFailed` (both with `code` `null`) |
| `doctor --format json` | `data_root` (relative to `PROJECT_DIR`), `mode` (`null` when the pre-validation could not run), `config` (only `digest`, `on_iteration_error`, and `repr_head`), `checks` (`check_id`, `status`, and `path` of each check), `flow_executed` (always `false`), `strict` |
| `report diagnose --json` | `run_id`, `run_status`, `failures`, `evidence` (next section) |
| `report explain --format json` | `run_id`, `run_status`, `mode`, `flow_id`, `summary`, `diagnostics_available`, `evidence`, `explanations` (next section) |
| `repro inspect --format json` | `archive`, `inputs` (`status`, `file_count`, `verified_count`, `mismatched`), `provenance`. The findings are `ReproChecksumMismatch`, `ReproProvenanceUnavailable`, `ReproInputsUnverifiable`, `ReproInputsNotIncluded`, and `ReproSourceNotIncluded` (all with `code` `null`) |

Examples of `checks[].check_id` in `doctor` are `inputs.directory.exists`, `invoice.source.exists`, `invoice.schema.exists`, `inputs.files`, and `nodes.lint`.

### Failures and evidence in report diagnose

The whole shape of `report diagnose --json` is defined in [`diagnostics-report.schema.json`](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/docs/usage/diagnostics-report.schema.json). `failures` is built only from the failures recorded in the RunReport.

| Key of a `failures` element | Type | Description |
| --- | --- | --- |
| `iteration_index` | int \| null | The number of the failed tile. `null` for a failure before the tiles |
| `node_id` | str \| null | The ID of the failed node. `null` if there is no record |
| `call_id` | str \| null | The ID of the failed call. `null` if there is no record |
| `redacted` | list | The names of fields set to `null` by the limit rules. Usually empty |
| `code` | int | The published error code |
| `name` | str | The catalog name. For a code not in the catalog (including `StructuredError` codes), `ExecutionError`, with the number unchanged |
| `message` | str | The catalog template |
| `remediation` | str | The catalog remedy |
| `source` | str | `"report"` |

`evidence` only shows the state of the files next to the report. It never adds failures.

| Key | Description |
| --- | --- |
| `evidence.iterations[].iteration_detail` | `path` (`iterations/iteration_<index>.json`), `state`, and `flags`. `state` is `verified` only when `schema_version` is `"1"` and `run_id` and `iteration_index` match the report. The other values are `missing`, `corrupt`, `unverified` (a file from before versions were added), `unsupported`, `mismatched` (a file from another run), and `truncated` |
| `evidence.events` | `path` (`events_<run_id>.jsonl`), `flags`, and `verified_records` (the number of records confirmed to belong to this run). The `incomplete` flag if there is no `run.completed`, and the `truncated` flag if there is W1002 |

Every flag also appears in `diagnostics` as a warning named `SupportingEvidence<flag>`, such as `SupportingEvidenceMismatched`.

### Explanations in report explain

Each element of `explanations` in `report explain --format json` explains one failure. It is empty for a successful run.

| Key | Description |
| --- | --- |
| `source` | `"diagnostics"` (from the failure diagnostics file) or `"report"` (from the report only) |
| `phase` | The stage that failed (the same values as `phase` in the [failure diagnostics file](#failure-diagnostics-file)). `null` if there is no diagnostics file |
| `iteration_index`, `node_id`, `call_id` | The failed tile, node, and call. `null` if unknown |
| `parameter`, `expected_type`, `actual_type` | The name, annotation, and actual type name of an argument rejected by the type check |
| `artifact_path` | The path of the related artifact (relative to the data root) |
| `redacted` | The names of fields set to `null` by the limit rules |
| `code`, `name`, `message`, `remediation` | The same catalog values as in `report diagnose` |
| `location` | The source location where the failure started (`file`, `line`, `function`) |
| `exception`, `causes` | The exception and its chain of causes. Each element has `relation`, `type`, and `location`. With `--full-traceback`, `frames` and `frames_truncated` are added too. Exception messages are not included |

The output also contains `summary` (the counts `iterations`, `failed_iterations`, `node_calls`, and `failed_node_calls`), `diagnostics_available` (whether the failure diagnostics file could be used), and `evidence` (the `iterations` and `events` of `report diagnose` plus `diagnostics`).

## Failure diagnostics file

When a run records a failure, the Runner writes `data/logs/diagnostics_<run_id>.json` next to the RunReport. The file shows at which stage and where each failure happened, and `report explain` reads it. A run without failures does not write it. The RunReport format (`schema_version` `"2"`) does not change; this file is a separate document with its own version.

```json title="Example of diagnostics_<run_id>.json (some frames only)"
{
  "schema_version": "1",
  "format": "rdetoolkit.failure-diagnostics",
  "producer": {"name": "rdetoolkit", "version": "2.0.1"},
  "run_id": "5b5ea49f19784c87822800fe809ef38b",
  "run_status": "failed",
  "diagnostics": [
    {
      "phase": "node_execution",
      "code": 3001,
      "name": "NodeExecutionFailed",
      "category": "execution",
      "message": "Node execution failed for call flows.parse#2: cannot parse sample Remediation: …",
      "iteration_index": 0,
      "node_id": "flows.parse",
      "call_id": "flows.parse#2",
      "parameter": null,
      "expected_type": null,
      "actual_type": null,
      "artifact_path": null,
      "location": {"file": "flows.py", "line": 5, "function": "parse"},
      "exception": {
        "relation": "primary",
        "type": "ValueError",
        "message": "cannot parse sample",
        "frames": [{"file": "flows.py", "line": 5, "function": "parse"}],
        "frames_truncated": false
      },
      "causes": [],
      "causes_truncated": false
    }
  ],
  "truncated": false
}
```

### Top level

| Key | Type | Description |
| --- | --- | --- |
| `schema_version` | str | `"1"` |
| `format` | str | `"rdetoolkit.failure-diagnostics"` |
| `producer` | object | `name` and `version` |
| `run_id` | str | The run ID. `report explain` uses the file only when this matches the RunReport |
| `run_status` | str | `failed` or `partial` |
| `diagnostics` | list | A record per failure (table below). At most 200. The failure of the whole run is always kept |
| `truncated` | bool | `true` when the list was cut at 200 |

### Elements of diagnostics

| Key | Type | Description |
| --- | --- | --- |
| `phase` | str | The stage that failed (table below) |
| `code`, `name`, `message` | int, str, str | The published error. The same values as the RunReport `error` (or the tile's `error`) and `job.failed` |
| `category` | str | The category decided by the code range: `config`, `registry`, `execution`, `validation`, `internal`, or `unknown`. A `StructuredError` code is `structured_error` |
| `iteration_index` | int \| null | The failed tile. Set only when it is known |
| `node_id`, `call_id` | str \| null | The failed node and call. Set only when they are known; never filled by guessing |
| `parameter`, `expected_type`, `actual_type` | str \| null | For `node_argument_validation`, the argument name, the annotation string, and the type name of the value passed (the value is not written) |
| `artifact_path` | str \| null | The path of the related artifact, relative to the data root (such as `meta/metadata.json`) |
| `location` | object \| null | The frame where the failure started (`file`, `line`, `function`). `null` if there is no frame |
| `exception` | object | The exception that caused the failure: `relation` (`primary`), `type`, `message`, `frames`, and `frames_truncated` |
| `causes` | list | The `__cause__` / `__context__` chain of `exception`, nearest first. Each element has the same shape as `exception`, with a `relation` such as `cause` |
| `causes_truncated` | bool | `true` when the chain was cut at 8 |

`location` is the frame where the failure started, not the place where rdetoolkit converted it to a catalog error. rdetoolkit searches from the deepest exception in the chain, frame by frame from the innermost, and prefers a frame in the project, then a frame outside rdetoolkit and the installed libraries, then a frame in rdetoolkit.

### Values of phase

| `phase` | Stage that failed |
| --- | --- |
| `config_load` | Loading the settings |
| `mode_resolution` | Detecting the registration mode (including `@flow(prepare=...)`) |
| `pre_validate` | Validation before the flow is called (required files, the invoice schema) |
| `tile_prepare` | Preparing the tile (planning the tile, preparing the tile's invoice, injecting the flow arguments) |
| `node_execution` | The flow or v1 callback raised an exception |
| `node_argument_validation` | With `type_check: strict`, an argument was rejected before the node ran. The rejected node does not run, so `call_id` is `null` |
| `artifact_publish` | The artifact stages (copying raw files, thumbnails, the invoice stages, writing `logs/iterations`) |
| `post_validate` | Validating the invoice and metadata of each tile |
| `finalize` | Writing the RunReport and `job.failed` |

### Privacy and limits

A frame records only `file`, `line`, and `function`. Local variables, source lines, argument values, environment variables, and input data are not written. A file path is relative to the project, or relative to the `sys.path` entry that contains the file (such as `rdetoolkit/...`). A file that matches neither is written as `<external>/<file name>`, so no absolute path is recorded.

Exception messages are stored as raised, up to 2000 characters each, because the RunReport and `job.failed` contain the same text. The messages are not rewritten, so they can contain values such as paths that your code or a library put in them. Check the contents before you share the file outside your organization.

The limits are 200 diagnostics, 64 frames per exception counted from the innermost (`frames_truncated`), and 8 exceptions in a chain (`causes_truncated`). If this file cannot be written, the run status, the exit code, the RunReport, and `job.failed` do not change, and one line saying that the diagnostics file is missing is written to standard error.

## Registration explanation format

`rdetoolkit run REF --validate-only --explain --format json` prints one JSON object that explains how the current inputs would be registered. It does not import the flow module, does not call `prepare=` or the flow, and writes nothing. The keys are sorted, so the same inputs give the same bytes every time. The format is defined in [`registration-explain.schema.json`](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/src/rdetoolkit/static/registration-explain.schema.json). This JSON is not the common diagnostics format.

### On success (status is success)

| Key | Type | Description |
| --- | --- | --- |
| `schema_version` | str | `"1"` |
| `status` | str | `"success"` |
| `decision` | object | The mode decision (table below) |
| `tile_count` | int | The number of tiles |
| `tiles` | list | The plan for each tile (see below) |
| `stages` | list | The artifact stages. Each element has `name` (`thumbnail`, `structured`, `magic`, `description`), `enabled`, `reason` (why it is disabled, for example `disabled_by_config`), and `side_effects` (the paths it rewrites) |
| `config_source` | str | Where the settings were loaded from (`defaults` if there is no settings file) |
| `iteration_policy` | str | How the tiles are ordered (for example `filesystem`) |
| `deterministic_order` | bool | Whether the tile order is the same on every machine |
| `warnings` | list[str] | Warning texts |
| `preparation` | object | How `prepare=` is handled: `status` (always `not_invoked`, because it is never called) and `reason` |
| `magic_preview` | object | A preview of the magic variables: `status`, `reason`, `checks` (the items checked), `not_checked` (the items not checked), and `tiles` |
| `graph_preview` | object | A preview of the graph inputs: `status`, `reason`, `checks`, `not_checked`, and `tiles` (for each `.csv` and `.tsv` input, which reader can read it) |

The keys of `decision` are as follows.

| Key | Description |
| --- | --- |
| `schema_version` | `"2"`. The schema also accepts the earlier `"1"` (without `selection`) |
| `configured_mode` | The mode set explicitly in the settings. `null` when omitted |
| `chosen_mode` | The chosen mode |
| `candidates` | The candidate modes |
| `evidence` | The input files that support the mode (`mode`, `filename`, `indicator`) |
| `reason_codes` | Why the mode was chosen (`explicit_mode`, `unique_file_evidence`, `default_invoice`, `fallback_mode`, and at the v1 callback entry point `legacy_precedence` and `legacy_file_override`) |
| `ambiguous` | Whether there were two or more special inputs |
| `warning_codes` | The codes of the warnings that will be emitted (`1001` for W1001 at the v1 callback entry point) |
| `selection` | The selection policy: `policy` (`auto`, `fixed`, or `legacy` at the v1 callback entry point), `source` (`registration`, `system.extended_mode`, or `default`), `supported_modes` (the accepted modes), and `fallback_mode` (the mode used when there is no special input file; `null` for `fixed`). See [Templates that accept more than one mode](/rdetoolkit/en/concepts/registration-modes#multi-mode-templates) |

Each element of `tiles` has `index`, `input_names` (the tile's input file names), `source_row` (the SmartTable or ExcelInvoice row, or `null`), `invoice_origin` (where the tile's invoice comes from), `output_paths` (the output directories), `invokes_flow` (whether the flow is called), and `stages`.

The per-file `status` in `graph_preview` is `detected` (one reader could be chosen), `ambiguous` (the candidates are shown with their confidence and evidence), `unreadable` (empty or unreadable), or `skipped` (inputs expanded only at run time, such as inputs inside SmartTable, ExcelInvoice, or RDEFormat archives). Column names and cell values are not printed. For an `ambiguous` file, choose the reader with `csv_format=<id>` or `--csv-format <id>`.

### On failure (status is failed)

| Key | Type | Description |
| --- | --- | --- |
| `schema_version` | str | `"1"` |
| `status` | str | `"failed"` |
| `error` | object | `code`, `name`, `message`, and `detail` when needed |

On failure, the command prints this one JSON object and ends with exit code 1. For failures of the invoice and schema validation (4001 to 4003), the rejected values are not included in the message.
