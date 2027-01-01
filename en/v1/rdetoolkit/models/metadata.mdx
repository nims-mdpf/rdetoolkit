---
title: Metadata Models API
slug: rdetoolkit/models/metadata
sidebar:
  label: Metadata Models
---

## Purpose

This module defines data models for metadata management in RDEToolKit. It provides structured metadata definitions, validation models, and type-safe representations for metadata files used in structured data processing.

## Key Features

### Metadata Structure Models
- Comprehensive metadata structure definitions
- Pydantic-based validation and serialization
- Type-safe metadata representation

### Data Validation
- Schema validation for metadata files
- Field validation with descriptive error messages
- Automatic type conversion and validation

---

## `metadata` [#src.rdetoolkit.models.metadata]

### `MAX_VALUE_SIZE` [#src.rdetoolkit.models.metadata.MAX_VALUE_SIZE]

```python
MAX_VALUE_SIZE: Final[int] = 1024
```

### `MetaValue` [#src.rdetoolkit.models.metadata.MetaValue]

```python
class MetaValue()
```

Metadata class for the 'value' and 'unit' attributes.

#### `unit` [#src.rdetoolkit.models.metadata.MetaValue.unit]

```python
unit: str | None = None
```

#### `value` [#src.rdetoolkit.models.metadata.MetaValue.value]

```python
value: Any
```

#### `check_value_size` *classmethod* [#src.rdetoolkit.models.metadata.MetaValue.check_value_size]

```python
def check_value_size(cls, v: Any) -> Any
```

Validator that verifies that the size of the 'value' does not exceed 1024 bytes if it is a string.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `v` | `dict[str, Any]` | Value of the metadata | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | Exception error if the value of the metadata is more than 1024 bytes |

### `MetadataDefEntry` [#src.rdetoolkit.models.metadata.MetadataDefEntry]

```python
class MetadataDefEntry()
```

Single metadata definition entry in metadata-def.json.

Represents one metadata item definition. This is used for metadata-def.json,
not for metadata.json (which uses MetadataItem instead).

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `name` | `NameField` | Multilingual name (ja/en required) |
| `schema_field` | `SchemaField` | Type and format definition (type required, serialized as "schema") |
| `unit` | `str \| None` | Optional unit for the metadata value |
| `description` | `str \| None` | Optional description |
| `uri` | `AnyUrl \| None` | Optional URI/URL for the metadata key |
| `mode` | `str \| None` | Optional measurement mode |
| `order` | `int \| None` | Optional display order |
| `original_name` | `str \| None` | Optional original name (serialized as "originalName") |

**Example:**

```json
{
    "temperature": {
        "name": {"ja": "温度", "en": "Temperature"},
        "schema": {"type": "number"},
        "unit": "K"
    }
}
```

#### `description` [#src.rdetoolkit.models.metadata.MetadataDefEntry.description]

```python
description: str | None = None
```

#### `mode` [#src.rdetoolkit.models.metadata.MetadataDefEntry.mode]

```python
mode: str | None = None
```

#### `model_config` [#src.rdetoolkit.models.metadata.MetadataDefEntry.model_config]

```python
model_config = ConfigDict(extra='allow', populate_by_name=True)
```

#### `name` [#src.rdetoolkit.models.metadata.MetadataDefEntry.name]

```python
name: NameField
```

#### `order` [#src.rdetoolkit.models.metadata.MetadataDefEntry.order]

```python
order: int | None = None
```

#### `original_name` [#src.rdetoolkit.models.metadata.MetadataDefEntry.original_name]

```python
original_name: str | None = Field(default=None, alias='originalName')
```

#### `schema_field` [#src.rdetoolkit.models.metadata.MetadataDefEntry.schema_field]

```python
schema_field: SchemaField = Field(alias='schema')
```

#### `unit` [#src.rdetoolkit.models.metadata.MetadataDefEntry.unit]

```python
unit: str | None = None
```

#### `uri` [#src.rdetoolkit.models.metadata.MetadataDefEntry.uri]

```python
uri: AnyUrl | None = None
```

### `MetadataDefinition` [#src.rdetoolkit.models.metadata.MetadataDefinition]

```python
class MetadataDefinition()
```

metadata-def.json root model.

Represents the entire metadata definition file as a dictionary
mapping metadata keys to their definitions. This is used for
metadata-def.json, not for metadata.json (which uses MetadataItem instead).

**Example:**

```json
{
    "temperature": {
        "name": {"ja": "温度", "en": "Temperature"},
        "schema": {"type": "number"},
        "unit": "K"
    },
    "operator": {
        "name": {"ja": "測定者", "en": "Operator"},
        "schema": {"type": "string"}
    }
}
```

#### `root` [#src.rdetoolkit.models.metadata.MetadataDefinition.root]

```python
root: dict[str, MetadataDefEntry]
```

### `MetadataItem` [#src.rdetoolkit.models.metadata.MetadataItem]

```python
class MetadataItem()
```

metadata.json class.

Stores metadata extracted by the data structuring process.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `constant` | `dict[str, MetaValue]` | A set of metadata common to all measurements. |
| `variable` | `ValidableItems` | An array of metadata sets that vary with each measurement. |

#### `constant` [#src.rdetoolkit.models.metadata.MetadataItem.constant]

```python
constant: dict[str, MetaValue]
```

#### `variable` [#src.rdetoolkit.models.metadata.MetadataItem.variable]

```python
variable: ValidableItems
```

### `NameField` [#src.rdetoolkit.models.metadata.NameField]

```python
class NameField()
```

Multilingual name field for metadata definition.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `ja` | `str` | Japanese name |
| `en` | `str` | English name |

#### `en` [#src.rdetoolkit.models.metadata.NameField.en]

```python
en: str
```

#### `ja` [#src.rdetoolkit.models.metadata.NameField.ja]

```python
ja: str
```

### `SchemaField` [#src.rdetoolkit.models.metadata.SchemaField]

```python
class SchemaField()
```

Schema field for metadata definition.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `type` | `str` | Type of the metadata value. One of "array", "boolean", "integer", "number", "string" |
| `format` | `str \| None` | Optional format specifier. One of "date-time" or "duration" |

#### `format` [#src.rdetoolkit.models.metadata.SchemaField.format]

```python
format: str | None = None
```

#### `type` [#src.rdetoolkit.models.metadata.SchemaField.type]

```python
type: str
```

### `ValidableItems` [#src.rdetoolkit.models.metadata.ValidableItems]

```python
class ValidableItems()
```

A class representing validatable items of metadata.

This class inherits from `RootModel`, and the `root` attribute holds a list of dictionaries,
where each dictionary has a string as a key and a `MetaValue` as a value.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `root` | `list[dict[str, MetaValue]]` | A list of validatable items of metadata. |

#### `root` [#src.rdetoolkit.models.metadata.ValidableItems.root]

```python
root: list[dict[str, MetaValue]]
```

### `Variable` [#src.rdetoolkit.models.metadata.Variable]

```python
class Variable()
```

Metadata class for the 'variable' attribute.

#### `variable` [#src.rdetoolkit.models.metadata.Variable.variable]

```python
variable: dict[str, Any]
```

#### `check_value_size` *classmethod* [#src.rdetoolkit.models.metadata.Variable.check_value_size]

```python
def check_value_size(cls, v: dict[str, Any]) -> dict[str, Any]
```

Validator that verifies that the size of the 'variable' type metadata value does not exceed 1024 bytes.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `v` | `dict[str, Any]` | Metadata of 'variable' | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | Exception error if the value of the metadata is more than 1024 bytes |

---

## Practical Usage

### Basic Metadata Model Usage

```python title="basic_metadata.py"
from rdetoolkit.models.metadata import MetadataItem
from rdetoolkit.validation import metadata_validate
from pathlib import Path

# Validate metadata file
metadata_path = Path("data/meta/metadata.json")
try:
    metadata_validate(metadata_path)
    print("Metadata validation successful")
except Exception as e:
    print(f"Validation error: {e}")
```
