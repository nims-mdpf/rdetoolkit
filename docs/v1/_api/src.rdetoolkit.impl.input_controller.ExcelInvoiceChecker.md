## `ExcelInvoiceChecker` [#src.rdetoolkit.impl.input_controller.ExcelInvoiceChecker]

```python
class ExcelInvoiceChecker(unpacked_dir_basename: Path)
```

A checker class to determine and parse the ExcelInvoice mode.

This class is used to identify, group, and validate the files in ExcelInvoice mode. The primary focus is on
determining the presence and validity of ZIP files, Excel Invoice files, and other file types.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `out_dir_temp` | `Path` | Temporary directory for unpacked content. |

[\<griffe._internal.docstrings.models.DocstringFunction object at 0x1077ceba0\>]

### `checker_type` *property* [#src.rdetoolkit.impl.input_controller.ExcelInvoiceChecker.checker_type]

```python
checker_type: str
```

Return the type identifier for this checker.

### `out_dir_temp` [#src.rdetoolkit.impl.input_controller.ExcelInvoiceChecker.out_dir_temp]

```python
out_dir_temp = unpacked_dir_basename
```

### `get_index` [#src.rdetoolkit.impl.input_controller.ExcelInvoiceChecker.get_index]

```python
def get_index(self, paths: Path, sort_items: Sequence) -> int
```

Retrieves the index of the `divided` folder.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `paths` | `pathlib.Path` | Directory path of the raw files. | *required* |
| `sort_items` | `Sequence` | A list of files sorted in the order described in the Excel invoice. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `int` | The index number. |

### `parse` [#src.rdetoolkit.impl.input_controller.ExcelInvoiceChecker.parse]

```python
def parse(self, src_dir_input: Path) -> tuple[RawFiles, Path | None]
```

Parse the source input directory, group files by their type, validate the groups, and return the raw files and Excel Invoice file.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_dir_input` | `Path` | Source directory containing the input files. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[RawFiles, Path \| None]` | tuple[RawFiles, Optional[Path]]: - RawFiles: List of tuples containing paths of raw files. - Optional[Path]: Path to the Excel Invoice file. |

**Note:**

This method uses legacy InputFilesGroup for backward compatibility.
New implementations should consider FileGroup for enhanced type safety.
Migration path: RawFiles -\> list[FileGroup] in future version.
