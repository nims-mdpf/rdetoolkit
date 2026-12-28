## `CompressedFlatFileParser` [#src.rdetoolkit.impl.compressed_controller.CompressedFlatFileParser]

```python
class CompressedFlatFileParser(xlsx_invoice: pd.DataFrame)
```

Parser for compressed flat files, providing functionality to read and extract the contents.

This parser specifically deals with flat files that are compressed. It extracts the files
and ensures they match the expected structure described in an excelinvoice.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `xlsx_invoice` | `pd.DataFrame` | DataFrame representing the expected structure or content description of the compressed files. |

### `xlsx_invoice` [#src.rdetoolkit.impl.compressed_controller.CompressedFlatFileParser.xlsx_invoice]

```python
xlsx_invoice = xlsx_invoice
```

### `read` [#src.rdetoolkit.impl.compressed_controller.CompressedFlatFileParser.read]

```python
def read(self, zipfile: Path, target_path: Path) -> list[tuple[Path, ...]]
```

Extracts the contents of the zipfile to the target path and checks their existence against the Excelinvoice.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `zipfile` | `Path` | Path to the compressed flat file to be read. | *required* |
| `target_path` | `Path` | Destination directory where the zipfile will be extracted to. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[tuple[Path, ...]]` | List[Tuple[Path, ...]]: A list of tuples containing file paths. Each tuple |
| `list[tuple[Path, ...]]` | represents files from the compressed archive that matched the xlsx_invoice structure. |
