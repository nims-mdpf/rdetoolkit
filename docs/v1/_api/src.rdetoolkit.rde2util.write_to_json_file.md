## `write_to_json_file` [#src.rdetoolkit.rde2util.write_to_json_file]

```python
def write_to_json_file(
    invoicefile_path: RdeFsPath,
    invoiceobj: dict[str, Any],
    enc: str = 'utf_8',
) -> None
```

Writes an content to a JSON file.

.. deprecated:: 1.0.0
    Use :func:`rdetoolkit.fileops.writef_json` instead.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoicefile_path` | `RdeFsPath` | Path to the destination JSON file. | *required* |
| `invoiceobj` | `dict[str, Any]` | Object to be serialized and written. | *required* |
| `enc` | `str` | Encoding to use when writing the file. Defaults to "utf_8". | `'utf_8'` |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | dict[str, Any]: The written json object. |
