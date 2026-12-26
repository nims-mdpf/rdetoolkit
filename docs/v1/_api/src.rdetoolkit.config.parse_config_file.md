## `parse_config_file` [#src.rdetoolkit.config.parse_config_file]

```python
def parse_config_file(*, path: str | None = None) -> Config
```

Parse the configuration file and return a Config object.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str` | The path to the configuration file. If not provided, the function will attempt to find and parse the default configuration file. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Config` | The parsed configuration object. |

**Raises:**

| Type | Description |
| --- | --- |
| `ConfigError` | If the specified configuration file does not exist or cannot be parsed. |

**File Loading Priority:**

1. If `path` is provided and the file extension is ".toml", the function will attempt to read the file as a TOML file.
2. If `path` is provided and the file extension is ".yaml" or ".yml", the function will attempt to read the file as a YAML file.
3. If `path` is not provided, the function will attempt to find and parse the default configuration file named "pyproject.toml" in the current working directory.

**Accepted Config Files:**

- "rdeconfig.yaml"
- "rdeconfig.yml"
- "pyproject.toml"

**Note:**

- If the specified file is not a recognized config file name (not in CONFIG_FILES),
  an empty Config object will be returned.
- If the specified file does not exist, ConfigError is raised.
- If the file contains invalid YAML/TOML syntax, ConfigError is raised with line/column info.
- If the configuration fails validation, ConfigError is raised with field details.

**Example:**

parse_config_file(path="rdeconfig.yaml")
