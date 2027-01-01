---
title: rdetoolkit.exceptions
slug: rdetoolkit/exceptions
---

`rdetoolkit.exceptions` defines the exceptions carried over from v1. When a structuring process raises `StructuredError(emsg, ecode)`, its code and message are written to `data/job.failed`. In a flow declared with `@flow(error_code=...)`, the code and message of a `StructuredError` raised by the body are still kept.

You can also import `ProcessingError`, added in v2, from this module. Its definition and usage are in [rdetoolkit.errors](</rdetoolkit/en/rdetoolkit/errors>). For processing failures that you want to report to users, use `ProcessingError`, which does not require you to choose a code. Use `StructuredError` when you need to return a custom code that the RDE side defined.

`SkipRemainingProcessorsError` was used to control the v1 processing pipeline (removed in v2), so this page does not cover it.

---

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

---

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

---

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

---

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

---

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

---

## `InvoiceSchemaValidationError` [#src.rdetoolkit.exceptions.InvoiceSchemaValidationError]

```python
class InvoiceSchemaValidationError(message: str = 'Validation error')
```

Raised when a validation error occurs.

### `message` [#src.rdetoolkit.exceptions.InvoiceSchemaValidationError.message]

```python
message = message
```

---

## `MetadataValidationError` [#src.rdetoolkit.exceptions.MetadataValidationError]

```python
class MetadataValidationError(message: str = 'Validation error')
```

Raised when a validation error occurs.

### `message` [#src.rdetoolkit.exceptions.MetadataValidationError.message]

```python
message = message
```

---

## `ConfigError` [#src.rdetoolkit.exceptions.ConfigError]

```python
class ConfigError(
    message: str,
    *,
    file_path: str | None = None,
    error_type: str = 'unknown',
    line_number: int | None = None,
    column_number: int | None = None,
    field_name: str | None = None,
    doc_url: str = 'https://nims-mdpf.github.io/rdetoolkit/usage/config/config/',
)
```

Exception raised for configuration file loading errors.

This exception provides structured, informative error messages for configuration
file failures, including file paths, error types, line/column information for
parse errors, and documentation links.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `message` | `str` | The error message describing what went wrong. |
| `file_path` | `str \| None` | Path to the configuration file that failed to load. |
| `error_type` | `str` | Type of error (e.g., 'file_not_found', 'parse_error', 'validation_error'). |
| `line_number` | `int \| None` | Line number where error occurred (for parse errors). |
| `column_number` | `int \| None` | Column number where error occurred (for parse errors). |
| `field_name` | `str \| None` | Field name that failed validation (for validation errors). |
| `doc_url` | `str` | Documentation URL for help and troubleshooting. |

**Examples:**

File not found error:

```python
>>> raise ConfigError(
...     "Configuration file not found",
...     file_path="config.yaml",
...     error_type="file_not_found"
... )
```

Parse error with line information:

```python
>>> raise ConfigError(
...     "Invalid YAML syntax: expected <block end>",
...     file_path="config.yaml",
...     error_type="parse_error",
...     line_number=10,
...     column_number=5
... )
```

Validation error with field information:

```python
>>> raise ConfigError(
...     "Invalid value for field",
...     file_path="config.yaml",
...     error_type="validation_error",
...     field_name="system.extended_mode"
... )
```

### `column_number` [#src.rdetoolkit.exceptions.ConfigError.column_number]

```python
column_number: int | None = column_number
```

### `doc_url` [#src.rdetoolkit.exceptions.ConfigError.doc_url]

```python
doc_url: str = doc_url
```

### `error_type` [#src.rdetoolkit.exceptions.ConfigError.error_type]

```python
error_type: str = error_type
```

### `field_name` [#src.rdetoolkit.exceptions.ConfigError.field_name]

```python
field_name: str | None = field_name
```

### `file_path` [#src.rdetoolkit.exceptions.ConfigError.file_path]

```python
file_path: str | None = file_path
```

### `line_number` [#src.rdetoolkit.exceptions.ConfigError.line_number]

```python
line_number: int | None = line_number
```

### `message` [#src.rdetoolkit.exceptions.ConfigError.message]

```python
message: str = message
```

---

## `DataRetrievalError` [#src.rdetoolkit.exceptions.DataRetrievalError]

```python
class DataRetrievalError(message: str = 'Data retrieval error')
```

Raised when an error occurs during data retrieval.

### `message` [#src.rdetoolkit.exceptions.DataRetrievalError.message]

```python
message = message
```

---

## `NoResultsFoundError` [#src.rdetoolkit.exceptions.NoResultsFoundError]

```python
class NoResultsFoundError(message: str = 'No results found')
```

Raised when no results are found.

### `message` [#src.rdetoolkit.exceptions.NoResultsFoundError.message]

```python
message = message
```

---

## `InvalidSearchParametersError` [#src.rdetoolkit.exceptions.InvalidSearchParametersError]

```python
class InvalidSearchParametersError(message: str = 'Invalid search term')
```

Raised when an invalid search term is used.

### `message` [#src.rdetoolkit.exceptions.InvalidSearchParametersError.message]

```python
message = message
```
