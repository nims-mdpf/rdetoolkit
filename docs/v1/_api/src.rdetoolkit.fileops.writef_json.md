## `writef_json` [#src.rdetoolkit.fileops.writef_json]

```python
def writef_json(
    path: str | Path,
    obj: dict[str, Any],
    *,
    enc: str = 'utf_8',
) -> dict[str, Any]
```

Writes an content to a JSON file.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str \| Path` | Path to the destination JSON file. | *required* |
| `obj` | `dict[str, Any]` | Invoice object to be serialized and written. | *required* |
| `enc` | `str` | Encoding to use when writing the file. Defaults to "utf_8". | `'utf_8'` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The parsed json object. |
