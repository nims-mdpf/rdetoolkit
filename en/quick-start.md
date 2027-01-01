---
title: Quick start
slug: quick-start
search:
  keywords: ["getting started", "rdetoolkit init", "main.py"]
---

On this page, you write an `@flow` function of about 10 lines in a project created with `rdetoolkit init`, read a CSV file, and write structured data with an added normalized column. You check the project before the run, and after the run you check the result and the run record (RunReport).

## 1. Install RDEToolKit

Create a virtual environment and install RDEToolKit. For details, see [Installation](/rdetoolkit/en/installation).

```bash
mkdir my-rde-project
cd my-rde-project
python3 -m venv .venv
source .venv/bin/activate
pip install rdetoolkit
```

## 2. Create a project

Use `rdetoolkit init` to create the directories and files that a structuring process needs.

```bash
rdetoolkit init
```

```text title="Output"
Ready to develop a structured program for RDE.
Created: /home/user/my-rde-project/container/requirements.txt
Created: /home/user/my-rde-project/container/Dockerfile
Created: /home/user/my-rde-project/container/data/invoice/invoice.json
Created: /home/user/my-rde-project/container/data/tasksupport/invoice.schema.json
Created: /home/user/my-rde-project/container/data/tasksupport/metadata-def.json
Created: /home/user/my-rde-project/template/tasksupport/invoice.schema.json
Created: /home/user/my-rde-project/template/tasksupport/metadata-def.json
Created: /home/user/my-rde-project/input/invoice/invoice.json

Check the folder: /home/user/my-rde-project
Done!
```

The structuring process itself is created in `container/`. This page does not use `template/` or `input/`.

```text
container
├── Dockerfile
├── data
│   ├── inputdata
│   ├── invoice
│   │   └── invoice.json
│   └── tasksupport
│       ├── invoice.schema.json
│       └── metadata-def.json
├── main.py
├── modules
└── requirements.txt
```

`data/invoice/invoice.json` is the invoice. It holds the information that a user enters when registering data (such as the data name and the sample name). `data/tasksupport/` contains `invoice.schema.json`, which defines the shape of the invoice, and `metadata-def.json`, which defines the metadata items.

## 3. Rewrite main.py

Even in v2, `rdetoolkit init` generates a v1-style `main.py`.

```python title="Generated container/main.py"
# The following script is a template for the source code.

import rdetoolkit

rdetoolkit.workflows.run()
```

Replace this content with the following `@flow` function.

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

This code does the following:

- `paths: InputPaths` and `out: OutputContext` are reserved types. The Runner reads the type annotations, not the argument names, and passes in the input paths and the output destination.
- `paths.rawfiles` is the tuple of input files to process in this data tile. A data tile is the unit for one flow call. In this example, the whole input is one tile.
- `read_csv_with_header` and `save_csv` are built-in nodes in `rdetoolkit.nodes`. `save_csv` saves a CSV file to the structured data directory of `out` (`data/structured/`).
- `for` and f-strings work the same as in ordinary Python.
- `workflows.run(flow=pipeline, exit_on_failure=True)` runs the flow with the Runner. It ends the process with exit code 1 on failure and 2 when only some tiles fail.

## 4. Add input data

Create `container/data/inputdata/sample.csv`.

```text title="container/data/inputdata/sample.csv"
angle,intensity
10.0,120
10.5,480
11.0,240
```

## 5. Check before you run

Move to `container/` and check the project with `rdetoolkit doctor`. Pass the flow to `--ref` as `<module name>:<function name>`. `doctor` checks the input, the configuration, the mode, and the invoice and metadata definitions, and also checks that the flow can be imported and that its arguments can be injected. It does not call the flow itself.

```bash
cd container
rdetoolkit doctor --ref main:pipeline
```

```text title="Output"
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
```

To see which mode is selected and which input becomes which tile, add `--validate-only --explain` to `run`. This check writes no files.

```bash
rdetoolkit run main:pipeline --validate-only --explain
```

```text title="Output (excerpt)"
Mode: invoice
Reasons: default_invoice
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 1 (filesystem)
  0: sample.csv
```

There is no configuration file, so the mode is the default, invoice, and the whole input becomes one tile. [Registration modes](/rdetoolkit/en/concepts/registration-modes) explains how the mode is decided.

## 6. Run

Run `main.py`. When it succeeds, nothing is shown on the screen.

```bash
python main.py
echo $?
```

```text title="Output"
0
```

You can also run the flow by naming it on the command line. In this case, the RunReport JSON is shown. The exit code is `0` on success, `1` on failure, `2` when only some tiles fail, and `3` for a usage error, such as when `main:pipeline` is not found.

```bash
rdetoolkit run main:pipeline
```

## 7. Check the result

A CSV file with the added normalized column is written to `data/structured/`.

```text title="container/data/structured/sample_normalized.csv"
angle,intensity,intensity_norm
10.0,120,0.25
10.5,480,1.0
11.0,240,0.5
```

The contents of `data/` look like this. With the default settings, the input file is copied to `nonshared_raw/`.

```text
data
├── attachment
├── inputdata
│   └── sample.csv
├── invoice
│   └── invoice.json
├── invoice_patch
├── logs
│   ├── events_<run_id>.jsonl
│   ├── iterations
│   │   └── iteration_0.json
│   └── run_report_<run_id>.json
├── main_image
├── meta
├── nonshared_raw
│   └── sample.csv
├── other_image
├── raw
├── structured
│   └── sample_normalized.csv
├── tasksupport
│   ├── invoice.schema.json
│   └── metadata-def.json
├── temp
└── thumbnail
```

`data/logs/run_report_<run_id>.json` is the run record (RunReport). For each data tile, it records which nodes were called in which order, how many milliseconds each took, and whether each succeeded.

```json title="Excerpt of run_report"
{
  "schema_version": "2",
  "status": "success",
  "flow_id": "main.pipeline",
  "mode": "invoice",
  "iterations": [
    {
      "index": 0,
      "datatile_id": "sample",
      "status": "completed",
      "node_calls": [
        {
          "call_id": "rdetoolkit.nodes.io.read_csv_with_header#1",
          "node_id": "rdetoolkit.nodes.io.read_csv_with_header",
          "seq": 1,
          "status": "completed",
          "duration_ms": 1.95
        },
        {
          "call_id": "rdetoolkit.nodes.structured.save_csv#2",
          "node_id": "rdetoolkit.nodes.structured.save_csv",
          "seq": 2,
          "status": "completed",
          "duration_ms": 1.94
        }
      ],
      "error": null
    }
  ],
  "warnings": [],
  "error": null
}
```

`flow_id` is `__main__.pipeline` when you run with `python main.py`, and `main.pipeline` when you run with `rdetoolkit run main:pipeline`.

`rdetoolkit report show` shows a summary, and `rdetoolkit report trace` shows the order of node calls. Replace `<run_id>` with the actual file name.

```bash
rdetoolkit report show data/logs/run_report_<run_id>.json
rdetoolkit report trace data/logs/run_report_<run_id>.json --format mermaid
```

```text title="Output of report show"
run_id: <run_id>
status: success
iterations: 1
```

## 8. See what happens on failure

If the input CSV has no `intensity` column, a `KeyError` occurs in the flow and the run fails. Standard error shows `1 iteration(s) failed`, and the exit code is 1. The error is written to `data/job.failed`.

```text title="data/job.failed"
ErrorCode=3001
ErrorMessage=Node execution failed for call unknown: 'intensity' Remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.
```

`ErrorCode` is the number in the error catalog. 3001 means that an exception occurred inside a flow or a node. The text after `Remediation:` is the remediation. `call unknown` shows that the exception occurred in the flow body, not inside a node.

Use `rdetoolkit report explain` to check where the run failed.

```bash
rdetoolkit report explain data/logs/run_report_<run_id>.json --full-traceback
```

```text title="Output (excerpt)"
failure 1 of 1 (from the failure diagnostics):
  phase: node_execution
  iteration: 0 (input: sample)
  error: 3001 NodeExecutionFailed
  exception: KeyError
  reason: KeyError: 'intensity'
  traceback (file, line and function of each recorded frame, outermost first):
    KeyError (primary)
      rdetoolkit/runner/execute.py:159 in run_tile
      rdetoolkit/core/flow.py:177 in flow.<locals>._decorator.<locals>.wrapper
      main.py:10 in pipeline
      pandas/core/frame.py:4113 in DataFrame.__getitem__
```

`main.py:10 in pipeline` shows that the run failed where line 10 of `main.py` referred to the column. Fix the input and run again, and the run succeeds. However, the `data/job.failed` that the previous run wrote is not removed, so check the result in the latest RunReport. [Error codes](/rdetoolkit/en/concepts/error-codes) explains the ideas behind error codes, and [Investigate a failed run](/rdetoolkit/en/tutorials/debugging) explains how to investigate failures.

## Next steps

- [Build a structuring process from scratch with v2](/rdetoolkit/en/tutorials/first-flow)
- [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types)
- [Built-in nodes](/rdetoolkit/en/usage/builtin-nodes)
- [Configuration file](/rdetoolkit/en/user-guide/config)
