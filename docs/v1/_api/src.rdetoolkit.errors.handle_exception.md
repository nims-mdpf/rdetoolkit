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
