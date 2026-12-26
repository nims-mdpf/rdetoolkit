## `InvoiceModeError` [#src.rdetoolkit.exceptions.InvoiceModeError]

```python
class InvoiceModeError(
    emsg: str = '',
    ecode: int = 100,
    eobj: Any | None = None,
    traceback_info: str | None = None,
)
```

Exception raised for errors related to invoice mode.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `emsg` | `str` | Error message describing the exception. |
| `ecode` | `int` | Error code associated with the exception. Default is 100. |
| `eobj` | `Any \| None` | Optional object related to the exception. Default is None. |
| `traceback_info` | `str \| None` | Optional traceback information. Default is None. |

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `emsg` | `str` | Error message describing the exception. | `''` |
| `ecode` | `int` | Error code associated with the exception. Default is 100. | `100` |
| `eobj` | `Any \| None` | Optional object related to the exception. Default is None. | `None` |
| `traceback_info` | `str \| None` | Optional traceback information. Default is None. | `None` |

### `ecode` [#src.rdetoolkit.exceptions.InvoiceModeError.ecode]

```python
ecode = ecode
```

### `emsg` [#src.rdetoolkit.exceptions.InvoiceModeError.emsg]

```python
emsg = emsg
```

### `eobj` [#src.rdetoolkit.exceptions.InvoiceModeError.eobj]

```python
eobj = eobj
```

### `traceback_info` [#src.rdetoolkit.exceptions.InvoiceModeError.traceback_info]

```python
traceback_info = traceback_info
```
