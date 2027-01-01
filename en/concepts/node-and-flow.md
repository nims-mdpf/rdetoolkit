---
title: "@node and @flow"
slug: concepts/node-and-flow
---

`@node` turns a function into a "recorded node", and `@flow` turns a function into "the entry point of the processing that the Runner calls". Neither decorator changes the body of the function or how you call it. This page is for users who split a structuring process into functions, and explains what each decorator does and does not do.

## What `@node` does

`@node` has only these three jobs:

1. Registration: when the decorator is evaluated (that is, when the module is imported), it registers the function's metadata (`NodeSpec`) in the node registry. You can see registered nodes with `rdetoolkit nodes list` and `rdetoolkit nodes show`.
2. Recording: only when the function is called while the Runner runs, it adds one entry for the call to the call log.
3. Type check: only when you set `execution.type_check` to `warn` or `strict`, it checks the arguments and the return value against the type annotations (the default is `off`). For details, see "Runtime type checking" in [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types).

When you call it outside the Runner, `@node` only calls the original function. It neither records nor type-checks.

```python
from rdetoolkit import node


@node
def scale(values: list[float], factor: float = 2.0) -> list[float]:
    return [value * factor for value in values]


assert scale([1.0, 2.0]) == [2.0, 4.0]   # callable as an ordinary function
```

### A node is just a function

You can test a node by calling it directly from pytest. You do not need to prepare a Runner or input files.

You can also use helper functions without `@node` in a flow as usual. However, they do not appear in the call log. Make only the processing that you want to record or reuse into a `@node`.

The built-in nodes (`rdetoolkit.nodes`) are also ordinary functions made with the same `@node`, with no special treatment. In the call log, they are recorded with ids in the same form as other nodes, such as `rdetoolkit.nodes.io.read_csv_with_header`.

### Node id

The node id is the value you pass to `@node(id="...")`, or, if you pass none, `<module name>.<function qualname>`.

```python
import pandas as pd

from rdetoolkit import node


@node(id="xrd.normalize")
def normalize(df: pd.DataFrame) -> pd.DataFrame:
    ...
```

- Registering two nodes with the same id gives [E2001](/rdetoolkit/en/reference/error-catalog#e2001) (`DuplicateNodeId`) at import time.
- A function defined inside a function has `<locals>` in its qualname, so its id is not stable. `rdetoolkit nodes lint` reports it as [E2005](/rdetoolkit/en/reference/error-catalog#e2005) (`UnstableNodeId`).
- The default id includes the module name. When you run with `python main.py`, the module name is `__main__`, and the id is `__main__.normalize`. With `rdetoolkit run main:pipeline`, it is `main.normalize`. To keep the same id regardless of the entry point, specify `id=`.

`@node` also accepts `tags`, `version` (default `"0.0.0"`), and `idempotent` (default `False`). These are metadata stored in `NodeSpec` and do not change how the node runs.

You can see the registered `NodeSpec` with `nodes show`. If you save `scale` from the first example in `mynodes.py`, the output is as follows.

```bash
rdetoolkit nodes show mynodes.scale --module mynodes
```

```text
id: mynodes.scale
name: scale
input_schema: {'values': {'type_name': 'list[float]', 'has_default': False, 'default_repr': None}, 'factor': {'type_name': 'float', 'has_default': True, 'default_repr': '2.0'}}
output_schema: ('list[float]',)
tags: ()
version: 0.0.0
idempotent: False
source_location: mynodes:scale
```

With `--json`, the same content is output as JSON.

### Calling a node from inside a node

When you call another node inside a node, both calls are recorded. The record sequence number `seq` is assigned in the order in which calls finish, so the inner node gets its number first.

```python
from rdetoolkit import node


@node
def outer(x: int) -> int:
    return inner(x) + 1      # inner gets seq 1, outer gets seq 2


@node
def inner(x: int) -> int:
    return x * 2
```

## What `@flow` does

`@flow` registers the function in the flow registry. You can list registered flows with `rdetoolkit flows list --module <module>`, and see the id and the definition location with `rdetoolkit flows show <id> --module <module>`.

When you call a flow directly, it is an ordinary function call. Arguments are passed by the rules of Python, and a missing argument gives a plain `TypeError`. Reserved-type injection (DI) does not happen.

```python
from rdetoolkit import flow


@flow(id="docs.label_even")
def label_even(values: list[int], prefix: str = "sample") -> list[str]:
    return [f"{prefix}-{value}" for value in values if value % 2 == 0]


assert label_even([1, 2, 3, 4]) == ["sample-2", "sample-4"]
```

Reserved-type injection happens only when the Runner calls the flow. When you run with `run(flow=pipeline)` or `rdetoolkit run main:pipeline`, the Runner inspects the flow signature for each tile and passes values to the arguments whose type annotations are reserved types. [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types) explains the rules.

The flow id is the value you pass to `@flow(id="...")`, or, if you pass none, `<module name>.<function qualname>`. This id becomes `flow_id` in the RunReport.

If you register a flow with an id that another flow already uses, you get [E2007](/rdetoolkit/en/reference/error-catalog#e2007) (`DuplicateFlowId`) when the decorator is evaluated. The message shows the duplicate id and both definition locations.

```text
rdetoolkit.errors.RdeRegistryError: [DuplicateFlowId] Duplicate flow id registered: xrd.pipeline is already owned by dup:pipeline_a; rejected dup:pipeline_b
```

You also get E2007 when you reload the module that defines the flow with `importlib.reload`, or when you rerun the notebook cell that defines the flow. In that case, restart the Python interpreter (the notebook kernel). When you define a flow inside a parametrized pytest test function, give a different `id=` for each case.

### Calling a flow from a flow

Calling another flow inside a flow is an ordinary function call. Reserved types are not injected into the inner flow, so pass the values it needs as arguments.

```python
import pandas as pd

from rdetoolkit import flow
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def save_all(df: pd.DataFrame, out: OutputContext) -> None:
    save_csv(df, out, "structured.csv")


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    df = read_csv_with_header(paths.rawfiles[0])
    save_all(df, out)          # pass out explicitly
```

Nodes called in the inner flow are also recorded in the call log of the same run. The `parent_flow` of those records is the id of the inner flow.

### Declare input preprocessing

Sometimes you want to process the input before it is split into tiles, for example when an instrument writes several measurements into one file. When you declare a preprocessing function with `@flow(prepare=fn)`, the Runner calls `fn(inputdata, config)` exactly once, after loading the configuration and before detecting the registration mode. The files that the preprocessing writes to `inputdata/` are used to detect the mode and to split the tiles.

```python title="prep_flow.py"
from pathlib import Path

from rdetoolkit import flow
from rdetoolkit.types import InputPaths, RdeConfig


def split_inputs(inputdata: Path, config: RdeConfig) -> None:
    combined = inputdata / "combined.txt"
    if not combined.exists():          # give the same result on a rerun
        return
    for i, part in enumerate(combined.read_text().split("---\n"), start=1):
        (inputdata / f"part{i}.csv").write_text(part)
    combined.unlink()


@flow(prepare=split_inputs)
def pipeline(paths: InputPaths) -> None:
    print([p.name for p in paths.rawfiles])
```

If you put `inputdata/combined.txt` and run `rdetoolkit run prep_flow:pipeline` with the setting `system.extended_mode: multidatatile`, the preprocessing creates `part1.csv` and `part2.csv`, and each of the two files becomes one tile.

When you write a preprocessing function, note the following:

- `inputdata` is the `Path` of the input data directory, and `config` is a copy of the configuration. Changing `config` does not change the run configuration.
- The preprocessing runs even with `--validate-only` and can rewrite `inputdata/`. `--validate-only --explain` and `rdetoolkit doctor` do not call the preprocessing.
- On a rerun or with `rdetoolkit repro`, the input that was already preprocessed is passed in. Write the function so that it gives the same result no matter how many times it is called.
- If the preprocessing raises an exception, the run fails without processing any tile. The `error_code` and `error_message` settings also apply to preprocessing failures. Without them, a plain exception becomes 3001.
- The preprocessing is called only for the flow that the Runner runs. The `prepare` of another flow called from inside a flow is not called. It is also not called when you call a flow directly.
- During the run, the events `prepare.started` and `prepare.completed` (`prepare.failed` on failure) are written to the event log.

### Error code and message on failure

With `@flow(error_code=..., error_message=...)`, you can wrap exceptions raised in the flow body in the error code and message you specify.

```python
from rdetoolkit import flow
from rdetoolkit.types import InputPaths


@flow(error_code=7, error_message="Cannot read sample: {error}")
def pipeline(paths: InputPaths) -> None:
    raise ValueError("header row is missing")
```

When the Runner runs this flow, `data/job.failed` looks like this:

```text title="data/job.failed"
ErrorCode=7
ErrorMessage=Cannot read sample: header row is missing
```

- In the message, you can embed `{error}`, the string of the exception, and `{error_type}`, the name of the exception class. Other braces stay as written.
- If you specify only `error_code`, the message of the original exception is used. If you specify only `error_message`, the code is 3001.
- If the body raises a `StructuredError` or a `ProcessingError`, the code and message of that exception are used regardless of these settings. `ProcessingError` is always 3007.
- This conversion happens only when the flow runs through the Runner. When you call the flow directly, the original exception is raised as is.

[How error codes work](/rdetoolkit/en/concepts/error-codes) explains how to choose an error code.

## `as_node` is for migration

`rdetoolkit.as_node` is a function for using a method of v1 class-based processing as a node during the migration period only.

```python
from rdetoolkit import as_node


class LegacyReader:
    def read(self, name: str) -> str:
        return name.upper()


read_legacy = as_node(LegacyReader(), method="read", id="docs.migration.legacy_reader")
assert read_legacy("sample.txt") == "SAMPLE.TXT"
```

`as_node` only uses the same registration and recording mechanism as `@node`, and has no special features. If you omit `id`, it becomes `<module name>.<class name>.<method name>`. Write new processing as functions with `@node`. For the migration steps, see the [Migration guide](/rdetoolkit/en/migration).

## What to read next

- [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types)
- [Built-in nodes](/rdetoolkit/en/usage/builtin-nodes)
- [Testing your flow](/rdetoolkit/en/tutorials/testing)
