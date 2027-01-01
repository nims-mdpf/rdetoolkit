---
title: rdetoolkit.models.metadata
slug: rdetoolkit/models/metadata
---

`rdetoolkit.models.metadata` defines models for the items and values of `metadata.json`. The CLI command `rdetoolkit validate metadata-def` validates a metadata definition with these models.

---

## `MetadataItem` [#src.rdetoolkit.models.metadata.MetadataItem]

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

### `constant` [#src.rdetoolkit.models.metadata.MetadataItem.constant]

```python
constant: dict[str, MetaValue]
```

### `variable` [#src.rdetoolkit.models.metadata.MetadataItem.variable]

```python
variable: ValidableItems
```

---

## `ValidableItems` [#src.rdetoolkit.models.metadata.ValidableItems]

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

### `root` [#src.rdetoolkit.models.metadata.ValidableItems.root]

```python
root: list[dict[str, MetaValue]]
```

---

## `MetaValue` [#src.rdetoolkit.models.metadata.MetaValue]

```python
class MetaValue()
```

Metadata class for the 'value' and 'unit' attributes.

### `unit` [#src.rdetoolkit.models.metadata.MetaValue.unit]

```python
unit: str | None = None
```

### `value` [#src.rdetoolkit.models.metadata.MetaValue.value]

```python
value: Any
```

### `check_value_size` *classmethod* [#src.rdetoolkit.models.metadata.MetaValue.check_value_size]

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

---

## `Variable` [#src.rdetoolkit.models.metadata.Variable]

```python
class Variable()
```

Metadata class for the 'variable' attribute.

### `variable` [#src.rdetoolkit.models.metadata.Variable.variable]

```python
variable: dict[str, Any]
```

### `check_value_size` *classmethod* [#src.rdetoolkit.models.metadata.Variable.check_value_size]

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
