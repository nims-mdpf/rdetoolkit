## `ExcelInvoiceModeError` [#src.rdetoolkit.exceptions.ExcelInvoiceModeError]

```python
class ExcelInvoiceModeError(
    emsg: str = '',
    ecode: int = 101,
    eobj: Any | None = None,
    traceback_info: str | None = None,
)
```

Exception raised for errors related to Excelinvoice mode.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `emsg` | `str` | Error message describing the exception. |
| `ecode` | `int` | Error code associated with the exception. Default is 101. |
| `eobj` | `Any \| None` | Optional object related to the exception. Default is None. |
| `traceback_info` | `str \| None` | Optional traceback information. Default is None. |

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `emsg` | `str` | Error message describing the exception. | `''` |
| `ecode` | `int` | Error code associated with the exception. Default is 102. | `101` |
| `eobj` | `Any \| None` | Optional object related to the exception. Default is None. | `None` |
| `traceback_info` | `str \| None` | Optional traceback information. Default is None. | `None` |

### `ecode` [#src.rdetoolkit.exceptions.ExcelInvoiceModeError.ecode]

```python
ecode = ecode
```

### `emsg` [#src.rdetoolkit.exceptions.ExcelInvoiceModeError.emsg]

```python
emsg = emsg
```

### `eobj` [#src.rdetoolkit.exceptions.ExcelInvoiceModeError.eobj]

```python
eobj = eobj
```

### `traceback_info` [#src.rdetoolkit.exceptions.ExcelInvoiceModeError.traceback_info]

```python
traceback_info = traceback_info
```
