---
title: rdetoolkit.config
slug: rdetoolkit/config
---

`rdetoolkit.config` reads v1 configuration files (`rdeconfig.yaml`, `rdeconfig.yml`, and `[tool.rdetoolkit]` in `pyproject.toml`) and returns the v1 `Config` model. The v1 entry point `run(custom_dataset_function=...)` reads the configuration in `data/tasksupport/` with this module's `load_config()`. The flow entry point also uses this module when there is no v2 configuration at the project root: it reads the configuration in `data/tasksupport/` and converts it to `RdeConfig`.

To load a v2 `RdeConfig` with the same rules as the Runner, use `load_run_config()` in [rdetoolkit.runner](</rdetoolkit/en/rdetoolkit/runner>). For the differences between the two, see [Configuration file specification](</rdetoolkit/en/reference/config>).

---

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

---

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

---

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

---

## `load_config` [#src.rdetoolkit.config.load_config]

```python
def load_config(
    tasksupport_path: RdeFsPath,
    *,
    config: Config | None = None,
) -> Config
```

Loads the configuration for the RDE Toolkit.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tasksupport_path` | `RdeFsPath` | The path to the tasksupport directory. | *required* |
| `config` | `Optional[Config]` | An optional existing configuration object. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Config` | The loaded configuration object. |

---

## `is_toml` [#src.rdetoolkit.config.is_toml]

```python
def is_toml(filename: str) -> bool
```

Check if the given filename has a .toml extension.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `filename` | `str` | The name of the file to check. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | True if the filename has a .toml extension, False otherwise. |

---

## `is_yaml` [#src.rdetoolkit.config.is_yaml]

```python
def is_yaml(filename: str) -> bool
```

Check if the given filename has a YAML file extension.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `filename` | `str` | The name of the file to check. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | True if the filename has a YAML file extension, False otherwise. |

---

## `get_pyproject_toml` [#src.rdetoolkit.config.get_pyproject_toml]

```python
def get_pyproject_toml() -> Path | None
```

Get the pyproject.toml file.

**Returns:**

| Type | Description |
| --- | --- |
| `Path \| None` | Optional[Path]: The path to the pyproject.toml file. |
