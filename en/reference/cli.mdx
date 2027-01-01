---
title: CLI reference
slug: reference/cli
search:
  keywords: ["command", "rdetoolkit run", "exit code"]
---

This page lists the arguments, options, defaults, and exit codes of every `rdetoolkit` command. It is based on the source in `src/rdetoolkit/cli/` and the `--help` output of each command. For usage that follows the workflow, see [Command line interface](/rdetoolkit/en/usage/cli).

Commands take the form `rdetoolkit <noun> <verb>` (for example, `rdetoolkit new config` and `rdetoolkit report show`). A typical project uses `init`, `new config`, `validate all`, `run`, and `package`, in that order. `rdetoolkit` and `python -m rdetoolkit` work the same way. Both can import modules from the current directory (`main.py` and `modules/`).

The `--help` output of each command shows its inputs, outputs and side effects, examples, and exit codes. To check the exact behavior of your installed version, use `--help`.

## Command overview

`rdetoolkit --help` groups the commands into panels by stage of work.

| Panel | Commands | Purpose |
| --- | --- | --- |
| Scaffold | [`init`](#init) | Create a project skeleton |
| Generate | [`new`](#new) (`config`, `invoice`, `excelinvoice`, `processing`), [`plot`](#plot) | Create the configuration, invoice, processing code, and graphs |
| Validate | [`validate`](#validate), [`doctor`](#doctor) | Validate schemas and data files, and check whether the project can run |
| Run | [`run`](#run), [`test`](#test) | Run a structuring process. Run the project's pytest tests |
| Inspect | [`report`](#report), [`nodes`](#nodes), [`flows`](#flows), [`skeletons`](#skeletons), [`formats`](#formats) | Read run reports. Look up registered nodes, flows, processing skeletons, and file formats |
| Package | [`package`](#package), [`repro`](#repro) | Create the zip to submit. Export a run and reproduce it |
| Migrate | [`migrate`](#migrate) | Find v1 code and CLI calls and convert them for v2 |
| Info | [`version`](#version) | Show the version |
| Deprecated | [Deprecated aliases](#deprecated-aliases-removed-in-v21) | v1 command names. They print a warning, then do the same work as the new command |

## Exit codes

Every command uses exit codes with the following meanings. Each section gives the details for its command.

| Code | Meaning |
| --- | --- |
| 0 | Success |
| 1 | The command or the run failed |
| 2 | For `run`, partial failure (`partial`; only some tiles failed). For other commands, a command-line error (an unknown option, a missing required argument, and so on). For `validate`, a usage error |
| 3 | Invalid input to a v2 command (a reference in the wrong form, a file that cannot be read, a lint violation, and so on) |

The exit code of `run` is separate from the error code written to `data/job.failed`. For example, when a flow raises `ValueError`, the exit code is 1 and `job.failed` contains `ErrorCode=3001`. For the meaning of error codes, see [Error catalog](/rdetoolkit/en/reference/error-catalog).

:::warning[`run` also returns 2 for command-line errors]
Errors found while parsing arguments, such as an unknown option passed to `run`, also give exit code 2, as Click defines. This is the same value as a partial failure, so the exit code alone cannot tell them apart. When you check the result of `run`, also check `status` in the RunReport JSON on standard output.
:::

For a usage error, every command writes what is wrong, and a fix that starts with `Remediation:`, to standard error.

## Shell completion

Two root options go before the subcommand. Both are provided by typer and support Bash, Zsh, Fish, and PowerShell.

| Option | Description |
| --- | --- |
| `--install-completion` | Sets up `rdetoolkit` completion for your shell. It takes effect after you restart the shell |
| `--show-completion` | Shows the completion script. Use it to add the script to your shell configuration file yourself |

For example, after you run `rdetoolkit --install-completion`, `rdetoolkit new <Tab>` offers `config`, `invoice`, `excelinvoice`, and `processing`. To stop completion, delete the added lines from your shell configuration file.

## init

Creates a structuring process project skeleton in the current directory.

```bash
rdetoolkit init
rdetoolkit init --template pyproject.toml
rdetoolkit init --entry-point my_main.py --modules my_modules/
```

It creates the following. It does not overwrite existing files: it prints `Skip: ... already exists.` and keeps them.

- `container/`: `main.py`, `requirements.txt`, `Dockerfile`, `modules/`, `data/inputdata/`, `data/invoice/invoice.json`, `data/tasksupport/invoice.schema.json`, `data/tasksupport/metadata-def.json`
- `input/`: `inputdata/`, `invoice/invoice.json`
- `template/tasksupport/`: `invoice.schema.json`, `metadata-def.json`

The `container/main.py` that `init` writes is in the v1 style (it calls `rdetoolkit.workflows.run()`). To write with `@flow`, rewrite this file, or generate processing code with [`new processing`](#new-processing).

| Option | Default | Description |
| --- | --- | --- |
| `--template PATH` | None | A `pyproject.toml` with `[tool.rdetoolkit.init]`, an `rdeconfig.yaml` / `rdeconfig.yml` with `init:`, or a directory that contains one. The command copies the template files listed in it |
| `--entry-point FILE` | None | A file to copy as `container/main.py` |
| `--modules PATH` | None | A file or directory to copy under `container/modules/` |
| `--tasksupport PATH` | None | A file or directory to copy to both `container/data/tasksupport/` and `template/tasksupport/` |
| `--inputdata DIRECTORY` | None | A directory to copy to `container/data/inputdata/` and `input/inputdata/` |
| `--other PATH` | None | A file or directory to copy additionally under `container/`. Can be given more than once |

Relative paths in the template configuration are resolved from the directory of the configuration file. The options from `--entry-point` to `--other` take precedence over the template configuration.

:::note[Path options are saved to pyproject.toml]
The values of `--entry-point`, `--modules`, `--tasksupport`, `--inputdata`, and `--other` are saved in `[tool.rdetoolkit.init]` of `pyproject.toml` in the current directory (or an existing `rdeconfig.yaml` / `rdeconfig.yml` if it does not exist, or a new `pyproject.toml` if none of them exist). The flow entry point reads `[tool.rdetoolkit]` in `pyproject.toml` at the project root as a v2 configuration and rejects the unknown key `init` with 1002 `ConfigLoadFailed`. To run `rdetoolkit run` in that directory, delete `[tool.rdetoolkit.init]`.
:::

Exit codes: 0 success, 1 a file cannot be created or the template configuration is invalid, 2 command-line error.

## new

Generates project files one kind at a time. It has four subcommands: `config`, `invoice`, `excelinvoice`, and `processing`.

Exit codes: 0 success, 1 failed or aborted (the reason is shown), 2 command-line error, 3 invalid input (`new processing` only).

### new config

Generates `rdeconfig.yaml` from a preset.

```bash
rdetoolkit new config
rdetoolkit new config --preset multitile -o container/data/tasksupport
rdetoolkit new config --preset interactive --lang ja --force
```

| Option | Default | Description |
| --- | --- | --- |
| `-o`, `--output DIRECTORY` | Current directory | The directory to write `rdeconfig.yaml` to. It is created if it does not exist |
| `--preset TEXT` | `minimal` | One of `minimal`, `full`, `multitile`, `rdeformat`, `smarttable`, and `interactive`. With `interactive`, you decide the content by answering questions |
| `--force` | Off | Replaces an existing `rdeconfig.yaml` without asking. Without it, the command asks for confirmation when the file exists |
| `--lang TEXT` | `en` | The language of the questions (`en` or `ja`). Used with `--preset interactive` |

The output is a v1-format configuration (sections such as `system:` and `traceback:`). Place it in `container/data/tasksupport/`. An `rdeconfig.yaml` at the project root is read as the v2 format, so v1-only keys such as `traceback:` cause 1002. For the differences between the formats, see [Configuration file specification](/rdetoolkit/en/reference/config).

Exit codes: 0 success, 1 writing failed or you declined to overwrite, 2 command-line error.

### new invoice

Generates the invoice file `invoice.json` from `invoice.schema.json`.

```bash
rdetoolkit new invoice data/tasksupport/invoice.schema.json
rdetoolkit new invoice invoice.schema.json -o data/invoice/invoice.json
rdetoolkit new invoice invoice.schema.json --required-only --format compact
```

| Argument / option | Default | Description |
| --- | --- | --- |
| `SCHEMA` | Required | The path of `invoice.schema.json`. It must be valid JSON |
| `-o`, `--output FILE` | `./invoice.json` | The output path. Parent directories are created and an existing file is overwritten |
| `--fill-defaults` / `--no-fill-defaults` | `--fill-defaults` | Whether to fill in default values |
| `--required-only` | Off | Outputs only the required fields |
| `--format TEXT` | `pretty` | `pretty` (4-space indent) or `compact` (one line) |

Default values are taken, in order, from the schema's `default`, the first item of `examples`, and the per-type value (`""` for strings, `0.0` for numbers, `0` for integers, `false` for booleans).

Exit codes: 0 success, 1 the schema cannot be read or the invoice cannot be written, 2 command-line error.

### new excelinvoice

Generates an ExcelInvoice workbook (`*_excel_invoice.xlsx`) from `invoice.schema.json`.

```bash
rdetoolkit new excelinvoice data/tasksupport/invoice.schema.json
rdetoolkit new excelinvoice schema.json -o b_excel_invoice.xlsx -m folder
```

| Argument / option | Default | Description |
| --- | --- | --- |
| `SCHEMA` | Required | The path of `invoice.schema.json` |
| `-o`, `--output FILE` | `./template_excel_invoice.xlsx` | The output path. The name must end with `_excel_invoice.xlsx`. An existing file is overwritten |
| `-m`, `--mode TEXT` | `file` | The registration unit. `file` puts one file on each row, and `folder` puts one folder on each row |

Exit codes: 0 success, 1 the schema is invalid, the file name is wrong, or writing failed, 2 command-line error.

### new processing

Generates `processing.py`, `main.py`, and a sample test `tests/test_processing.py` from a registered processing skeleton (a subclass of `ProcessingTemplate`). For the idea behind processing skeletons, see [Processing skeletons and incremental authoring](/rdetoolkit/en/concepts/templates).

```bash
rdetoolkit new processing XrdTemplate --module modules.skeletons
rdetoolkit new processing XrdTemplate -o container --force
```

| Argument / option | Default | Description |
| --- | --- | --- |
| `SKELETON` | Required | A skeleton ID that [`skeletons list`](#skeletons-list) shows, or a class name that identifies one skeleton |
| `--module TEXT` | None | A module that declares skeletons, imported before the search. Can be given more than once. Without it, the command searches `*.py` in the current directory, its `modules/` package, and installed plugins |
| `-o`, `--output DIRECTORY` | Current directory | The directory to write the generated files to |
| `--force` | Off | Overwrites the files to generate if they already exist. Without it, the command stops with exit code 3 if any of them exists |

rdetoolkit itself has no registered skeletons. Install a package that provides skeletons, or name a module that declares your own with `--module`.

Exit codes: 0 success, 2 command-line error, 3 the skeleton is not found, a module cannot be imported, or an output file already exists.

## plot

Draws graphs (PNG, and interactive HTML if you ask for it) from a CSV file. It is the successor of v1 `csv2graph`, and its options are the same as those of the Python `csv2graph()`. For the Python API that does the drawing, see [Drawing graphs with the Graph Engine](/rdetoolkit/en/usage/structured_process/graph_engine). For how to use the options, see [Turning CSV into graphs](/rdetoolkit/en/usage/structured_process/csv2graph).

```bash
rdetoolkit plot data/structured/sample.csv
rdetoolkit plot sample.csv -o data/other_image --title 'XRD pattern'
rdetoolkit plot sample.csv --x-col 0 --y-cols 1 --y-cols 2 --logy --html
```

By default, it writes one PNG with all series overlaid and one PNG per series to the `-o` directory (by default, the directory of the CSV). Files with the same name are overwritten.

| Argument / option | Default | Description |
| --- | --- | --- |
| `CSV_PATH` | Required | The path of the CSV file |
| `-o`, `--output-dir PATH` | Same directory as the CSV | The output directory for graphs |
| `--main-image-dir PATH` | None | Writes only the graph with all series overlaid to a separate directory |
| `--html-output-dir PATH` | Same directory as the CSV | The output directory for HTML |
| `--csv-format TEXT` | `standard` | The CSV format: `standard` (with a header row), `transpose` (series along rows), `noheader`, `meta_block` (leading `#` metadata lines), the ID of an installed reader, or `auto` (detected from the content) |
| `--detect` | Off | Shows how `--csv-format auto` reads the file (the chosen reader, the reasons, the column names, and the row count), then ends with exit code 0 without drawing |
| `--logy`, `--logx` | Off | Uses a logarithmic Y axis or X axis |
| `--html` | Off | Also outputs interactive HTML |
| `--mode TEXT` | `overlay` | `overlay` (overlaid) or `individual` (only one PNG per series). dual-axis is not supported |
| `--x-col TEXT` | First column | The X-axis column (a 0-based index or a header name). Can be given more than once |
| `--y-cols TEXT` | None | The Y-axis columns (index or header name). Can be given more than once |
| `--direction-cols TEXT` | None | Columns that indicate direction. Can be given more than once |
| `--direction-filter TEXT` | None | Direction values to plot. Can be given more than once |
| `--direction-colors TEXT` | None | A color per direction (`direction=color`). Can be given more than once |
| `--title TEXT` | None | The graph title |
| `--legend-info TEXT` | None | Information to add to the legend |
| `--legend-loc TEXT` | None | The legend position |
| `--xlim FLOAT FLOAT`, `--ylim FLOAT FLOAT` | None | The axis range (min max) |
| `--xmin`, `--xmax`, `--ymin`, `--ymax` | None | Sets only one end of an axis range. The other end stays automatic |
| `--grid` | Off | Shows a grid |
| `--invert-x`, `--invert-y` | Off | Inverts the axis |
| `--no-individual` / `--individual` | Auto | Whether to create one PNG per series. If not given, none are created for an overlay with a single series |
| `--max-legend-items INTEGER` | None | The maximum number of items in the legend |
| `--legend-policy TEXT` | `legacy` | The legend placement policy: `legacy`, `auto`, `inside`, `outside_right`, `outside_bottom`, or `hide` |
| `--legend-outside-threshold INTEGER` | `8` | With `auto`, the number of items at which the legend moves outside the graph |
| `--legend-bottom-threshold INTEGER` | `21` | With `auto`, the number of items at which the legend moves below the graph. 0 or less disables it |
| `--legend-ncol INTEGER` | None | The number of legend columns for `outside_bottom` |
| `--x-tick-format TEXT`, `--y-tick-format TEXT` | `auto` | The tick label format: `auto`, `plain`, `sci`, or `eng` |

`--csv-format auto` reads only the start of the file (at most 64 KiB and 50 lines) to detect the format, the encoding, and the delimiter. For a file it cannot classify, it does not guess: it fails with an error that lists the candidates and the reasons.

A request that cannot be accepted fails before any file is written. Examples are an invalid `--mode`, `--mode individual` together with `--no-individual`, `--xlim` together with `--xmin` on the same axis, a range with a non-finite value or equal limits, and a range of 0 or less on a logarithmic axis.

Exit codes: 0 success, 1 the CSV cannot be read or cannot be drawn, 2 command-line error (including an invalid axis range).

## validate

Validates RDE schemas and data files. It has five subcommands: `invoice-schema`, `metadata-def`, `invoice`, `metadata`, and `all`. Run `validate all` at the project root to validate the files in the standard locations at once.

```bash
rdetoolkit validate all
rdetoolkit validate all --format json --strict
rdetoolkit validate invoice-schema data/tasksupport/invoice.schema.json
```

Every subcommand has the following options. None of them writes files.

| Option | Default | Description |
| --- | --- | --- |
| `-f`, `--format [text\|json]` | `text` | The output format. `json` is machine-readable |
| `--strict` / `--no-strict` | `--no-strict` | Treats warnings as failures too |
| `-q`, `--quiet` | Off | Shows only errors (only with `text`) |

Exit codes: 0 success, 1 validation failed (a file violates its schema; with `--strict`, warnings too), 2 usage error (a file is missing, an argument is invalid, or validation cannot run).

For what is validated and how to use it in CI, see [Validation](/rdetoolkit/en/usage/validation).

### validate invoice-schema

Validates the structure and field definitions of `invoice.schema.json`.

```bash
rdetoolkit validate invoice-schema invoice.schema.json --format json
```

| Argument | Description |
| --- | --- |
| `SCHEMA_PATH` | The path of `invoice.schema.json` (required) |

### validate metadata-def

Validates the structure of the metadata definition file `metadata-def.json`.

```bash
rdetoolkit validate metadata-def data/tasksupport/metadata-def.json
```

| Argument | Description |
| --- | --- |
| `METADATA_DEF_PATH` | The path of `metadata-def.json` (required) |

### validate invoice

Validates `invoice.json` against `invoice.schema.json`.

```bash
rdetoolkit validate invoice invoice.json -s invoice.schema.json -f json
```

| Argument / option | Description |
| --- | --- |
| `INVOICE_PATH` | The path of `invoice.json` (required) |
| `-s`, `--schema FILE` | The `invoice.schema.json` to validate against (required) |

### validate metadata

Validates `metadata.json` against the metadata definition.

```bash
rdetoolkit validate metadata metadata.json -s metadata-def.json -f json
```

| Argument / option | Description |
| --- | --- |
| `METADATA_PATH` | The path of `metadata.json` (required) |
| `-s`, `--schema FILE` | The `metadata-def.json` to validate against (required) |

### validate all

Looks for the following files in the standard layout that [`init`](#init) creates, and validates every file it finds.

```bash
rdetoolkit validate all path/to/project --format json
rdetoolkit validate all --strict --require-files
```

- `container/data/tasksupport/invoice.schema.json`, `container/data/tasksupport/metadata-def.json`
- `template/tasksupport/invoice.schema.json`, `template/tasksupport/metadata-def.json`
- `input/invoice/invoice.json` (against the schema)
- `input/metadata/metadata.json` (against the definition, if it exists)

| Argument / option | Default | Description |
| --- | --- | --- |
| `PROJECT_DIR` | Current directory | The root of a project created with `init` |
| `--require-files` | Off | When no file to validate is found, fails and shows the directories it searched (exit code 1, error type `no_target_files`) |

Without `--require-files`, the exit code is 0 even when no file is found. So that CI does not pass without validating anything, give `--strict --require-files` in CI.

In a v1 project without `template/tasksupport/`, the command reads the old `templates/tasksupport/` and prints a warning. This warning causes a failure only with `--strict`.

## doctor

Checks whether the project can run, without running the flow. It inspects the input files, the configuration, the registration mode, and the invoice and metadata definitions, and runs a pre-run validation equivalent to `--validate-only` on a temporary copy of the inputs, the same way the Runner does.

```bash
rdetoolkit doctor
rdetoolkit doctor --format json --ref modules.processing:pipeline
rdetoolkit doctor --strict --module modules.processing
```

doctor calls neither the flow nor a `prepare=` function, writes nothing to the project, and does not connect to the network. Because it does not run the flow, passing doctor does not guarantee that processing succeeds. The second line of the text output says so, and the JSON contains `"flow_executed": false`.

| Argument / option | Default | Description |
| --- | --- | --- |
| `PROJECT_DIR` | Current directory | The project root or its `data/` directory. The location of `data/` is decided by the same rules as `rdetoolkit run` |
| `--ref REF` | None | Also checks the flow `pkg.mod:callable`: whether it can be imported and whether the Runner can inject every argument. It does not call the flow |
| `--module NAME` | None | Imports a project module and adds the findings of [`nodes lint`](#nodes-lint). Can be given more than once |
| `--strict` | Off | Treats warnings as failures too (exit code 1), for example the warning `NoInputFiles` when `inputdata/` has no files |
| `--format TEXT` | `text` | `text` or `json`. `json` outputs one object in the [common diagnostics format](/rdetoolkit/en/reference/diagnostics) |

The modules given with `--ref` and `--module` are imported, so their top-level code runs. When a required input (`inputdata/`, `invoice/invoice.json`, `tasksupport/invoice.schema.json`) is missing, the command fails even without `--strict`. Paths in the output are relative to `PROJECT_DIR`, and the output contains no input values, configuration values, or exception text.

Exit codes: 0 every check passed (warnings allowed without `--strict`), 1 a check failed, or a warning with `--strict`, 2 command-line error, 3 `PROJECT_DIR` is not a directory, or `--format` is neither `text` nor `json`.

## run

Runs a structuring process. When you run it at the project root, the Runner reads `data/inputdata`, `data/invoice`, and `data/tasksupport`, looks for `rdeconfig.yaml`, and processes every tile.

```bash
rdetoolkit run modules.processing:pipeline
rdetoolkit run modules.processing:pipeline --config overrides.yaml
rdetoolkit run modules.processing:pipeline --validate-only
rdetoolkit run modules.processing:pipeline --validate-only --explain --format json
rdetoolkit run --legacy main.py::dataset
```

| Argument / option | Default | Description |
| --- | --- | --- |
| `REF` | Required | A v2 flow in the form `pkg.mod:callable`. The target is an `@flow` function or a `ProcessingTemplate` subclass. With `--legacy`, a v1 dataset function in the form `module_or_file::attr` |
| `--legacy` | Off | Runs a v1 dataset function (`def f(srcpaths, resource_paths)`, the function you passed to `workflows.run(custom_dataset_function=...)`) |
| `--config PATH` | None | An override YAML merged recursively into the discovered `rdeconfig.yaml`. The top level must be a mapping. Only for v2 flows |
| `--validate-only` | Off | Validates only the configuration, the mode, and the invoice, without calling the flow. Only for v2 flows. If the flow has `prepare=`, that function still runs |
| `--explain` | Off | Use with `--validate-only`. Explains how the current inputs would be registered, without running anything |
| `--format TEXT` | `text` | The output format of `--explain`: `text` or `json`. Use with `--explain` |

When you run a v2 flow, the command writes the RunReport as JSON to standard output and also saves it to `data/logs/run_report_<run_id>.json`. It writes the RDE outputs (`structured/`, `meta/`, `raw/`, images, `logs/`) under `data/`, and on failure it also writes `data/job.failed`. The `--legacy` form goes through the v1 entry point and outputs v1-format status JSON. The v1 Python API ends normally even on partial failure, but the CLI returns exit code 2 if that JSON has a failed tile.

On success, `--validate-only` prints `Validation succeeded` and returns 0. On failure, it writes `Validation failed: <reason>` to standard error and returns 1. It does not write the RDE outputs or `data/job.failed`, but it writes the RunReport and the event log to `data/logs/`.

`--validate-only --explain` shows the selected mode and the reason, the tile assignments and input files, the stages of the artifacts, where the configuration was loaded from, a preview of magic variables (`magic_preview`), a preview of graph inputs (`graph_preview`), and warnings. It does not import the flow module, calls neither `prepare=` nor the flow, and writes nothing. The `--format json` output sorts its keys, so the same inputs always give the same bytes. For the format, see [Diagnostics schema](/rdetoolkit/en/reference/diagnostics#registration-explanation-format). On failure, it outputs one `{"status": "failed", "error": ...}` and ends with exit code 1.

:::note[The `::` form and --legacy]
In v2.0.x, `module_or_file::attr` without `--legacy` also runs as a v1 dataset function (with no warning, so that the output stays the same). From v2.1, `--legacy` is required, so add it now.
:::

Exit codes: 0 every tile succeeded (or the `--validate-only` validation succeeded), 1 the run failed (or the validation failed), 2 some tiles failed, 3 `REF` is missing or in the wrong form, the flow or legacy target cannot be loaded, `--config` cannot be read, an option that `--legacy` does not accept (`--validate-only`, `--config`, `--explain`) was given, `--explain` was given without `--validate-only`, or `--format` was given without `--explain`.

## test

Runs the project's pytest tests. `rdetoolkit test ARGS` runs `python -m pytest ARGS` with the same interpreter and current directory, and returns pytest's exit code.

```bash
rdetoolkit test
rdetoolkit test tests/ -k xrd -x
rdetoolkit test -- --help
```

| Argument | Description |
| --- | --- |
| `PATH` | A test file or directory. If omitted, pytest searches from the current directory |
| `PYTEST_ARGS` | pytest options (`-k EXPR`, `-m MARK`, `-x`, `-v`, `--rde-update-snapshots`, and so on), passed to pytest as they are. To pass an option that rdetoolkit itself reads, put `--` first |

When a test that uses the `rde_runner` or `rde_run` fixture fails, the pytest output gets an `rdetoolkit: retained runs` section. For each retained run, it shows the location of the data root, the RunReport, the failure diagnostics file, and `job.failed`. For how to write tests, see [Testing structuring processes](/rdetoolkit/en/usage/testing).

This command is a thin wrapper for newcomers and is the same as running `pytest` directly. In CI, use `pytest` as it is. pytest is not installed with rdetoolkit, so install it with `pip install "rdetoolkit[testing]"`.

Exit codes (pytest's): 0 every test passed, 1 some tests failed, 2 pytest is not installed (the command shows how to install it) or the run was interrupted, 3 pytest internal error, 4 pytest rejected the command line, 5 no tests were collected.

## report

Reads a RunReport (`run_report_<run_id>.json`) that `rdetoolkit run` wrote to `data/logs/`. No subcommand writes files.

```bash
rdetoolkit report show data/logs/run_report_<id>.json
rdetoolkit report diagnose data/logs/run_report_<id>.json --json
```

| Argument | Description |
| --- | --- |
| `RUN_REPORT` | The path of `run_report_<run_id>.json` (required). `diagnose` and `explain` also read `diagnostics_<run_id>.json`, `iterations/`, and `events_<run_id>.jsonl` next to it, so keep them together in the same place |

For how to investigate a failed run, see [Debugging a failed run](/rdetoolkit/en/tutorials/debugging) and [Diagnostic commands](/rdetoolkit/en/usage/diagnostics).

Exit codes: 0 success, 1 `diagnose --fail-on-error` found a recorded failure, 2 command-line error, 3 the report does not exist or is not a RunReport.

### report show

Shows the run's `run_id`, `status`, the number of tiles, a `failed` line with the `call_id` for each failed node call, and the error message if one is set.

```bash
rdetoolkit report show container/data/logs/run_report_<id>.json
```

If the report's `schema_version` differs from the version this rdetoolkit writes, the command writes a warning to standard error.

### report trace

Draws the node calls recorded in a RunReport in the order they ran. The output is a record of the calls (Call Sequence: call ID, parent flow, status, and argument preview). It does not draw data dependencies.

```bash
rdetoolkit report trace data/logs/run_report_<id>.json
rdetoolkit report trace run_report_<id>.json --format html > trace.html
```

| Option | Default | Description |
| --- | --- | --- |
| `--format TEXT` | `json` | One of `json`, `mermaid` (a Mermaid `flowchart TB`; `--help` says sequence diagram, but the output is a flowchart), and `html` (a standalone HTML page) |

The result goes to standard output, so redirect it to save it. The `json` format has `title` (`"Call Sequence"`), `run_id`, and `iterations`, and outputs `call_id`, `node_id`, `seq`, `status`, and `duration_ms` for each call. A `--format` other than these three gives exit code 3.

### report diagnose

Shows each recorded failure as a tile number, node ID, call ID, catalog code, and remediation.

```bash
rdetoolkit report diagnose run_report_<id>.json --json --fail-on-error
```

| Option | Default | Description |
| --- | --- | --- |
| `--json` | Off | Outputs one JSON object in the [common diagnostics format](/rdetoolkit/en/reference/diagnostics) |
| `--fail-on-error` | Off | Ends with exit code 1 if the run has a recorded failure |

Failures are taken only from the records in the report. The `iterations/` directory and the event log next to it are used as evidence only when their run ID matches. When they do not match or are not found, the output says so. Exception messages, tracebacks, and argument previews are not shown. If the report can be diagnosed, the exit code is 0 even when the run failed. To detect failures in CI, add `--fail-on-error`.

### report explain

Shows why one run failed, as a phase, tile, node, exception, source location, and remediation.

```bash
rdetoolkit report explain data/logs/run_report_<id>.json
rdetoolkit report explain run_report_<id>.json --iteration 2 --full-traceback
```

| Option | Default | Description |
| --- | --- | --- |
| `--format TEXT` | `text` | `text` or `json`. `json` uses the [common diagnostics format](/rdetoolkit/en/reference/diagnostics) and does not copy run-time strings |
| `--iteration INTEGER` | None | Explains only the tile with this number (0 or greater) |
| `--full-traceback` | Off | Adds every frame (file, line, function) for each recorded exception |

The result is decided by the RunReport. If a [failure diagnostics file](/rdetoolkit/en/reference/diagnostics#failure-diagnostics-file) `diagnostics_<run_id>.json` with a matching run ID exists, the command adds the phase, the exception chain, and the source location. Without this file (an old run, or only the report was moved), it explains from the report alone and states that the diagnostics file is missing. A successful run gets no cause. The text output includes the recorded exception messages.

If the command can explain the run, the exit code is 0 even when the run failed. An unknown `--format` or an `--iteration` that is not in the report gives exit code 3.

## nodes

Inspects nodes registered with `@node`. A node is registered when the module that defines it is imported. To include your project's nodes, name the module with `--module`. The built-in nodes (`rdetoolkit.nodes`) are always registered, even without `--module`.

```bash
rdetoolkit nodes list --module modules.processing
rdetoolkit nodes show rdetoolkit.nodes.io.read_json
```

Exit codes: 0 success, 2 command-line error, 3 the node ID is not found, a module cannot be imported, or `nodes lint` found a violation.

### nodes list

Shows the registered node IDs, one per line.

```bash
rdetoolkit nodes list --module modules.processing --json
```

| Option | Default | Description |
| --- | --- | --- |
| `--json` | Off | Outputs the node specifications as a JSON array |
| `--plugin` | Off | Shows only the nodes registered by discovered plugins (with a `plugin` field) |
| `--module TEXT` | None | A module to import before listing. Can be given more than once |

### nodes show

Shows the ID, version, tags, and input and output schemas of one node.

```bash
rdetoolkit nodes show rdetoolkit.nodes.io.read_json --json
```

| Argument / option | Default | Description |
| --- | --- | --- |
| `ID` | Required | A node ID that `nodes list` shows |
| `--json` | Off | Outputs one JSON object |
| `--module TEXT` | None | A module to import before showing. Can be given more than once |

### nodes lint

Statically checks the registered nodes and flows and reports problems that would break a run or its reproducibility. If there are no violations, it prints `0 violations` and returns 0. If there are violations, it prints one per line and returns 3 (warnings included).

```bash
rdetoolkit nodes lint --module modules.processing
rdetoolkit nodes lint --module modules.processing --json
```

| Option | Default | Description |
| --- | --- | --- |
| `--module TEXT` | None | A module to import before checking. Can be given more than once |
| `--json` | Off | Outputs the [common diagnostics format](/rdetoolkit/en/reference/diagnostics). An import failure becomes a `ModuleImportFailed` finding, and output printed during import goes to standard error |

It checks the following.

- Duplicate node IDs (2001)
- Unstable node IDs created from local functions (2005)
- Node arguments without type annotations (`MissingTypeAnnotation`)
- The same reserved type annotated on more than one flow argument (2006)
- Errors in processing skeleton declarations (2101 to 2105)
- Processing skeleton slots that read `self` state (W1101)

Importing a module runs its top-level code. lint is not a sandbox. lint does not detect a missing annotation on a flow argument (2003). [`doctor --ref`](#doctor) or the run detects it.

## flows

Inspects flows registered with `@flow`.

```bash
rdetoolkit flows list --module modules.processing
rdetoolkit flows show pkg.flows.pipeline --module pkg.flows
```

Exit codes: 0 success, 2 command-line error, 3 the flow ID is not found or a module cannot be imported.

### flows list

Shows the registered flow IDs, one per line.

```bash
rdetoolkit flows list --module modules.processing --json
```

| Option | Default | Description |
| --- | --- | --- |
| `--json` | Off | Outputs the flow specifications as a JSON array |
| `--module TEXT` | None | A module to import before listing. Can be given more than once |

### flows show

Shows the ID, version, and signature of one flow.

```bash
rdetoolkit flows show pkg.flows.pipeline --module pkg.flows --json
```

| Argument / option | Default | Description |
| --- | --- | --- |
| `NAME` | Required | A flow ID that `flows list` shows |
| `--json` | Off | Outputs one JSON object |
| `--module TEXT` | None | A module to import before showing. Can be given more than once |

## skeletons

Inspects registered processing skeletons (subclasses of `ProcessingTemplate`). A processing skeleton declares the slots that a structuring process implements, and [`new processing`](#new-processing) generates code from it.

Without `--module`, the command searches `*.py` in the current directory, its `modules/` package, and installed plugins for processing skeletons. rdetoolkit itself has none registered, so without a package that provides them or a file that declares them, it shows nothing.

```bash
rdetoolkit skeletons list
rdetoolkit skeletons show XrdTemplate --module modules.skeletons
```

Exit codes: 0 success, 2 command-line error, 3 the processing skeleton is not found or a module cannot be imported.

### skeletons list

Shows the IDs of the registered processing skeletons, one per line.

```bash
rdetoolkit skeletons list --module modules.skeletons --json
```

| Option | Default | Description |
| --- | --- | --- |
| `--json` | Off | Outputs the processing skeleton specifications as a JSON array |
| `--module TEXT` | None | A module that declares processing skeletons, imported before listing. Can be given more than once |

### skeletons show

Shows the ID, slots, and slot signatures of one processing skeleton.

```bash
rdetoolkit skeletons show modules.skeletons.XrdTemplate --json
```

| Argument / option | Default | Description |
| --- | --- | --- |
| `NAME` | Required | An ID that `skeletons list` shows, or a class name that identifies one skeleton |
| `--json` | Off | Outputs one JSON object |
| `--module TEXT` | None | A module to import before showing. Can be given more than once |

## formats

Inspects the file format handlers that installed plugins declare.

Exit codes: 0 success, 2 command-line error.

### formats list

Lists the handlers declared through the `rdetoolkit.plugins` entry point. The text output shows one handler per line, in the form `name (extensions) -> target [plugin name]`. If no plugin declares a handler, it shows nothing.

```bash
rdetoolkit formats list --json
```

| Option | Default | Description |
| --- | --- | --- |
| `--json` | Off | Outputs a JSON array |

## package

Creates the zip to submit to RDE from a source directory. It also creates a report that checks for a Dockerfile and requirements.txt, external communication, and security concerns in the code. It is the successor of v1 `artifact`.

```bash
rdetoolkit package -s container
rdetoolkit package -s container -o rde_submission.zip -e '^tests' -e '(^|[\\/])\.'
```

| Option | Default | Description |
| --- | --- | --- |
| `-s`, `--source-dir DIRECTORY` | Required | The directory to archive. Usually `container/` |
| `-o`, `--output PATH` | `<YYYYMMDD>_<id>_rde_artifact.zip` next to the source directory | The output zip. The name must end with `.zip`, and an existing file is replaced |
| `-e`, `--exclude TEXT` | Names that start with `.`, `venv`, `site-packages` | A regular expression for paths to exclude. A path is excluded if the expression matches anywhere in its path relative to the source directory. Can be given more than once. If you give any, the default exclusions are not used |

The report is written next to the zip, with the same name and the extension `.md`.

:::warning[Giving `-e` replaces the default exclusions]
If you give any `-e`, the default exclusions (names that start with `.`, `venv`, and `site-packages`) are not used, and only the values you give exclude files. For example, with only `-e '^tests'`, `.env` and `.git` go into the zip as well. To keep hidden files out too, also give `-e '(^|[\\/])\.'`. Check the contents of the zip with `unzip -l` or a similar tool.
:::

A link that points outside the source directory is skipped with a warning. When the output is inside the source directory, the zip and the report themselves are not added to the zip.

Exit codes: 0 success, 1 the output name does not end with `.zip`, or creating the zip or the report failed, 2 command-line error.

## repro

Exports the inputs and the configuration actually used by a finished run to a zip, so that you can import it in another place and run it again. For the steps, see [Checking and reproducing run results](/rdetoolkit/en/usage/run-reports).

```bash
rdetoolkit repro export data/logs/run_report_<id>.json -o repro.zip
rdetoolkit repro inspect repro.zip
rdetoolkit repro import repro.zip ./replay
```

There are two kinds of archives.

- Full archive (default): contains all input files, the invoice, the RunReport, and the configuration. It can contain unpublished research data or credentials, so keep it on your machine until you have checked its contents. Do not attach it to an external agent or an issue without checking.
- Metadata-only archive (`--manifest-only`): contains only the file sizes and SHA-256 digests and the result of `report diagnose`. It does not contain file names or contents, and `repro import` cannot import it. Someone who has the same files can identify them from the digests, so it is not anonymization.

Exit codes: 0 success, 2 command-line error, 3 a report or archive cannot be read, an input is missing or unsafe, a checksum does not match, the configuration does not reproduce `config_digest`, and so on (see each section).

### repro export

Bundles the RunReport, the run's input directories, and the `rdeconfig.yaml` actually used into one zip.

```bash
rdetoolkit repro export data/logs/run_report_<id>.json -o r.zip --config overrides.yaml
rdetoolkit repro export run_report_<id>.json -o m.zip --manifest-only
```

| Argument / option | Default | Description |
| --- | --- | --- |
| `RUN_REPORT` | Required | `data/logs/run_report_<run_id>.json`. The neighboring `data/inputdata`, `data/invoice`, and `data/tasksupport` must still exist and must not contain symbolic links or special files |
| `-o`, `--output PATH` | Required | The output zip. Parent directories are created. An existing file is not replaced |
| `--config PATH` | None | The override YAML used in the run (the same one as for `run --config`). Required if the run used overrides. The configuration is archived only when it reproduces the report's `config_digest` |
| `--manifest-only` | Off | Writes metadata only (`archive_kind` is `"manifest-only"`). `--config` is not needed |

A full zip contains `data/{inputdata,invoice,tasksupport}`, `data/logs/<report>`, `rdeconfig.yaml`, and `repro_manifest.json` (`schema_version` `"3"`, listing the size and SHA-256 of every member). Both kinds record the environment at export time (provenance: the rdetoolkit, Python, and platform versions, the git commit and whether there were changes, and the digests of the matching lock files). Source code is not archived. Before writing a full zip, the command writes its contents (the number of files and bytes per directory) and a sensitivity warning to standard error.

`config_digest` is the SHA-256 of the configuration actually used, as JSON with sorted keys, not of the YAML file.

Exit code 3 means the report cannot be read, an input directory is missing, the inputs contain links or special files, the output already exists, the inputs exceed the archive limits, or the configuration does not reproduce the digest.

### repro import

Extracts a full archive into a new or empty directory so that you can run `rdetoolkit run` there.

```bash
rdetoolkit repro import downloads/repro.zip ../replays/run_0001
```

| Argument | Description |
| --- | --- |
| `ARCHIVE` | A full zip written by `repro export` (required). A `--manifest-only` zip is rejected |
| `TARGET_DIR` | The destination. A directory that does not exist or is empty, and is not a symbolic link (required) |

Before extracting, the command inspects every member and rejects anything outside the `repro export` layout, paths that are absolute or contain `..`, backslashes, control characters, links or special files, names that differ only in case, and archives that exceed the size limits. It extracts into a temporary directory next to the destination, and renames it to the destination only when every member matches the SHA-256 in the manifest and the `config_digest` of the stored configuration, read again, matches the values in the manifest and the report. On failure, the destination is left as it was.

A matching digest only shows that the contents are consistent. It does not show who made the archive. Check the imported data and configuration before you run the flow. Old archives with `schema_version` `"1"` can also be imported, but the command notes that they have no provenance and no per-file checksums.

Exit code 3 means the destination is not empty, the zip cannot be read, a member differs from the manifest, or a member, the manifest, or the configuration digest is not accepted.

### repro inspect

Shows, without extracting, what an archive records for reproduction and what it does not.

```bash
rdetoolkit repro inspect repro.zip --format json
```

| Argument / option | Default | Description |
| --- | --- | --- |
| `ARCHIVE` | Required | A zip written by `repro export`. It can be full or metadata-only, and any manifest version |
| `--format TEXT` | `text` | `text` or `json`. `json` uses the [common diagnostics format](/rdetoolkit/en/reference/diagnostics) |

After the same member checks as `repro import`, the command reads every member of a full archive (without writing to disk) and compares it with the SHA-256 in `repro_manifest.json`. The output has three parts: the verified inputs, the recorded provenance, and the items that are unknown or could not be recorded. The provenance is that of the environment where `repro export` ran, which can differ from the environment where the flow ran. A matching digest does not prove that a rerun gives the same result.

Exit code 3 means the zip cannot be read or is unsafe, the manifest is not supported, a member differs from the manifest, or `--format` is unknown. If only the provenance is missing, the exit code is 0.

### repro to-pytest

Writes the run in a full archive as an editable pytest regression test (a test that uses `rde_case`). Use it to keep checking a fixed failure with a test from then on.

```bash
rdetoolkit repro to-pytest repro.zip --ref modules.processing:main -o tests/test_regression.py --project ./replay
rdetoolkit repro to-pytest repro.zip --ref pkg.flows:main -o tests/test_case.py --stage-inputs tests/cases/case1
```

| Argument / option | Default | Description |
| --- | --- | --- |
| `ARCHIVE` | Required | A full zip written by `repro export`. A `--manifest-only` zip is rejected |
| `--ref REF` | Required | The flow `pkg.mod:callable` that the test runs. It is imported from the working directory (its top-level code runs), but the flow is not called |
| `-o`, `--output PATH` | Required | The test file to write. The name must end with `.py` |
| `--project PATH` | None | An existing project whose inputs match the archive (for example, one created with `repro import`). Its inputs and effective configuration must match the archive's digests, and the archive must have `schema_version` `"3"` |
| `--stage-inputs PATH` | None | Extracts the archive into this new or empty directory and uses it. Raw research data files are copied here, so use it only for data that can be stored with the tests |
| `--expect-status TEXT` | `success` | The expected run result: `success`, `partial`, or `failed` |
| `--force` | Off | Replaces an existing output file |

Give exactly one of `--project` and `--stage-inputs`. The generated test expects `success`, the behavior after the fix. It does not use the archive's failure as the expected result. Give `--expect-status` only when you have checked the result and expect a different one. Read the generated file before you commit it.

Exit codes: 0 success, 2 command-line error (including when neither or both of `--project` and `--stage-inputs` are given), 3 the archive cannot be read, is unsafe, is metadata-only, or was modified, `--ref` is invalid or cannot be imported, the project differs from the archive, the `--stage-inputs` directory is not empty, or the output already exists or is not a file.

## migrate

Finds v1 code and CLI calls that need changes for v2, and converts v1 callbacks to v2 flows. For the steps, see [Rewriting with migrate check / apply](/rdetoolkit/en/migration/migrate-command).

```bash
rdetoolkit migrate check container
rdetoolkit migrate apply container --no-dry-run -o container_v2
```

Exit codes: 0 success, 2 the input path of `migrate apply` does not exist (detected during argument parsing), 3 the input path or output path is invalid.

### migrate check

Shows the lines that need migration to v2, one per line, in the form `path:line: finding`. It does not change any files. If there is nothing to migrate, it shows nothing.

```bash
rdetoolkit migrate check container/main.py
```

| Argument | Default | Description |
| --- | --- | --- |
| `PATH` | `.` | One file, or a directory to search recursively |

In Python files, it detects entry point calls with `custom_dataset_function=`, references to `RdeOutputResourcePath`, classes in the shape of v1 handlers, and CLI commands renamed in v2.0. In shell, CI, and container files (`*.sh`, `*.yml`, `*.yaml`, `*.toml`, `*.cfg`, `Makefile`, `Dockerfile`), it detects only renamed CLI commands. It reports a directory that still has the v1 `templates/tasksupport/` layout once.

Exit code 3 means the path does not exist.

### migrate apply

Converts v1 `custom_dataset_function` callbacks to v2 flows and writes them to a separate directory. It does not change the input files.

```bash
rdetoolkit migrate apply container/main.py
```

| Argument / option | Default | Description |
| --- | --- | --- |
| `PATH` | `.` | A Python file to convert, or a directory whose `*.py` files are converted |
| `-o`, `--output PATH` | `<PATH>_migrated` next to the input | The directory to write the conversion result to. It must be outside the input |
| `--dry-run` / `--no-dry-run` | `--dry-run` | By default, only shows the conversion result. `--no-dry-run` writes it |

Places that cannot be converted safely get a `# TODO(rdetoolkit-migrate)` comment. For a directory with the v1 `templates/tasksupport/` layout, the output renames `templates/` to `template/`.

Exit code 3 means there is nothing to convert, both `templates/` and `template/` exist, or the output directory already exists or is inside the input.

## version

Shows the installed version of rdetoolkit.

```bash
rdetoolkit version
python -m rdetoolkit version
```

Exit codes: 0 success.

## Deprecated aliases (removed in v2.1)

In v2.0.x, the v1 command names remain as deprecated aliases. When you run one, it writes a warning and a `Remediation:` line to standard error, then does the same work as the new command. They are removed in v2.1, so change to the new names. Names that existed only in the v2 release candidates (such as `run --flow`) were removed with no alias. For the full mapping, see [CLI command renames](/rdetoolkit/en/migration/cli-renames). `rdetoolkit migrate check` reports old names left in scripts and CI.

| Deprecated alias | New command | Differences in arguments and options |
| --- | --- | --- |
| `rdetoolkit gen-config [OUTPUT_DIR] [--template X] [--overwrite]` | [`rdetoolkit new config [-o DIR] [--preset X] [--force]`](#new-config) | The output directory is `-o` instead of a positional argument, `--template` is `--preset`, and `--overwrite` is `--force` |
| `rdetoolkit gen-invoice` | [`rdetoolkit new invoice`](#new-invoice) | Same |
| `rdetoolkit make-excelinvoice` | [`rdetoolkit new excelinvoice`](#new-excelinvoice) | Same |
| `rdetoolkit csv2graph` | [`rdetoolkit plot`](#plot) | Same |
| `rdetoolkit artifact --output-archive` | [`rdetoolkit package -o`](#package) | `--output-archive` is `-o` / `--output` |

The arguments and options of each alias are as follows. For their meaning and defaults, see the section of the new command.

### gen-config

An alias of `new config`. Its arguments and options are `OUTPUT_DIR` (default: the current directory), `--template` (default `minimal`), `--overwrite`, and `--lang` (default `en`).

### gen-invoice

An alias of `new invoice`. Its arguments and options are `SCHEMA`, `-o`, `--output`, `--fill-defaults`, `--no-fill-defaults`, `--required-only`, and `--format`, the same as `new invoice`.

### make-excelinvoice

An alias of `new excelinvoice`. Its arguments and options are `SCHEMA`, `-o`, `--output`, `-m`, and `--mode`, the same as `new excelinvoice`.

### csv2graph

An alias of `plot`. Its arguments and options are the same as those of `plot`: `CSV_PATH`, `-o`, `--output-dir`, `--main-image-dir`, `--html-output-dir`, `--csv-format`, `--logy`, `--logx`, `--html`, `--mode`, `--x-col`, `--y-cols`, `--direction-cols`, `--direction-filter`, `--direction-colors`, `--title`, `--legend-info`, `--legend-loc`, `--xlim`, `--ylim`, `--grid`, `--invert-x`, `--invert-y`, `--no-individual`, `--individual`, `--max-legend-items`, `--legend-policy`, `--legend-outside-threshold`, `--legend-bottom-threshold`, `--legend-ncol`, `--x-tick-format`, `--y-tick-format`, `--xmin`, `--xmax`, `--ymin`, `--ymax`, and `--detect`.

### artifact

An alias of `package`. Its options are `-s`, `--source-dir`, `-o`, `--output-archive`, `-e`, and `--exclude`. Only `--output-archive` has a different name from `--output` of `package`.
