---
title: What are file mode and folder mode
slug: usage/config/file_folder_mode
sidebar:
  label: File/folder mode
---

## Purpose

ExcelInvoice mode has two variants. File mode maps each Excel row to one file. Folder mode maps each row to one folder. This page explains how the two differ, how the variant is decided, and how to build the zip.

## Comparing the two modes

| Item | File mode | Folder mode |
| --- | --- | --- |
| What one row maps to | One file in the zip | One folder in the zip |
| What you write in column A of the Excel file | File name (including the extension) | Folder name |
| Heading in row 3 of column A | `name` | `data_folder` |
| Each tile's `rawfiles` | That one file | All files in that folder |
| Suited data | Data where one item fits in one file | A set of data files, settings files, images, and so on |

## How the mode is decided

Which mode runs is decided by the headings in column A of the ExcelInvoice file, not by the zip content. If row 2 of column A is `data_file_names` and row 3 is `name`, it is file mode. Otherwise (row 3 is `data_folder`), it is folder mode.

These headings are set by the `-m` option of `rdetoolkit new excelinvoice` when you create the template.

```shell
# File mode template (default)
python3 -m rdetoolkit new excelinvoice template/tasksupport/invoice.schema.json -m file

# Folder mode template
python3 -m rdetoolkit new excelinvoice template/tasksupport/invoice.schema.json -o folder_excel_invoice.xlsx -m folder
```

```mermaid
flowchart TD
    A[Check the column A headings of the ExcelInvoice] --> B{Row 2 data_file_names, row 3 name}
    B -->|Yes| C[File mode: 1 row = 1 file]
    B -->|No| D[Folder mode: 1 row = 1 folder]
```

## File mode

### Writing the Excel file

Row 3 of column A is `name`. From row 5 on, write in column A the names of the files you put in the zip, including the extension.

![filemode_excelinvoice](/rdetoolkit/blume-assets/content/img/filemode_excelinvoice.png)

### Example zip layout

```text
experiment_data.zip
├── sample001.csv
├── sample002.csv
└── sample003.csv
```

Files are matched by file name only. Folders in the zip are ignored. If a file named in column A is not in the zip, or if the zip has two or more files with the same name, the run fails. With the flow entry point, you get error 4006 (for example `Workbook row 2 requires one unique archive filename`) before any row is registered. With the v1 callback entry point, you get `ERROR: raw file not found: <file name>`.

### Result

If you write `sample001.csv`, `sample002.csv`, and `sample003.csv` in that order in the Excel file, they are registered as follows.

```text
data/
├── nonshared_raw/
│   └── sample001.csv      # row 1
├── structured/
└── divided/
    ├── 0001/              # row 2
    │   ├── nonshared_raw/
    │   │   └── sample002.csv
    │   └── structured/
    └── 0002/              # row 3
        ├── nonshared_raw/
        │   └── sample003.csv
        └── structured/
```

Where input files are copied (`raw/` or `nonshared_raw/`) is decided by the `system.save_raw` and `system.save_nonshared_raw` settings. The example above uses the default settings.

## Folder mode

### Writing the Excel file

Row 3 of column A is `data_folder`. From row 5 on, write the folder names in the zip in column A.

![foldermode_excelinvoice](/rdetoolkit/blume-assets/content/img/foldermode_excelinvoice.png)

### Example zip layout

```text
experiment_data.zip
├── experiment_001/
│   ├── data.csv
│   ├── config.json
│   └── image.png
├── experiment_002/
│   ├── data.csv
│   ├── config.json
│   └── image.png
└── experiment_003/
    ├── data.csv
    ├── config.json
    └── image.png
```

Each folder that contains files becomes one tile. Folders map to rows by position. The folder names in column A are used only to reorder the folders. If you put the folders directly under the zip root, as in the example above, and write each folder name in column A, each row gets the folder whose name matches. For the rules for nested folders and for names in column A that do not match, see ["How rows map to files in the zip" in ExcelInvoice mode](/rdetoolkit/en/usage/mode/mode_excelinvoice#how-rows-map-to-files-in-the-zip).

If the number of folders does not match the number of Excel rows, you get an error (4006 with the flow entry point, `Error! The input file and the description in the ExcelInvoice are not consistent.` with the v1 callback entry point). However, if the zip has only one folder that contains files, that folder's files go into every row.

If the zip has folder or file names that differ only in case (such as `folder1` and `Folder1`), the flow entry point stops with error 1007 (`AmbiguousModeInput`) before registration. This prevents zips that cannot be extracted on Windows.

### Result

```text
data/
├── nonshared_raw/            # experiment_001 (row 1)
│   ├── config.json
│   ├── data.csv
│   └── image.png
├── structured/
└── divided/
    ├── 0001/                 # experiment_002 (row 2)
    │   ├── nonshared_raw/
    │   │   ├── config.json
    │   │   ├── data.csv
    │   │   └── image.png
    │   └── structured/
    └── ...
```

## Handling in the flow

You write the `@flow` function the same way in both modes. The Runner calls the `@flow` function for each tile and passes that tile's files in `paths.rawfiles`. You do not need to walk `data/divided` yourself, as v1 structuring processes did.

In file mode, `rawfiles` has one element. In folder mode, the files in the folder come in name order, so pick the file you need by extension or similar.

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    csv_files = [src for src in paths.rawfiles if src.suffix == ".csv"]
    json_files = [src for src in paths.rawfiles if src.suffix == ".json"]
    df = read_csv_with_header(csv_files[0])
    if json_files:
        print(f"Settings file: {json_files[0].name}")
    save_csv(df, out, csv_files[0].name)


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

This example handles one CSV in file mode, and the CSV and JSON in the folder in folder mode.

With the v1 entry point (`run(custom_dataset_function=...)`) too, the way the mode is decided and the way files are assigned to tiles are the same. The callback receives the tile's files in `resource_paths.rawfiles`.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| It does not run in the mode you expected | The headings in rows 2 and 3 of column A of the ExcelInvoice (`data_file_names` / `name`, or `data_folder`) |
| 4006 `requires one unique archive filename`, or `ERROR: raw file not found` | Whether the file names in column A match the file names in the zip, including the extension. Whether the zip has several files with the same name |
| 4006 `row count does not match archive groups`, or `Error! The input file and the description in the ExcelInvoice are not consistent.` | The number of folders in the zip and the number of Excel data rows |
| A duplicate name error such as 1007 `Colliding archive directory names` | Whether there are folder or file names that differ only in case |
| Folders are not assigned to the rows you expected | Check each tile's input files with `rdetoolkit run REF --validate-only --explain` |
| A tile failed | `data/job.failed` and `data/logs/run_report_<run_id>.json` |

System files in the zip such as `.DS_Store`, `__MACOSX`, and `Thumbs.db` are removed after extraction.

## Next steps

- Check how to create the Excel file in [ExcelInvoice mode](/rdetoolkit/en/usage/mode/mode_excelinvoice)
- [What are data registration modes](/rdetoolkit/en/usage/mode/mode)
- Check the `divided` directory specification in [Supported directories](/rdetoolkit/en/usage/structured_process/directory)
