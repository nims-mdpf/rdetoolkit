## `StructuredError` [#src.rdetoolkit.exceptions.StructuredError]

```python
class StructuredError(
    emsg: str = '',
    ecode: int = 1,
    eobj: Any | None = None,
    traceback_info: str | None = None,
)
```

A custom exception class providing structured error information.

This class extends the standard Exception class to include additional information
such as an error message, an error code, an error object, and traceback information.
This allows for a more detailed representation of errors.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `emsg` | `str` | The error message. | `''` |
| `ecode` | `int` | The error code. Defaults to 1. | `1` |
| `eobj` | `any` | An additional error object. This can be an object of any type to provide more context to the error. | `None` |
| `traceback_info` | `str` | Additional traceback information. Defaults to None. | `None` |

### `ecode` [#src.rdetoolkit.exceptions.StructuredError.ecode]

```python
ecode = ecode
```

### `emsg` [#src.rdetoolkit.exceptions.StructuredError.emsg]

```python
emsg = emsg
```

### `eobj` [#src.rdetoolkit.exceptions.StructuredError.eobj]

```python
eobj = eobj
```

### `traceback_info` [#src.rdetoolkit.exceptions.StructuredError.traceback_info]

```python
traceback_info = traceback_info
```
