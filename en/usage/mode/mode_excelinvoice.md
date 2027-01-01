---
title: What is ExcelInvoice mode
slug: usage/mode/mode_excelinvoice
sidebar:
  label: ExcelInvoice mode
---

ExcelInvoice mode registers many data items at once, using several invoices written in an Excel file. It suits you if you want to register, in one go, data whose sample information or experimental conditions differ for each item. Think of it as Invoice mode registrations bundled together, one per Excel row. The Runner treats one Excel row as one tile and calls the `@flow` function for each row.

## Features

- You write several invoices in one Excel file and register the data in one go.
- You can change the sample information and experimental conditions for each row.
- If you have `invoice.schema.json`, a command creates the Excel template for you.

## When to use it

- When you run many experiments of the same kind and the sample information or conditions differ for each data item

## How to enable it

Put an Excel file whose name ends with `_excel_invoice` (`*_excel_invoice.xlsx`) in `inputdata`, and the mode becomes ExcelInvoice. No change to the settings file is needed.

With the flow entry point, if you set `system.extended_mode` explicitly to another mode (such as `invoice`) and put an ExcelInvoice Excel file in place, the run stops with error 1005 (`ModeInputConflict`). Do not write `extended_mode`, or write `excelinvoice`. If you write `excelinvoice` and there is no Excel file, you get error 1008. With the v1 callback entry point, the Excel file takes priority over the setting as before, and if you set `extended_mode` explicitly, warning W1001 is emitted. For the detailed rules, see [Data registration modes overview](/rdetoolkit/en/usage/mode/mode#how-the-mode-is-decided).

## Create the Excel file

ExcelInvoice mode assumes that `invoice.schema.json` exists. The following command creates an ExcelInvoice template file.

```shell title="Unix/macOS"
python3 -m rdetoolkit new excelinvoice <invoice.schema.json path> -o <save file path> -m <file or folder>

# Example
python3 -m rdetoolkit new excelinvoice template/tasksupport/invoice.schema.json
```

```powershell title="Windows"
py -m rdetoolkit new excelinvoice <invoice.schema.json path> -o <save file path> -m <file or folder>

# Example
py -m rdetoolkit new excelinvoice template/tasksupport/invoice.schema.json
```

If you omit `-o`, the command creates `template_excel_invoice.xlsx` in the current directory. The name you give to `-o` must end with `_excel_invoice.xlsx`. Otherwise, the command stops with exit code 1. If a file with the same name exists, the command overwrites it. `-m` is `file` (the default) or `folder`. It decides whether each row maps to one file or to one folder. For the difference, see [What are file mode and folder mode](/rdetoolkit/en/usage/config/file_folder_mode).

The command creates an Excel file like the one below. Write data from row 5. Each row is registered as one tile. In each row, write the invoice content you want to register for that tile.

![excelinvoice_format](/rdetoolkit/blume-assets/content/img/excelinvoice_format.png)

If Excel rows fill in required invoice items, the content of `data/invoice/invoice.json` is not validated before the flow is called. Each tile's invoice, which reflects the row values, is validated against `invoice.schema.json` at the end.

:::warning
If the UUID of the data registrant (NIMS user UUID), or the sample UUID when you refer to an existing sample, is wrong, registration can fail.
:::

### Finding your user UUID on RDE

Log in to [https://rde.nims.go.jp/rde/datasets](https://rde.nims.go.jp/rde/datasets) and click your user name at the top right of the screen. When your user information appears, the string after `users/` in the URL is your UUID.

![UserUUID](/rdetoolkit/blume-assets/content/img/rde_user_uuid.png)

### Finding a sample UUID on RDE

You can find the UUID on the sample information page.

![SampleUUID](/rdetoolkit/blume-assets/content/img/rde_sample_uuid.png)

## Preparing the input files

Along with the Excel file, prepare a zip file that holds the data files. In file mode, put files in the zip whose names match the file names you wrote in column A of the Excel file.

> The files are an example.

```bash
files.zip
├── sample1.data
├── sample2.data
└── sample3.data
```

`inputdata` can hold only one ExcelInvoice Excel file and one zip. You can also run with only the Excel file and no zip. In that case, each tile's `rawfiles` is empty.

## Writing the flow

Each tile's `paths.rawfiles` contains only the files for that row. In file mode, that is one file per row. In folder mode, it is all the files in that row's folder. The `@flow` function works when written the same way as in Invoice mode.

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.types import InputPaths, IterationInfo, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, info: IterationInfo) -> None:
    # info.index is the position of the Excel data row (starting at 0)
    for src in paths.rawfiles:
        out.write_bytes("struct", f"{src.stem}.txt", src.read_bytes())


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

The Runner writes each row's invoice to the tile's `invoice/invoice.json`. The flow does not need to read the invoice values.

### Directory structure

Put the Excel file and the zip file in `inputdata`.

```bash
data/
├── inputdata/
│   ├── files.zip
│   └── experiment_excel_invoice.xlsx
├── invoice/
└── tasksupport/
```

After the run, it looks like this. The data from the first Excel row goes directly under `data/`. The second and later rows go to `divided/0001/`, `divided/0002/`, and so on.

```bash
data/
├── inputdata/
│   ├── files.zip
│   └── experiment_excel_invoice.xlsx
├── invoice/
│   └── invoice.json      # invoice for row 1
├── structured/
├── meta/
├── nonshared_raw/
│   └── sample1.data
├── divided/
│   ├── 0001/
│   │   ├── invoice/
│   │   │   └── invoice.json  # invoice for row 2
│   │   ├── structured/
│   │   ├── meta/
│   │   └── nonshared_raw/
│   │       └── sample2.data
│   └── 0002/
│       └── ...           # row 3
├── logs/
├── tasksupport/
└── temp/                 # where the zip is extracted
```

## How rows map to files in the zip

In file mode (the column A heading is `name`), the Runner looks in the zip for the file whose name matches the file name in column A of each row, and assigns it to that row. Only the file name is compared. Folders in the zip are ignored. If the zip has two or more files with the same name, the Runner cannot decide which one to assign, so you get an error.

In folder mode, rows and folders map by position. The folder names in column A are used only to reorder the folders. So a folder with the name you wrote in column A is not always assigned to that row.

### How folders are assigned to rows

1. Make one group for each folder that contains files, and sort the groups by path. A parent folder comes before its child folders.
2. For the first file in each group, take the elements of its relative path in the zip (folder names and file name). Check column A of the Excel file from the top row down, and give the group the number of the first row that exactly matches one of the elements (case-sensitive). If no row matches, give the group a number after all rows.
3. Sort the groups by that number. Groups with the same number keep the order from step 1.
4. Assign the sorted groups to the Excel rows from the top.

### How column A affects the assignment

| State of column A | Result |
| --- | --- |
| Each folder's path contains exactly one of the names, and the names differ for each folder | Each row gets the folder whose name matches. This holds even if you reorder the Excel rows |
| All names differ, but a name also appears in another folder's path (an ancestor folder name or a file name) | That folder gets the number of the highest row among the names in its path (see the example below) |
| No row matches | Folders are assigned from the top row in path order |
| The same name is in several rows | The folders that match the name get the same number and are assigned in path order |
| You write the name of a parent folder | The child folders' paths also contain the parent name, so parent and child get the same number. If a row with the child's name is higher, the child gets that row's number |
| Only some rows do not match | Matched folders come first and unmatched folders after them, assigned by position. For example, with folders `a` and `b` and column A `missing`, `a` in that order, row 1 gets `a` and row 2 gets `b` |

Here is an example of a nested zip.

```text
files.zip
└── parent/
    ├── root.txt
    ├── a/
    │   └── a.txt
    └── b/
        └── b.txt
```

If column A is `parent`, `b`, `a` from the top, the paths of all three groups contain `parent`, so all of them get the number of row 1 and are assigned in path order (`parent/`, `parent/a/`, `parent/b/`). Row 1 gets `root.txt`, row 2 (`b`) gets `a/a.txt`, and row 3 (`a`) gets `b/b.txt`. The file in the parent folder (`root.txt`) forms a group separate from the files in the child folders and is paired with the invoice of the matching row.

### A layout that maps reliably

Put each row's folder directly under the zip root without nesting, and write that folder name in column A. Make sure the folder names do not overlap with other folder or file names in the zip. Under these conditions, each row gets the folder whose name matches.

You can check the mapping before you register with `rdetoolkit run REF --validate-only --explain`.

```text
Mode: excelinvoice
Reasons: unique_file_evidence
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 2 (workbook_order)
  0: files.zip!/b/2.txt
  1: files.zip!/a/1.txt
```

With `--format json`, the output includes each tile's `input_names` (the assigned files) and `source_row` (the number of the Excel data row, starting at 1). The preview and the actual run build the same mapping from the same input.

If the number of folders does not match the number of rows, you get an error. However, if the zip has only one folder that contains files, that folder's files go into every row.

These rules are the same as in v1, with one difference. v1 also compared against the elements of the absolute path of the extraction location, so a name in column A that equals part of that location, such as `data` or `temp`, matched every folder. v2 compares only against the relative path in the zip, so such names are treated as not matching.

## Common errors

With the flow entry point, the Runner checks the Excel file and the zip before it processes any tile. If there is a problem, it stops without registering any row. With the v1 callback entry point, you get the traditional messages (error code 1 and so on).

| Situation | Flow entry point | v1 callback entry point |
| --- | --- | --- |
| The Excel file has no data rows | 4004 (`EmptyExcelInvoice`) | 999 |
| A file in column A is not in the zip, or several files have the same name | 4006 (`InputPlanningFailed`, for example `Workbook row 2 requires one unique archive filename`) | 1 (`ERROR: raw file not found: <file name>`) |
| The number of folders does not match the number of rows | 4006 (`... row count does not match archive groups`) | 1 (`Error! The input file and the description in the ExcelInvoice are not consistent.`) |
| `inputdata` has files other than the Excel file and the zip | 4006 (`ExcelInvoice accepts only its workbook and optional archive`) | 1 (`ERROR: input file should be EXCEL or ZIP file`) |

With the flow entry point, the run also stops before registration with error 1007 (`AmbiguousModeInput`) if there are two or more ExcelInvoice Excel files, if there are two or more zips, or if the zip has folder or file names that differ only in letter case, or unsafe paths such as ones that contain `..`.

Here is an example for an Excel file with no data rows.

```text title="data/job.failed"
ErrorCode=4004
ErrorMessage=The Excel invoice has no data rows. Remediation: Add at least one data row to the Excel invoice, then rerun.
```

### The UUID is not specified correctly

If the data registrant UUID or the sample UUID is wrong, registration fails. Check the UUIDs on RDE.

### The invoice content does not match the schema

The invoice built from each row is validated against `invoice.schema.json`. If validation fails, for example because a required field is missing, you get `ErrorCode=4001` (`InvoiceSchemaInvalid`), and `job.failed` names the field that failed.

### The Excel file is not recognized as an ExcelInvoice

An Excel file is not recognized as an ExcelInvoice file if its name is like the following.

- The name does not end with `_excel_invoice` (the check uses the part without the extension)
- There is an extra string at the end (`_excel_invoice(1).xlsx`, `_excel_invoice copy.xlsx`, and so on)

### The zip contains unneeded files

System files such as macOS `.DS_Store` and `__MACOSX` are removed before processing, but do not put unneeded files in the zip.

## What stays the same with the v1 entry point

With a v1-style callback, how the file is recognized, how rows map to files and folders, and the output directories are the same. What changes is the mode priority (the Excel file takes priority over the setting) and the error codes and messages in the table above.

## Next steps

- Check the zip layout in [What are file mode and folder mode](/rdetoolkit/en/usage/config/file_folder_mode)
- [SmartTable mode](/rdetoolkit/en/usage/mode/mode_smarttableinvoice)
- [How to handle errors](/rdetoolkit/en/usage/structured_process/errorhandling)
