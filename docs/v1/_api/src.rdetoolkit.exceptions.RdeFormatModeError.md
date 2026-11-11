## `RdeFormatModeError` [#src.rdetoolkit.exceptions.RdeFormatModeError]

```python
class RdeFormatModeError(
    emsg: str = '',
    ecode: int = 103,
    eobj: Any | None = None,
    traceback_info: str | None = None,
)
```

Exception raised for errors in the RDE format mode.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `emsg` | `str` | Error message describing the exception. |
| `ecode` | `int` | Error code associated with the exception. Default is 103. |
| `eobj` | `Any \| None` | Optional object related to the error. Default is None. |
| `traceback_info` | `str \| None` | Optional traceback information. Default is None. |

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `emsg` | `str` | Error message describing the exception. | `''` |
| `ecode` | `int` | Error code associated with the exception. Default is 103. | `103` |
| `eobj` | `Any \| None` | Optional object related to the error. Default is None. | `None` |
| `traceback_info` | `str \| None` | Optional traceback information. Default is None. | `None` |

### `ecode` [#src.rdetoolkit.exceptions.RdeFormatModeError.ecode]

```python
ecode = ecode
```

### `emsg` [#src.rdetoolkit.exceptions.RdeFormatModeError.emsg]

```python
emsg = emsg
```

### `eobj` [#src.rdetoolkit.exceptions.RdeFormatModeError.eobj]

```python
eobj = eobj
```

### `traceback_info` [#src.rdetoolkit.exceptions.RdeFormatModeError.traceback_info]

```python
traceback_info = traceback_info
```
