---
title: How error codes work
slug: concepts/error-codes
sidebar:
  label: How error codes work
search:
  keywords: ["job.failed", "ErrorCode", "StructuredError", "RdeError"]
---

When a structuring process fails, an error code is written to `data/job.failed` and to the RunReport. The codes that rdetoolkit itself raises are 4-digit integers. This page explains how to read the code numbers, where codes come from and where they end up, and which method to choose when you report a failure from your own processing. Look up the meaning of each code in the [Error catalog](/rdetoolkit/en/reference/error-catalog).

## The thousands digit shows the category

Every error that RDEToolKit raises is registered in one catalog (`rdetoolkit.errors.ERROR_CATALOG`) as a set of an integer code, a name, a message, and a remediation. The thousands digit shows the category of the error.

| Range | Category | What happened | Main codes |
|---|---|---|---|
| 1xxx | Configuration | A mistake in the configuration file or in how something is called. The run stops before processing starts | 1001 arguments of `run()`, 1002 configuration file, 1005 to 1009 mismatch between the registration mode and the input |
| 2xxx | Registration and declaration | A mistake in how `@node`, `@flow`, or a processing skeleton is written | 2001 duplicate node id, 2003 flow argument cannot be injected, 2007 duplicate flow id, 2101 to 2105 processing skeletons |
| 3xxx | Execution | A failure during the run | 3001 exception in a flow or node, 3002 type mismatch, 3004 interruption, 3007 `ProcessingError`, 3008 another run is using the same data root |
| 4xxx | Validation | The input or output does not match a schema or a rule | 4001 invoice schema, 4002 metadata definition, 4003 required file missing, 4005 SmartTable mapping, 4007 to 4010 interpolation, 4011 to 4013 invoice `custom` fields |
| 5xxx | Internal | A bug in RDEToolKit itself | 5001 |

Every error comes with a remediation, and the message in `job.failed` and the RunReport has the form `<message> Remediation: <remediation>`. Read the part after `Remediation:` first.

Once a number is assigned, it is never reused for a different meaning. Codes that are no longer used remain as gaps (2002 is retired, and 2004 is unassigned).

### The `E` and `W` prefixes

`job.failed` and `error.code` in the RunReport contain only the number. In displays for people, errors are written with `E`, as in `E2001`.

Warnings call attention to something without stopping the run. They are managed in a separate catalog (`WARNING_CATALOG`) and displayed with `W`, as in `W1001`. Warnings go to standard error and the event log. [E1001](/rdetoolkit/en/reference/error-catalog#e1001) (`RunArgumentUsageError`) and W1001 (`ModeOverriddenByFileDetection`) have the same number but are different things.

## The exception class hierarchy

The error categories are also represented as Python exception classes. You use them when you catch errors with `except` or check the kind of an error in a test.

```text
Exception
├── RdeError                      Base of v2 errors. Has code, name, message, and detail
│   ├── RdeConfigError            1xxx
│   ├── RdeRegistryError          2xxx
│   ├── RdeExecutionError         3xxx (also has the call_id of the failed call)
│   │   └── ProcessingError       Always 3007
│   ├── RdeValidationError        4xxx
│   └── RdeInternalError          5xxx
└── StructuredError               Exception from v1 whose code the author chooses (rdetoolkit.exceptions)
```

`RdeError` and its subclasses are in `rdetoolkit.errors`. You can import `ProcessingError` and `StructuredError` from `rdetoolkit.exceptions`.

## How a code reaches `job.failed`

When a failure occurs, the Runner converts the exception into one error record (code, name, message, remediation, and `call_id`). The conversion rule depends on the kind of exception.

| Raised exception | Recorded code | Message |
|---|---|---|
| A catalog `RdeError` (for example, `RdeConfigError` for a configuration mistake) | The code of that exception | The catalog message and remediation |
| `ProcessingError(message, remediation=...)` | 3007 | `message` and `remediation` |
| `StructuredError(emsg, ecode)` | `ecode` (1 if omitted) | `emsg` as is |
| Any other exception (`ValueError`, `KeyError`, and so on) | 3001 | `Node execution failed for call <call_id>: <exception text>` and the remediation |

When a plain exception occurs inside a node, `<call_id>` is the call id of the node, such as `main.parse#1`. When it occurs in the flow body, it is `unknown`. When a plain exception comes from a v1 callback, the code is 3001 and the message is `Dataset callback <function> failed (<exception type>): <exception text>`.

The record reaches three places:

- RunReport: `error` in `data/logs/run_report_<run_id>.json` contains the code, name, message, remediation, and `call_id`. The records of failed tiles also go into `iterations[*].error`.
- `job.failed`: when the whole run is `failed`, two lines, `ErrorCode=<code>` and `ErrorMessage=<message>`, are written to `data/job.failed`. The format is the same as v1.
- Exit code: the exit code of `rdetoolkit run` is decided by the result of the run, not by the error code. `failed` is 1, and `partial` is 2.

A failed run also writes the failure diagnostics file `data/logs/diagnostics_<run_id>.json`, which records the failed phase (`phase`) and the exception chain. You can read what happened in which phase with `rdetoolkit report explain`.

## Report a failure from your own processing

When the author of a structuring process wants to tell the user about a failure, for example when the input is not what was expected, there are three methods.

| Method | Code | When to use it |
|---|---|---|
| Raise `ProcessingError(message, remediation=...)` | 3007 (the author does not choose it) | When you want to tell the user what is wrong and what to do. The recommended method in v2 |
| Raise `StructuredError(emsg, ecode=...)` | A number the author chooses | When RDE operations need a fixed number |
| Add `@flow(error_code=..., error_message=...)` | A number the author chooses | When you want to turn plain exceptions raised in the flow into one code |

```python title="errs.py"
from rdetoolkit import flow
from rdetoolkit.exceptions import ProcessingError, StructuredError
from rdetoolkit.types import InputPaths


@flow
def proc(paths: InputPaths) -> None:
    raise ProcessingError("測定ファイルの列数が足りません。", remediation="CSV のヘッダー行を確認してください。")


@flow
def structured(paths: InputPaths) -> None:
    raise StructuredError("CSV ファイルが見つかりません", ecode=42)


@flow(error_code=7, error_message="試料データを読めません: {error}")
def mapped(paths: InputPaths) -> None:
    raise ValueError("header row is missing")
```

When you run each of them, as in `rdetoolkit run errs:proc`, `data/job.failed` looks like this:

```text title="proc"
ErrorCode=3007
ErrorMessage=測定ファイルの列数が足りません。 Remediation: CSV のヘッダー行を確認してください。
```

```text title="structured"
ErrorCode=42
ErrorMessage=CSV ファイルが見つかりません
```

```text title="mapped"
ErrorCode=7
ErrorMessage=試料データを読めません: header row is missing
```

To keep the original exception, chain it with `from`, as in `raise ProcessingError(...) from exc`. You can check the chained exception in the failure diagnostics file and with `rdetoolkit report explain`.

### `ProcessingError` is not converted to another code

Even if you raise `ProcessingError` in a flow with `@flow(error_code=7, ...)`, the code stays 3007, not 7. A `ProcessingError` already has the message and the remediation that the author wrote for the user. Overwriting them with a blanket conversion would lose what the author wanted to say, so `ProcessingError` is excluded from the conversion. For the same reason, `StructuredError` and the interruption by SIGTERM (3004) are not converted either.

### Catalog codes and author codes

You can write any number in the `ecode` of `StructuredError`, so it can overlap with a catalog number. For this reason, `rdetoolkit report diagnose` does not look up codes that come from `StructuredError` in the catalog, and shows the name as `ExecutionError`. Read the message in `job.failed` or in `error.message` of the RunReport.

```text title="Output of report diagnose (with ecode=42)"
iteration 0: no node call: ExecutionError (42)
```

The remediation you write in `ProcessingError` goes into `job.failed` and into `error.remediation` of the RunReport. The remediation that `report diagnose` and `report explain` show is the general text of catalog code 3007.

### `catch_exception_with_message` is deprecated

v1's `rdetoolkit.errors.catch_exception_with_message` decorator still works, but it emits a `DeprecationWarning` when you apply it. For failures you want to show to the user, raise `ProcessingError`, and leave other exceptions to the Runner. To rewrite flows that used `catch_exception_with_message` in v1 all at once, use `@flow(error_code=..., error_message=...)`. The v1 default code was 1, so to get the same behavior, set `error_code=1` explicitly.

## Changes from v1

Some codes also change from v1 at the v1 entry point `workflows.run(custom_dataset_function=...)`. For example, the code for a plain exception from a callback changes from v1's 999 to 3001. The code and message of `StructuredError` reach `job.failed` as they are, the same as v1. The list is in [Cases where results differ from v1](/rdetoolkit/en/migration/differences).

## What to read next

- [Error catalog](/rdetoolkit/en/reference/error-catalog): the names, messages, and remediations of all codes
- [Diagnostics](/rdetoolkit/en/usage/diagnostics): when to use `doctor`, `report diagnose`, and `report explain`
- [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling): how to handle errors in a flow
- [Investigate a failed run](/rdetoolkit/en/tutorials/debugging)
