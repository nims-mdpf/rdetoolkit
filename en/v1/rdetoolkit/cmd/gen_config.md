---
title: Config Generator Command
slug: rdetoolkit/cmd/gen_config
sidebar:
  label: Config Generation
---

## Purpose

This module provides the implementation of the `gen-config` CLI command. It creates validated `rdeconfig.yaml` files using predefined templates or an interactive questionnaire so new projects can start with consistent defaults.

## Key Features

### Template Generation
- Minimal, full, MultiDataTile, RDEFormat, and SmartTable presets
- Prompts before overwriting unless the `--overwrite` flag forces replacement
- Structured YAML output that matches `rdetoolkit` configuration models

### Interactive Workflow
- Guided prompts for each configuration option
- English or Japanese question set switching via `--lang`
- Automatic serialization of boolean and extended mode selections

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

---

## Practical Usage

### Generate the Minimal Template

```python title="generate_minimal_config.py"
from pathlib import Path
from rdetoolkit.cmd.gen_config import GenerateConfigCommand

command = GenerateConfigCommand(
    output_dir=Path("./project"),
    template="minimal",
    overwrite=False,
    lang="en",
)

command.invoke()
print("Minimal config generated under ./project/rdeconfig.yaml")
```

### Interactive Japanese Prompts with Overwrite

```python title="interactive_config_generation.py"
from pathlib import Path
from rdetoolkit.cmd.gen_config import GenerateConfigCommand

command = GenerateConfigCommand(
    output_dir=Path("./project"),
    template="interactive",
    overwrite=True,
    lang="ja",
)

# The command uses click to ask questions; invoke() should be run inside a CLI context.
command.invoke()
```
