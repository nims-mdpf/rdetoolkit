## `find_config_files` [#src.rdetoolkit.config.find_config_files]

```python
def find_config_files(target_dir_path: RdeFsPath) -> list[str]
```

Find and return a list of configuration files in the given input directory.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `target_dir_path` | `RdeFsPath` | (RdeFsPath): An object containing the paths to the input directories. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[str]` | list[str]: A list of configuration file paths. |
