## `IInputFileChecker` [#src.rdetoolkit.interfaces.filechecker.IInputFileChecker]

```python
class IInputFileChecker()
```

An abstract interface for checking and parsing input files.

This interface is designed to define the structure for classes that handle the parsing of source input files. It's responsible for validating and extracting necessary information from these files.

### `checker_type` *abstractmethod* *property* [#src.rdetoolkit.interfaces.filechecker.IInputFileChecker.checker_type]

```python
checker_type: str
```

Return the type identifier for this checker.

**Returns:**

| Type | Description |
| --- | --- |
| `str` | A string identifier representing the checker type. |

### `parse` *abstractmethod* [#src.rdetoolkit.interfaces.filechecker.IInputFileChecker.parse]

```python
def parse(
    self,
    src_input_path: Path,
) -> tuple[RawFiles | SmartTableRawFiles, Path | None]
```

Parses the given source input path and extracts relevant information.

This method should analyze the file or files located at the specified path and extract
essential data needed for further processing.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_input_path` | `Path` | The path to the source input file(s). | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[RawFiles \| SmartTableRawFiles, Path \| None]` | tuple[RawFiles \| SmartTableRawFiles, Optional[Path]]: A tuple where the first element is the extracted raw file data, and the second element is an optional path to additional relevant data. |

**Note:**

This method uses legacy RawFiles type for backward compatibility.
Future implementations may consider FileGroup and ProcessedFileGroup for
enhanced type safety. Migration path: RawFiles -\> list[FileGroup] in future version.
``SmartTableRawFiles`` is used by ``SmartTableChecker.parse()``, whose tiles are
``(row_csv, user_files)`` pairs rather than flat path tuples.
