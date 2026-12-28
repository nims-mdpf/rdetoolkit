## `MultiDataTileModeError` [#src.rdetoolkit.exceptions.MultiDataTileModeError]

```python
class MultiDataTileModeError(
    emsg: str = '',
    ecode: int = 102,
    eobj: Any | None = None,
    traceback_info: str | None = None,
)
```

Exception raised for errors in MultiData tile mode operations.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `emsg` | `str` | Error message describing the exception. |
| `ecode` | `int` | Error code associated with the exception. Default is 102. |
| `eobj` | `Any \| None` | Optional object related to the error. Default is None. |
| `traceback_info` | `str \| None` | Optional traceback information. Default is None. |

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `emsg` | `str` | Error message describing the exception. | `''` |
| `ecode` | `int` | Error code associated with the exception. Default is 101. | `102` |
| `eobj` | `Any \| None` | Optional object related to the error. Default is None. | `None` |
| `traceback_info` | `str \| None` | Optional traceback information. Default is None. | `None` |

### `ecode` [#src.rdetoolkit.exceptions.MultiDataTileModeError.ecode]

```python
ecode = ecode
```

### `emsg` [#src.rdetoolkit.exceptions.MultiDataTileModeError.emsg]

```python
emsg = emsg
```

### `eobj` [#src.rdetoolkit.exceptions.MultiDataTileModeError.eobj]

```python
eobj = eobj
```

### `traceback_info` [#src.rdetoolkit.exceptions.MultiDataTileModeError.traceback_info]

```python
traceback_info = traceback_info
```
