---
title: Build a structuring process from scratch with v2
slug: tutorials/first-flow
---

In this tutorial, you build a structuring process from scratch in the v2 style. The process takes one CSV and writes structured data, metadata, and a graph. This page is for people who use rdetoolkit for the first time: it walks you through every step from creating a project to checking the results of a run.

It takes about 20 minutes. The output on this page is from rdetoolkit 2.0.1. Run IDs, timestamps, and durations change on every run.

Before you start, install rdetoolkit with `pip install rdetoolkit`. For details, see [Installation](/rdetoolkit/en/installation).

## What you build and the steps

A structuring process is a program that writes the data to register in RDE to fixed directories in a fixed form. It has three inputs: `data/inputdata/` (measurement files), `data/invoice/` (the invoice: registration information such as the data name and the sample), and `data/tasksupport/` (the schema and the metadata definition). It writes its output to directories such as `data/structured/` and `data/meta/`.

In v2, you write this process as an ordinary Python function with `@flow`. You add `@node` to the functions that the flow calls as building blocks. For a function with `@node`, the call order and the result are kept in the run record.

This page proceeds in the following order.

1. Create a project with `rdetoolkit init`
2. Rewrite `main.py` with `@flow` and `@node`
3. Put the input data and the metadata definition in place
4. Check the project before you run it
5. Run it, then check the output and the run record

## 1. Create a project

Run `rdetoolkit init` in a working directory.

{/* test: init */}
```bash
mkdir my-first-flow
cd my-first-flow
rdetoolkit init
```

It creates the following files.

```text
my-first-flow/
├── container/
│   ├── Dockerfile
│   ├── main.py
│   ├── modules/
│   ├── requirements.txt
│   └── data/
│       ├── inputdata/
│       ├── invoice/
│       │   └── invoice.json
│       └── tasksupport/
│           ├── invoice.schema.json
│           └── metadata-def.json
├── input/
│   ├── inputdata/
│   └── invoice/
│       └── invoice.json
└── template/
    └── tasksupport/
        ├── invoice.schema.json
        └── metadata-def.json
```

Put the code of the structuring process in `container/`. `container/data/` is the input and output directory (the data root) when you run it on your machine. `template/tasksupport/` holds the template files that you register in RDE. You do not use them when you run on your machine.

:::note[The main.py that init writes is the v1 entry point]
The `container/main.py` that `rdetoolkit init` generates only calls the v1 entry point `rdetoolkit.workflows.run()`. It does not generate a `main.py` that uses v2's `@flow`. In the next step, you replace the whole `main.py`.
:::

## 2. Write main.py with `@flow` and `@node`

Replace `container/main.py` with the following content.

{/* test: main-basic */}
```python title="container/main.py"
import pandas as pd

from rdetoolkit import flow, node, workflows
from rdetoolkit.nodes import build_meta, plot_lines, read_csv_with_header, save_csv, save_meta
from rdetoolkit.types import InputPaths, OutputContext


@node
def summarize(df: pd.DataFrame) -> dict[str, float]:
    """測定データからメタデータの値を求める。"""
    return {"data_points": len(df), "max_temperature": df["temperature_K"].max()}


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    source = paths.rawfiles[0]
    df = read_csv_with_header(source)
    save_csv(df, out, source.name)

    metadata = build_meta(summarize(df), paths.tasksupport / "metadata-def.json")
    save_meta(metadata, out)

    plot_lines(df, out, "temperature.png", x="time_s", y="temperature_K")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

There are five points to note in this code.

`pipeline` is the flow. Even with `@flow`, it is an ordinary function that runs line by line from top to bottom. You can write `if` and `for` as usual.

The Runner (the part of rdetoolkit that calls the flow and handles the steps before and after it) passes the values of the arguments `paths` and `out`. The type annotations `InputPaths` and `OutputContext` decide which values it passes. `paths.rawfiles` holds the input files of this data tile (the unit for one call of the flow), and `out` is the set of output directories. [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types) explains this in detail.

`summarize` is a node that you wrote yourself. With `@node`, its calls are kept in the run record. Without it, the function still works, but its calls are not recorded.

`read_csv_with_header` through `plot_lines` are built-in nodes from `rdetoolkit.nodes`. They read the CSV, save it to `structured/`, build the metadata according to metadata-def.json, save it to `meta/metadata.json`, and save a line graph to `main_image/`. The list is in [Built-in nodes](/rdetoolkit/en/usage/builtin-nodes).

The last line, `workflows.run(flow=pipeline, exit_on_failure=True)`, is the entry point when you run `python main.py`. With `exit_on_failure=True`, the process ends with exit code 1 on failure and 2 when only some tiles fail. In this tutorial, you run it with the `rdetoolkit run` command instead.

## 3. Put the input data and the metadata definition in place

As sample measurement data, put a CSV with two columns, time and temperature, at `container/data/inputdata/sample.csv`.

{/* test: sample-csv */}
```csv title="container/data/inputdata/sample.csv"
time_s,temperature_K
0,300.0
10,305.2
20,311.8
30,318.1
40,322.5
```

Next, declare the metadata items that the structuring process outputs in `container/data/tasksupport/metadata-def.json`. The file that `init` creates is an empty `{}`, so overwrite it with the following content. It has two items: the number of data points (an integer) and the maximum temperature (a number, in K).

{/* test: metadata-def */}
```json title="container/data/tasksupport/metadata-def.json"
{
    "data_points": {
        "name": {"ja": "データ点数", "en": "Data points"},
        "schema": {"type": "integer"},
        "order": 1
    },
    "max_temperature": {
        "name": {"ja": "最高温度", "en": "Maximum temperature"},
        "schema": {"type": "number"},
        "unit": "K",
        "order": 2
    }
}
```

For details on writing metadata-def.json, see [Metadata definition file](/rdetoolkit/en/usage/metadata_definition_file).

## 4. Check the project before you run it

Before you run the process, find mistakes in the files and files you forgot to put in place. None of the check commands changes any file.

### Validate the JSON files

Run `rdetoolkit validate all` at the project root (`my-first-flow/`). It validates invoice.schema.json and metadata-def.json in `container/data/tasksupport/` and `template/tasksupport/`, and `input/invoice/invoice.json`, together. The `container/data/invoice/invoice.json` that the flow reads is not among them; `doctor`, in the next step, checks it.

{/* test: validate-all */}
```bash
rdetoolkit validate all
echo $?
```

```text
✓ VALID: /path/to/my-first-flow/container/data/tasksupport/invoice.schema.json

✓ VALID: /path/to/my-first-flow/container/data/tasksupport/metadata-def.json

✓ VALID: /path/to/my-first-flow/template/tasksupport/invoice.schema.json

✓ VALID: /path/to/my-first-flow/template/tasksupport/metadata-def.json

✓ VALID: /path/to/my-first-flow/input/invoice/invoice.json

0
```

In the actual output, `/path/to` is replaced by the absolute path of your working directory. If any file fails validation, the exit code is 1. For the individual commands, see [Validation](/rdetoolkit/en/usage/validation).

### Check that the project is ready to run

Move to `container/` and run `rdetoolkit doctor`. `doctor` checks the input files, the settings, the registration mode, the invoice, and the metadata definition. With `--ref main:pipeline`, it also checks that it can import `pipeline` from `main.py` and that the Runner can pass a value to every argument.

{/* test: doctor */}
```bash
cd container
rdetoolkit doctor --ref main:pipeline
echo $?
```

```text
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
0
```

As the second line says, `doctor` does not run the flow. Passing these checks does not guarantee that the process succeeds to the end.

### See what happens before you run it

`rdetoolkit run main:pipeline --validate-only --explain` shows the registration mode that a run would choose and how the input is split into data tiles. It does not import `main.py` or call the flow, and it writes nothing.

{/* test: explain */}
```bash
rdetoolkit run main:pipeline --validate-only --explain
```

```text
Mode: invoice
Reasons: default_invoice
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 1 (filesystem)
  0: sample.csv
Magic preview: no_templates (no_eligible_templates)
  previewed (pre_flow_snapshot): 1 tile(s)
  Checked: syntax, source_resolution, normalization, output_limits
  Not checked: invoice_schema, invoice_standard_checks, flow_side_effects
Graph preview: previewed (pre_flow_snapshot)
  tile 0 sample.csv: detected -> standard (confident_builtin_reader, 2 column(s))
  Checked: table_format_detection
  Not checked: plugin_readers, flow_plot_configuration, rendering
Warning: User preparation and flow are not invoked; this plan describes only the current input snapshot.
Warning: Filesystem ordering is not deterministic across filesystems.
```

Read the first five lines.

- `Mode: invoice` and `Reasons: default_invoice`: The settings file does not specify a registration mode and there is no special input file, so the standard invoice mode was chosen.
- `Config source: defaults`: There is no `rdeconfig.yaml`, so every setting has its default value.
- `Tiles: 1` and `0: sample.csv`: The flow is called once, and its input is `sample.csv`.

`Magic preview` shows how the magic variables in the invoice expand, and `Graph preview` shows how the graph feature expects to read the CSV. You can ignore them in this tutorial. [Registration modes](/rdetoolkit/en/concepts/registration-modes) explains how the registration mode is chosen.

## 5. Run it

In `container/`, pass the flow to `rdetoolkit run` and run it. `main:pipeline` means "`pipeline` in the `main` module". You can name a module in the current directory.

{/* test: run-main */}
```bash
rdetoolkit run main:pipeline
echo $?
```

```text
{
  "schema_version": "2",
  "run_id": "0619df457ccc4e71b45b3136be2e4ec8",
  "status": "success",
  "flow_id": "main.pipeline",
  "mode": "invoice",
  "started_at": "2026-11-21T01:59:02",
  "duration_ms": 46.376943588256836,
  "config_digest": "sha256:b8d2bdd4a8ca0559e3cd129368e7804417080dad31886d6ef506ad977fb75825",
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
          "duration_ms": 1.5284998808056116
        },
        {
          "call_id": "rdetoolkit.nodes.structured.save_csv#2",
          "node_id": "rdetoolkit.nodes.structured.save_csv",
          "seq": 2,
          "status": "completed",
          "duration_ms": 1.17770885117352
        },
        {
          "call_id": "main.summarize#3",
          "node_id": "main.summarize",
          "seq": 3,
          "status": "completed",
          "duration_ms": 0.8257918525487185
        },
        {
          "call_id": "rdetoolkit.nodes.meta.build_meta#4",
          "node_id": "rdetoolkit.nodes.meta.build_meta",
          "seq": 4,
          "status": "completed",
          "duration_ms": 1.5139998868107796
        },
        {
          "call_id": "rdetoolkit.nodes.meta.save_meta#5",
          "node_id": "rdetoolkit.nodes.meta.save_meta",
          "seq": 5,
          "status": "completed",
          "duration_ms": 0.21087494678795338
        },
        {
          "call_id": "rdetoolkit.nodes.plot.plot_lines#6",
          "node_id": "rdetoolkit.nodes.plot.plot_lines",
          "seq": 6,
          "status": "completed",
          "duration_ms": 34.38037494197488
        }
      ],
      "error": null,
      "title": "toy dataset",
      "target": "data/inputdata",
      "stacktrace": null
    }
  ],
  "warnings": [],
  "error": null
}
0
```

The output is the RunReport, which summarizes the result of this run. The same content is saved to `data/logs/run_report_<run_id>.json`. The exit code is 0 on success, 1 on failure, and 2 when only some tiles fail.

Look at the following items in the RunReport first.

- `status`: The result of the whole run. It is one of `success`, `partial`, and `failed`.
- `iterations`: The result of each data tile. In invoice mode, there is one tile.
- `node_calls`: The `@node` functions called inside the flow, in call order. The `summarize` node that you wrote is recorded with the ID `main.summarize`. An ID is "module name.function name".

The record covers which node ran, in what order, how long it took, and whether it succeeded. It does not record how values were passed (which output became which input).

## 6. Check the output

The following files appear under `data/` (not counting the ones you put there as input).

```text
data/
├── structured/sample.csv
├── meta/metadata.json
├── main_image/temperature.png
├── nonshared_raw/sample.csv
└── logs/
    ├── run_report_<run_id>.json
    ├── events_<run_id>.jsonl
    └── iterations/iteration_0.json
```

`structured/sample.csv` is a CSV with the same content as the input, and `main_image/temperature.png` is a line graph of the temperature. `nonshared_raw/sample.csv` was written by the Runner, not by the flow. The setting `system.save_nonshared_raw` defaults to `true`, so the input file is copied here. Empty directories such as `raw/` and `thumbnail/` are also created. [Directory structure](/rdetoolkit/en/usage/structured_process/directory) describes the role of each directory.

`meta/metadata.json` holds values that follow the types and units in metadata-def.json.

```json title="data/meta/metadata.json"
{
    "constant": {
        "data_points": {
            "value": 5
        },
        "max_temperature": {
            "value": 322.5,
            "unit": "K"
        }
    },
    "variable": []
}
```

## 7. Read the run record

You can read the saved RunReport with the `rdetoolkit report` subcommands. Replace the run ID in the file name with the `run_id` from the output of step 5. `report show` prints a summary of the result.

{/* test: report-show */}
```bash
rdetoolkit report show data/logs/run_report_0619df457ccc4e71b45b3136be2e4ec8.json
```

```text
run_id: 0619df457ccc4e71b45b3136be2e4ec8
status: success
iterations: 1
```

`report trace` prints the order in which the nodes were called (the Call Sequence). With `--format mermaid`, it prints a Mermaid diagram. The default is JSON, and `--format html` produces a single HTML page.

{/* test: report-trace */}
```bash
rdetoolkit report trace data/logs/run_report_0619df457ccc4e71b45b3136be2e4ec8.json --format mermaid
```

```text
flowchart TB
    %% Call Sequence
    subgraph tile_0["Tile 0: completed"]
        call_0_0["1. rdetoolkit.nodes.io.read_csv_with_header#1 (rdetoolkit.nodes.io.read_csv_with_header) - completed, 1.5284998808056116 ms"]
        call_0_1["2. rdetoolkit.nodes.structured.save_csv#2 (rdetoolkit.nodes.structured.save_csv) - completed, 1.17770885117352 ms"]
        call_0_2["3. main.summarize#3 (main.summarize) - completed, 0.8257918525487185 ms"]
        call_0_3["4. rdetoolkit.nodes.meta.build_meta#4 (rdetoolkit.nodes.meta.build_meta) - completed, 1.5139998868107796 ms"]
        call_0_4["5. rdetoolkit.nodes.meta.save_meta#5 (rdetoolkit.nodes.meta.save_meta) - completed, 0.21087494678795338 ms"]
        call_0_5["6. rdetoolkit.nodes.plot.plot_lines#6 (rdetoolkit.nodes.plot.plot_lines) - completed, 34.38037494197488 ms"]
        call_0_0 -->|seq| call_0_1
        call_0_1 -->|seq| call_0_2
        call_0_2 -->|seq| call_0_3
        call_0_3 -->|seq| call_0_4
        call_0_4 -->|seq| call_0_5
    end
```

The arrows show the call order (`seq`), not the flow of data. The input and output types of each node and the head of each value (`repr_head`) are kept in `data/logs/iterations/iteration_0.json`. [Run records](/rdetoolkit/en/concepts/run-records) gives the full picture of the records.

:::note[Records accumulate with each run]
The `run_report_*` and `events_*` files in `data/logs/` accumulate with each run, each under a new run ID. To see the latest record, pick the file by its modification time.
:::

## Next steps

- [Test your flow and nodes](/rdetoolkit/en/tutorials/testing): Add pytest tests to `pipeline` and `summarize` from this tutorial.
- [Find the cause of a failed run](/rdetoolkit/en/tutorials/debugging): Break the input on purpose, then track down the cause with `job.failed` and `report explain`.
- [`@node` and `@flow`](/rdetoolkit/en/concepts/node-and-flow): How to split processing into your own nodes, and how node IDs are determined.
- [Registration modes](/rdetoolkit/en/concepts/registration-modes): How modes that handle multiple files split the input into tiles and call the flow.
