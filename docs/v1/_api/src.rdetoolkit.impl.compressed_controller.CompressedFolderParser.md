## `CompressedFolderParser` [#src.rdetoolkit.impl.compressed_controller.CompressedFolderParser]

```python
class CompressedFolderParser(xlsx_invoice: pd.DataFrame)
```

Parser for compressed folders, extracting contents and ensuring they match an expected structure.

This parser is specifically designed for compressed folders. It extracts the content
and verifies against a provided xlsx invoice structure.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `xlsx_invoice` | `pd.DataFrame` | DataFrame representing the expected structure or content description of the compressed folder contents. |

### `xlsx_invoice` [#src.rdetoolkit.impl.compressed_controller.CompressedFolderParser.xlsx_invoice]

```python
xlsx_invoice = xlsx_invoice
```

### `read` [#src.rdetoolkit.impl.compressed_controller.CompressedFolderParser.read]

```python
def read(self, zipfile: Path, target_path: Path) -> list[tuple[Path, ...]]
```

Extracts the contents of the zipfile and returns validated file paths.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `zipfile` | `Path` | Path to the compressed folder to be read. | *required* |
| `target_path` | `Path` | Destination directory where the zipfile will be extracted. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[tuple[Path, ...]]` | List[Tuple[Path, ...]]: A list of tuples containing file paths that have been |
| `list[tuple[Path, ...]]` | validated based on unique directory names. |

### `validation_uniq_fspath` [#src.rdetoolkit.impl.compressed_controller.CompressedFolderParser.validation_uniq_fspath]

```python
def validation_uniq_fspath(
    self,
    target_path: str | Path,
    exclude_names: list[str],
) -> dict[str, list[Path]]
```

Check if there are any non-unique directory names under the target directory.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `target_path` | `str \| Path` | The directory path to scan | *required* |
| `exclude_names` | `list[str]` | Excluded files | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | An exception is raised when duplicate directory names are detected |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, list[Path]]` | dict[str, Path]: Returns the unique directory names and a list of files under each directory |

**Note:**

This function checks for the existence of folders with the same name,
differing only in case (e.g., 'folder1' and 'Folder1'). In a Unix-based filesystem,
such folders can coexist when creating a zip file. However, Windows does not allow
for this coexistence when downloading and unzipping the file, leading to an unzip
failure in my environment. Therefore, it's necessary to check for folders whose names
differ only in case.
