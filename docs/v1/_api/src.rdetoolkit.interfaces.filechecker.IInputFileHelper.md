## `IInputFileHelper` [#src.rdetoolkit.interfaces.filechecker.IInputFileHelper]

```python
class IInputFileHelper()
```

An abstract interface representing a helper for input file operations.

This interface defines the expected operations to handle and process zip files
among a list of input files.

[\<griffe._internal.docstrings.models.DocstringFunction object at 0x1081eb890\>, \<griffe._internal.docstrings.models.DocstringFunction object at 0x1081ebb10\>]

### `get_zipfiles` *abstractmethod* [#src.rdetoolkit.interfaces.filechecker.IInputFileHelper.get_zipfiles]

```python
def get_zipfiles(self, input_files: list[Path]) -> ZipFilesPathList
```

Retrieves a list of paths to zip files from a list of input file paths.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `input_files` | `list[Path]` | A list of file paths to search for zip files. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `ZipFilesPathList` | A list of paths pointing to the found zip files. |

**Note:**

Future versions may return tuple[ZipFile, ...] for enhanced type safety.
Consider using ZipFile type for stricter validation in new implementations.

### `unpacked` *abstractmethod* [#src.rdetoolkit.interfaces.filechecker.IInputFileHelper.unpacked]

```python
def unpacked(self, zipfile: Path, target_dir: Path) -> UnZipFilesPathList
```

Unpacks a specified zip file into a target directory and returns a list of paths to the unpacked files.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `zipfile` | `Path` | The path to the zip file to be unpacked. | *required* |
| `target_dir` | `Path` | The directory where the zip file contents will be unpacked. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `UnZipFilesPathList` | A list of paths to the unpacked files. |

**Note:**

Consider using ZipFile type for zipfile parameter and ValidatedDirectory
for target_dir in future versions for enhanced type safety and validation.
