## `castval` [#src.rdetoolkit.rde2util.castval]

```python
def castval(valstr: Any, outtype: str | None, outfmt: str | None) -> Any
```

Cast the value-string to the specified type-string.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `valstr` | `Any` | Value to cast. | *required* |
| `outtype` | `str \| None` | Data type ("boolean", "integer", "number", "string"). | *required* |
| `outfmt` | `str \| None` | Data format (used only for "string" type). | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Any` | Casted value. For "string" without a format, returns the original value. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If the type conversion fails or the type is unknown. |
