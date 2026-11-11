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
