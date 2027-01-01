---
title: Validation API
slug: rdetoolkit/validation
---

## Purpose

This module provides validation functionality for template files in RDEToolKit. It validates the structure and data validity of metadata files (metadata.json) and invoice files (invoice.json).

## Key Features

### Metadata Validation
- Structure validation of metadata.json files
- Schema validation using Pydantic models
- Detailed error message provision

### Invoice Validation
- Schema validation of invoice.json files
- Consistency verification with invoice.schema.json
- JSONSchema Draft 2020-12 compliant validation

---

## `MetadataValidator` [#src.rdetoolkit.validation.MetadataValidator]

```python
class MetadataValidator()
```

Validator for metadata files (metadata.json).

This validator checks metadata.json files against the
MetadataItem Pydantic model, ensuring proper structure
for actual metadata data.

**Note:**

This is separate from MetadataDefinitionValidator which validates
metadata-def.json files (metadata definitions).

### `schema` [#src.rdetoolkit.validation.MetadataValidator.schema]

```python
schema = MetadataItem
```

### `validate` [#src.rdetoolkit.validation.MetadataValidator.validate]

```python
def validate(
    self,
    *,
    path: str | Path | None = None,
    json_obj: dict[str, Any] | None = None,
) -> dict[str, Any]
```

Validates the provided JSON data against the MetadataItem schema.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Union[str, Path]` | The path to the JSON file to be validated. Defaults to None. | `None` |
| `json_obj` | `dict[str, Any]` | The JSON object to be validated. Defaults to None. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The validated JSON data. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If neither 'path' nor 'json_obj' is provided. |
| `ValueError` | If both 'path' and 'json_obj' are provided. |
| `ValueError` | If an unexpected error occurs. |

---

## `metadata_validate` [#src.rdetoolkit.validation.metadata_validate]

```python
def metadata_validate(path: str | Path) -> None
```

Validate metadata.json file.

This function validates the metadata.json file (actual metadata data)
specified by the given path. It checks if the file exists and then uses
MetadataValidator to validate the file against the MetadataItem schema.

**Note:**

This function is for metadata.json files. For metadata-def.json
files, use MetadataDefinitionValidator instead.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Union[str, Path]` | The path to the metadata.json file. | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If the schema and path do not exist. |
| `MetadataValidationError` | If there is an error in validating the metadata file. |

---

## `InvoiceValidator` [#src.rdetoolkit.validation.InvoiceValidator]

```python
class InvoiceValidator(schema_path: str | Path)
```

### `pre_basic_info_schema` [#src.rdetoolkit.validation.InvoiceValidator.pre_basic_info_schema]

```python
pre_basic_info_schema = os.path.join(os.path.dirname(__file__), 'static', 'invoice_basic_and_sample.schema_.json')
```

### `schema` [#src.rdetoolkit.validation.InvoiceValidator.schema]

```python
schema = self.__pre_validate()
```

### `schema_path` [#src.rdetoolkit.validation.InvoiceValidator.schema_path]

```python
schema_path = schema_path
```

### `__get_data` [#src.rdetoolkit.validation.InvoiceValidator.__get_data]

```python
def __get_data(
    self,
    path: str | Path | None,
    obj: Mapping[str, Any] | None,
) -> dict[str, Any]
```

Get validation data from path or object.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str \| Path \| None` | Path to JSON file | *required* |
| `obj` | `Mapping[str, Any] \| None` | Mapping object to validate (will be normalized to dict) | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: Data to validate (always a concrete dict) |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If neither path nor obj provided, or if both are provided |

### `__pre_validate` [#src.rdetoolkit.validation.InvoiceValidator.__pre_validate]

```python
def __pre_validate(self) -> dict[str, Any]
```

### `__temporarily_modify_json_schema` [#src.rdetoolkit.validation.InvoiceValidator.__temporarily_modify_json_schema]

```python
def __temporarily_modify_json_schema(self) -> dict[str, Any] | None
```

Temporarily modifies the structure of the schema to validate invoice.json using invoice.schema.json.

This method modifies the 'generalAttributes' and 'specificAttributes' sections of the schema by replacing
the 'items' with a new dictionary that has 'oneOf' as the key and the original 'items' as the value.
This allows the schema to validate invoice.json using invoice.schema.json.

**Note:**

- The modifications are temporary and only affect the current instance of the schema.
- If the 'sample' property does not exist in the schema, the method returns the original schema without any modifications.

### `validate` [#src.rdetoolkit.validation.InvoiceValidator.validate]

```python
def validate(
    self,
    *,
    path: str | Path | None = None,
    obj: Mapping[str, Any] | None = None,
    preserve_none_values: bool = False,
) -> dict[str, Any]
```

Validate the provided JSON data against the schema.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Optional[Union[str, Path]]` | The path to the JSON file to validate. | `None` |
| `obj` | `Optional[Mapping[str, Any]]` | The mapping object to validate. The mapping will be copied to a dict, enabling read-only intent while maintaining internal dict behavior. Accepts any Mapping type including dict, MappingProxyType, ChainMap, etc. | `None` |
| `preserve_none_values` | `bool` | If True, returns original data with None values preserved after successful validation. Validation itself is always performed against a cleaned copy without None values. | `False` |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If neither 'path' nor 'obj' is provided. |
| `ValueError` | If both 'path' and 'obj' are provided. |
| `InvoiceSchemaValidationError` | If validation fails against the schema. |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The validated data as a concrete dict. |

---

## `invoice_validate` [#src.rdetoolkit.validation.invoice_validate]

```python
def invoice_validate(path: str | Path, schema: str | Path) -> None
```

invoice.json validation function.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Union[str, Path]` | invoice.json file path | *required* |
| `schema` | `Union[str, Path]` | invoice.schema.json file path | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If the provided schema file does not exist. |
| `FileNotFoundError` | If the provided invoice.json file does not exist. |
| `InvoiceSchemaValidationError` | If the invoice.json file fails to validate against the schema. |

---

## Practical Usage

### Metadata File Validation

```python title="metadata_validation.py"
from rdetoolkit.validation import MetadataValidator, metadata_validate
from rdetoolkit.exceptions import MetadataValidationError
from pathlib import Path

# Basic metadata validation
try:
    metadata_path = Path("data/meta/metadata.json")
    metadata_validate(metadata_path)
    print("Metadata file is valid")
except MetadataValidationError as e:
    print(f"Metadata validation error: {e}")
except FileNotFoundError as e:
    print(f"File not found: {e}")

# Validation using MetadataValidator class
validator = MetadataValidator()

# Validate from file path
try:
    validated_data = validator.validate(path=metadata_path)
    print(f"Validated data: {validated_data}")
except ValueError as e:
    print(f"Validation error: {e}")

# Direct validation from JSON object
metadata_obj = {
    "basic": {
        "dataName": "Experiment Data 001",
        "description": "Temperature measurement experiment"
    },
    "sample": {
        "generalAttributes": [],
        "specificAttributes": []
    }
}

try:
    validated_data = validator.validate(json_obj=metadata_obj)
    print("JSON object is valid")
except ValueError as e:
    print(f"Validation error: {e}")
```

### Invoice File Validation

```python title="invoice_validation.py"
from rdetoolkit.validation import InvoiceValidator, invoice_validate
from rdetoolkit.exceptions import InvoiceSchemaValidationError
from pathlib import Path

# Basic invoice validation
try:
    invoice_path = Path("data/invoice/invoice.json")
    schema_path = Path("data/tasksupport/invoice.schema.json")
    
    invoice_validate(invoice_path, schema_path)
    print("Invoice file is valid")
except InvoiceSchemaValidationError as e:
    print(f"Invoice validation error: {e}")
except FileNotFoundError as e:
    print(f"File not found: {e}")

# Detailed validation using InvoiceValidator class
validator = InvoiceValidator(schema_path)

# Validate from file path
try:
    validated_data = validator.validate(path=invoice_path)
    print("Invoice file validation completed")
    print(f"Data name: {validated_data.get('basic', {}).get('dataName')}")
except InvoiceSchemaValidationError as e:
    print(f"Schema validation error: {e}")

# Direct validation from JSON object
invoice_obj = {
    "basic": {
        "dataName": "Experiment Data 001",
        "description": "Temperature measurement experiment",
        "tags": ["temperature", "measurement"]
    },
    "sample": {
        "generalAttributes": [],
        "specificAttributes": []
    }
}

try:
    validated_data = validator.validate(obj=invoice_obj)
    print("Invoice object is valid")
except InvoiceSchemaValidationError as e:
    print(f"Validation error: {e}")
```

### Batch Validation Processing

```python title="batch_validation.py"
from rdetoolkit.validation import metadata_validate, invoice_validate
from pathlib import Path
import logging

def validate_rde_files(data_dir: Path):
    """Batch validation of RDE file groups"""
    results = {
        "metadata": False,
        "invoice": False,
        "errors": []
    }
    
    # Validate metadata file
    metadata_path = data_dir / "meta" / "metadata.json"
    if metadata_path.exists():
        try:
            metadata_validate(metadata_path)
            results["metadata"] = True
            print(f"✓ Metadata validation successful: {metadata_path}")
        except Exception as e:
            results["errors"].append(f"Metadata error: {e}")
            print(f"✗ Metadata validation failed: {e}")
    
    # Validate invoice file
    invoice_path = data_dir / "invoice" / "invoice.json"
    schema_path = data_dir / "tasksupport" / "invoice.schema.json"
    
    if invoice_path.exists() and schema_path.exists():
        try:
            invoice_validate(invoice_path, schema_path)
            results["invoice"] = True
            print(f"✓ Invoice validation successful: {invoice_path}")
        except Exception as e:
            results["errors"].append(f"Invoice error: {e}")
            print(f"✗ Invoice validation failed: {e}")
    
    return results

# Usage example
data_directory = Path("data/experiment_001")
validation_results = validate_rde_files(data_directory)

if all([validation_results["metadata"], validation_results["invoice"]]):
    print("All file validations successful")
else:
    print("Validation errors found:")
    for error in validation_results["errors"]:
        print(f"  - {error}")
```
