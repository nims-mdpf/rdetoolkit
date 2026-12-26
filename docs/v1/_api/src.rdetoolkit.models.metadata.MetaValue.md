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
