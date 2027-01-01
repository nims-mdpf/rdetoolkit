---
title: Processing skeletons and step-by-step writing
slug: concepts/templates
sidebar:
  label: Processing skeletons
---

v2 divides its usage into 5 levels, so that you can use it without knowing the concepts of a higher level until you need them. Processing skeletons are the mechanism that supports level 1 and level 4. This page explains what you write at each level and the ideas behind processing skeletons.

In Python, you write a processing skeleton with the class `ProcessingTemplate` and the decorator `@slot`. On the command line, you handle processing skeletons with `rdetoolkit skeletons` and `rdetoolkit new processing`. This manual calls the mechanism a "processing skeleton" and the Python class `ProcessingTemplate`.

## The 5 levels

| Level | Who | What you write | Concepts to know |
|--------|------|----------|----------------|
| 0 | Existing v1 users | `run(custom_dataset_function=fn)` | Same as v1 |
| 1 | Researchers whose method has a matching processing skeleton | A subclass of the processing skeleton that implements 2 to 3 slots | Processing skeletons, reserved types received as arguments |
| 2 | Researchers whose method has no matching processing skeleton | One `@flow` function and type annotations | The 5 reserved types |
| 3 | People who want to split processing and reuse it | Splitting with `@node` and combining it with built-in nodes | Nodes, `nodes list` |
| 4 | Authors of processing skeletons and plugins | The frame of a processing skeleton, plugins | The `ProcessingTemplate` foundation, entry_points |

Level 1 assumes that a domain package provides a matching processing skeleton. For a method without a processing skeleton, the level 2 `@flow` is the shortest way to write it. Every level uses the same Runner, the same call log, and the same testing tools.

:::note[Processing skeletons available today]
rdetoolkit itself includes no processing skeletons. Running `rdetoolkit skeletons list` in a directory where you have defined nothing shows nothing. Domain processing skeletons, such as for XRD, are planned as packages separate from the main package. Today, you use processing skeletons only when you make your own (level 4).
:::

## What a processing skeleton is

A processing skeleton is a pair of "a pre-wired flow and the holes (slots) that you fill in". The author of the processing skeleton owns the frame of the processing (in what order to read, convert, and save), and you write only the slot methods.

The author of a processing skeleton writes a frame class that directly inherits from `ProcessingTemplate`.

```python title="instrument_template.py"
from typing import final

from rdetoolkit.templates import ProcessingTemplate, slot
from rdetoolkit.types import InputPaths, OutputContext


class InstrumentTemplate(ProcessingTemplate):
    @slot
    def read(self, paths: InputPaths) -> int: ...          # required slot

    def transform(self, n: int) -> int:                     # optional hook (has a default implementation)
        return n

    @final
    def __flow__(self, paths: InputPaths, out: OutputContext) -> None:   # the frame
        n = self.read(paths)
        n = self.transform(n)
        out.write_bytes("struct", "n.txt", str(n).encode())
```

- A method decorated with `@slot` is a required slot. You must implement it.
- A public method without `@slot` is an optional hook. It has a default implementation, and you override it only when you need to.
- `__flow__` is the frame. The Runner calls it as the flow.

You inherit from the frame class once and implement the slots.

```python title="modules/my_instrument.py"
from rdetoolkit.types import InputPaths

from instrument_template import InstrumentTemplate


class MyInstrument(InstrumentTemplate):
    def read(self, paths: InputPaths) -> int:
        return len(paths.rawfiles)
```

## Constraints that make inheritance safe

Processing skeletons use inheritance. To avoid the usual problems with inheritance (breaking when the base class changes, state piling up on `self`), they have the following constraints. Constraints 1 to 5 are checked when the class is defined (when the module is imported), and a violation is an error on the spot. A run never fails for the first time with an `AttributeError`.

1. If your class defines `__flow__`, the error is [E2103](/rdetoolkit/en/reference/error-catalog#e2103) (`TemplateFinalOverride`). You cannot override the frame.
2. If you inherit from your class again, the error is [E2104](/rdetoolkit/en/reference/error-catalog#e2104) (`TemplateDeepInheritance`). Inheritance is limited to two levels: `ProcessingTemplate` → frame → your class.
3. If you do not implement a required slot, the error is [E2101](/rdetoolkit/en/reference/error-catalog#e2101) (`TemplateSlotMissing`).
4. If a slot signature differs from its declaration, the error is [E2102](/rdetoolkit/en/reference/error-catalog#e2102) (`TemplateSlotSignatureMismatch`). The check compares the number, names, and kinds of the arguments, the type annotations, and the return type annotation. The error message shows the expected signature and the actual signature.
5. If your class cannot be created without arguments, the error is [E2105](/rdetoolkit/en/reference/error-catalog#e2105) (`TemplateCtorNotDefault`). The Runner creates the instance without arguments, as in `MyInstrument()`. Receive parameters from `config.custom`.

There is one more convention: do not pass values between slots through `self`. The frame passes values explicitly, as in `n = self.read(paths)`, and slots communicate only through arguments and return values. If a slot or a hook uses an attribute of `self` that `__init__` does not set, `rdetoolkit nodes lint` reports it as W1101 (`TemplateSelfStateUsage`). This is a warning. `nodes lint` ends with exit code 3, but a run with the Runner does not stop.

If you follow this convention, a slot is effectively just a function, and you can test it directly from pytest, as in `MyInstrument().read(paths)`.

## A processing skeleton is another way to write a flow

A processing skeleton does not have a separate execution model. From the Runner's point of view, it is a kind of flow.

- You run it by passing the class as is, with `run(flow=MyInstrument)` or `rdetoolkit run modules.my_instrument:MyInstrument`.
- The Runner creates an instance of the class and calls `__flow__` as the flow. Reserved types are injected into the signature of `__flow__` by the same rules as for an ordinary flow.
- Slots and hooks are registered as nodes when your class is defined. The node id is `<module name>.<class name>.<method name>` (for example, `modules.my_instrument.MyInstrument.read`), with the `template` tag. They are recorded in the call log in the same form as ordinary nodes.
- The `flow_id` in the RunReport is `<module name>.<class name>`.

## Find processing skeletons and generate a starting point

`rdetoolkit skeletons list` lists the registered processing skeletons. It searches the `*.py` files in the current directory, the `modules/` package, and installed plugins, and you can also specify a module to import with `--module`. In the directory that contains the `instrument_template.py` above, it shows the following.

```bash
rdetoolkit skeletons list
```

```text title="Output"
instrument_template.InstrumentTemplate
```

`rdetoolkit skeletons show <name>` shows the names and types of the required slots and the optional hooks. For the name, specify the id, or the class name if it is not ambiguous. With `--json`, the output is JSON.

```bash
rdetoolkit skeletons show InstrumentTemplate
```

```text title="Output"
id: instrument_template.InstrumentTemplate
name: InstrumentTemplate
slots: ({'name': 'read', 'parameters': ({'name': 'paths', 'type_name': 'rdetoolkit.types.InputPaths', 'kind': 'positional_or_keyword', 'default': None, 'default_literal': False},), 'return_type': 'int', 'docstring': ''},)
hooks: ({'name': 'transform', 'parameters': ({'name': 'n', 'type_name': 'int', 'kind': 'positional_or_keyword', 'default': None, 'default_literal': False},), 'return_type': 'int', 'docstring': ''},)
domain_types: ()
```

`rdetoolkit new processing <name>` generates `processing.py`, a starting point for your class with the slots left as TODO, a `main.py` that runs it, and a sample test, `tests/test_processing.py`. By default, the output goes to the current directory, and you can change it with `-o`. If a file already exists, the command writes nothing and stops with exit code 3 unless you add `--force`.

```bash
rdetoolkit new processing InstrumentTemplate
```

```text title="Output"
Generated /home/user/my-project/processing.py
Generated /home/user/my-project/tests/test_processing.py
Generated /home/user/my-project/main.py
```

```python title="Generated processing.py"
"""Generated ProcessingTemplate implementation."""

from __future__ import annotations

from instrument_template import InstrumentTemplate
from rdetoolkit.types import InputPaths


class InstrumentProcessing(InstrumentTemplate):
    """TODO: implement each required domain slot."""

    def read(self, paths: InputPaths) -> int:
        # TODO: implement the read template slot.
        raise NotImplementedError
```

The generated `main.py` calls `workflows.run(flow=InstrumentProcessing)` and exits with `exit_code` of the RunReport. After you replace the `raise NotImplementedError` line with the slot implementation, run it with `python main.py` or `rdetoolkit run processing:InstrumentProcessing`, and run the generated test with `rdetoolkit test`.

`rdetoolkit init` does not use processing skeletons and generates a v1-style `main.py`. For the steps to make and use processing skeletons, see [Using processing skeletons](/rdetoolkit/en/usage/processing-templates).

## What to read next

- [Using processing skeletons](/rdetoolkit/en/usage/processing-templates)
- [`@node` and `@flow`](/rdetoolkit/en/concepts/node-and-flow)
- [Build a structuring process from scratch with v2](/rdetoolkit/en/tutorials/first-flow)
