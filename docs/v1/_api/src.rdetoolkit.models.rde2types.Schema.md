## `Schema` [#src.rdetoolkit.models.rde2types.Schema]

```python
class Schema()
```

Represents a schema definition as a Typed Dictionary.

This class is used to define the structure of a schema with optional keys.
It extends TypedDict with `total=False` to allow partial dictionaries.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `type` | `str` | The type of the schema. |
| `format` | `str` | The format of the schema. |

### `format` [#src.rdetoolkit.models.rde2types.Schema.format]

```python
format: str
```

### `type` [#src.rdetoolkit.models.rde2types.Schema.type]

```python
type: str
```
