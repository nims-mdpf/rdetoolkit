---
title: rdetoolkit.errors
slug: rdetoolkit/errors
---

`rdetoolkit.errors` defines the v2 error catalogs (`ERROR_CATALOG`, `WARNING_CATALOG`) and their entry types, the v2 exception hierarchy, and the error handling functions carried over from v1. The list of codes is in [Error catalog](</rdetoolkit/en/reference/error-catalog>).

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

When the code of your structuring process needs to tell users "this input cannot be processed", raise `ProcessingError(message, *, remediation=None)`. You do not need to choose an error code. The Runner treats it as 3007 `ProcessingFailed` and writes `message` and `remediation` (how to fix it) to the RunReport, to the per-tile record, and to `data/job.failed`. If you omit `remediation`, the remediation of catalog entry 3007 is used. Chain the original exception with `raise ProcessingError(...) from exc` so that you can trace it later.

You can also import `ProcessingError` with `from rdetoolkit.exceptions import ProcessingError`. `@flow(error_code=..., error_message=...)` does not replace the code and message of this exception.

## Functions carried over from v1

`skip_exception_context`, `handle_exception`, `handle_generic_error`, `write_job_errorlog_file`, and `format_simplified_traceback` are functions carried over from v1, and they keep the same contract in v2.

`catch_exception_with_message` is now deprecated. Applying it emits a `DeprecationWarning`. Its behavior does not change, and v2 does not remove it. Raise failures that users should see as `ProcessingError`, and leave other exceptions to the Runner. This decorator also passes `ProcessingError` through unchanged.

`handle_and_exit_on_structured_error` is also deprecated. Nothing inside rdetoolkit calls it, and it remains only for compatibility.

## Removed names

`ErrorCode` (string codes starting at `E001`), `RdeIOError`, `RdeCompileError`, `RdeGraphError`, `UnconnectedInputError`, and the `E_*` constants existed in the v2 pre-releases and have been removed. If you pass a string as the `code` of `RdeError`, it is still accepted at runtime, but the only official codes are the ints in the catalog.

---

## `ErrorDef` *dataclass* [#src.rdetoolkit.errors.ErrorDef]

```python
class ErrorDef(
    name: str,
    message_template: str,
    remediation: str,
    retired: bool = False,
)
```

Single catalog entry for a v2 error code.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | Human-readable stable error name. | *required* |
| `message_template` | `str` | Message template used by callers when formatting errors. | *required* |
| `remediation` | `str` | Researcher-facing guidance on how to fix the error (R9: required, never empty; rendered in error messages and generated docs). | *required* |
| `retired` | `bool` | True when the number is permanently retired (R1). Retired numbers must never be reused for a different meaning. | `False` |

### `message_template` [#src.rdetoolkit.errors.ErrorDef.message_template]

```python
message_template: str
```

### `name` [#src.rdetoolkit.errors.ErrorDef.name]

```python
name: str
```

### `remediation` [#src.rdetoolkit.errors.ErrorDef.remediation]

```python
remediation: str
```

### `retired` [#src.rdetoolkit.errors.ErrorDef.retired]

```python
retired: bool = False
```

---

## `WarningDef` *dataclass* [#src.rdetoolkit.errors.WarningDef]

```python
class WarningDef(name: str, message_template: str)
```

Single catalog entry for a v2 warning code.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | Human-readable stable warning name. | *required* |
| `message_template` | `str` | Message template used by callers when formatting warnings. | *required* |

### `message_template` [#src.rdetoolkit.errors.WarningDef.message_template]

```python
message_template: str
```

### `name` [#src.rdetoolkit.errors.WarningDef.name]

```python
name: str
```

---

## `RdeError` [#src.rdetoolkit.errors.RdeError]

```python
class RdeError(
    *,
    code: int | str,
    message: str,
    name: str | None = None,
    detail: dict[str, _Any] | None = None,
)
```

Base exception for rdetoolkit v2.

The canonical form carries an int ``code`` from ``ERROR_CATALOG`` and its
stable ``name``. A string ``code`` is still accepted at runtime (pre-GA
tolerance); its display name then defaults to the code itself.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `code` | `int \| str` | Catalogued int error code (e.g. ``3001``). | *required* |
| `message` | `str` | Human-readable error description. | *required* |
| `name` | `str \| None` | Stable error name. Defaults to the catalog name for a catalogued int code, ``E{code}`` for an uncatalogued int code, or the code itself for a string code. | `None` |
| `detail` | `dict[str, _Any] \| None` | Optional structured context about the error. | `None` |

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `code` | `int \| str` | The error code as passed. |
| `name` | `str` | The resolved stable error name. |
| `message` | `str` | Human-readable error description. |
| `detail` | `dict[str, _Any] \| None` | Optional structured context, or None. |

### `code` [#src.rdetoolkit.errors.RdeError.code]

```python
code: int | str = code
```

### `detail` [#src.rdetoolkit.errors.RdeError.detail]

```python
detail: dict[str, _Any] | None = detail
```

### `message` [#src.rdetoolkit.errors.RdeError.message]

```python
message: str = message
```

### `name` [#src.rdetoolkit.errors.RdeError.name]

```python
name: str = error_name
```

### `to_dict` [#src.rdetoolkit.errors.RdeError.to_dict]

```python
def to_dict(self) -> dict[str, _Any]
```

Serialize the error to a dictionary.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, _Any]` | Dictionary with ``code``, ``name`` and ``message``, plus ``detail`` |
| `dict[str, _Any]` | when it is not None. |

---

## `RdeConfigError` [#src.rdetoolkit.errors.RdeConfigError]

```python
class RdeConfigError()
```

Configuration or usage error for v2 1xxx codes.

---

## `RdeRegistryError` [#src.rdetoolkit.errors.RdeRegistryError]

```python
class RdeRegistryError()
```

Registration or declaration error for v2 2xxx codes.

---

## `RdeExecutionError` [#src.rdetoolkit.errors.RdeExecutionError]

```python
class RdeExecutionError(
    *,
    code: int | str,
    message: str,
    name: str | None = None,
    detail: dict[str, _Any] | None = None,
    call_id: str | None = None,
)
```

Execution error for v2 3xxx codes.

Preserves the Python ``__cause__`` chain when raised with ``from``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `code` | `int \| str` | Catalogued int error code (e.g. ``3001``). | *required* |
| `message` | `str` | Human-readable error description. | *required* |
| `name` | `str \| None` | Stable error name; see ``RdeError``. | `None` |
| `detail` | `dict[str, _Any] \| None` | Optional structured context about the error. | `None` |
| `call_id` | `str \| None` | Call-log identifier of the failing node call, if any. | `None` |

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `call_id` | `str \| None` | Call-log identifier of the failing node call, or None. |

### `call_id` [#src.rdetoolkit.errors.RdeExecutionError.call_id]

```python
call_id: str | None = call_id
```

---

## `ProcessingError` [#src.rdetoolkit.errors.ProcessingError]

```python
class ProcessingError(message: str, *, remediation: str | None = None)
```

A processing failure reported by structured-processing code (#634).

Raise it when the input cannot be processed and the user should be told
what went wrong and what to do about it. The caller chooses no error code:
the Runner publishes it as the catalogued ``3007 ProcessingFailed`` with
``message`` and ``remediation`` in ``RunReport``, the iteration log and
``job.failed``. Chain the underlying exception with ``raise ... from exc``
to keep it traceable. ``@flow(error_code=..., error_message=...)`` and the
deprecated ``catch_exception_with_message`` do not remap this error.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | What went wrong, written for the person who submitted the data. | *required* |
| `remediation` | `str \| None` | What to do next. Defaults to the catalog 3007 guidance. | `None` |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If ``message`` or ``remediation`` is not a ``str``. |
| `ValueError` | If ``message`` or ``remediation`` is empty or blank. |

**Example:**

```python
from rdetoolkit.exceptions import ProcessingError

if not path.exists():
    raise ProcessingError(
        "Input file was not found.",
        remediation="Verify the input file location.",
    )
```

### `code` [#src.rdetoolkit.errors.ProcessingError.code]

```python
code: int
```

### `message` [#src.rdetoolkit.errors.ProcessingError.message]

```python
message: str
```

### `name` [#src.rdetoolkit.errors.ProcessingError.name]

```python
name: str
```

### `remediation` [#src.rdetoolkit.errors.ProcessingError.remediation]

```python
remediation: str = definition.remediation if remediation is None else _required_text('remediation', remediation)
```

### `to_dict` [#src.rdetoolkit.errors.ProcessingError.to_dict]

```python
def to_dict(self) -> dict[str, _Any]
```

Serialize the error, including its remediation.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, _Any]` | Dictionary with code, name, message and remediation. |

---

## `RdeValidationError` [#src.rdetoolkit.errors.RdeValidationError]

```python
class RdeValidationError()
```

Validation error for v2 4xxx codes.

---

## `RdeInternalError` [#src.rdetoolkit.errors.RdeInternalError]

```python
class RdeInternalError()
```

Internal rdetoolkit error for v2 5xxx codes.

---

## `catch_exception_with_message` [#src.rdetoolkit.errors.catch_exception_with_message]

```python
def catch_exception_with_message(
    *,
    error_message: str | None = None,
    error_code: int | None = None,
    eobj: Any | None = None,
    verbose: bool = False,
) -> Callable
```

A decorator that catches exceptions and re-raises a StructuredError with a customized message and error code.

Deprecated since v2: raise ``ProcessingError`` for failures the user should
see and let other exceptions reach the Runner. Applying the decorator emits
a ``DeprecationWarning``; it keeps working and is not removed in v2.

An exception raised in the decorated function is re-raised as a
StructuredError carrying the exception's own ``emsg``/``ecode``/``eobj``
when it has them, else the decorator's ``error_message``/``error_code``/
``eobj``. A ``ProcessingError`` propagates unchanged. ``verbose`` controls
whether the original traceback is also written to stderr.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `error_message` | `Optional[str]` | Customized message to be used in case of an error. Defaults to None. | `None` |
| `error_code` | `Optional[int]` | Error code to be used in case of an error. Defaults to None. | `None` |
| `eobj` | `Optional[Any]` | Additional object to include in the error. Defaults to None. | `None` |
| `verbose` | `bool` | If set to True, provides detailed error messages. Defaults to False. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `Callable` | A function decorator that provides customized error handling on exception occurrence. |

---

## `skip_exception_context` [#src.rdetoolkit.errors.skip_exception_context]

```python
def skip_exception_context(
    exception_type: type[Exception],
    logger: logging.Logger | None = None,
    enabled: bool = False,
) -> Generator[dict[str, str | None], None, None]
```

Context manager to skip exceptions and log them.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `exception_type` | `type[Exception]` | The type of exception to skip. | *required* |
| `logger` | `logging.Logger \| None` | The logger to use for logging. Defaults to None. | `None` |
| `enabled` | `bool` | Whether to enable the context manager. Defaults to False. | `False` |

**Yields:**

| Type | Description |
| --- | --- |
| `dict[str, str \| None]` | dict[str, object \| None]: Yields None if no exception occurs, otherwise yields a tuple containing the error code, error message, and stack trace. |

**Example:**

```python
with skip_exception_context(ValueError, logger=logger, enabled=True) as error_info:
    raise ValueError("Test error")
if error_info["code"]:
    print(f"Code: {error_info['code']}, Message: {error_info['message']}")
    print(f"Stack Trace: {error_info['stacktrace']}")
```

---

## `handle_exception` [#src.rdetoolkit.errors.handle_exception]

```python
def handle_exception(
    e: Exception,
    error_message: str | None = None,
    error_code: int | None = None,
    eobj: Any | None = None,
    verbose: bool = False,
    config: Config | None = None,
) -> StructuredError
```

Handles exceptions and formats them into a StructuredError with optional custom message, error code, and additional object.

This function captures the exception type and traceback, then formats a simplified version of the traceback.
It constructs a custom error message, optionally including the full original traceback if verbose mode is enabled.
The function returns a StructuredError containing the error message, error code, optional additional object,
and simplified traceback information.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `e` | `Exception` | The exception to handle. | *required* |
| `error_message` | `Optional[str]` | Customized message to be used in case of an error. Defaults to the exception message. | `None` |
| `error_code` | `Optional[int]` | Error code to be used in case of an error. Defaults to 1. | `None` |
| `eobj` | `Optional[Any]` | Additional object to include in the error. Defaults to None. | `None` |
| `verbose` | `bool` | If set to True, includes the original traceback in the error message. Defaults to False. | `False` |
| `config` | `Config \| None` | Optional configuration object whose ``traceback`` attribute (``TracebackSettings``) determines how traceback text is produced when ``e.traceback_info`` is missing. If None, traceback settings are resolved from environment variables (fallback behavior). | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `StructuredError` | A structured error object containing the error message, error code, additional object, |
| `StructuredError` | and simplified traceback information. |

---

## `handle_generic_error` [#src.rdetoolkit.errors.handle_generic_error]

```python
def handle_generic_error(
    e: Exception,
    logger: logging.Logger,
    config: Config | None = None,
) -> None
```

Catch a generic (non-StructuredError) exception, emit a formatted traceback, log it, and exit.

**This helper:**

1. Formats the exception into a structured traceback (compact or python style depending on settings).
2. Writes the formatted traceback to stderr.
3. Writes a generic job error file with a fixed error code (999) to assist external supervisors.
4. Logs the exception (including stack trace) via the provided logger.
5. Exits the process with status code 1.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `e` | `Exception` | The caught exception instance. | *required* |
| `logger` | `logging.Logger` | Logger used to record the exception (`logger.exception` is invoked so a stack trace is included). | *required* |
| `config` | `Config \| None` | Optional configuration object. If provided and it contains traceback settings, those settings control whether a compact traceback, a standard Python traceback, or both are generated. If omitted, traceback settings are resolved from the environment (see `get_traceback_settings_from_env`). | `None` |

**Side Effects:**

- Writes structured traceback text to stderr.
- Creates/overwrites an error marker file via `write_job_errorlog_file` (default filename: job.failed) with code=999.
- Emits an ERROR-level log entry with stack trace.
- Terminates the interpreter with `sys.exit(1)`.

**Returns:**

| Type | Description |
| --- | --- |
| `None` | None. (The function does not return; it terminates the process.) |

---

## `write_job_errorlog_file` [#src.rdetoolkit.errors.write_job_errorlog_file]

```python
def write_job_errorlog_file(
    code: int,
    message: str,
    *,
    filename: str = 'job.failed',
) -> None
```

Write the error log to a file.

This function writes the given error code and message to a specified file.
The file will be saved in a directory determined by `StorageDir.get_datadir(False)`.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `code` | `int` | The error code to be written to the log file. | *required* |
| `message` | `str` | The error message to be written to the log file. | *required* |
| `filename` | `str` | The name of the file to which the error log will be written. Defaults to "job.failed". | `'job.failed'` |

**Example:**

```python
write_job_errorlog_file(404, 'Not Found', filename='error.log')
```

---

## `format_simplified_traceback` [#src.rdetoolkit.errors.format_simplified_traceback]

```python
def format_simplified_traceback(tb_list: list[traceback.FrameSummary]) -> str
```

Formats a simplified version of the traceback information.

This function takes a list of traceback frame summaries and constructs a formatted string representing the call stack.
The formatted string includes indentation and node characters to indicate the call path,
highlighting the file, line number, and function name. The final line of the traceback is marked with a fire emoji.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tb_list` | `list[traceback.FrameSummary]` | A list of traceback frame summaries to format. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | A formatted string representing the simplified traceback information. |

---

## `handle_and_exit_on_structured_error` [#src.rdetoolkit.errors.handle_and_exit_on_structured_error]

```python
def handle_and_exit_on_structured_error(
    e: StructuredError,
    logger: logging.Logger,
    config: Config | None = None,
) -> None
```

Catch StructuredError and write to log file.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `e` | `StructuredError` | StructuredError instance | *required* |
| `logger` | `logging.Logger` | Logger instance | *required* |
| `config` | `Config \| None` | Optional configuration object whose ``traceback`` attribute (``TracebackSettings``) determines how traceback text is produced when ``e.traceback_info`` is missing. If None, traceback settings are resolved from environment variables (fallback behavior) | `None` |
