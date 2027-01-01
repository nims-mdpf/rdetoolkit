---
title: What is RDEFormat mode
slug: usage/mode/mode_rdeformat
sidebar:
  label: RDEFormat mode
---

## Purpose

RDEFormat mode registers data that is already in the RDE registration format. You pack the data into a zip, and it is registered in RDE as is. Use it, for example, to register RDE-format data produced by another system.

![rdeformat](/rdetoolkit/blume-assets/content/img/rdeformat.svg)

## Features

- Registers a zip in the RDE registration format (a directory layout with `raw/`, `structured/`, `meta/`, and so on) as is.
- You can also add processing in a `@flow` function.

## When to use it

- When you want to register in RDE the RDE-format data that another system created
- When you want to open a sample dataset (a mock) and register prepared data in it

## How to enable it

Set `system.extended_mode` to `rdeformat`. The value is case-sensitive, so write it exactly as shown. The spelling is the same in the v1-style settings (`data/tasksupport/rdeconfig.yaml`) and in the v2-style settings (`rdeconfig.yaml` at the project root).

The v2-style settings also accept the former name `RDEFormat`, but only the flow entry point reads `RDEFormat` as meaning the same as `rdeformat`. With the v1 callback entry point, `RDEFormat` does not select RDEFormat mode. Write the lowercase `rdeformat`, which works with both entry points.

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: "rdeformat"
```

## Input files

Compress the directory layout of the RDE registration format into a zip and put exactly one zip in `inputdata`. With the flow entry point, the run stops before registration with error 1008 (`ModeInputMissing`) if there is no zip, and with error 1007 (`AmbiguousModeInput`) if there are two or more zips, or if the zip contains unsafe paths or names that differ only in letter case.

```bash
input.zip
├── main_image
│   └── sample1.png
├── meta
│   └── metadata.json
├── nonshared_raw
├── other_image
│   └── other_sampling.png
├── raw
│   └── sample1.raw
└── structured
    └── sample1.csv
```

### Sorting rules

The Runner extracts the zip to `data/temp/`, looks at the directory names in each file's path, and copies the file to the tile directory with the same name. The directory names used as destinations are as follows.

- `raw`
- `main_image`
- `other_image`
- `meta`
- `structured`
- `logs`
- `nonshared_raw`

If a path contains more than one candidate, the one listed first above is chosen. A file whose path contains none of these names (for example, `other/x.txt`) is not copied. In RDEFormat mode, the `system.save_raw` and `system.save_nonshared_raw` settings are not used. These rules alone decide the destination.

### Registering several tiles

If you split the zip into folders with four-digit numbers such as `0000/`, `0001/`, and so on, each folder becomes a separate tile. The tiles are ordered by ascending number. The first tile is registered directly under `data/`, and the second and later tiles in `divided/0001/`, `divided/0002/`, and so on. A zip without numbered folders is one tile.

The numbers in `divided/` are the tile order, not the folder numbers in the zip. For example, if the zip has only `0000/` and `0002/`, the content of `0002/` is registered in `divided/0001/`. Files that are not in any numbered folder become input files of the first tile.

```bash
input.zip
├── 0000
│   ├── raw
│   │   └── first.txt
│   └── structured
│       └── result.csv
└── 0001
    ├── meta
    │   └── metadata.json
    └── raw
        └── second.txt
```

## Directory structure

Put the zip file in `inputdata`.

```bash
data/
├── inputdata/
│   └── input.zip
├── invoice/
└── tasksupport/
    └── rdeconfig.yaml
```

After the run, the zip content is registered as is.

```bash
data/
├── inputdata/
│   └── input.zip
├── invoice/
├── tasksupport/
├── main_image
│   └── sample1.png
├── meta
│   └── metadata.json
├── nonshared_raw
├── other_image
│   └── other_sampling.png
├── raw
│   └── sample1.raw
├── structured
│   └── sample1.csv
└── temp/            # where the zip is extracted
```

## Writing the flow

In RDEFormat mode too, the Runner calls the `@flow` function for each tile. `paths.rawfiles` contains the extracted files that belong to that tile. If you only want to register the zip content as is, a flow that does nothing is fine.

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.types import InputPaths


@flow
def pipeline(paths: InputPaths) -> None:
    print([src.name for src in paths.rawfiles])


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

A `meta/metadata.json` in the zip is validated against the `metadata.json` format after the flow runs, as in the other modes. If its format is wrong, the run fails with `ErrorCode=4002` (`MetadataDefinitionInvalid`).

## Common errors and questions

### Can I write a structuring process in RDEFormat mode?

Yes. Write a `@flow` function as you would in Invoice mode and the other modes, and that processing runs at registration.

### Can I overwrite invoice.json in RDEFormat mode?

No. `invoice` is not one of the destinations, so an `invoice/invoice.json` in the zip is not registered.

### Can I use magic variables?

No. The only post-processing in RDEFormat mode is thumbnail creation and transcription to the data tile description. Magic variable replacement and saving the invoice to `structured/` do not happen.

## What stays the same with the v1 entry point

With a v1-style callback, the sorting rules, the tile split, and the output directories are the same.

## Next steps

- Back to [What are data registration modes](/rdetoolkit/en/usage/mode/mode)
- [What is the magic variable feature](/rdetoolkit/en/usage/config/magic_variable)
- [How to handle errors](/rdetoolkit/en/usage/structured_process/errorhandling)
