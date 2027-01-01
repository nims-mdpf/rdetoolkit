---
title: What is invoice mode
slug: usage/mode/mode_invoice
sidebar:
  label: Invoice mode
---

## Purpose

Invoice mode is the most basic mode. It registers data one item at a time from the RDE invoice (the registration screen on the web). The Runner treats the whole run as one tile and calls the `@flow` function only once.

![invoice_mode](/rdetoolkit/blume-assets/content/img/invoice_mode.svg)

### Features

- Registers one experimental result as one data item.
- Needs no change to the settings file.
- Suits first-time authors of structuring processes.

## When to use it

- When you register data from a single experiment

## Settings

Invoice mode is the default mode. If you do not write `system.extended_mode`, you get Invoice mode unless `inputdata` has a special file. If `inputdata` has a `smarttable_*` file or a `*_excel_invoice.xlsx`, SmartTable mode or ExcelInvoice mode, respectively, is chosen automatically.

If you write `system.extended_mode: invoice` explicitly in the v2-style settings, you tell the Runner not to choose automatically and to register in Invoice mode. In that case, with the flow entry point, the run stops with error 1005 (`ModeInputConflict`) if a `smarttable_*` file or a `*_excel_invoice.xlsx` is mixed in. For the detailed rules, see [Data registration modes overview](/rdetoolkit/en/usage/mode/mode#how-the-mode-is-decided).

## Writing the flow

All files you put in `inputdata` go into `paths.rawfiles` of the same tile. If there are two files, `rawfiles` has two elements. A zip is not extracted. The zip file itself goes into `rawfiles`. To register each file as separate data, use [MultiDataTile mode](/rdetoolkit/en/usage/mode/mode_multidatatile).

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    for src in paths.rawfiles:
        if src.suffix == ".csv":
            df = read_csv_with_header(src)
            save_csv(df, out, src.name)


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

Output locations such as `out.struct` point to directories directly under `data/`, such as `data/structured/`. Invoice mode does not create `divided/`.

## Directory structure

Before you run a structuring process, the directory structure is as follows.

```bash
data
├── inputdata
│   └── 20250101_myexp.csv
├── invoice
│   └── invoice.json
└── tasksupport
    ├── invoice.schema.json
    └── metadata-def.json
```

After the run, the directory looks like this.

> The files are an example output. They change with the content of your structuring process and the `system.*` settings.

```bash
data
├── attachment
├── inputdata
│   └── 20250101_myexp.csv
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
│   └── 20250101_myexp.csv
├── other_image
├── raw
├── structured
│   └── 20250101_myexp.csv
├── tasksupport
│   ├── invoice.schema.json
│   └── metadata-def.json
├── temp
└── thumbnail
```

Where the input files are copied depends on the settings. By default, `system.save_nonshared_raw` is `true` and `system.save_raw` is `false`, so the files are copied to `nonshared_raw/`.

Both entry points write the three kinds of files in `logs/` on every run. `events_<run_id>.jsonl` is the event log, `run_report_<run_id>.json` is the RunReport with the run result, and `iterations/` holds the result of each tile. When you run with the v1 entry point (`run(custom_dataset_function=...)`), `rdesys_<timestamp>.log` is created as well. For details, see [Logging with get_logger](/rdetoolkit/en/usage/logging).

## What stays the same with the v1 entry point

With a v1-style callback, the number of tiles (1) and the output directories are the same. The callback receives the input files in `resource_paths.rawfiles`. Only the mode detection follows the v1 priority order: a special file takes priority over `extended_mode` in the settings (if you set `extended_mode` explicitly, warning W1001 is emitted).

## Next steps

- Register many items at once with [ExcelInvoice mode](/rdetoolkit/en/usage/mode/mode_excelinvoice)
- Check the fields of `InputPaths` and `OutputContext` in [Accessing directory paths in a structuring process](/rdetoolkit/en/usage/structured_process/rdepath)
- Check the nodes for saving output in [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes)
