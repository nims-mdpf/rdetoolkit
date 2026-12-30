<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/nims-mdpf/rdetoolkit/main/docs/public/logo/rdetoolkit-full-lite.svg">
    <img alt="RDEToolKit" src="https://raw.githubusercontent.com/nims-mdpf/rdetoolkit/main/docs/public/logo/rdetoolkit-full-dark.svg" width="420">
  </picture>
</p>

[![PyPI](https://img.shields.io/pypi/v/rdetoolkit)](https://pypi.org/project/rdetoolkit/)
[![python.org](https://img.shields.io/badge/Python-3.10%7C3.11%7C3.12%7C3.13%7C3.14-%233776AB?logo=python)](https://www.python.org/downloads/)
[![MIT License](https://img.shields.io/badge/license-MIT-green)](https://github.com/nims-mdpf/rdetoolkit/blob/main/LICENSE)
[![Issue](https://img.shields.io/badge/issue_tracking-github-orange)](https://github.com/nims-mdpf/rdetoolkit/issues)
![workflow](https://github.com/nims-mdpf/rdetoolkit/actions/workflows/main.yml/badge.svg)
![coverage](https://raw.githubusercontent.com/nims-mdpf/rdetoolkit/main/docs/img/coverage.svg)

> Documentation: [日本語](https://nims-mdpf.github.io/rdetoolkit/) | [English](https://nims-mdpf.github.io/rdetoolkit/en/)

# RDEToolKit

RDEToolKit is a Python package for building structuring processes for
RDE (Research Data Express). A structuring process
reads the data that a user registers in RDE, converts it, and writes the
structured data, metadata, and images that RDE stores.

This README describes **rdetoolkit v2** (2.0.1). For the v1 series (up to
1.7.1), see the [v1 documentation](https://nims-mdpf.github.io/rdetoolkit/v1/).

## What's new in v2

- **Write processing as plain Python.** Decorate a function with `@flow` and
  it runs as written: `if`, `for`, and f-strings work as usual. Reusable steps
  are `@node` functions, and you can call them directly in tests.
- **Values injected by type.** A flow declares the values it needs with
  reserved types such as `InputPaths`, `OutputContext`, and `RdeConfig`. The
  Runner reads the type annotations and passes them in.
- **One Runner for every entry point.** The Runner handles the RDE
  directory contract, the five registration modes (invoice, ExcelInvoice,
  SmartTable, MultiDataTile, RDEFormat), validation, and `job.failed`.
- **Run records.** Every run writes a RunReport and an event log. Inspect them
  with `rdetoolkit report show`, `report trace`, and `report explain`.
- **Diagnostics before you run.** `rdetoolkit doctor` and
  `rdetoolkit run --validate-only --explain` check the input, configuration,
  mode, and tiles without running the flow.
- **Testing and reproduction.** `rdetoolkit.testing` provides pytest fixtures
  for RDE runs, and `rdetoolkit repro` exports a run so that you can run it
  again elsewhere.
- **v1 programs keep running.** `workflows.run(custom_dataset_function=...)`
  keeps the v1 contract, so existing structuring processes run on v2 without
  a rewrite.

The full list is in [What's new in v2](https://nims-mdpf.github.io/rdetoolkit/en/whats-new/)
and the [release notes](https://nims-mdpf.github.io/rdetoolkit/en/releases/).

## Requirements

- Python 3.10 or later

## Install

```shell
pip install rdetoolkit
```

See [Installation](https://nims-mdpf.github.io/rdetoolkit/en/installation/)
for optional dependencies and for installing a specific version.

## Quick start

### 1. Create a project

```shell
rdetoolkit init
```

The command creates `container/`, where you write the structuring process:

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

### 2. Write a flow

Replace `container/main.py` with the following flow. It reads each input CSV
file, adds a normalized column, and saves the result as structured data.

```python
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

- `paths: InputPaths` and `out: OutputContext` are reserved types. The Runner
  passes in the input paths and the output destination by type, not by name.
- `read_csv_with_header` and `save_csv` are built-in nodes. `save_csv` writes to
  `data/structured/`.
- `exit_on_failure=True` ends the process with exit code 1 on failure and 2
  when only some tiles fail.

### 3. Add input data

Create `container/data/inputdata/sample.csv`:

```text
angle,intensity
10.0,120
10.5,480
11.0,240
```

### 4. Check, then run

```shell
cd container
rdetoolkit doctor --ref main:pipeline
python main.py
```

`doctor` checks the project without running the flow. After the run,
`data/structured/sample_normalized.csv` holds the result, and
`data/logs/run_report_<run_id>.json` records which nodes ran, in which order,
and whether each succeeded:

```shell
rdetoolkit report show data/logs/run_report_<run_id>.json
```

If the run fails, `data/job.failed` holds the error code and message, and
`rdetoolkit report explain` shows where it failed.

The [Quick start](https://nims-mdpf.github.io/rdetoolkit/en/quick-start/) walks
through these steps with the expected output, and
[Build your first flow](https://nims-mdpf.github.io/rdetoolkit/en/tutorials/first-flow/)
builds a structuring process from scratch.

## Command line

`rdetoolkit` commands follow a `rdetoolkit <noun> <verb>` structure. Run
`rdetoolkit --help` for the full list, grouped by workflow phase.

| Task | Command |
|---|---|
| Create a project or a file | `rdetoolkit init`, `rdetoolkit new config`, `rdetoolkit new invoice`, `rdetoolkit new excelinvoice` |
| Check before running | `rdetoolkit doctor`, `rdetoolkit validate all`, `rdetoolkit run <module>:<flow> --validate-only --explain` |
| Run | `python main.py`, `rdetoolkit run <module>:<flow>` |
| Inspect a run | `rdetoolkit report show`, `report trace`, `report explain`, `report diagnose` |
| Test and reproduce | `rdetoolkit test`, `rdetoolkit repro export`, `repro import`, `repro to-pytest` |
| Discover | `rdetoolkit nodes list`, `rdetoolkit flows list`, `rdetoolkit skeletons list` |
| Migrate from v1 | `rdetoolkit migrate check`, `rdetoolkit migrate apply` |
| Package for submission | `rdetoolkit package` |

Commands renamed in v2 (such as `gen-config` → `new config` and `csv2graph` →
`plot`) still work with a deprecation warning in v2.0.x. See
[CLI command renames](https://nims-mdpf.github.io/rdetoolkit/en/migration/cli-renames/).
Details are in the [CLI guide](https://nims-mdpf.github.io/rdetoolkit/en/usage/cli/).

## Upgrading from v1

The v1 entry point `workflows.run(custom_dataset_function=...)` keeps its
signature, return value, exit behavior, `job.failed` format, and output
directory layout. Most v1 structuring processes run on v2 without changes.

1. Read [Migrating from v1 to v2](https://nims-mdpf.github.io/rdetoolkit/en/migration/),
   which lists what was kept, what was removed, and the cases whose results
   differ from v1.
2. Run `rdetoolkit migrate check` in your project to find removed APIs and
   renamed commands.
3. Optionally, rewrite the callback as a `@flow` to gain run reports, call
   records, and the test kit. `rdetoolkit migrate apply` previews the
   conversion.

To roll back, pin the last v1 release: `rdetoolkit==1.7.1`.

## Agent Skills for coding agents

Agent Skills teach coding agents such as Claude Code and Codex how to write,
test, debug, and migrate v2 structuring processes. The Skills pack
`rdetoolkit-skills-<version>.zip` is attached to each
[GitHub Release](https://github.com/nims-mdpf/rdetoolkit/releases). See
[Install the Agent Skills](https://nims-mdpf.github.io/rdetoolkit/en/usage/agent_skills/).

## Contributing

Read [CONTRIBUTING.md](https://github.com/nims-mdpf/rdetoolkit/blob/main/CONTRIBUTING.md)
before you open an issue or a pull request.

## License

RDEToolKit is released under the [MIT License](https://github.com/nims-mdpf/rdetoolkit/blob/main/LICENSE).
