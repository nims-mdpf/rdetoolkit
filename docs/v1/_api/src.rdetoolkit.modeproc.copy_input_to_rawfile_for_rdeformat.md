## `copy_input_to_rawfile_for_rdeformat` [#src.rdetoolkit.modeproc.copy_input_to_rawfile_for_rdeformat]

```python
def copy_input_to_rawfile_for_rdeformat(
    resource_paths: RdeOutputResourcePath,
) -> None
```

Copy the input raw files to their respective directories based on the file's part names.

This function scans through the parts of each file's path in `resource_paths.rawfiles`. If the file path
contains a directory name listed in the `directories` dict, the file will be copied to the corresponding
directory.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `resource_paths` | `RdeOutputResourcePath` | Paths to the resources where data will be written or read from. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | None |
