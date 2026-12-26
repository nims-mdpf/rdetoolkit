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
