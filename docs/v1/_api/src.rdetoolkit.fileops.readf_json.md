## `readf_json` [#src.rdetoolkit.fileops.readf_json]

```python
def readf_json(path: str | Path) -> dict[str, Any]
```

A function that reads a JSON file and returns the JSON object.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str \| Path` | The path to the JSON file. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The parsed json object. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If an error occurs while processing the file. |
