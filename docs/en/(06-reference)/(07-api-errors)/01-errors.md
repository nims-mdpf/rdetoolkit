---
title: rdetoolkit.errors
slug: rdetoolkit/errors
---

`rdetoolkit.errors` defines the v2 error catalogs (`ERROR_CATALOG`, `WARNING_CATALOG`) and their entry types, the v2 exception hierarchy, and the error handling functions carried over from v1. The list of codes is in [Error catalog](<../04-error-catalog.mdx>).

v2 exceptions derive from `RdeError`, with one subclass for each code band.

| Exception | Code band |
| --- | --- |
| `RdeConfigError` | 1xxx (configuration and usage) |
| `RdeRegistryError` | 2xxx (registration and declaration) |
| `RdeExecutionError` | 3xxx (runtime) |
| `RdeValidationError` | 4xxx (validation) |
| `RdeInternalError` | 5xxx (rdetoolkit internals) |

`catch_exception_with_message`, `skip_exception_context`, `handle_exception`, `handle_generic_error`, `write_job_errorlog_file`, and `format_simplified_traceback` are functions carried over from v1, and they keep the same contract in v2. `handle_and_exit_on_structured_error` is deprecated. Nothing inside rdetoolkit calls it, and it remains only for compatibility.

The `RdeError` docstring still describes string codes (such as `'E001'`), but the official v2 codes are the ints in `ERROR_CATALOG`. String codes are accepted for compatibility. `RdeCompileError`, `RdeGraphError`, `UnconnectedInputError`, and `ErrorCode` are leftovers of an abandoned design, so this page does not cover them.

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

<include>/_api/src.rdetoolkit.errors.RdeValidationError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeInternalError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeIOError.md</include>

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
