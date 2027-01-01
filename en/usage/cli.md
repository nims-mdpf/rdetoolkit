---
title: Using the CLI
slug: usage/cli
sidebar:
  label: Using the CLI
---

This page introduces the `rdetoolkit` command by task. For each task, such as creating a project, running a structuring process, inspecting the results, or packaging for submission, it shows the commands you use and a short example. The [CLI reference](/rdetoolkit/en/reference/cli) lists every argument, option, and exit code of each command.

Commands have the form `rdetoolkit <noun> <verb>` (for example, `rdetoolkit new config` or `rdetoolkit report show`). A typical project uses them in this order:

```bash
rdetoolkit init                                   # create the project skeleton
rdetoolkit validate all --strict --require-files  # validate the invoice and schemas
rdetoolkit run modules.flows:pipeline             # run the structuring process (run in container/)
rdetoolkit package -s container -o rde_submission.zip  # create the zip for submission
```

`rdetoolkit` and `python -m rdetoolkit` behave the same way. On Windows, you can also write `py -m rdetoolkit`. In every form, the command can import modules in the current directory (`main.py` and `modules/`).

## Reading help and exit codes

`rdetoolkit --help` groups the commands into panels by stage of work (Scaffold, Generate, Validate, Run, Inspect, Package, Migrate, Info). The `--help` of each command (for example, `rdetoolkit run --help`) shows its inputs, outputs and side effects, examples, exit codes, and related commands. Use `--help` to check the exact behavior of the version you have installed.

Every command uses the exit codes with the same meaning.

| Exit code | Meaning |
| --- | --- |
| 0 | Success |
| 1 | The command or the run failed |
| 2 | For `run`, only some tiles failed (`partial`). For other commands, a command-line error |
| 3 | Invalid input to a v2 command (a malformed reference, an unreadable file, a lint violation, and so on) |

If you use a command incorrectly, standard error shows what is wrong and a fix that starts with `Remediation:`. Passing an unknown option to `run` also exits with code 2, so check the `status` of the RunReport when you need to tell this apart from a partial failure.

The v1 names (the commands that create configuration files and invoices, plot CSV files, and create the submission archive) remain in v2.0.x as deprecated aliases that print a warning. For the aliases and their replacements, see [CLI command renames](/rdetoolkit/en/migration/cli-renames).

## Start a project

### Create a template with init

`init` creates a structuring process template in the current directory. It does not overwrite existing files; it prints `Skip: ... already exists.` and leaves them.

```bash
rdetoolkit init
```

It creates the following directories and files.

```text
.
├── container
│   ├── Dockerfile
│   ├── main.py
│   ├── requirements.txt
│   ├── modules
│   └── data
│       ├── inputdata
│       ├── invoice
│       │   └── invoice.json
│       └── tasksupport
│           ├── invoice.schema.json
│           └── metadata-def.json
├── input
│   ├── inputdata
│   └── invoice
│       └── invoice.json
└── template
    └── tasksupport
        ├── invoice.schema.json
        └── metadata-def.json
```

`container/` is the structuring process itself, and you run `rdetoolkit run` inside it. Put measurement data in `container/data/inputdata/` and processing code in `container/modules/`. The generated `main.py` is a v1 entry point (it only calls `rdetoolkit.workflows.run()`). To write processing with `@flow`, see [Quick start](/rdetoolkit/en/quick-start).

With options such as `--template` and `--entry-point`, you can initialize by copying files from your own template. For how to specify them, see [init in the CLI reference](/rdetoolkit/en/reference/cli#init).

### Create configuration files and invoices with new

`new` generates files that a project uses.

| Command | What it creates |
| --- | --- |
| `rdetoolkit new config` | `rdeconfig.yaml`. Use `--preset` to choose `minimal` (default), `full`, `multitile`, `rdeformat`, `smarttable`, or `interactive` |
| `rdetoolkit new invoice` | `invoice.json` from `invoice.schema.json` |
| `rdetoolkit new excelinvoice` | An Excel invoice (`*_excel_invoice.xlsx`) from `invoice.schema.json` |
| `rdetoolkit new processing` | `processing.py`, `main.py`, and a sample test from a processing skeleton (a subclass of `ProcessingTemplate`) |

```bash
rdetoolkit new config --preset multitile -o data/tasksupport
rdetoolkit new invoice data/tasksupport/invoice.schema.json -o new_invoice.json
rdetoolkit new excelinvoice data/tasksupport/invoice.schema.json -o sample_excel_invoice.xlsx -m file
```

:::warning[new config creates a v1 configuration file]
The `rdeconfig.yaml` that `new config` creates is in v1 format, with `system:` and `traceback:`. Put it in `data/tasksupport/`. If you put it in the project root, it is read as v2 format, and because it contains `traceback:`, the run stops with configuration error 1002. For configuration file formats and locations, see [Configuration file](/rdetoolkit/en/user-guide/config).
:::

To see the processing skeletons that `new processing` can use, run `rdetoolkit skeletons list`. rdetoolkit itself ships no processing skeletons, so the list is empty unless your project or a plugin provides one. For usage, see [Using and writing processing skeletons](/rdetoolkit/en/usage/processing-templates). Each option is in [new in the CLI reference](/rdetoolkit/en/reference/cli#new).

## Run a structuring process

### Run a flow with run

`run` runs a structuring process with the Runner. Run it in a directory that contains `data/`, such as `container/`. The Runner reads `data/inputdata`, `data/invoice`, and `data/tasksupport`, looks for a configuration file, and processes every tile.

Specify the flow to run with the `REF` argument, in the form `package.module:function`. Besides a function decorated with `@flow`, you can also specify a subclass of `ProcessingTemplate`.

```bash
rdetoolkit run modules.flows:pipeline
```

The run writes the RunReport (the result of the whole run) as JSON to standard output and saves the same content to `data/logs/run_report_<run_id>.json`. When the run fails, it also writes `data/job.failed`. The exit code is 0 when every tile succeeds, 1 on failure, 2 when only some tiles fail, and 3 when `REF` is invalid and the flow cannot be loaded.

To change the configuration for one run, pass an override YAML with `--config`. It is applied key by key on top of the configuration file that was found.

```bash
rdetoolkit run modules.flows:pipeline --config overrides.yaml
```

For how to read the result, see [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports). For how failures are handled, see [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling).

### Check before you run

With `--validate-only`, the command only loads the configuration, resolves the mode, and validates the invoice; it does not call the flow. On success, it prints `Validation succeeded` and exits with code 0. It writes no artifacts and no `job.failed`, but it does write a RunReport and an event log to `data/logs/`. If the flow has `prepare=`, note that that function does run.

```bash
rdetoolkit run modules.flows:pipeline --validate-only
```

If you also add `--explain`, the command explains how the current input would be processed instead of validating it. The output shows the selected mode and why, the input files for each tile, and previews of magic variables and graph inputs. In this case, the command does not import your modules, calls neither `prepare=` nor the flow, and writes no files. `--explain` requires `--validate-only`, and `--format json` requires `--explain`.

```bash
rdetoolkit run modules.flows:pipeline --validate-only --explain
```

```text
Mode: invoice
Reasons: default_invoice
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 1 (filesystem)
  0: sample.csv
Magic preview: no_templates (no_eligible_templates)
...
Warning: User preparation and flow are not invoked; this plan describes only the current input snapshot.
```

For `doctor`, which runs all the pre-run checks at once, see [Check the project](#check-the-project).

### Run a v1 callback

To run a v1-style function `def dataset(srcpaths, resource_paths)`, add `--legacy` and specify it as `module-or-file::function`. This is the function you passed to `workflows.run(custom_dataset_function=...)`.

```bash
rdetoolkit run --legacy main.py::dataset
```

In v2.0.x, the `::` form runs as a v1 callback even without `--legacy`, but `--legacy` becomes required in v2.1. `--config` and `--validate-only` work only with v2 flows. For the differences between the v1 and v2 entry points, see [Registration modes](/rdetoolkit/en/concepts/registration-modes) and [Cases where results differ from v1](/rdetoolkit/en/migration/differences).

Each option is in [run in the CLI reference](/rdetoolkit/en/reference/cli#run).

## Inspect run results

### Read the run report with report

`report` reads the `data/logs/run_report_<run_id>.json` that `run` wrote. Use one of four subcommands depending on what you want to know.

| Command | What it tells you |
| --- | --- |
| `rdetoolkit report show` | A summary of the status, tile count, failed node calls, and error message |
| `rdetoolkit report trace` | The order in which nodes were called (Call Sequence). `--format` selects `json`, `mermaid`, or `html` |
| `rdetoolkit report diagnose` | The failed tiles, nodes, error codes, and remediations. `--json` gives a machine-readable format |
| `rdetoolkit report explain` | The phase that failed, the exception type, the source file and line, and the remediation |

```bash
rdetoolkit report show data/logs/run_report_<run_id>.json
rdetoolkit report trace data/logs/run_report_<run_id>.json --format html > trace.html
rdetoolkit report explain data/logs/run_report_<run_id>.json
```

`report diagnose` and `report explain` exit with code 0 when they can read the report, even if the run failed. To detect failures in CI, use `report diagnose --fail-on-error`, which exits with code 1 when the report records a failure. For output examples, see [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports) and [Finding the cause with the diagnostic commands](/rdetoolkit/en/usage/diagnostics).

### Look up registered nodes and flows

The following commands list or show what is registered in the Python process. Import your project's modules first with `--module <module name>` (you can repeat it). `--json` prints JSON.

| Command | What it shows |
| --- | --- |
| `rdetoolkit nodes list` | The registered node ids (including built-in nodes). `--plugin` shows only plugin nodes |
| `rdetoolkit nodes show` | The argument and return types, tags, version, and definition location of one node |
| `rdetoolkit nodes lint` | Mistakes in node and flow declarations (duplicate ids, unstable ids, missing type annotations, and so on) |
| `rdetoolkit flows list` / `rdetoolkit flows show` | The list and details of registered flows |
| `rdetoolkit skeletons list` / `rdetoolkit skeletons show` | The list of processing skeletons and their slots |
| `rdetoolkit formats list` | The file formats that installed plugins declare |

```bash
rdetoolkit nodes show modules.flows.count_rows --module modules.flows
```

```text
id: modules.flows.count_rows
name: count_rows
input_schema: {'path': {'type_name': 'pathlib.Path', 'has_default': False, 'default_repr': None}}
output_schema: ('int',)
tags: ()
version: 0.0.0
idempotent: False
source_location: modules.flows:count_rows
```

`nodes lint` prints `0 violations` and exits with code 0 when it finds no problem, and exits with code 3 when it reports something. Add it to CI to find declaration mistakes before a run. For how to use built-in nodes, see [Built-in nodes](/rdetoolkit/en/usage/builtin-nodes). Each option is in [nodes in the CLI reference](/rdetoolkit/en/reference/cli#nodes).

## Check the project

### Validate invoices and schemas with validate

`validate` validates the invoice, the invoice schema, the metadata definition, and the metadata. It has five subcommands: `invoice-schema`, `metadata-def`, `invoice`, `metadata`, and `all`. Run `validate all` in the root of a project created by `init` (the directory that contains `container/`, `template/`, and `input/`); it validates the files in their standard locations at once.

```bash
rdetoolkit validate all --strict --require-files
rdetoolkit validate invoice data/invoice/invoice.json --schema data/tasksupport/invoice.schema.json
```

By default, `validate all` exits with code 0 even when there is no file to validate. `--require-files` treats that case as a failure (exit code 1), so CI cannot pass without validating anything. `--strict` treats warnings as failures too. In CI, use both. For details, see [Validation](/rdetoolkit/en/usage/validation).

### Check whether the project can run with doctor

`doctor` checks the input files, configuration, mode, invoice, and metadata definition together before a run. Run it in a directory that contains `data/`, such as `container/`. It calls neither the flow nor `prepare=`, and writes nothing to the project.

```bash
rdetoolkit doctor
```

```text
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
```

With `--ref modules.flows:pipeline`, it imports the flow and also checks that the Runner can inject every argument. `--module` adds the findings of `nodes lint`. `--strict` treats warnings (such as an empty `inputdata/`) as failures too. For when to use which and how to read the output, see [Finding the cause with the diagnostic commands](/rdetoolkit/en/usage/diagnostics).

### Run tests with test

`rdetoolkit test` is a thin wrapper that runs `python -m pytest` with the same Python. It passes every argument to pytest as is, and the exit code is pytest's. In CI, you can use `pytest` directly. pytest is not installed with rdetoolkit, so install it with `pip install "rdetoolkit[testing]"`.

```bash
rdetoolkit test tests/ -x
```

For how to write tests, see [Testing structuring processes](/rdetoolkit/en/usage/testing).

## Package for submission and reproduce runs

### Create the submission zip with package

`package` bundles the directory given by `-s` (usually `container/`) into a zip and writes an inspection report to a `.md` file with the same name. The inspection report shows whether `Dockerfile` and `requirements.txt` exist, code that communicates externally, and code that needs security attention. Files and directories whose names start with `.` (such as `.git`, `.env`, and `.venv`), `venv`, and `site-packages` are left out of the zip. To leave out anything else, use `-e`. Each value is a regular expression, and a path is left out when the value matches anywhere in its path relative to the source directory.

```bash
rdetoolkit package -s container -o rde_submission.zip
```

:::warning[Giving `-e` replaces the default exclusions]
If you give any `-e`, the default exclusions (names that start with `.`, `venv`, and `site-packages`) are not used, and only the values you give exclude files. For example, with only `-e '^tests'`, `.env` and `.git` go into the zip as well. To keep hidden files out too, also give `-e '(^|[\\/])\.'`. Check the contents of the zip with `unzip -l` or a similar tool.
:::

If you omit `-o`, the command creates `<YYYYMMDD>_<id>_rde_artifact.zip` next to the source directory. An existing zip is replaced. Each option is in [package in the CLI reference](/rdetoolkit/en/reference/cli#package).

### Export and reproduce a run with repro

`repro` exports a finished run to a zip so that you can run it again elsewhere with the same input and configuration.

| Command | Role |
| --- | --- |
| `rdetoolkit repro export` | Bundles the RunReport, the input (`data/inputdata`, `data/invoice`, `data/tasksupport`), and the configuration actually used into a zip. `--manifest-only` creates a zip without data |
| `rdetoolkit repro import` | Extracts the zip into a new (or empty) directory |
| `rdetoolkit repro inspect` | Shows the result of checking the zip content and the recorded environment, without extracting it |
| `rdetoolkit repro to-pytest` | Creates a pytest regression test that reproduces the run from the zip |

```bash
rdetoolkit repro export data/logs/run_report_<run_id>.json -o repro.zip
rdetoolkit repro import repro.zip restored
```

A full zip contains the measurement data and invoice as they are. Check its content before you share it. For the procedure and cautions, see [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports#reproduce-a-run-with-repro).

## Plot a CSV file

`plot` creates graph images from a CSV file. `--csv-format auto` detects the file format automatically, and `--detect` only prints the detection result and exits.

```bash
rdetoolkit plot data/inputdata/sample.csv -o plots --title 'sample'
rdetoolkit plot data/inputdata/sample.csv --csv-format auto --detect
```

For the options, see [Plotting CSV files](/rdetoolkit/en/usage/structured_process/csv2graph) and [plot in the CLI reference](/rdetoolkit/en/reference/cli#plot).

## Migrate v1 code

`migrate check` prints each place that needs rewriting for v2, one per line, in the form `path:line: description`. It does not change any file. Besides Python code, it also finds old command names left in shell scripts, CI definitions, and `Dockerfile`.

```bash
rdetoolkit migrate check container
```

```text
container/main_v1.py:8: custom_dataset_function keyword
```

Rewrite the reported lines by hand. For how to read the findings, and how to rename the v1 `templates/` to `template/`, see [Find what to migrate with migrate check](/rdetoolkit/en/migration/migrate-command).

## Check the version and set up completion

```bash
rdetoolkit version
```

Running `rdetoolkit --install-completion` sets up completion of command names and options for your shell (Bash, Zsh, Fish, or PowerShell). It takes effect after you restart the shell. For details, see the [CLI reference](/rdetoolkit/en/reference/cli).

## Next steps

- [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports)
- [Finding the cause with the diagnostic commands](/rdetoolkit/en/usage/diagnostics)
- [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling)
- [CLI reference](/rdetoolkit/en/reference/cli)
