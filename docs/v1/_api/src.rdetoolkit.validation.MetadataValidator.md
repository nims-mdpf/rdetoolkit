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
