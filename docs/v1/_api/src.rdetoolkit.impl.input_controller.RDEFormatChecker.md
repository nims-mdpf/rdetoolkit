## `RDEFormatChecker` [#src.rdetoolkit.impl.input_controller.RDEFormatChecker]

```python
class RDEFormatChecker(unpacked_dir_basename: Path)
```

A checker class to identify and parse the RDE Format.

This class is designed to handle files in the RDE Format. It checks the presence of ZIP files,
unpacks them, and retrieves raw files from the unpacked content.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `out_dir_temp` | `Path` | Temporary directory for unpacked content. |

### `checker_type` *property* [#src.rdetoolkit.impl.input_controller.RDEFormatChecker.checker_type]

```python
checker_type: str
```

Return the type identifier for this checker.

### `out_dir_temp` [#src.rdetoolkit.impl.input_controller.RDEFormatChecker.out_dir_temp]

```python
out_dir_temp = unpacked_dir_basename
```

### `parse` [#src.rdetoolkit.impl.input_controller.RDEFormatChecker.parse]

```python
def parse(self, src_dir_input: Path) -> tuple[RawFiles, Path | None]
```

Parse the source input directory, identify ZIP files, unpack the ZIP file, and return the raw files.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_dir_input` | `Path` | Source directory containing the input files. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[RawFiles, Path \| None]` | tuple[RawFiles, Optional[Path]]: - RawFiles: List of tuples containing paths of raw files. - Optional[Path]: This will always return None for this implementation. |

**Note:**

This method uses legacy RawFiles type for backward compatibility.
New implementations should consider FileGroup and ProcessedFileGroup for
enhanced type safety. Migration path: RawFiles -\> list[FileGroup] in future version.
