---
title: Supported directory structure
slug: usage/structured_process/directory
sidebar:
  label: Supported directories
---

This page explains the role and naming rules of the directories under `data/` that a structuring process reads and writes. Read it when you prepare the input for a local run, or when you want to check where the output goes. The directory layout is the same as in v1. In v2, run record files are added under `data/logs/`.

## Input directories

These are the input directories that a structuring process needs to run. When you run locally, create them beforehand.

| Directory name | Kind | Purpose |
|---|---|---|
| `inputdata` | Input data | Holds the input data files |
| `invoice` | Invoice | Holds the invoice (`invoice.json`) |
| `tasksupport` | Support files | Holds `invoice.schema.json`, `metadata-def.json`, the configuration file, and other files registered when the template was created |

### Example directory before a run

To run a structuring process locally, prepare the directories like this.

```shell
.
├── modules
│   └── custom_modules.py
├── data
│   ├── inputdata
│   │   └── sample_data.ras
│   ├── invoice
│   │   └── invoice.json
│   └── tasksupport
│       ├── invoice.schema.json
│       └── metadata-def.json
├── main.py # entry point of the structuring process
└── requirements.txt
```

Starting from the directory where you run (the directory that contains `main.py`), the Runner decides once which directory plays the role of `data/`, in this order:

1. If the directory where you run is named `data`, that directory
2. If it contains `data/`, that `data/`
3. If any of `inputdata/`, `invoice/`, or `tasksupport/` sits directly in it, the directory where you run itself
4. Otherwise, `data/` under it (created if it does not exist)

If you start two runs on the same `data/` at the same time, the run that starts later ends with an error (3008 `RunRootBusy`) without writing anything. Until the first run finishes writing its report, `data/` belongs to that run.

## Output directories

The Runner creates the following directories for each data tile before it calls the flow. From the flow, you refer to them through the `OutputContext` fields of the same name (only `structured` has a different field name, `struct`).

| Directory name | `OutputContext` field | Purpose |
|---|---|---|
| `meta` | `out.meta` | Holds the main parameter information file (`metadata.json`) |
| `main_image` | `out.main_image` | Holds the representative image shown on the RDE data detail screen |
| `other_image` | `out.other_image` | Holds images shown only in the RDE file list |
| `thumbnail` | `out.thumbnail` | Holds the image shown in the RDE data list |
| `attachment` | `out.attachment` | Holds attachments |
| `nonshared_raw` | `out.nonshared_raw` | Holds raw data that is not shared |
| `raw` | `out.raw` | Holds raw data that is shared |
| `structured` | `out.struct` | Holds files created by the structuring process |
| `invoice` | `out.invoice` | Holds that tile's `invoice.json` |
| `logs` | `out.logs` | Holds run records and logs. Not registered in the dataset |
| `temp` | None | Holds temporary files. Not registered in the dataset |
| `invoice_patch` | None | For invoice diff files. Not registered in the dataset |

`temp/` and `invoice_patch/` are created as in v1, but `OutputContext` has no matching fields for them. When you need temporary files inside a flow, use Python's standard `tempfile.TemporaryDirectory()`.

:::warning
`attachment/` is created, but RDEToolKit never puts files there automatically.
:::

## Run record files

The v2 Runner writes the following files to `data/logs/` with either entry point (`run(flow=...)` or `run(custom_dataset_function=...)`).

| File | When it is written | Contents |
|---|---|---|
| `run_report_<run_id>.json` | Every run | The RunReport for the run. Success or failure of each tile, the order and duration of node calls, and errors |
| `events_<run_id>.jsonl` | Every run | A log of events during the run, one event per line. Capped at 64 MiB per run |
| `iterations/iteration_<n>.json` | When a tile is processed | The result of each tile |
| `diagnostics_<run_id>.json` | Only on failure | At which stage, which exception occurred, and at which line of which file. Variable values are not recorded |
| `invoice_org.json` | In SmartTable mode | A copy of the invoice as it was when the run started, so that every tile can read the original invoice |

`iterations/` is emptied when the tile loop starts. `run_report_*`, `events_*`, and `diagnostics_*` remain across runs. The v1 entry point (`run(custom_dataset_function=...)`) also writes `rdesys_<timestamp>.log`. `run(flow=...)` does not write `rdesys_*.log`.

When a run fails, the error code and message are written to `data/job.failed`. `job.failed` is written only when the status is `failed`, and a later successful run does not remove it. To check whether a `job.failed` from an earlier run is left over, look at the file's timestamp or the status in the latest RunReport. For how to read a RunReport, see [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports). For the format specification, see [RunReport / events schema](/rdetoolkit/en/reference/run-report).

### Example directory after a run

This is an example of the directory after running invoice mode processing with `run(flow=...)` (empty directories are omitted).

```shell
.
├── modules
│   └── custom_modules.py
├── data
│   ├── inputdata
│   │   └── sample_data.ras
│   ├── invoice
│   │   └── invoice.json
│   ├── logs
│   │   ├── events_<run_id>.jsonl
│   │   ├── iterations
│   │   │   └── iteration_0.json
│   │   └── run_report_<run_id>.json
│   ├── main_image
│   │   └── image.png
│   ├── meta
│   │   └── metadata.json
│   ├── raw
│   │   └── sample_data.ras
│   ├── structured
│   │   └── sample.csv
│   ├── tasksupport
│   │   ├── invoice.schema.json
│   │   └── metadata-def.json
│   └── thumbnail
│       └── image.png
├── main.py
└── requirements.txt
```

## The divided directory

### Overview

In modes that create several data tiles in one registration, such as ExcelInvoice, SmartTable, MultiDataTile, and RDEFormat, the output of the second and later tiles goes under `data/divided/`. The Runner creates the directories for each tile, so the flow does not need to create them. The `OutputContext` passed to the flow points to that tile's directories.

### Naming rules

- The first tile (tile number 0) is output directly under `data/`.
- The second and later tiles are output under `data/divided/NNNN/`. `NNNN` is the tile number zero-padded to 4 digits (for example, `0001/` or `0029/`).
- Under `data/divided/NNNN/`, the same 12 directories as the output directories are created. `invoice/` is one of them and holds that tile's `invoice.json`.
- The input directories `inputdata/` and `tasksupport/` are not created under `divided/`.

### Example structure

```text
data/
├── divided/
│   ├── 0001/
│   │   ├── attachment/
│   │   ├── invoice/
│   │   ├── invoice_patch/
│   │   ├── logs/
│   │   ├── main_image/
│   │   ├── meta/
│   │   ├── nonshared_raw/
│   │   ├── other_image/
│   │   ├── raw/
│   │   ├── structured/
│   │   ├── temp/
│   │   └── thumbnail/
│   └── 0002/
│       └── ...
├── inputdata/
├── invoice/
├── tasksupport/
├── structured/
├── meta/
├── main_image/
├── other_image/
├── thumbnail/
├── nonshared_raw/
├── raw/
└── ...
```

To find the current tile number from a flow, take `IterationInfo` as an argument.

```python
from rdetoolkit import flow
from rdetoolkit.types import IterationInfo, OutputContext


@flow
def pipeline(out: OutputContext, iteration: IterationInfo) -> None:
    print(iteration.index, iteration.total, out.struct)
```

## Creating directories with DirectoryOps

Outside a flow, for example to prepare test data, you can use `rdetoolkit.core.DirectoryOps` to create RDE-format directories.

```python title="Using DirectoryOps"
from rdetoolkit.core import DirectoryOps

# 1. Use the data directory as the base
dir_ops = DirectoryOps("data")

# 2. Create the structured directory
p = dir_ops.structured.path
print(p)  # data/structured

# 3. Create a directory with a tile number
p = dir_ops.structured(2).path
print(p)  # data/divided/0002/structured

# 4. Create all directories under data at once and get their paths
p = dir_ops.all()
print(p)  # ['data/invoice', 'data/invoice_patch', 'data/attachment', ...]

# 5. Create all directories with a tile number at once and get their paths
p = dir_ops.all(1)
print(p)  # ['data/invoice', ..., 'data/divided/0001/structured', ...]

# 6. Get the list of files in a directory
p = dir_ops.structured.list()
print(p)  # ['data/structured/structured_item_1.csv', ...]

# 7. Get the list of files in a directory with a tile number
p = dir_ops.structured(2).list()
print(p)  # ['data/divided/0002/structured/structured_item_1.csv', ...]
```

## Next steps

- [Accessing directory paths in a structuring process](/rdetoolkit/en/usage/structured_process/rdepath): get input and output paths from a flow
- [What are data registration modes](/rdetoolkit/en/usage/mode/mode): learn which modes use `divided/`
- [What is a structuring process](/rdetoolkit/en/user-guide/structured-processing): learn the processing flow in which these directories are used
