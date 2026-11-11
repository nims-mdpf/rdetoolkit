## `parse_compressedfile_mode` [#src.rdetoolkit.impl.compressed_controller.parse_compressedfile_mode]

```python
def parse_compressedfile_mode(
    xlsx_invoice: pd.DataFrame,
) -> ICompressedFileStructParser
```

Parses the mode of a compressed file and returns the corresponding parser object.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `xlsx_invoice` | `pandas.DataFrame` | The invoice data in Excel format. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `ICompressedFileStructParser` | An instance of the compressed file structure parser. |
