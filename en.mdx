---
title: RDEToolKit
---

[![PyPI](https://img.shields.io/pypi/v/rdetoolkit)](https://pypi.org/project/rdetoolkit/)
[![python.org](https://img.shields.io/badge/Python-3.10%7C3.11%7C3.12%7C3.13%7C3.14-%233776AB?logo=python)](https://www.python.org/downloads/)
[![MIT License](https://img.shields.io/badge/license-MIT-green)](https://github.com/nims-mdpf/rdetoolkit/blob/main/LICENSE)
[![Issue](https://img.shields.io/badge/issue_tracking-github-orange)](https://github.com/nims-mdpf/rdetoolkit/issues)
![workflow](https://github.com/nims-mdpf/rdetoolkit/actions/workflows/main.yml/badge.svg)

RDEToolKit is a Python package for building structuring processes that register research data in RDE (Research Data Express). A structuring process reads the files that an instrument writes and writes structured data, metadata, and images to the locations and in the formats that RDE defines.

In v2, you write how to read the data and what to save as plain Python functions. RDEToolKit handles loading the configuration, detecting the data registration mode, validating the invoice, and writing the run records and `job.failed`.

<br />

![overview_workflow](/rdetoolkit/blume-assets/content/img/overview_workflow.svg)

## Minimal example

A v2 structuring process can start from a single function decorated with `@flow`.

```python title="container/main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    for src in paths.rawfiles:
        df = read_csv_with_header(src)
        df["intensity_norm"] = df["intensity"] / df["intensity"].max()
        save_csv(df, out, f"{src.stem}_normalized.csv")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

In a project created with `rdetoolkit init`, replace `container/main.py` with this code, put a CSV file with an `intensity` column in `container/data/inputdata/`, and run `python main.py`. A CSV file with the added normalized column is written to `container/data/structured/`. RDEToolKit reads the argument type annotations `InputPaths` and `OutputContext` and passes in the list of input files and the output destination. The [Quick start](/rdetoolkit/en/quick-start) explains the steps.

A structuring process written for v1 with `workflows.run(custom_dataset_function=...)` keeps working without changes.

## How this manual is organized

If you are new to RDEToolKit, read Getting started and then the Tutorials. Open the other sections when you need them.

1. [Getting started](/rdetoolkit/en/overview): learn what RDEToolKit does, then run your first structuring process with [Installation](/rdetoolkit/en/installation) and the [Quick start](/rdetoolkit/en/quick-start). [What's new in v2](/rdetoolkit/en/whats-new) lists the changes from v1 and explains the ideas behind flows and nodes, reserved types, the Runner, [registration modes](/rdetoolkit/en/concepts/registration-modes), [error codes](/rdetoolkit/en/concepts/error-codes), and run records.
2. [Tutorials](/rdetoolkit/en/tutorials/first-flow): build a structuring process from scratch, [write tests for it](/rdetoolkit/en/tutorials/testing), and [investigate the cause of a failure](/rdetoolkit/en/tutorials/debugging). The [worked example](/rdetoolkit/en/tutorials/examples/xrd) builds a structuring process for XRD measurement data from scratch.
3. [User guide](/rdetoolkit/en/user-guide): look up configuration, built-in nodes, graphs, invoices and metadata, data registration modes, and how to run and check your processing.
4. [Reference](/rdetoolkit/en/reference/config): look up the exact specifications of the configuration file, the CLI, error codes, the run record schemas, and the API.
5. [Migration guide](/rdetoolkit/en/migration): read this when you move a structuring process written for v1 to v2.
6. [Working with AI agents](/rdetoolkit/en/usage/agent_skills): install the Agent Skills in Claude Code or Codex to build a structuring process or to migrate one from v1.

## Version covered by this manual

This manual describes rdetoolkit 2.0.1. The [Release notes](/rdetoolkit/en/releases) list the changes since 2.0.0rc1.

To view the v1 manual, select v1 in the site's version switcher.

Before making changes, read [CONTRIBUTING.md](https://github.com/nims-mdpf/rdetoolkit/blob/main/CONTRIBUTING.md).
