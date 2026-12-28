## `get_config` [#src.rdetoolkit.config.get_config]

```python
def get_config(target_dir_path: RdeFsPath) -> Config | None
```

Retrieves the configuration from the specified directory path.

This function searches for configuration files in the specified directory.
It parses each found configuration file until it finds a valid configuration,
which it then returns. If no valid configuration is found in the directory,
it searches for a pyproject.toml file, parses it, and returns its configuration
if valid. If no valid configuration is found, it returns None.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `target_dir_path` | `RdeFsPath` | The path of the directory to search for configuration files. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Config \| None` | Optional[Config]: The first valid configuration found, or None if no valid configuration is found. |

**Raises:**

| Type | Description |
| --- | --- |
| `ConfigError` | If the target directory does not exist. |
