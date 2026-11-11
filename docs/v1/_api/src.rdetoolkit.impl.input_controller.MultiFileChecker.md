## `MultiFileChecker` [#src.rdetoolkit.impl.input_controller.MultiFileChecker]

```python
class MultiFileChecker(unpacked_dir_basename: Path)
```

A checker class to identify and parse the MultiFile mode.

This class is designed to handle multiple file modes. It checks the files in the source input
directory, groups them, and retrieves the raw files.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `out_dir_temp` | `Path` | Temporary directory used for certain operations. |

### `checker_type` *property* [#src.rdetoolkit.impl.input_controller.MultiFileChecker.checker_type]

```python
checker_type: str
```

Return the type identifier for this checker.

### `out_dir_temp` [#src.rdetoolkit.impl.input_controller.MultiFileChecker.out_dir_temp]

```python
out_dir_temp = unpacked_dir_basename
```

### `parse` [#src.rdetoolkit.impl.input_controller.MultiFileChecker.parse]

```python
def parse(self, src_dir_input: Path) -> tuple[RawFiles, Path | None]
```

Parse the source input directory, group ZIP files and other files, and return the raw files.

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
New implementations should consider FileGroup for enhanced type safety.
Migration path: RawFiles -\> list[FileGroup] in future version.
