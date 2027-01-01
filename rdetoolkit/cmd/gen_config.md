---
title: rdetoolkit.cmd.gen_config
slug: rdetoolkit/cmd/gen_config
---

`rdetoolkit.cmd.gen_config` は CLI の `new config` の実装です(非推奨の別名 `gen-config` も同じ処理です)。書き出す `rdeconfig.yaml` は v1 形式なので、`data/tasksupport/` に置いて使います。プロジェクト直下に置くと v2 形式として読まれ、`traceback:` などの v1 のキーが E1002 になります。

---

## `GenerateConfigCommand` [#src.rdetoolkit.cmd.gen_config.GenerateConfigCommand]

```python
class GenerateConfigCommand(
    output_dir: Path,
    template: Literal['minimal', 'full', 'multitile', 'rdeformat', 'smarttable', 'interactive'],
    overwrite: bool,
    lang: Literal['en', 'ja'],
)
```

Create rdeconfig.yaml files from predefined templates.

### `lang` [#src.rdetoolkit.cmd.gen_config.GenerateConfigCommand.lang]

```python
lang: Literal['en', 'ja'] = lang
```

### `logger` [#src.rdetoolkit.cmd.gen_config.GenerateConfigCommand.logger]

```python
logger: Logger = get_logger(__name__)
```

### `output_dir` [#src.rdetoolkit.cmd.gen_config.GenerateConfigCommand.output_dir]

```python
output_dir: Path = output_dir
```

### `overwrite` [#src.rdetoolkit.cmd.gen_config.GenerateConfigCommand.overwrite]

```python
overwrite: bool = overwrite
```

### `template` [#src.rdetoolkit.cmd.gen_config.GenerateConfigCommand.template]

```python
template: Literal['minimal', 'full', 'multitile', 'rdeformat', 'smarttable', 'interactive'] = template
```

### `invoke` [#src.rdetoolkit.cmd.gen_config.GenerateConfigCommand.invoke]

```python
def invoke(self) -> None
```

Generate the configuration file at the resolved output path.

Ensures the output directory exists, optionally prompts before overwriting an
existing file, renders the configuration template, writes it to disk, and logs
the operation. Raises a `typer.BadParameter` if the directory creation or
file write fails, and raises `typer.Abort` if the user declines to overwrite.
