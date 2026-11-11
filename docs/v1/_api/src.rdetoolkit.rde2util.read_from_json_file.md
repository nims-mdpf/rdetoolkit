## `read_from_json_file` [#src.rdetoolkit.rde2util.read_from_json_file]

```python
def read_from_json_file(invoice_file_path: RdeFsPath) -> dict[str, Any]
```

A function that reads json file and returns the json object.

.. deprecated:: 1.1.0
    Use :func:`rdetoolkit.fileops.readf_json` instead.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoice_file_path` | `RdeFsPath` | The path to the JSON file. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The parsed json object. |
