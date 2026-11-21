---
title: rdetoolkit.errors
slug: rdetoolkit/errors
---

`rdetoolkit.errors` defines the v2 error catalogs (`ERROR_CATALOG`, `WARNING_CATALOG`) and their entry types, the v2 exception hierarchy, and the error handling functions carried over from v1. The list of codes is in [Error catalog](<../04-error-catalog.mdx>).

v2 exceptions derive from `RdeError`, with one subclass for each code band. A code is a 4-digit int registered in `ERROR_CATALOG`.

| Exception | Code band |
| --- | --- |
| `RdeConfigError` | 1xxx (configuration and usage) |
| `RdeRegistryError` | 2xxx (registration and declaration) |
| `RdeExecutionError` | 3xxx (runtime) |
| `ProcessingError` | Fixed to 3007 `ProcessingFailed` (a subclass of `RdeExecutionError`) |
| `RdeValidationError` | 4xxx (validation) |
| `RdeInternalError` | 5xxx (rdetoolkit internals) |

## Tell users that an input cannot be processed: ProcessingError

When your structuring processing code needs to tell users "this input cannot be processed", raise `ProcessingError(message, *, remediation=None)`. You do not need to choose an error code. The Runner treats it as 3007 `ProcessingFailed` and writes `message` and `remediation` (how to fix it) to the RunReport, to the per-tile record, and to `data/job.failed`. If you omit `remediation`, the remediation of catalog entry 3007 is used. Chain the original exception with `raise ProcessingError(...) from exc` so that you can trace it later.

You can also import `ProcessingError` with `from rdetoolkit.exceptions import ProcessingError`. `@flow(error_code=..., error_message=...)` does not replace the code and message of this exception.

## Functions carried over from v1

`skip_exception_context`, `handle_exception`, `handle_generic_error`, `write_job_errorlog_file`, and `format_simplified_traceback` are functions carried over from v1, and they keep the same contract in v2.

`catch_exception_with_message` is now deprecated. Applying it emits a `DeprecationWarning`. Its behavior does not change, and v2 does not remove it. Raise failures that users should see as `ProcessingError`, and leave other exceptions to the Runner. This decorator also passes `ProcessingError` through unchanged.

`handle_and_exit_on_structured_error` is also deprecated. Nothing inside rdetoolkit calls it, and it remains only for compatibility.

## Removed names

`ErrorCode` (string codes starting at `E001`), `RdeIOError`, `RdeCompileError`, `RdeGraphError`, `UnconnectedInputError`, and the `E_*` constants were leftovers of the pre-GA design, and they have been removed (#646). If you pass a string as the `code` of `RdeError`, it is still accepted at runtime, but the only official codes are the ints in the catalog.

The 2.0.0rc1 release on PyPI does not have `ProcessingError` and 3007 (#634) or the `DeprecationWarning` of `catch_exception_with_message` yet. Conversely, the removed names above are still present in rc1.

---

<include>/_api/src.rdetoolkit.errors.ErrorDef.md</include>

---

<include>/_api/src.rdetoolkit.errors.WarningDef.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeConfigError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeRegistryError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeExecutionError.md</include>

---

<include>/_api/src.rdetoolkit.errors.ProcessingError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeValidationError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeInternalError.md</include>

---

<include>/_api/src.rdetoolkit.errors.catch_exception_with_message.md</include>

---

<include>/_api/src.rdetoolkit.errors.skip_exception_context.md</include>

---

<include>/_api/src.rdetoolkit.errors.handle_exception.md</include>

---

<include>/_api/src.rdetoolkit.errors.handle_generic_error.md</include>

---

<include>/_api/src.rdetoolkit.errors.write_job_errorlog_file.md</include>

---

<include>/_api/src.rdetoolkit.errors.format_simplified_traceback.md</include>

---

<include>/_api/src.rdetoolkit.errors.handle_and_exit_on_structured_error.md</include>
