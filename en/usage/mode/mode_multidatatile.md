---
title: What is MultiDataTile mode
slug: usage/mode/mode_multidatatile
sidebar:
  label: MultiDataTile mode
---

## Purpose

MultiDataTile mode registers many files at once with a single invoice (the registration screen on the web). It extends Invoice mode, and you can register without an Excel file. The Runner treats one file in `inputdata` as one tile and calls the `@flow` function for each file.

ExcelInvoice mode also registers many data items, but in MultiDataTile mode every tile is registered with the same invoice content (the same sample information and so on).

![multidatatile_mode](/rdetoolkit/blume-assets/content/img/multidatatile_mode.svg)

## Features

- One setting lets you register many data items at once from the invoice.
- Suits registering data that shares the same experimental conditions and sample information.

## When to use it

- When you want to register, in one go, data that shares the same experimental conditions and sample information

## How to enable it

Specify MultiDataTile mode with `system.extended_mode`. The value is case-sensitive. The spellings you can write depend on the style of the settings file.

In the v1-style settings (`data/tasksupport/rdeconfig.yaml`), write `MultiDataTile`. The v1 style does not accept the lowercase `multidatatile`. It causes a settings error.

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: "MultiDataTile"
```

In the v2-style settings (`rdeconfig.yaml` at the project root), write the canonical name `multidatatile`. The former name `MultiDataTile` also works.

```yaml title="rdeconfig.yaml (project root)"
system:
  extended_mode: multidatatile
```
With the flow entry point, if you specify MultiDataTile and put a `smarttable_*` file or a `*_excel_invoice.xlsx` in `inputdata`, the run stops with error 1005 (`ModeInputConflict`). With the v1 callback entry point, the mode of that file takes priority, and warning W1001 is emitted. For the order in which settings files are searched and the differences between the two styles, see [Configuration file](/rdetoolkit/en/user-guide/config). For how the mode is decided, see [Data registration modes overview](/rdetoolkit/en/usage/mode/mode#how-the-mode-is-decided).

## Writing the flow

Each tile's `paths.rawfiles` contains one file, the file for that tile. If `inputdata` is empty, one tile with an empty `rawfiles` is created. In the following example, that tile ends without writing any output.

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.types import InputPaths, IterationInfo, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, info: IterationInfo) -> None:
    if not paths.rawfiles:
        return
    src = paths.rawfiles[0]
    print(f"{src.name}: {info.index + 1} / {info.total}")
    out.write_bytes("struct", f"{src.stem}.txt", src.read_bytes())


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    for iteration in report.iterations:
        print(iteration["index"], iteration["status"])
    raise SystemExit(report.exit_code)
```

## Directory structure

Put the files you want to register in `inputdata`.

```bash
data/
├── inputdata/
│   ├── file1.rasx
│   └── file2.rasx
├── invoice/
└── tasksupport/
    └── rdeconfig.yaml
```

After the run, it looks like this. The tile for the first file in name order goes directly under `data/`. The second and later files go to `divided/0001/` and so on.

```bash
data/
├── inputdata/
│   ├── file1.rasx
│   └── file2.rasx
├── invoice/
│   └── invoice.json
├── structured/          # tile for file1.rasx
├── meta/
├── nonshared_raw/
│   └── file1.rasx
├── divided/
│   └── 0001/            # tile for file2.rasx
│       ├── invoice/
│       │   └── invoice.json
│       ├── structured/
│       ├── meta/
│       └── nonshared_raw/
│           └── file2.rasx
├── logs/
├── tasksupport/
└── temp/
```

## Tile order

By default, the input files are sorted by their path strings and assigned to tiles in that order. If `inputdata` is empty, one tile without input files is created. This is the same order as v1 MultiDataTile. Numbers are compared as characters, so `10.txt` comes before `2.txt`.

If your v1 structuring process listed `inputdata` itself, as in `for f in inputdata.glob("*")`, and built tiles from that, its tiles followed the directory listing order. If you need the same order when you rewrite it for v2, set `multidata_tile.order: filesystem`.

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: "MultiDataTile"
multidata_tile:
  order: filesystem   # default is name
```

- `name` (default): assigns tiles in path string order.
- `filesystem`: assigns tiles in the order that `Path.glob("*")` lists `inputdata`. The listing order depends on the file system and is not guaranteed to be the same on another machine.

You can write `multidata_tile.order` in both v1-style and v2-style settings, and both the v1 entry point and the flow entry point use it.

## When some files fail

MultiDataTile mode processes several tiles in turn, so you need to decide what happens when the `@flow` function fails in a middle tile. With the flow entry point, you set this with `execution.on_iteration_error`.

- `continue`: records the failed tile and keeps processing the remaining tiles.
- `fail_fast`: stops the run at the first failed tile.

### Defaults by settings file style

With the flow entry point (`run(flow=...)`), the default for `on_iteration_error` is `continue`. However, if a v1-style settings file `data/tasksupport/rdeconfig.yaml` (also `rdeconfig.yml` or `pyproject.toml`) is loaded, it starts from `fail_fast`. This is so that when v1-style settings are converted to v2 settings, the initial value is the same immediate stop as in v1.

| Settings loaded | Default with the flow entry point |
| --- | --- |
| No settings file (mode given with `run(flow=..., config=...)`) | `continue` |
| `rdeconfig.yaml` at the project root (v2 style) | `continue` |
| `data/tasksupport/rdeconfig.yaml` (v1 style), no `ignore_errors` | `fail_fast` |
| `data/tasksupport/rdeconfig.yaml` (v1 style), `multidata_tile.ignore_errors: true` | `continue` |

Real RDE structuring processes often have `data/tasksupport/rdeconfig.yaml`, so in many cases the effective value is `fail_fast`. If you need to be sure which one applies, set the value explicitly.

In v1-style settings, use `multidata_tile.ignore_errors`.

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: "MultiDataTile"
multidata_tile:
  ignore_errors: true   # continue. false means fail_fast
```

In v2-style settings, use `execution.on_iteration_error`. If you write `multidata_tile.ignore_errors` in v2-style settings, it is an unknown key and causes a settings error (1002). In v2-style settings, `order` is the only key you can write under `multidata_tile`.

```yaml title="rdeconfig.yaml (project root)"
system:
  extended_mode: multidatatile
execution:
  on_iteration_error: fail_fast   # or continue
```

The `execution` section works only in the v2 style. If you write `execution:` in the v1-style `data/tasksupport/rdeconfig.yaml`, it is treated as a template-specific setting, goes into `custom.execution` without any warning, and is not applied to `on_iteration_error`. To get `continue` with only the flow entry point while keeping `data/tasksupport/rdeconfig.yaml`, pass a mapping to the `config` argument of `run`. The mapping is merged on top of the settings file that was found.

```python title="main.py"
report = workflows.run(
    flow=pipeline,
    config={"execution": {"on_iteration_error": "continue"}},
)
```

### Differences in the run result

If only the second of three files fails, the flow entry point gives the following results.

| | `continue` | `fail_fast` |
| --- | --- | --- |
| Tiles processed | 1, 2, 3 | 1, 2 (the third is not processed) |
| `RunReport.status` | `partial` | `failed` |
| Exit code of `python -m rdetoolkit run` | 2 | 1 |
| `data/job.failed` | Not written | Written |

In both cases, standard error shows the number of failed tiles, as in `1 iteration(s) failed`, and `RunReport.warnings` records the same count. If every tile fails, `status` is `failed` even with `continue`, and `job.failed` is written.

`run(flow=...)` returns a RunReport without raising an exception, whether the run fails or partly fails. Each element of `report.iterations` is a dict, so read it as `iteration["status"]`. To reflect the result in the process exit code, pass `report.exit_code` (0 on success, 1 on failure, 2 on partial failure) to `SystemExit`, as in the example above.

:::note[exit_on_failure and RunReport.exit_code]
With `run(flow=..., exit_on_failure=True)`, the process ends with exit code 1 on failure and 2 on partial failure. `RunReport.exit_code` returns the same value.
:::

## What stays the same with the v1 entry point

With a v1-style callback (`run(custom_dataset_function=...)`), the v1 rules apply as they are.

- The default is an immediate stop. Only with `multidata_tile.ignore_errors: true` does the run skip failed tiles and continue.
- If every tile fails with `ignore_errors: true`, the run behaves as in v1. It returns the list of each tile's status (JSON), does not write `job.failed`, and exits with code 0. With the flow entry point, this case is `failed`.

How files are recognized, how tiles are split, and the output directories are the same with both entry points.

## Common errors and questions

### I want to register several files in one tile

In MultiDataTile mode, one tile maps to one file. To register several files in one tile, use the `inputdataN` columns of SmartTableInvoice mode, or pack the files for each tile into a zip and extract it inside the flow.

## Next steps

- Check how failures are handled in [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling)
- [Configuration file](/rdetoolkit/en/user-guide/config)
- [What is RDEFormat mode](/rdetoolkit/en/usage/mode/mode_rdeformat)
