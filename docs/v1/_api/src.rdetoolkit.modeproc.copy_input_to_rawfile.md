## `copy_input_to_rawfile` [#src.rdetoolkit.modeproc.copy_input_to_rawfile]

```python
def copy_input_to_rawfile(
    raw_dir_path: Path,
    raw_files: tuple[Path, ...],
) -> None
```

Copy the input raw files to the specified directory.

This function takes a list of raw file paths and copies each file to the given `raw_dir_path`.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `raw_dir_path` | `Path` | The directory path where the raw files will be copied to. | *required* |
| `raw_files` | `tuple[Path, ...]` | A tuple of file paths that need to be copied. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | None |
