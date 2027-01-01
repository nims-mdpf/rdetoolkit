---
title: Exceptions API
slug: rdetoolkit/exceptions
---

## Purpose

This module defines specialized exception classes for RDEToolKit. It provides exception handling specific to structured processing, metadata validation, invoice schema validation, and other functionality.

## Key Features

### Specialized Exception Classes
- Exceptions specific to structured processing
- Error handling for each mode
- Metadata validation errors
- Invoice schema validation errors

### Error Classification
- Function-specific error classification
- Detailed error information provision
- Debugging support information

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

## Practical Usage

### Structuring Processing Error Handling

```python title="structured_error_handling.py"
from rdetoolkit.exceptions import StructuredError
from rdetoolkit.workflows import run

def safe_structured_processing(dataset_function):
    """Safe structured processing execution"""
    try:
        result = run(custom_dataset_function=dataset_function)
        print(f"Structured processing completed: {result}")
        return result

    except StructuredError as e:
        print(f"Structured processing error: {e}")
        print(f"Error type: {type(e).__name__}")

        if hasattr(e, 'error_code'):
            print(f"Error code: {e.error_code}")
        if hasattr(e, 'context'):
            print(f"Error context: {e.context}")

        return {"status": "error", "error": str(e)}

    except Exception as e:
        print(f"Unexpected error: {e}")
        return {"status": "unexpected_error", "error": str(e)}

# Usage example
def problematic_dataset_function(srcpaths, resource_paths):
    raise StructuredError("Error occurred in dataset processing")

result = safe_structured_processing(problematic_dataset_function)
print(f"Final result: {result}")
```

### Mode-Specific Error Handling

```python title="mode_specific_errors.py"
from rdetoolkit.exceptions import (
    InvoiceModeError,
    ExcelInvoiceModeError,
    MultiDataTileModeError,
    RdeFormatModeError
)

def handle_mode_specific_error(mode: str, operation):
    """Mode-specific error handling"""
    try:
        return operation()
    except InvoiceModeError as e:
        print(f"Invoice mode error: {e}")
        return {"status": "invoice_error", "error": str(e)}
    except ExcelInvoiceModeError as e:
        print(f"ExcelInvoice mode error: {e}")
        return {"status": "excel_invoice_error", "error": str(e)}
    except MultiDataTileModeError as e:
        print(f"MultiDataTile mode error: {e}")
        return {"status": "multidatatile_error", "error": str(e)}
    except RdeFormatModeError as e:
        print(f"RdeFormat mode error: {e}")
        return {"status": "rdeformat_error", "error": str(e)}

# Usage examples
def invoice_operation():
    raise InvoiceModeError("Error occurred in Invoice processing")

def excel_operation():
    raise ExcelInvoiceModeError("Error occurred in ExcelInvoice processing")

result1 = handle_mode_specific_error("Invoice", invoice_operation)
result2 = handle_mode_specific_error("ExcelInvoice", excel_operation)
```

### Validation Error Handling

```python title="validation_errors.py"
from rdetoolkit.exceptions import MetadataValidationError, InvoiceSchemaValidationError
from rdetoolkit.validation import metadata_validate, invoice_validate
from pathlib import Path

def comprehensive_validation(data_dir: Path):
    """Comprehensive validation processing"""
    results = {"metadata": None, "invoice": None, "errors": []}

    # Metadata validation
    metadata_path = data_dir / "meta" / "metadata.json"
    try:
        metadata_validate(metadata_path)
        results["metadata"] = "valid"
        print(f"✓ Metadata validation successful: {metadata_path}")
    except MetadataValidationError as e:
        results["metadata"] = "invalid"
        results["errors"].append(f"Metadata error: {e}")
        print(f"✗ Metadata validation failed: {e}")

    # Invoice validation
    invoice_path = data_dir / "invoice" / "invoice.json"
    schema_path = data_dir / "tasksupport" / "invoice.schema.json"
    try:
        invoice_validate(invoice_path, schema_path)
        results["invoice"] = "valid"
        print(f"✓ Invoice validation successful: {invoice_path}")
    except InvoiceSchemaValidationError as e:
        results["invoice"] = "invalid"
        results["errors"].append(f"Invoice error: {e}")
        print(f"✗ Invoice validation failed: {e}")

    return results

# Usage example
data_directory = Path("data/experiment_001")
validation_results = comprehensive_validation(data_directory)

if all([validation_results["metadata"] == "valid", validation_results["invoice"] == "valid"]):
    print("All validations successful")
else:
    print("Validation errors found:")
    for error in validation_results["errors"]:
        print(f"  - {error}")
```
