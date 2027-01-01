---
title: What is RDEToolKit
slug: overview
---

This page explains what RDEToolKit does and in what order to read the manual. It is for both first-time users of RDEToolKit and users moving from v1.

## A library for writing structuring processes in plain Python

RDEToolKit is a library that lets researchers who are not software developers run an RDE structuring process by writing plain Python functions. You write only how to read your data and what to save. RDEToolKit handles the RDE rules: detecting the registration mode, the input and output directory conventions, validating the invoice, and writing `job.failed`.

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    for src in paths.rawfiles:
        df = read_csv_with_header(src)
        if "intensity" in df.columns:
            df["intensity_norm"] = df["intensity"] / df["intensity"].max()
        save_csv(df, out, f"{src.stem}.csv")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

This function runs as plain Python. `if`, `for`, f-strings, literal arguments, and default arguments mean the same thing they mean in ordinary Python.

## The four parts of RDEToolKit

### Runner: the framework that carries out the RDE steps

The Runner is the framework that carries out every fixed step of a structuring process. The flow function you write is one of those steps, and the Runner calls it once for each data tile (the unit for one flow call).

```mermaid
graph LR
    A[Load configuration] --> P[Prepare input]
    P --> B[Detect mode]
    B --> C[Pre-validation]
    C --> D[Run flow for each data tile]
    D --> E[Post-validation]
    E --> F[Write RunReport and job.failed]
```

`run(flow=...)`, `rdetoolkit run <module>:<function>`, and v1's `run(custom_dataset_function=...)` all go through the same Runner. When you call a flow directly, it behaves as an ordinary function call. Values are injected into its arguments only when the Runner runs it. [Runner and the execution flow](/rdetoolkit/en/concepts/runner) explains this in detail.

### Built-in nodes: parts for reading and writing

Reading files, saving CSV and JSON, creating metadata, converting images, and drawing graphs are provided as built-in nodes in `rdetoolkit.nodes`. Run `rdetoolkit nodes list` to see them. When you save outputs through built-in nodes, the run records show what was saved. [Built-in nodes](/rdetoolkit/en/usage/builtin-nodes) explains them in detail.

### Run records: what happened during the run

Every call to a function decorated with `@node` is recorded: which node was called, in what order, how long it took, and whether it succeeded. This record is called the call log. After the run, it is written to `data/logs/run_report_<run_id>.json`, and `rdetoolkit report trace` displays it as the order of calls (the Call Sequence). A failed run also writes a diagnostics file for investigating the cause, which you can read with `rdetoolkit report explain`.

What is recorded is the call history. It does not record provenance, that is, which node passed a value to which node. [Run records](/rdetoolkit/en/concepts/run-records) explains this in detail.

### Processing skeletons: the frame for each measurement method

With a processing skeleton (the Python class name is `ProcessingTemplate`), a domain package owns the frame of the processing for a measurement method, and you implement only the designated holes (`@slot`). Inside, a processing skeleton is a flow with the order of node calls already written, so the Runner, the run records, and the testing tools work the same as for a flow.

:::note[Availability of processing skeletons]
RDEToolKit itself ships no processing skeletons. `rdetoolkit skeletons list` shows nothing until you install a package that provides processing skeletons or define one yourself. For a measurement method without a processing skeleton, writing a single `@flow` function is the shortest path.
:::

## What RDEToolKit does not do

RDEToolKit is not a workflow engine. It does not provide these features:

- Scheduling or distributed execution
- Parallel execution of nodes
- Resuming from the middle of a run
- Caching results

An RDE structuring process is mostly a conversion that finishes in seconds to minutes on one machine for each data registration. A run that stops partway is rerun from the start.

## Concepts to know at each level

You do not need to know the concepts of a higher level until you need them.

| Level | Who | What you write | Concepts to know |
|---|---|---|---|
| 0 | Existing v1 users | `run(custom_dataset_function=fn)` | Same as v1 |
| 1 | Researchers whose measurement method has a processing skeleton | A processing skeleton subclass and 2 to 3 slots | Processing skeletons, reserved types |
| 2 | Researchers writing processing that has no processing skeleton | One `@flow` function and type annotations | The 5 reserved types |
| 3 | Users who want to split processing into parts | Splitting with `@node` and combining built-in nodes | `@node`, `nodes list` |
| 4 | Developers building extensions | Developing processing skeletons or plugins | `ProcessingTemplate`, entry points |

Reserved types are the 5 types (`InputPaths`, `OutputContext`, `RdeConfig`, `InvoiceData`, `IterationInfo`) for which the Runner passes a value when you annotate a flow argument with them. [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types) explains them in detail.

## How to read this manual

Read the sections in the order of the sidebar:

1. Getting started: run your first structuring process with [Installation](/rdetoolkit/en/installation) and the [Quick start](/rdetoolkit/en/quick-start). [What's new in v2](/rdetoolkit/en/whats-new) summarizes the differences from v1. The pages under it explain how v2 works: start with [The v2 design and eager execution](/rdetoolkit/en/concepts/eager-execution), then read [`@node` and `@flow`](/rdetoolkit/en/concepts/node-and-flow), [reserved types](/rdetoolkit/en/concepts/reserved-types), the [Runner](/rdetoolkit/en/concepts/runner), [registration modes](/rdetoolkit/en/concepts/registration-modes), [error codes](/rdetoolkit/en/concepts/error-codes), and [run records](/rdetoolkit/en/concepts/run-records), in that order.
2. Tutorials: [build a structuring process from scratch](/rdetoolkit/en/tutorials/first-flow), [write tests for it](/rdetoolkit/en/tutorials/testing), and [investigate the cause of a failed run](/rdetoolkit/en/tutorials/debugging).
3. User guide: look up individual features when you need them, such as the [configuration file](/rdetoolkit/en/user-guide/config), [built-in nodes](/rdetoolkit/en/usage/builtin-nodes), [data registration modes](/rdetoolkit/en/usage/mode/mode), the [CLI](/rdetoolkit/en/usage/cli), and [diagnostics](/rdetoolkit/en/usage/diagnostics).
4. Reference: look up the lists of commands, settings, and error codes, and the API specifications, in the [Reference](/rdetoolkit/en/reference/cli).
5. Migration guide: if you have a v1 structuring process, read [Migrating from v1 to v2](/rdetoolkit/en/migration). v1 code runs on v2 without changes.
6. Working with AI agents: install the [Agent Skills](/rdetoolkit/en/usage/agent_skills), and learn how to [build a structuring process from scratch with an AI agent](/rdetoolkit/en/ai/build-from-scratch) and how to [replace v1 processing with v2](/rdetoolkit/en/ai/migrate-v1).
