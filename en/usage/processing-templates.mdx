---
title: Use and create processing skeletons
slug: usage/processing-templates
---

This page explains how to write a structuring process with a processing skeleton, and how to create and distribute a processing skeleton yourself. Read it when you write processing of the same shape many times for different instruments or methods, or when you want to give a fixed workflow to other people.

## What a processing skeleton is

A processing skeleton is a mechanism in which the structure (the skeleton) of a structuring process is written in advance, and users implement only the predefined holes. A hole is called a slot. For example, if only the input reading differs between instruments while saving and graph output stay the same, you can create one processing skeleton that makes reading a slot, and users only write the reading function.

In Python, you write a processing skeleton as a class that inherits from `rdetoolkit.templates.ProcessingTemplate`. The skeleton is the `__flow__` method, and the Runner runs it the same way as a regular `@flow`. Slots and hooks (methods that have a default implementation and are overridden only when needed) are registered as `@node`, so their calls appear in the run record. On the command line, you use `rdetoolkit skeletons` and `rdetoolkit new processing`. [Processing skeletons and step-by-step writing](/rdetoolkit/en/concepts/templates) explains where processing skeletons fit in the design.

:::note[rdetoolkit itself ships no processing skeletons]
rdetoolkit itself provides only the mechanism and ships no processing skeletons for specific instruments or methods. Processing skeletons are loaded from modules in your project or from packages that have an `rdetoolkit.plugins` entry point. If no suitable processing skeleton is available, write your processing with a regular `@flow`.
:::

## Use a processing skeleton

This section assumes that the `instrument_template.py` written later in "Create a processing skeleton" is in the current directory.

### 1. Find a processing skeleton

`rdetoolkit skeletons list` shows the IDs of the processing skeletons that can be loaded, one per line.

```bash
rdetoolkit skeletons list
```

```text
instrument_template.InstrumentTemplate
```

If you omit `--module`, the command looks for processing skeletons in the `.py` files directly under the current directory and in the `modules/` package, and also loads installed plugins. Specify modules in other locations with `--module` (you can repeat it). If no processing skeleton is found, nothing is shown.

Pass an ID or a class name to `rdetoolkit skeletons show` to show the argument and return types of the slots and hooks.

```bash
rdetoolkit skeletons show InstrumentTemplate
```

```text
id: instrument_template.InstrumentTemplate
name: InstrumentTemplate
slots: ({'name': 'read', 'parameters': ({'name': 'paths', 'type_name': 'rdetoolkit.types.InputPaths', 'kind': 'positional_or_keyword', 'default': None, 'default_literal': False},), 'return_type': 'pandas.core.frame.DataFrame', 'docstring': 'Turn the input file into a DataFrame.'},)
hooks: ({'name': 'transform', 'parameters': ({'name': 'df', 'type_name': 'pandas.core.frame.DataFrame', 'kind': 'positional_or_keyword', 'default': None, 'default_literal': False},), 'return_type': 'pandas.core.frame.DataFrame', 'docstring': ''},)
domain_types: ('pandas.core.frame.DataFrame',)
```

`slots` are the slots you must implement, and `hooks` are the hooks you override only when needed. Both commands print JSON with `--json`.

### 2. Generate the starter files

Pass the class name or ID of a processing skeleton to `rdetoolkit new processing`.

```bash
rdetoolkit new processing InstrumentTemplate
```

```text
Generated /path/to/project/processing.py
Generated /path/to/project/tests/test_processing.py
Generated /path/to/project/main.py
```

The following three files are created in the current directory.

| File | Contents |
|---|---|
| `processing.py` | A class that inherits from the processing skeleton. Each slot contains a `TODO` comment and `raise NotImplementedError`. The class name is the processing skeleton's name with its trailing `Template` replaced by `Processing` |
| `main.py` | An entry point that calls `workflows.run(flow=<class>)` and exits the process with `report.exit_code` |
| `tests/test_processing.py` | A sample pytest test. It takes the fixtures `rde_paths`, `rde_out`, `rde_config`, and `rde_invoice` |

The generated `processing.py` looks like this:

```python title="processing.py (as generated)"
"""Generated ProcessingTemplate implementation."""

from __future__ import annotations

from instrument_template import InstrumentTemplate
from pandas.core.frame import DataFrame
from rdetoolkit.types import InputPaths


class InstrumentProcessing(InstrumentTemplate):
    """TODO: implement each required domain slot."""

    def read(self, paths: InputPaths) -> DataFrame:
        # TODO: implement the read template slot.
        raise NotImplementedError
```

The command has three options.

| Option | Meaning |
|---|---|
| `--module NAME` | Imports the module that declares the processing skeleton before searching. You can repeat it |
| `-o DIR` / `--output DIR` | The directory to write the files to. The default is the current directory |
| `--force` | Overwrites existing files |

If any of the three files already exists, the command stops with exit code 3 without overwriting. An unknown processing skeleton name, or a module that cannot be imported, also gives exit code 3.

```text
Refusing to overwrite existing file(s): /path/to/project/processing.py, /path/to/project/tests/test_processing.py, /path/to/project/main.py.
Remediation: rerun with --force to overwrite them, or pass -o with another directory.
```

:::note[This is a different command from rdetoolkit init]
`new processing` creates only the three files above; it does not create the `container/` or `data/` directories. Create the whole project template with `rdetoolkit init`. For example, in a project created with `rdetoolkit init`, `rdetoolkit new processing InstrumentTemplate -o container` generates the files in `container/`.
:::

### 3. Implement the slots

Implement the slots in the generated `processing.py`. The argument names and type annotations must match those declared in the processing skeleton.

```python title="processing.py"
"""Generated ProcessingTemplate implementation."""

from __future__ import annotations

from instrument_template import InstrumentTemplate
from pandas.core.frame import DataFrame
from rdetoolkit.nodes import read_csv_with_header
from rdetoolkit.types import InputPaths


class InstrumentProcessing(InstrumentTemplate):
    def read(self, paths: InputPaths) -> DataFrame:
        return read_csv_with_header(paths.rawfiles[0])
```

Write a slot as a plain function that passes values through its arguments and return value. Avoid storing values on the instance, as in `self.df`, and reading them from another slot. `rdetoolkit nodes lint` reports this with warning W1101 (`TemplateSelfStateUsage`).

### 4. Run it

In the directory that has `data/`, pass the class to `rdetoolkit run`. `rdetoolkit run` accepts a class that inherits from a processing skeleton. The Runner instantiates the class with no arguments and runs `__flow__` as the flow. Because `main.py` was generated, you can also run `python main.py`.

```bash
rdetoolkit run processing:InstrumentProcessing
```

In the run record, slots and hooks appear with IDs such as `processing.InstrumentProcessing.read`. Check the call order with `report trace`.

```bash
rdetoolkit report trace data/logs/run_report_<run_id>.json --format mermaid
```

```text
flowchart TB
    %% Call Sequence
    subgraph tile_0["Tile 0: completed"]
        call_0_0["1. rdetoolkit.nodes.io.read_csv_with_header#1 (rdetoolkit.nodes.io.read_csv_with_header) - completed, 3.9570420049130917 ms"]
        call_0_1["2. processing.InstrumentProcessing.read#2 (processing.InstrumentProcessing.read) - completed, 6.812125211581588 ms"]
        call_0_2["3. processing.InstrumentProcessing.transform#3 (processing.InstrumentProcessing.transform) - completed, 0.9529590606689453 ms"]
        call_0_3["4. rdetoolkit.nodes.structured.save_csv#4 (rdetoolkit.nodes.structured.save_csv) - completed, 2.0819578785449266 ms"]
        call_0_4["5. rdetoolkit.nodes.plot.plot_lines#5 (rdetoolkit.nodes.plot.plot_lines) - completed, 50.48804101534188 ms"]
        call_0_0 -->|seq| call_0_1
        call_0_1 -->|seq| call_0_2
        call_0_2 -->|seq| call_0_3
        call_0_3 -->|seq| call_0_4
    end
```

Calls are numbered in the order they finish. So the built-in node `read_csv_with_header`, called inside the slot `read`, is recorded as number 1, and the slot itself as number 2.

In tests, you can pass the class instead of a flow, as in `rde_runner.run(flow=InstrumentProcessing, project=...)`. See [Testing structuring processes](/rdetoolkit/en/usage/testing) for how to write such tests.

## Create a processing skeleton

### Write the skeleton

A class that directly inherits from `ProcessingTemplate` is a processing skeleton.

```python title="instrument_template.py"
from typing import final

import pandas as pd

from rdetoolkit.nodes import plot_lines, save_csv
from rdetoolkit.templates import ProcessingTemplate, slot
from rdetoolkit.types import InputPaths, OutputContext


class InstrumentTemplate(ProcessingTemplate):
    """A skeleton that reads one CSV and outputs a structured CSV and a graph."""

    @slot
    def read(self, paths: InputPaths) -> pd.DataFrame:
        """Turn the input file into a DataFrame."""
        ...

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        return df

    @final
    def __flow__(self, paths: InputPaths, out: OutputContext) -> None:
        df = self.read(paths)
        df = self.transform(df)
        save_csv(df, out, "data.csv")
        plot_lines(df, out, "data.png")
```

A processing skeleton has three kinds of methods:

- Slots: methods decorated with `@slot`. Users must implement them. The docstring is shown by `skeletons show`.
- Hooks: public methods without `@slot` (names that do not start with `_`). They have a default implementation, and users override them only when needed.
- `__flow__`: the processing workflow. Reserved types (`InputPaths`, `OutputContext`, `RdeConfig`, `InvoiceData`, `IterationInfo`) are injected by type annotation, the same as in a regular `@flow`. Decorate it with `typing.final` to show that users must not override it.

Slot inputs and outputs can use types specific to an instrument or field (`pd.DataFrame` in the example). `skeletons show` lists the slot types that come from outside the standard library and `rdetoolkit.types` under `domain_types`.

The user's class is instantiated with no arguments, so you cannot write an `__init__` that requires arguments. Take parameters from `config.custom` instead.

### Inheritance constraints and errors

The user's class is checked when the class is defined (when its module is imported). A violation raises `RdeRegistryError`.

| Code | Name | When it occurs |
|---|---|---|
| [E2101](/rdetoolkit/en/reference/error-catalog#e2101) | `TemplateSlotMissing` | A required slot is not implemented |
| [E2102](/rdetoolkit/en/reference/error-catalog#e2102) | `TemplateSlotSignatureMismatch` | A slot's argument names, argument kinds, type annotations, or return type do not match the declaration |
| [E2103](/rdetoolkit/en/reference/error-catalog#e2103) | `TemplateFinalOverride` | The user's class defines `__flow__` |
| [E2104](/rdetoolkit/en/reference/error-catalog#e2104) | `TemplateDeepInheritance` | The user's class is inherited again (inheritance is limited to one level below the processing skeleton) |
| [E2105](/rdetoolkit/en/reference/error-catalog#e2105) | `TemplateCtorNotDefault` | The class cannot be instantiated with no arguments |

`rdetoolkit nodes lint --module <module>` runs the same checks. If it finds a violation, it shows it and exits with code 3. The following example checks a module in which the argument name of the slot `read` was changed from `paths` to `p`.

```bash
rdetoolkit nodes lint --module bad_processing
```

```text
TemplateSlotSignatureMismatch (E2102): Template slot signature mismatch: read; expected (self, paths: rdetoolkit.types.InputPaths) -> pandas.core.frame.DataFrame; actual (self, p: 'InputPaths') -> 'DataFrame' Remediation: Match the slot's declared signature (parameter names and type annotations); see 'rdetoolkit skeletons show <name>'.
```

When you extend a published processing skeleton, add hooks. Adding a required slot makes existing user classes fail to load with E2101, and users must update their implementations too.

### Distribute it as a plugin

To distribute a processing skeleton as a package, add an entry point in the `rdetoolkit.plugins` group to `pyproject.toml`. Its value is the module that defines the processing skeleton.

```toml title="pyproject.toml"
[project]
name = "rdetoolkit-demo"
version = "0.1.0"

[project.entry-points."rdetoolkit.plugins"]
demo = "rdetoolkit_demo"
```

After you install the package, `skeletons list` and `new processing` find it without `--module`. A plugin that fails to load is skipped, with a warning on standard error.

Besides processing skeletons, a plugin can also provide nodes and file format declarations. To declare file formats, put a tuple `FORMAT_HANDLERS` of `rdetoolkit.plugin.FormatHandler` in the module, and check them with `rdetoolkit formats list`.

```python title="rdetoolkit_demo/__init__.py (excerpt)"
from rdetoolkit.plugin import FormatHandler

FORMAT_HANDLERS = (
    FormatHandler(name="Demo CSV", extensions=(".csv",), target="rdetoolkit_demo:DemoTemplate"),
)
```

```bash
rdetoolkit formats list
```

```text
Demo CSV (.csv) -> rdetoolkit_demo:DemoTemplate [demo]
```

`FORMAT_HANDLERS` is only a declaration. The Runner never calls it; `formats list` only uses it for display.

When you distribute a plugin, keep the following in mind:

- Plugins cannot insert processing into the Runner lifecycle. Only the commands `nodes list --plugin`, `skeletons list`, `skeletons show`, `new processing`, and `formats list` load plugins; the Runner does not. Plugin nodes and processing skeletons work through the same mechanism as the ones you write in your project and have no special privileges.
- Prefix node IDs with the package name (for example, `rdetoolkit_demo.count_lines`). Registering the same ID as another package gives [E2001](/rdetoolkit/en/reference/error-catalog#e2001) (`DuplicateNodeId`) at import time.
- You can check the nodes a plugin registered with `rdetoolkit nodes list --plugin`. From Python, `rdetoolkit.plugin.discover_plugins()` returns one `DiscoveredPlugin` (`name`, `node_ids`, `template_ids`, `format_handlers`) for each plugin it finds.
- Before you distribute, run `rdetoolkit nodes lint --module rdetoolkit_demo` in CI. It finds registration mistakes, such as arguments without type annotations or unstable node IDs, before the code runs.

## Next steps

- [Processing skeletons and step-by-step writing](/rdetoolkit/en/concepts/templates): where processing skeletons fit in the design.
- [About the CLI](/rdetoolkit/en/usage/cli): how to use `skeletons`, `new`, `nodes`, and `run`.
- [Check and reproduce run results](/rdetoolkit/en/usage/run-reports): how to read the run record.
