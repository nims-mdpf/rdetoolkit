---
title: What is SmartTableInvoice mode
slug: usage/mode/mode_smarttableinvoice
sidebar:
  label: SmartTableInvoice mode
---

## Purpose

SmartTableInvoice mode (the canonical name in the settings is `smarttable`; called SmartTable mode below) builds an invoice (`invoice.json`) automatically from each row of a table file (Excel / CSV / TSV) and registers many data items at once. It suits you if only some invoice fields change for each data item and you want to manage the data in a table while you register it. The Runner treats one table row as one tile and calls the `@flow` function for each row.

## Features

- Reads Excel (`.xlsx`), CSV, and TSV table files.
- Uses a two-row header: display names in row 1 and mapping keys in row 2.
- Columns whose keys start with `basic/`, `custom/`, or `sample/` are written to the invoice. Columns whose keys start with `meta/` are written to `metadata.json`.
- Combined with a zip of data files, lets you name the files to register for each row.

## When to use it

- When only some invoice fields change for each data item
- When you want to register several files in one data tile

## How to enable it

No change to the settings file is needed. Put an Excel / CSV / TSV file whose name starts with `smarttable_` in `inputdata`, and the mode becomes SmartTableInvoice.

- `smarttable_tabledata.xlsx`
- `smarttable_imagedata.csv`
- `smarttable_20250101.tsv`

With the flow entry point, if you set `system.extended_mode` explicitly to another mode (such as `invoice`) and put a table file in place, the run stops with error 1005 (`ModeInputConflict`). Do not write `extended_mode`, or write `smarttable`. If you write `smarttable` and there is no table file, you get 1008. If there are two or more table files, you get 1007. With the v1 callback entry point, the table file takes priority over the setting as before, and if you set `extended_mode` explicitly, warning W1001 is emitted.

## Table data format

### Overview

```csv
# Row 1: display names (descriptions for users)
データ名,入力ファイル1,サイクル,厚さ,温度,試料名,試料ID,一般項目

# Row 2: mapping keys (used in the actual processing)
basic/dataName,inputdata1,custom/cycle,custom/thickness,custom/temperature,sample/names,sample/sampleId,sample/generalAttributes.3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e

# Row 3 and later: data
実験1,file1.txt,1,2mm,25,sample001,S001,value1
実験2,file2.txt,2,3mm,30,sample002,S002,value2
```

![smarttable_excel_sample](/rdetoolkit/blume-assets/content/img/smarttable_excel_sample.png)

### Row 1: display names

Row 1 is not used in what gets registered. Write display names there so that the meaning of each column is clear when you manage the table.

```csv
データ名,入力ファイル1,サイクル,厚さ,温度,試料名,試料ID,一般項目
```

### Row 2: mapping keys

The value in each column is written to the invoice or the metadata according to the key in row 2.

- `basic/<key name in invoice.json>`: written to `basic` in the invoice.
- `custom/<key name in invoice.json>`: written to `custom` in the invoice.
- `sample/<key name in invoice.json>`: written to `sample` in the invoice.
- `sample/generalAttributes.<termId>`: written to `value` of the entry in the `generalAttributes` array with the matching `termId`.
- `sample/specificAttributes.<classId>.<termId>`: written to `value` of the entry in the `specificAttributes` array with the matching `classId` and `termId`.
- `meta/<metadata-def key>`: written to `constant` in `metadata.json`, following the definition in `metadata-def.json`. The value is converted to the type in `schema.type`, and `unit` is added if it is defined. `variable` definitions are not supported.
- `inputdataX`: names a file path inside the zip file (X = 1, 2, 3, ...).

:::warning[meta/ columns need metadata-def.json]
If you use even one `meta/` column, `tasksupport/metadata-def.json` is required. If the file is missing, or if a key you name is not in the definition, the run fails. The column is never silently ignored. With the flow entry point, the run stops with error 4005 before any row is processed ([pre-check of the table](#pre-check-of-the-table-with-the-flow-entry-point)). With the v1 callback entry point, the run fails with error code 1 (`Metadata definition not found for key: <key>`) when it processes that row.
:::

The table values are written automatically only to the invoice and to `metadata.json` (`meta/` columns). All other columns are expanded into a CSV for each row so that your structuring process can use them (described below).

#### How input files are handled

In an `inputdata<number>` column, write the path inside the zip of a file you want to include in that data tile.

- If you write `data1/file1.txt` in `inputdata1`, the zip must contain `data1/file1.txt`.
- If you write `data1/file1.txt` in `inputdata1` and `data1/file2.txt` in `inputdata2`, both files go into `rawfiles` of the same tile.
- In the zip, the Runner looks for a path that exactly matches the path you wrote, or a path whose end (at a `/` boundary) matches it. If no file matches, or two or more files match, the flow entry point stops with error 4006 (for example `SmartTable row 4, column inputdata1: missing_file_reference`) before any row is processed. With the v1 callback entry point, you get error code 1 (`SmartTable row 4 references missing file in uploaded zip: ...`). To avoid ambiguity, write the full relative path in the zip.

### Row 3 and later

Write the data to register. Each row is registered as one data tile.

```csv
実験1,file1.txt,1,2mm,25,sample001,S001,value1
実験2,file2.txt,2,3mm,30,sample002,S002,value2
```

### Extensions

The table file extension must be `.csv`, `.xlsx`, or `.tsv`.

## Pre-check of the table with the flow entry point

With the flow entry point, before the Runner calls the flow for any row, it checks the mapping keys and cell values of the whole table against `invoice.schema.json` and `metadata-def.json`. If there is even one problem, it stops with error 4005 (`SmartTableMappingInvalid`) without registering any row. The run never fails after registering only some of the rows. `rdetoolkit run REF --validate-only` performs the same check, so you can check the table before you register.

The check covers the following.

- The form of each mapping key (one of `basic/`, `custom/`, `sample/`, `meta/`, `inputdataN`) and duplicate keys
- That `custom/` columns are defined in `custom` of `invoice.schema.json` and have a type (`string`, `number`, `integer`, `boolean`)
- That `basic/` and `sample/` columns are known invoice fields
- That `meta/` columns are constants (not `variable`) defined in `metadata-def.json`
- That non-empty cell values can be converted to the defined type

```text title="data/job.failed"
ErrorCode=4005
ErrorMessage=SmartTable mapping failed at row 2, column custom/undefined_col: unknown_custom_field Remediation: Correct the indicated mapping header or cell type using invoice.schema.json and metadata-def.json, then validate the complete table again.
```
`row` is the physical row number in the table. The mapping key row is 2, and data starts at row 3. The message shows the first problem found and does not show the cell value itself. After you fix it, run again to check that no problems remain.

A `custom/`, `basic/`, or `sample/` column that is not defined in the schema is ignored if its cells are empty in every row. As in v1, only columns with values are written to the invoice. If even one cell has a value, you get 4005. Columns that do not have the form of a mapping key (columns that contain no `/` and do not start with `inputdata`) are ignored as before.

The v1 callback entry point does not perform this pre-check. The run fails with error code 1 (for example `Field 'custom.undefined_col' is not defined in invoice.schema.json.`) when it processes the problem row. The tiles for the rows before it have already been processed.

## Input files

Put the table file and a zip file of data files in `inputdata`. The zip is optional.

- `smarttable_imagedata.csv`
- `inputdata.zip`

## Writing the flow

Each tile's `paths.rawfiles` contains only the user data files named in that row's `inputdataN` columns. The per-row CSV that the Runner creates (`fsmarttable_*.csv`) is not in `rawfiles`. So a flow written for Invoice mode works in SmartTableInvoice mode without changes.

To read the per-row CSV itself, use `paths.smarttable_rawfile`. It is `None` outside SmartTableInvoice mode and in the tile that registers the original table file (`save_table_file`).

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    # Values of this row (the row 2 mapping keys become the column names)
    if paths.smarttable_rawfile is not None:
        row = read_csv_with_header(paths.smarttable_rawfile)
        print(row.loc[0, "basic/dataName"])

    # Files named in this row's inputdataN columns
    for src in paths.rawfiles:
        out.write_bytes("struct", f"{src.stem}.txt", src.read_bytes())


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

## Directory structure

Put the table file and the zip file in `inputdata`.

```bash
data/
├── inputdata/
│   ├── inputdata.zip
│   └── smarttable_imagedata.csv
├── invoice/
└── tasksupport/
```

If the table has three data rows, the result after the run looks like this. The last row becomes tile 0 and is written directly under `data/`. The earlier rows are written to `divided/0001/` and `divided/0002/` in table order. The flow is also called in this order: tile 0 (the last row), tile 1 (row 1), and tile 2 (row 2).

```bash
data/
├── inputdata/
│   ├── inputdata.zip
│   └── smarttable_imagedata.csv
├── invoice/
│   └── invoice.json          # built from row 3 (the last row)
├── structured/
├── nonshared_raw/
├── divided/
│   ├── 0001/
│   │   ├── invoice/
│   │   │   └── invoice.json  # built from row 1
│   │   ├── structured/
│   │   └── nonshared_raw/
│   └── 0002/
│       ├── invoice/
│       │   └── invoice.json  # built from row 2
│       └── ...
├── logs/
│   └── invoice_org.json      # saved copy of the original invoice
├── tasksupport/
└── temp/
    ├── fsmarttable_imagedata_0000.csv   # row 1
    ├── fsmarttable_imagedata_0001.csv   # row 2
    └── fsmarttable_imagedata_0002.csv   # row 3
```

## Where to read the original invoice

In SmartTable mode, `data/invoice/invoice.json` of tile 0 is overwritten with the values of the last row. So at the start of the run, the Runner saves a copy of the original invoice to `data/logs/invoice_org.json` and passes it to each tile as `invoice_org`. In a flow, `paths.invoice_org` points to this file. In a v1 callback, `resource_paths.invoice_org` does. Magic variables `${invoice:...}` also read values from this original invoice.

The copy is saved in a location separate from `data/temp/`, where the zip is extracted. Even if the zip contains a file named `invoice_org.json`, the copy is not overwritten.

:::note[Differences from v1]
In v1.7.1, `invoice_org` pointed to `data/invoice/invoice.json`, and no copy was saved. So the second and later tiles could not read the original invoice, and `${invoice:...}` was replaced with the values of tile 0's row. In v2, both entry points use `data/logs/invoice_org.json`.
:::

## Registering the table file itself in RDE

By default, the table file is not registered in RDE. Set `smarttable.save_table_file: true` in the settings to register it.

```yaml title="data/tasksupport/rdeconfig.yaml"
smarttable:
  save_table_file: true
```

In this case, the original table file is registered in `divided/0001`, and the data from row 1 onward shifts to start at `divided/0002`. The data from the last row still goes directly under `data/`. The `@flow` function is not called for the tile that registers the table file.

:::note[Behavior since v1.7]
The behavior of `rawfiles`, `smarttable_rawfile`, and `save_table_file` in this section came with a change in v1.7.0, and v2 keeps it as is. Before v1.7.0, the per-row CSV was the first element of `rawfiles`, and the accessor was named `smarttable_rowfile`. In `RdeOutputResourcePath` of the v1 entry point, the old name `smarttable_rowfile` remains as a deprecated alias that raises a `DeprecationWarning`.
:::

## Automatic clearing of sample fields (new sample registration)

In SmartTableInvoice mode, the invoice is built from the original `invoice.json` and partly overwritten with each row's values. So if you specify no `sample` columns, the sample information from the original `invoice.json` stays as is.

Given this, a row that has a value in the `sample/names` column and no valid value in the `sample/sampleId` column is treated as intended to register a new sample. In this case, the fields of the dummy sample carried over from the original `invoice.json` are cleared automatically.

### Decision rules

| SmartTable columns | Interpretation | Behavior |
| --- | --- | --- |
| `sample/names` only | New sample registration | Clears the dummy `sampleId` and other fields |
| `sample/names` + empty `sample/sampleId` | New sample registration | Clears as when `sample/sampleId` is not given |
| `sample/names` + `sample/sampleId` with a value | Reference to an existing sample | Does not clear |
| No `sample/names` | No intent to register a sample | Keeps the sample information from the original `invoice.json` |

> A `sample/sampleId` that contains only whitespace, not only an empty string, is also treated as having no value.

### Fields that are cleared

| Field | Value after clearing | Notes |
| --- | --- | --- |
| `sample.sampleId` | `null` | Marks a new sample |
| `sample.description` | `null` | Resets the dummy sample's description |
| `sample.composition` | `null` | Resets the dummy sample's composition |
| `sample.referenceUrl` | `null` | Resets the dummy sample's reference URL |
| `sample.generalAttributes[*].value` | `null` | Keeps the structure (`termId`) and clears only the value |
| `sample.specificAttributes[*].value` | `null` | Keeps the structure (`classId` + `termId`) and clears only the value |
| `sample.ownerId` | Set to `basic.dataOwnerId` automatically | Applies the existing rule |

### Relation to blank cells

If you work with a fixed header, columns such as `sample/sampleId`, `sample/description`, and `sample/generalAttributes.<termId>` are always present, and only the cells may be blank.

For a row judged to be a new sample registration, the following structure is kept even when these blank columns are present.

- `sample.sampleId`, `sample.description`, `sample.composition`, and `sample.referenceUrl` keep their keys, and their values become `null`.
- `sample.generalAttributes[*]` and `sample.specificAttributes[*]` keep their array entries, and each gets `value: null`.

On the other hand, in a row that refers to an existing sample with a valid value in `sample/sampleId`, a blank cell is treated as an instruction to clear that field.

### Examples

```csv
# Only sample/names given (no sample/sampleId) -> treated as a new sample
basic/dataName,sample/names
Experiment data 1,Sample A
```

Even if the original `invoice.json` has a `sampleId` or a `description`, all of them are cleared and the row is registered as a new sample.

```csv
# With a fixed header, sample columns that are blank keep the structure for a new sample
basic/dataName,sample/names,sample/sampleId,sample/description,sample/generalAttributes.3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e
Experiment data 1,Sample A,,,
```

`sample.sampleId` and `sample.description` are not removed but become `null`, and the matching general attribute entry also remains in the form `{"termId": "...", "value": null}`.

```csv
# sample/sampleId given explicitly -> treated as a reference to an existing sample, not cleared
basic/dataName,sample/names,sample/sampleId
Experiment data 2,Sample B,12345678-abcd-ef01-2345-6789abcdef01
```

The `sampleId` is kept, and the row is registered as a reference to an existing sample. If the same row has blank columns such as `sample/description`, those fields are cleared as usual.

## What stays the same with the v1 entry point

With a v1-style callback, how the table is read, how rows map to tiles, how the invoice and `metadata.json` are built, and the output directories are the same. The callback receives the per-row CSV in `resource_paths.smarttable_rawfile` and the user data files in `resource_paths.rawfiles`. The differences are the mode priority (the table file takes priority over the setting) and that the pre-check of the table is not performed.

## Next steps

- [What is MultiDataTile mode](/rdetoolkit/en/usage/mode/mode_multidatatile)
- Check how to write `metadata-def.json` in [Schema files](/rdetoolkit/en/usage/metadata_definition_file)
- [Accessing directory paths in a structuring process](/rdetoolkit/en/usage/structured_process/rdepath)
