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

This decorator catches exceptions thrown within the decorated function.
If a StructuredError is raised, it re-raises it with the specified error message, error code, and optional additional error object.
For other exceptions, it re-raises them as standard Exceptions. The verbosity level of the error message can be controlled via the verbose parameter.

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
