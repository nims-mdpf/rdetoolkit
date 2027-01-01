---
title: Build a structuring process from scratch with an AI agent
slug: ai/build-from-scratch
sidebar:
  label: Build a structuring process from scratch
---

This page shows how to work when you have an AI coding agent write a v2 structuring process. It walks through one flow of work: what you prepare, what you ask the agent, which commands the agent uses to check its own work, and what you check at the end.

For the steps to build the processing by hand without an agent, see [Build your first structuring process](/rdetoolkit/en/tutorials/first-flow). That page also helps you read the code the agent writes, so read it once before you start.

:::note[Prerequisites]
Your project must have the Agent Skills pack installed. For how to install it, see [Install the Agent Skills](/rdetoolkit/en/usage/agent_skills).
:::

## Overall flow

You and the agent work in the following order.

1. You prepare the full set of project inputs and a description of the output you want.
2. You ask the agent to create the processing.
3. The agent writes the processing, runs the check commands itself, and fixes any failure.
4. You look at the output files, the metadata and the invoice, and decide whether they are correct.
5. You ask for tests so that the same checks can be repeated.

When the agent reports "the run succeeded", that only means the processing ran to the end. Only you can judge whether the content of the output is correct for your research. Do not skip step 4.

## 1. What you prepare

A structuring process reads its input from fixed locations under `data/` in the project root. For the agent to write and run the processing, you need the following.

| Location | Content | How to prepare it |
|---|---|---|
| `data/inputdata/` | Sample measurement files | Put copies of real data here. Keep the original files elsewhere |
| `data/invoice/invoice.json` | The invoice (the information entered when data is registered) | Use the output of `rdetoolkit init`, or generate it with `rdetoolkit new invoice` |
| `data/tasksupport/invoice.schema.json` | The invoice schema | Put the one defined in your dataset template here. `rdetoolkit init` creates a template file |
| `data/tasksupport/metadata-def.json` | The metadata definition (item names, types, units) | Put the one defined in your dataset template here. `rdetoolkit init` creates a template file |
| `data/tasksupport/rdeconfig.yaml` | The configuration file (optional) | Generate it with `rdetoolkit new config --preset <preset>` |

If you do not have the set yet, the easiest way is to create a scaffold with `rdetoolkit init`. It creates the full `data/` set under `container/`, so use `container/` as the project root. Install the Skills there and start the agent there too.

```bash
rdetoolkit init
cd container
```

:::warning[The main.py that init writes uses the v1 style]
The `container/main.py` that `rdetoolkit init` generates only calls the v1 entry point `rdetoolkit.workflows.run()`. To turn it into v2 processing, ask the agent to rewrite it (see the example requests below).
:::

Instead of the scaffold, you can also create the files one by one with the generator commands.

```bash
rdetoolkit new config --preset minimal -o data/tasksupport
rdetoolkit new invoice data/tasksupport/invoice.schema.json -o data/invoice/invoice.json
```

`--preset` accepts `minimal` (the default), `full`, `multitile`, `rdeformat`, `smarttable` and `interactive`. Choose one when you want to change the data registration mode (how one registration splits and processes its input).

You also prepare a written description of the output you want. The agent knows neither what the input files mean nor which values matter for your research. Writing at least the following reduces rework.

- The format of the input files (for example, a CSV whose first 2 lines are headers, and its character encoding), and which column holds which quantity
- The output file names and content you want (for example, a cleaned-up CSV in `structured/` and a graph image)
- The items and units to put in the metadata: which item in `metadata-def.json` takes its value from which part of the input
- The data registration mode. If you are not sure, write "invoice mode, one file per data entry"

## 2. Ask the agent

You can write the request in plain language. Naming the Skill you want it to use gives the agent a hint to read the matching instructions. In Claude Code, you can also call a Skill as a slash command, such as `/rdetoolkit-flow-authoring`.

The following requests are written as examples for this page. They are not quoted from the Skills.

```text title="Build a new process"
Following rdetoolkit-flow-authoring, build a v2 structuring process.
Read the CSV in data/inputdata/ (line 1 is the header, column 1 is temperature in K, column 2 is resistance in Ω),
and output a CSV with the same columns to structured/ and a temperature-resistance graph to main_image/.
Write the process as an @flow named pipeline in processing.py,
and look for existing nodes with nodes list --json before you use them.
Rewrite main.py so that it calls workflows.run(flow=pipeline, exit_on_failure=True).
Run doctor and run, and show me the run report and the list of output files.
```

```text title="Add metadata"
Following rdetoolkit-metadata, output the measurement temperature (constant, unit K) and the resistance at each point
(variable, unit Ω) to meta/metadata.json exactly as defined in metadata-def.json.
Do not guess units, and do not add anything that is not in metadata-def.json. Do not fill empty cells.
```

```text title="Write tests"
Following rdetoolkit-testing, write pytest tests in tests/ that run pipeline in two cases,
a valid input and a broken input, and run them with rdetoolkit test.
Check the contents of the output files, the units in metadata.json, and job.failed on failure.
```

```text title="Fix a failure"
The last rdetoolkit run failed. Following rdetoolkit-debugging, find the cause.
Run report diagnose and report explain on the run report whose run_id matches, identify the failed node,
make the smallest fix, and rerun with the same input. Copy the input first,
and move job.failed out of the way before you rerun. Do not send data or stack traces outside.
```

## 3. Check commands the agent runs itself

To check its own work, the agent uses the following commands from top to bottom. The Skills instruct the agent to use discovery, `nodes lint`, `doctor`, `run`, and `report show` / `report diagnose`. `run --validate-only --explain`, `report explain` and `rdetoolkit test` are not in the Skills, so name them in your request when you want the agent to use them. Run all of them in the project root. Use the table as a guide when you read the agent's report or check things yourself.

| Stage | Command | What it tells you |
|---|---|---|
| Discover | `rdetoolkit nodes list --json`, `rdetoolkit flows list --json`, `rdetoolkit skeletons list --json` | The existing nodes, flows and processing skeletons you can use. Look them up before guessing an API |
| Inspect | `rdetoolkit nodes show <id> --json` | The arguments and return value of a node found in the list |
| Static check | `rdetoolkit nodes lint --module processing --json`, `rdetoolkit flows list --module processing --json` | Whether the declarations of the written nodes and flows have problems, and whether `processing.pipeline` is registered |
| Preflight | `rdetoolkit doctor --format json --ref processing:pipeline` | Whether the input, configuration, mode, invoice and schema are in order, and whether the flow can be imported and its arguments injected |
| Execution plan | `rdetoolkit run processing:pipeline --validate-only --explain` | Which mode was selected and why, and the list of tiles to process |
| Run | `rdetoolkit run processing:pipeline` | The actual output and the run report |
| Read the result | `rdetoolkit report show <report>`, `rdetoolkit report diagnose <report>`, `rdetoolkit report explain <report>` | Success or failure, the failed tile (unit of data) and node, the error code, and how to fix it |
| Test | `rdetoolkit test` | Whether all tests pass |

When there is no problem, `nodes lint` prints `"status": "passed"` and exits with code 0; if there is even one problem, it exits with code 3. `skeletons list --json` returns `[]` when the project declares no processing skeletons. There are no built-in processing skeletons.

`doctor` does not run the flow and writes nothing to the project. Passing it does not guarantee that the processing succeeds, but it finds missing input and configuration mistakes before the run.

```text
$ rdetoolkit doctor --ref processing:pipeline
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
```

`run --validate-only --explain` does not import your modules and writes nothing. In invoice mode with one input file, it prints the following.

```text
$ rdetoolkit run processing:pipeline --validate-only --explain
Mode: invoice
Reasons: default_invoice
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 1 (filesystem)
  0: sample.txt
...
```

`rdetoolkit run` prints the run report JSON to standard output and saves the same content to `data/logs/run_report_<run_id>.json`. The exit code is 0 for success, 1 for failure, 2 when only some tiles failed (partial), and 3 for a reference error (for example, `processing:pipeline` cannot be found).

### What to read when a run fails

When a run fails, the error code and message are written to `data/job.failed`, and the run exits with code 1. `report explain` shows the failed tile, the node, the exception type and the line where it happened in one place.

```text
$ rdetoolkit report explain data/logs/run_report_01798b1b6b684300aeb97ce6a6b6f279.json
run_id: 01798b1b6b684300aeb97ce6a6b6f279
status: failed (1 of 1 iterations failed)
mode: invoice
flow: processing.pipeline

failure 1 of 1 (from the failure diagnostics):
  phase: node_execution
  iteration: 0 (input: sample)
  node: processing.to_value
  call_id: processing.to_value#2
  error: 3001 NodeExecutionFailed
  exception: ValueError
  location: processing.py:9 in to_value
  reason: ValueError: could not convert string to float: 'invalid'
  ...
```

[Find the cause of a failed run](/rdetoolkit/en/tutorials/debugging) and [Diagnostic commands](/rdetoolkit/en/usage/diagnostics) explain how to investigate failures in detail. Before you have the agent fix anything, know these two points.

- The Runner does not delete an existing `data/job.failed` even when a run succeeds. The presence of `job.failed` alone does not prove that the previous run failed. Ask the agent to move `job.failed` aside before it runs again.
- The output of `report diagnose --json` contains no error messages or input values. The text output of `report explain` and `report show`, on the other hand, shows exception messages and values (`'invalid'` in the example above) as they are. When the agent reads it, that content goes to the model the agent uses.

## 4. What you check

When the agent finishes a piece of work, check the following points with your own eyes. Exit code 0 and a successful import do not mean the output is correct.

- Output files: Check that `data/structured/`, `data/main_image/` and so on contain the file names and content you expected. Also look at the number of digits, the column order and the character encoding.
- Metadata: Check that the values and units in `data/meta/metadata.json` match `metadata-def.json` and the original input. Check that the agent did not fill in units or create empty values.
- Invoice: Check that `data/invoice/invoice.json` is what you intended. If the processing rewrites the invoice, check that the change is correct.
- Data registration mode: In modes other than invoice (ExcelInvoice, MultiDataTile, SmartTable, RDEFormat), the output can be split under `data/divided/`. Check the actual output tree.
- Behavior on failure: When you give broken input, check that the error code and message in `job.failed` make sense to users.
- Error policy: In a mode with several tiles, decide whether to stop when one tile fails (`fail_fast`) or continue with the rest (the default, `continue`). `execution.on_iteration_error` in `rdeconfig.yaml` sets this.
- Check that the v1 style (`custom_dataset_function=`, `run --legacy`, the v1 path types) has not crept into the new code.

When the checks are done, ask for tests. `rdetoolkit test` is a thin wrapper that runs `python -m pytest`, and it needs pytest (`pip install "rdetoolkit[testing]"`). For how to write tests, see [Test your flow and nodes](/rdetoolkit/en/tutorials/testing) and [Testing structuring processes](/rdetoolkit/en/usage/testing).

## Next steps

- [Build your first structuring process](/rdetoolkit/en/tutorials/first-flow): A tutorial that does the same by hand
- [@node and @flow](/rdetoolkit/en/concepts/node-and-flow): The ideas behind the `@node` / `@flow` code the agent writes
- [Replace v1 processing with v2 using an AI agent](/rdetoolkit/en/ai/migrate-v1): When you already have v1 processing
