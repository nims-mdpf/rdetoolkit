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
