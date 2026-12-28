## `InitCommand` [#src.rdetoolkit.cmd.command.InitCommand]

```python
class InitCommand(
    template_path: Optional[Path] = None,
    cli_template_config: Optional[InitTemplateConfig] = None,
)
```

### `cli_template_config` [#src.rdetoolkit.cmd.command.InitCommand.cli_template_config]

```python
cli_template_config = cli_template_config
```

### `default_dirs` [#src.rdetoolkit.cmd.command.InitCommand.default_dirs]

```python
default_dirs = [Path('container/modules'), Path('container/data/inputdata'), Path('container/data/invoice'), Path('container/data/tasksupport'), Path('input/inv ...
```

### `template_path` [#src.rdetoolkit.cmd.command.InitCommand.template_path]

```python
template_path: Optional[Path] = template_path
```

### `__apply_directory_template` [#src.rdetoolkit.cmd.command.InitCommand.__apply_directory_template]

```python
def __apply_directory_template(
    self,
    source: Path,
    destinations: list[Path],
) -> None
```

### `__apply_other_templates` [#src.rdetoolkit.cmd.command.InitCommand.__apply_other_templates]

```python
def __apply_other_templates(
    self,
    sources: list[Path],
    container_dir: Path,
) -> None
```

### `__assign_config_entries` [#src.rdetoolkit.cmd.command.InitCommand.__assign_config_entries]

```python
def __assign_config_entries(
    self,
    target: dict[str, Any],
    templates: InitTemplateConfig,
) -> None
```

### `__copy_entry_point_template` [#src.rdetoolkit.cmd.command.InitCommand.__copy_entry_point_template]

```python
def __copy_entry_point_template(self, source: Path, destination: Path) -> None
```

### `__delete_dirs` [#src.rdetoolkit.cmd.command.InitCommand.__delete_dirs]

```python
def __delete_dirs(self) -> None
```

### `__determine_config_path` [#src.rdetoolkit.cmd.command.InitCommand.__determine_config_path]

```python
def __determine_config_path(self) -> tuple[Path, str]
```

### `__format_path_for_config` [#src.rdetoolkit.cmd.command.InitCommand.__format_path_for_config]

```python
def __format_path_for_config(self, path: Path) -> str
```

### `__load_template_config` [#src.rdetoolkit.cmd.command.InitCommand.__load_template_config]

```python
def __load_template_config(self) -> Optional[InitTemplateConfig]
```

### `__make_dirs` [#src.rdetoolkit.cmd.command.InitCommand.__make_dirs]

```python
def __make_dirs(self) -> None
```

### `__make_dockerfile` [#src.rdetoolkit.cmd.command.InitCommand.__make_dockerfile]

```python
def __make_dockerfile(self, path: Path) -> None
```

### `__make_invoice_json` [#src.rdetoolkit.cmd.command.InitCommand.__make_invoice_json]

```python
def __make_invoice_json(self, path: Path) -> None
```

### `__make_main_script` [#src.rdetoolkit.cmd.command.InitCommand.__make_main_script]

```python
def __make_main_script(self, path: Path) -> None
```

### `__make_metadata_def_json` [#src.rdetoolkit.cmd.command.InitCommand.__make_metadata_def_json]

```python
def __make_metadata_def_json(self, path: Path) -> None
```

### `__make_requirements_txt` [#src.rdetoolkit.cmd.command.InitCommand.__make_requirements_txt]

```python
def __make_requirements_txt(self, path: Path) -> None
```

### `__make_template_json` [#src.rdetoolkit.cmd.command.InitCommand.__make_template_json]

```python
def __make_template_json(self, path: Path) -> None
```

### `__merge_template_configs` [#src.rdetoolkit.cmd.command.InitCommand.__merge_template_configs]

```python
def __merge_template_configs(
    self,
    base: Optional[InitTemplateConfig],
    override: Optional[InitTemplateConfig],
) -> Optional[InitTemplateConfig]
```

### `__persist_cli_templates` [#src.rdetoolkit.cmd.command.InitCommand.__persist_cli_templates]

```python
def __persist_cli_templates(self, cli_templates: InitTemplateConfig) -> None
```

### `__populate_from_template` [#src.rdetoolkit.cmd.command.InitCommand.__populate_from_template]

```python
def __populate_from_template(self, source: Path, destination: Path) -> None
```

### `__write_pyproject_init` [#src.rdetoolkit.cmd.command.InitCommand.__write_pyproject_init]

```python
def __write_pyproject_init(
    self,
    path: Path,
    templates: InitTemplateConfig,
) -> None
```

### `__write_yaml_init` [#src.rdetoolkit.cmd.command.InitCommand.__write_yaml_init]

```python
def __write_yaml_init(self, path: Path, templates: InitTemplateConfig) -> None
```

### `invoke` [#src.rdetoolkit.cmd.command.InitCommand.invoke]

```python
def invoke(self) -> None
```

Create the boilerplate layout for developing RDE structured programs.
