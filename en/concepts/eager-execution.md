---
title: The v2 design and eager execution
slug: concepts/eager-execution
sidebar:
  label: Design and eager execution
---

This page explains what v2 was built to achieve, and why `@flow` is designed to run immediately as written (eager execution). Read this page first if you want to understand how v2 works. If you only want to know how to use it, start with the [Quick start](/rdetoolkit/en/quick-start).

## What v2 aims for

The goal of v2 is to let researchers who are not software developers complete an RDE structuring process by writing plain Python. RDEToolKit takes on the RDE rules, such as mode detection, path conventions, validation, the invoice, `job.failed`, and the `divided/` structure, and researchers write only how to read their data and what to save.

v1 had three problems that stood in the way of this goal:

- The design burden fell on users. The official v1 templates showed only the interfaces of the classes for each role, such as reading files, parsing metadata, and making graphs, and left the assembly to users. In v2, RDEToolKit owns the frame, and users only fill in the holes.
- Useful functions were not known, so the same processing was written again and again. v2 collects the parts for reading and writing as built-in nodes and makes them searchable with `rdetoolkit nodes list`.
- Users could not explain what was executed. In v2, the call log, which records function calls, and the RunReport are the primary record of a run.

## `@flow` runs as plain Python

The following flow reads a CSV file for each input file, normalizes it depending on the configuration, and saves the result.

```python title="main.py"
import pandas as pd

from rdetoolkit import flow, node
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext, RdeConfig


@node
def normalize(df: pd.DataFrame, column: str) -> pd.DataFrame:
    result = df.copy()
    result[column] = result[column] / result[column].abs().max()
    return result


@flow
def pipeline(paths: InputPaths, out: OutputContext, config: RdeConfig) -> None:
    for path in paths.rawfiles:                        # an ordinary for statement
        df = read_csv_with_header(path)
        if config.custom.get("normalize", True):       # an ordinary if statement
            df = normalize(df, column=df.columns[1])   # literal arguments are passed as is
        save_csv(df, out, f"{path.stem}.csv")          # f-strings work as is
```

`if`, `for`, f-strings, literal arguments, and default arguments are all evaluated by the rules of Python. There is no stage that analyzes the code or builds the processing flow before the run. When the Runner calls `pipeline`, it runs from the first line as an ordinary function.

## Why v2 does not build a graph in advance

Another approach runs the `@flow` function once with proxy values (Trace), builds the processing flow as a static graph (DAG), and then runs that graph. This approach does not fit the code that researchers naturally write. Branches such as `if result == 3:`, f-strings, literal arguments, `for` loops, and passing values in lists or dictionaries can be turned into wrong graphs without any error.

Fixing each pattern leaves other patterns behind, and a specification cannot give a complete list of the ways you must not write code. For this reason, v2 does not build a graph in advance and uses eager execution. TensorFlow moving to eager execution from 1.x to 2.x, and Prefect dropping static DAGs from 1.x to 2.x, are examples in the same direction.

## The graph is "observed"

In v2, you write plain Python. Each time a function decorated with `@node` is called, the call is added as one entry to the run record (the call log). The explanation of the run is built from this record after the fact.

```mermaid
sequenceDiagram
    participant R as Runner (per tile)
    participant C as CallLogRecorder
    participant F as @flow function
    participant N as @node function
    R->>R: Decide reserved-type arguments from type annotations
    R->>C: Start recording
    R->>F: Call the flow
    F->>N: Ordinary function call
    N->>C: Record one call
    N-->>F: Return value
    F-->>R: The flow returns
    R->>R: Write the call log to the RunReport and the event log
```

The record covers which node was called, in what order, how many milliseconds it took, whether it succeeded or failed, and the types of its arguments and return value. Values themselves are not tracked. Data flow, such as whether the return value of one node became an argument of another node, is not recorded.

For this reason, the content of the record changes from run to run, even for the same flow. When you run the example above with `rdetoolkit run main:pipeline`, the call records (`call_id`) of the first tile are as follows. If you set `normalize` in `config.custom` to `false`, the call to `normalize` does not appear in the record.

```text
normalize: true
  rdetoolkit.nodes.io.read_csv_with_header#1
  main.normalize#2
  rdetoolkit.nodes.structured.save_csv#3

normalize: false
  rdetoolkit.nodes.io.read_csv_with_header#1
  rdetoolkit.nodes.structured.save_csv#2
```

`rdetoolkit report trace <run_report.json>` shows this record as a "Call Sequence" (the order of calls). The output is not a data flow graph. For details of the record, see [Run records](/rdetoolkit/en/concepts/run-records).

## Ways to check before a run

Because v2 no longer builds the flow statically, you cannot "verify the whole processing flow without running it". Instead, the following tools exist, and each one checks a fixed scope.

| Tool | Command | What it checks |
|------|----------|------------------|
| Project check | `rdetoolkit doctor --ref <module>:<function>` | Loading the input and the configuration, the mode, the invoice and metadata definitions, importing the flow, and injecting its arguments. It does not call the flow |
| Explanation of the registration mode and tiles | `rdetoolkit run <module>:<function> --validate-only --explain` | The selected mode and the reasons, and the input files of each tile. It writes nothing and does not import your module |
| Input validation | `rdetoolkit run <module>:<function> --validate-only` | Loading the configuration, deciding the mode, and pre-validating the invoice. It does not call the flow |
| Registration check | `rdetoolkit nodes lint --module <module>` | Duplicate node ids ([E2001](/rdetoolkit/en/reference/error-catalog#e2001)), missing type annotations, unstable node ids ([E2005](/rdetoolkit/en/reference/error-catalog#e2005)), duplicate reserved-type annotations ([E2006](/rdetoolkit/en/reference/error-catalog#e2006)), and hidden state in processing skeletons (W1101) |
| Processing skeleton check | Automatic when the class is defined (at import time) | Unimplemented slots, signature mismatches, and so on ([E2101](/rdetoolkit/en/reference/error-catalog#e2101) to [E2105](/rdetoolkit/en/reference/error-catalog#e2105)) |
| Check after the run | `rdetoolkit report trace <run_report.json>` | Which nodes were called in which order in the previous run |

`nodes lint` shows `0 violations` when there are no violations, and ends with exit code 3 when there are. `--validate-only` does not write `job.failed`. However, if you declare input preprocessing with `@flow(prepare=...)`, the preprocessing runs even with `--validate-only`.

[Diagnostics](/rdetoolkit/en/usage/diagnostics) explains when to use which tool. There is no command that outputs the plan of the whole processing before the run. v2 treats "what happened", not "what is about to happen", as the primary information.

## What v2 does not provide

v2 is not a workflow engine. An RDE structuring process usually runs a conversion of seconds to minutes per tile, once for each data registration, on one machine. Workflow engine features are too much for this scale, so v2 does not provide the following:

- Scheduling and distributed execution
- Parallel execution of nodes
- Resuming from the middle of a run
- Caching and memoization
- A persistent state store

Tiles are processed one at a time, in order. If you want to resume from the middle, run again. Building a graph before the run and value tracking are not planned either.

## What to read next

- [`@node` and `@flow`](/rdetoolkit/en/concepts/node-and-flow)
- [The Runner and the execution flow](/rdetoolkit/en/concepts/runner)
- [Run records](/rdetoolkit/en/concepts/run-records)
