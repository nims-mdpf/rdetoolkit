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
