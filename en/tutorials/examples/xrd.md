---
title: Build a structuring process for XRD data
slug: tutorials/examples/xrd
sidebar:
  label: XRD
---

In this tutorial, you build from scratch a structuring process that registers RAS files from a Rigaku X-ray diffractometer (XRD) in RDE. You use a real measurement file and implement, step by step, reading the input file, extracting metadata, and writing a CSV and a graph.

It helps to go through [Build a structuring process from scratch with v2](/rdetoolkit/en/tutorials/first-flow) first, so that you know how `@flow` and `@node` are written. It takes about 30 minutes. The output on this page is from rdetoolkit 2.0.1. Run IDs, timestamps, and durations change on every run.

Before you start, install rdetoolkit with `pip install rdetoolkit`. For details, see [Installation](/rdetoolkit/en/installation).

## The data

### Acknowledgment for the data

The sample data on this page is published by the "NIMS Materials Data Conversion Tools (M-DaC)" project of the National Institute for Materials Science (NIMS).

- Data provider: National Institute for Materials Science (NIMS)
- Project: NIMS Materials Data Conversion Tools (M-DaC) for XRD
- Repository: [nims-mdpf/M-DaC_XRD](https://github.com/nims-mdpf/M-DaC_XRD)
- License: the source code is under the MIT License. For the terms of use of the sample data, follow "Terms of Use and License" in the repository.
- Citation: H. Nagao, S. Matsunami, M. Suzuki, and H. Yoshikawa: "NIMS Materials Data Conversion Tools (M-DaC) ver 1.1"

This page uses `source/XRD_RIGAKU.ras` at commit `1a5c1ef1ddd6947530c9a624562d90464e2a325d`.

### Structure of a RAS file

A RAS file is a text file written by Rigaku X-ray diffractometers such as SmartLab. `XRD_RIGAKU.ras` has two parts.

- Header: from `*RAS_HEADER_START` to `*RAS_HEADER_END`. Each line holds one item in the form `*ITEM_NAME "value"`: measurement conditions, the instrument, and the sample. This file has 466 items.
- Measurement data: from `*RAS_INT_START` to `*RAS_INT_END`. Each line is one point with three space-separated columns: the angle 2θ, the count, and the attenuation correction factor. This file has 3501 points from 25° to 60° in steps of 0.01°.

The beginning and the end of the file look like this. Lines end with CRLF.

```text
*RAS_DATA_START
*RAS_HEADER_START
*DISP_LINE_COLOR "4294901760"
*FILE_COMMENT "XRD example"
*FILE_MD5 ""
*FILE_MEMO "Rigaku XRD memo"
*FILE_OPERATOR "English"
...
*MEAS_SCAN_UNIT_X "deg"
*MEAS_SCAN_UNIT_Y "counts"
*RAS_HEADER_END
*RAS_INT_START
25.0000 13.0000 1.0000
25.0100 7.0000 1.0000
25.0200 12.0000 1.0000
...
60.0000 2.0000 1.0000
*RAS_INT_END
*RAS_DATA_END
*DSC_DATA_END
```

## What you build and the steps

The structuring process takes one RAS file and writes the following files.

| Output | Content | Nodes |
|---|---|---|
| `meta/metadata.json` | Metadata taken from the header | `build_meta`, `save_meta` (built-in) |
| `structured/XRD_RIGAKU.csv` | A two-column CSV of angle and intensity (one header row) | `save_csv` (built-in) |
| `main_image/XRD_RIGAKU.png` | A graph with 2θ on the x axis and intensity on the y axis | `plot_lines` (built-in) |

rdetoolkit has no reader for RAS files, so the only node you write yourself is `parse_ras`, which splits the file into the header and the measurement data. Everything else is a call to a built-in node. The list of built-in nodes is in [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes).

This page proceeds in the following order.

1. Decide the metadata to extract and the invoice fields
2. Create the project and put the files in place
3. Read the input file
4. Extract the metadata
5. Write the CSV
6. Draw the graph
7. Put everything together
8. Check, run, and look at the output
9. Write the measurement date into the invoice (advanced)

## 1. Decide the metadata to extract and the invoice fields

Before you write the structuring process, decide two files of the dataset template.

- `metadata-def.json`: the definition of the metadata that you take from the input file and write to `metadata.json`.
- `invoice.schema.json`: the fields of the invoice that people fill in when they register data. They become the input fields of the registration screen.

This page uses items chosen in advance for this tutorial. When you make a template for your own instrument, choose the items that you want to keep. The format is described in [Schema files](/rdetoolkit/en/usage/metadata_definition_file).

### metadata-def.json

From the 466 header items of the RAS file, 19 items were chosen from three points of view.

| Point of view | Items |
|---|---|
| Measurement conditions | Tube voltage, tube current, X-ray target, wavelengths Kα1 and Kα2, scan start and stop angles, step, scan speed, scan mode |
| Sample | Sample name, comment, memo, operator, user group |
| Time and traceability | Scan start and end times, data count, file version |

{/* test: metadata-def */}
```json title="metadata-def.json"
{
    "meas_cond_xg_voltage": {
        "name": {"ja": "管電圧", "en": "Tube voltage"},
        "schema": {"type": "number"},
        "unit": "$HW_XG_VOLTAGE_UNIT",
        "order": 1,
        "originalName": "MEAS_COND_XG_VOLTAGE"
    },
    "meas_cond_xg_current": {
        "name": {"ja": "管電流", "en": "Tube current"},
        "schema": {"type": "number"},
        "unit": "$HW_XG_CURRENT_UNIT",
        "order": 2,
        "originalName": "MEAS_COND_XG_CURRENT"
    },
    "hw_xg_target_name": {
        "name": {"ja": "X 線源のターゲット", "en": "X-ray target"},
        "schema": {"type": "string"},
        "order": 3,
        "originalName": "HW_XG_TARGET_NAME"
    },
    "hw_xg_wave_length_alpha1": {
        "name": {"ja": "波長 Kα1", "en": "Wavelength Kalpha1"},
        "schema": {"type": "number"},
        "unit": "$HW_XG_WAVE_LENGTH_UNIT",
        "order": 4,
        "originalName": "HW_XG_WAVE_LENGTH_ALPHA1"
    },
    "hw_xg_wave_length_alpha2": {
        "name": {"ja": "波長 Kα2", "en": "Wavelength Kalpha2"},
        "schema": {"type": "number"},
        "unit": "$HW_XG_WAVE_LENGTH_UNIT",
        "order": 5,
        "originalName": "HW_XG_WAVE_LENGTH_ALPHA2"
    },
    "meas_scan_start": {
        "name": {"ja": "測定開始角度", "en": "Scan start"},
        "schema": {"type": "number"},
        "unit": "$MEAS_SCAN_UNIT_X",
        "order": 6,
        "originalName": "MEAS_SCAN_START"
    },
    "meas_scan_stop": {
        "name": {"ja": "測定終了角度", "en": "Scan stop"},
        "schema": {"type": "number"},
        "unit": "$MEAS_SCAN_UNIT_X",
        "order": 7,
        "originalName": "MEAS_SCAN_STOP"
    },
    "meas_scan_step": {
        "name": {"ja": "測定ステップ", "en": "Scan step"},
        "schema": {"type": "number"},
        "unit": "$MEAS_SCAN_UNIT_X",
        "order": 8,
        "originalName": "MEAS_SCAN_STEP"
    },
    "meas_scan_speed": {
        "name": {"ja": "測定速度", "en": "Scan speed"},
        "schema": {"type": "number"},
        "unit": "$MEAS_SCAN_SPEED_UNIT",
        "order": 9,
        "originalName": "MEAS_SCAN_SPEED"
    },
    "meas_scan_mode": {
        "name": {"ja": "測定モード", "en": "Scan mode"},
        "schema": {"type": "string"},
        "order": 10,
        "originalName": "MEAS_SCAN_MODE"
    },
    "file_sample": {
        "name": {"ja": "試料名", "en": "Sample name"},
        "schema": {"type": "string"},
        "order": 11,
        "originalName": "FILE_SAMPLE"
    },
    "file_comment": {
        "name": {"ja": "コメント", "en": "Comment"},
        "schema": {"type": "string"},
        "order": 12,
        "originalName": "FILE_COMMENT"
    },
    "file_memo": {
        "name": {"ja": "メモ", "en": "Memo"},
        "schema": {"type": "string"},
        "order": 13,
        "originalName": "FILE_MEMO"
    },
    "file_operator": {
        "name": {"ja": "測定者", "en": "Operator"},
        "schema": {"type": "string"},
        "order": 14,
        "originalName": "FILE_OPERATOR"
    },
    "file_usergroup": {
        "name": {"ja": "ユーザーグループ", "en": "User group"},
        "schema": {"type": "string"},
        "order": 15,
        "originalName": "FILE_USERGROUP"
    },
    "meas_scan_start_time": {
        "name": {"ja": "測定開始時刻", "en": "Scan start time"},
        "schema": {"type": "string", "format": "date-time"},
        "order": 16,
        "originalName": "MEAS_SCAN_START_TIME"
    },
    "meas_scan_end_time": {
        "name": {"ja": "測定終了時刻", "en": "Scan end time"},
        "schema": {"type": "string", "format": "date-time"},
        "order": 17,
        "originalName": "MEAS_SCAN_END_TIME"
    },
    "meas_data_count": {
        "name": {"ja": "データ点数", "en": "Data count"},
        "schema": {"type": "integer"},
        "order": 18,
        "originalName": "MEAS_DATA_COUNT"
    },
    "file_version": {
        "name": {"ja": "ファイルバージョン", "en": "File version"},
        "schema": {"type": "string"},
        "order": 19,
        "originalName": "FILE_VERSION"
    }
}
```

The definition uses two features that later steps rely on.

- `originalName`: the name of the item in the input file. If you write the RAS header name (such as `MEAS_COND_XG_VOLTAGE`) here, you only have to pass the header as a dictionary, and the built-in node `build_meta` maps it to the definition keys. You do not need code that renames the keys.
- `"unit": "$HW_XG_VOLTAGE_UNIT"`: a unit that starts with `$` means "use another item of the passed values as the unit". The RAS file holds the unit of the tube voltage in its header, as in `HW_XG_VOLTAGE_UNIT "kV"`, so the unit also comes from the file.

### invoice.schema.json

The invoice holds information that is not in the file and that the person registering the data types in. Here the custom information (`custom`) has two fields: the measurement temperature and the measurement date. In the advanced step at the end, the measurement date is filled in from the RAS file. `generalAttributes` of the sample information (`sample`) lists general sample items that RDE provides, selected by term ID (`termId`).

{/* test: invoice-schema */}
```json title="invoice.schema.json"
{
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "myproject/XRD/project",
    "description": "固有情報と試料情報のスキーマ",
    "type": "object",
    "required": ["custom", "sample"],
    "properties": {
        "custom": {
            "type": "object",
            "label": {"ja": "固有情報", "en": "Specific Information"},
            "required": [],
            "properties": {
                "measurement_temperature": {
                    "type": "number",
                    "label": {"ja": "測定温度", "en": "Measurement Temperature"},
                    "options": {"unit": "C"}
                },
                "measurement_date": {
                    "type": "string",
                    "format": "date",
                    "label": {"ja": "測定日", "en": "Measurement Date"}
                }
            }
        },
        "sample": {
            "type": "object",
            "label": {"ja": "試料情報", "en": "Sample Information"},
            "required": ["names"],
            "properties": {
                "generalAttributes": {
                    "type": "array",
                    "items": [
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "e2d20d02-2e38-2cd3-b1b3-66fdb8a11057"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "efcf34e7-4308-c195-6691-6f4d28ffc9bb"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "7cc57dfb-8b70-4b3a-5315-fbce4cbf73d0"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "1e70d11d-cbdd-bfd1-9301-9612c29b4060"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "5e166ac4-bfcd-457a-84bc-8626abe9188f"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "0d0417a3-3c3b-496a-b0fb-5a26f8a74166"}}}
                    ]
                }
            }
        }
    }
}
```

To check the customized input fields on your machine, you can use [template_viewer](https://github.com/nims-mdpf/RDE_datasettemplate-schemafile-make-tool/tree/main/template_viewer).

## 2. Create the project and put the files in place

### Create the project

Run `rdetoolkit init` in a working directory.

{/* test: init */}
```bash
mkdir xrd-tutorial
cd xrd-tutorial
rdetoolkit init
```

The code of the structuring process goes in `container/`, and the inputs and outputs for local runs go in `container/data/`. For the list of created files and their roles, see [Build a structuring process from scratch with v2](/rdetoolkit/en/tutorials/first-flow).

### Put the input file in place

Download `XRD_RIGAKU.ras` into `container/data/inputdata/`. You can also save it from [the M-DaC_XRD page](https://github.com/nims-mdpf/M-DaC_XRD/blob/1a5c1ef1ddd6947530c9a624562d90464e2a325d/source/XRD_RIGAKU.ras) in a browser.

{/* no-test: downloads a file from the network; the test places the same file from disk */}
```bash
curl -L -o container/data/inputdata/XRD_RIGAKU.ras https://raw.githubusercontent.com/nims-mdpf/M-DaC_XRD/1a5c1ef1ddd6947530c9a624562d90464e2a325d/source/XRD_RIGAKU.ras
```

### Put the template files in place

Put the two files from step 1 in `container/data/tasksupport/`. Overwrite the files with the same names that `init` created.

Next, overwrite the invoice itself, `container/data/invoice/invoice.json`, with the following content. When data is registered in RDE, this file is made from what was entered on the registration screen. For local runs, you use one that you write yourself. Leave the measurement date (`measurement_date`) empty (`null`) for now.

{/* test: invoice */}
```json title="container/data/invoice/invoice.json"
{
    "datasetId": "",
    "basic": {
        "dateSubmitted": "",
        "dataOwnerId": "00000000000000000000000000000000000000000000000000000000",
        "dataName": "XRD_RIGAKU",
        "instrumentId": null,
        "experimentId": null,
        "description": null
    },
    "custom": {
        "measurement_temperature": 25.0,
        "measurement_date": null
    },
    "sample": {
        "sampleId": "",
        "names": ["Test Sample"],
        "composition": null,
        "referenceUrl": null,
        "description": null,
        "generalAttributes": [],
        "specificAttributes": [],
        "ownerId": "00000000000000000000000000000000000000000000000000000000"
    }
}
```

Copy the same files to the template that you register in RDE (`template/`) and to `input/`.

{/* test: copy-templates */}
```bash
cp container/data/tasksupport/metadata-def.json container/data/tasksupport/invoice.schema.json template/tasksupport/
cp container/data/invoice/invoice.json input/invoice/
```

Validate the files so far with `rdetoolkit validate all`. Run it in the project root (`xrd-tutorial/`).

{/* test: validate-all */}
```bash
rdetoolkit validate all
```

```text
✓ VALID: /path/to/xrd-tutorial/container/data/tasksupport/invoice.schema.json

✓ VALID: /path/to/xrd-tutorial/container/data/tasksupport/metadata-def.json

✓ VALID: /path/to/xrd-tutorial/template/tasksupport/invoice.schema.json

✓ VALID: /path/to/xrd-tutorial/template/tasksupport/metadata-def.json

✓ VALID: /path/to/xrd-tutorial/input/invoice/invoice.json
```

In the real output, `/path/to` is the absolute path of your working directory.

### Create the configuration file

Move to `container/` and create the configuration file `rdeconfig.yaml` in `data/tasksupport/` with `rdetoolkit new config`.

{/* test: new-config */}
```bash
cd container
rdetoolkit new config -o data/tasksupport
```

```text
Generated rdeconfig.yaml at /path/to/xrd-tutorial/container/data/tasksupport/rdeconfig.yaml
```

It has the following content.

```yaml title="container/data/tasksupport/rdeconfig.yaml"
system:
  save_raw: false
  save_nonshared_raw: true
  magic_variable: false
  save_thumbnail_image: true
  save_invoice_to_structured: false
  extended_mode: null

traceback: # custom traceback settings
  enabled: false
```

Two keys matter in this tutorial. Use the file as it is.

- `save_nonshared_raw: true`: copies the input file to `nonshared_raw/`.
- `save_thumbnail_image: true`: after the flow succeeds, makes a thumbnail in `thumbnail/` from the image in `main_image/`. You do not need to write code for the thumbnail.

For the other keys, see [Configuration file](/rdetoolkit/en/user-guide/config).

## 3. Read the input file

Write a node that splits a RAS file into a dictionary of the header and a table of the measurement data. Create `container/modules/ras.py` with the following content.

{/* test: ras-module */}
```python title="container/modules/ras.py"
import pandas as pd

from rdetoolkit import node

ANGLE = "2theta (deg)"
INTENSITY = "intensity (counts)"


@node
def parse_ras(lines: list[str]) -> tuple[dict[str, str], pd.DataFrame]:
    """RAS ファイルの行を、ヘッダーの辞書と測定データの表に分ける。"""
    header: dict[str, str] = {}
    rows: list[tuple[float, float]] = []
    in_data = False
    for line in lines:
        if line == "*RAS_INT_START":
            in_data = True
        elif line == "*RAS_INT_END":
            break
        elif in_data:
            angle, counts, factor = (float(value) for value in line.split())
            rows.append((angle, counts * factor))
        elif line.startswith("*") and " " in line:
            key, value = line[1:].split(" ", 1)
            header[key] = value.strip('"')
    return header, pd.DataFrame(rows, columns=[ANGLE, INTENSITY])
```

`parse_ras` takes a list of lines, not a file. Opening the file and splitting it into lines is left to the built-in node `read_lines`. `read_lines` detects the encoding and returns the lines with the CRLF line endings removed. When reading the file and interpreting its content are separate, you can test `parse_ras` with a short list of lines.

The header becomes a dictionary: each `*ITEM_NAME "value"` line gives the item name as the key and the value without quotes as the value. Lines without a value, such as `*RAS_HEADER_START`, are skipped. For the measurement data, the intensity is the count multiplied by the attenuation correction factor. Column names that include the unit become the CSV header as they are.

A function with `@node` can be called directly as an ordinary function. Before you put it in a flow, check how it behaves on the real file. Create `container/check_ras.py`.

{/* test: check-ras-script */}
```python title="container/check_ras.py"
from rdetoolkit.nodes import read_lines

from modules.ras import parse_ras

header, df = parse_ras(read_lines("data/inputdata/XRD_RIGAKU.ras"))
print(len(header), "header items")
print(header["FILE_SAMPLE"], header["MEAS_COND_XG_VOLTAGE"], header["MEAS_SCAN_START_TIME"])
print(df.head())
print(len(df), "rows")
```

Run it in `container/`.

{/* test: check-ras */}
```bash
python check_ras.py
```

```text
466 header items
Test Sample 40 11/21/2017 08:32:31
   2theta (deg)  intensity (counts)
0         25.00                13.0
1         25.01                 7.0
2         25.02                12.0
3         25.03                 6.0
4         25.04                 3.0
3501 rows
```

The header has 466 items and the measurement data has 3501 points. All header values are still strings. In the next step, `build_meta` converts them to numbers and date-times. `check_ras.py` is only for this check; you do not use it after this.

### Test parse_ras

`parse_ras` takes a list of lines, so a pytest test only needs to pass a short list of lines. Create `container/tests/test_ras.py`. If pytest is not installed, install it with `pip install "rdetoolkit[testing]"`.

{/* test: test-ras */}
```python title="container/tests/test_ras.py"
from modules.ras import ANGLE, INTENSITY, parse_ras


def test_parse_ras_splits_header_and_data():
    lines = [
        "*RAS_HEADER_START",
        '*FILE_SAMPLE "Test Sample"',
        "*RAS_HEADER_END",
        "*RAS_INT_START",
        "25.00 13 1.0",
        "25.01 7 2.0",
        "*RAS_INT_END",
    ]

    header, df = parse_ras(lines)

    assert header == {"FILE_SAMPLE": "Test Sample"}
    assert df[ANGLE].tolist() == [25.0, 25.01]
    assert df[INTENSITY].tolist() == [13.0, 14.0]
```

The test checks that the `*RAS_HEADER_START` line, which has no value, is skipped, and that the intensity is the count multiplied by the attenuation correction factor. Run it in `container/`.

{/* test: pytest-ras */}
```bash
python -m pytest tests -q
```

```text
.                                                                        [100%]
1 passed in 0.05s
```

[Test your flow and nodes](/rdetoolkit/en/tutorials/testing) shows how to test a whole flow through the Runner, using a temperature CSV as the example.

## 4. Extract the metadata

From here on, the page explains the lines that go in the body of the flow, `container/main.py`, one part at a time. The whole file is shown in step 7.

For the metadata, pass the header dictionary that `parse_ras` returned to the built-in node `build_meta`, and save the result to `meta/metadata.json` with `save_meta`.

{/* test: fragment-meta */}
```python title="container/main.py (excerpt)"
metadata = build_meta(header, paths.tasksupport / "metadata-def.json")
save_meta(metadata, out)
```

`build_meta` takes from the header only the 19 items defined in `metadata-def.json`. It maps the RAS item names with the `originalName` you wrote in step 1, and converts each value according to the type in `schema`. `"40"` becomes the number `40`, and `"11/21/2017 08:32:31"` becomes `2017-11-21T08:32:31` in ISO 8601 form. A unit that starts with `$` is taken from the header item of that name.

`paths` and `out` are the input paths and the output destinations that the flow receives as arguments. `paths.tasksupport` is `data/tasksupport/`, and `out` is the set of output directories such as `meta/` and `structured/`. For details, see [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types).

## 5. Write the CSV

Save the table of measurement data to `structured/` as a CSV whose first line holds the column names. The file name follows the name of the input file.

{/* test: fragment-csv */}
```python title="container/main.py (excerpt)"
save_csv(df, out, f"{source.stem}.csv")
```

By default, `save_csv` writes the column names on the first line and does not write the row numbers (index) of the table. The column names are `2theta (deg)` and `intensity (counts)`, given in `parse_ras`. The arguments that change the number format or the encoding are in [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes#saving-structured-data).

## 6. Draw the graph

Save a line graph with 2θ on the x axis and the intensity on the y axis to `main_image/` with the built-in node `plot_lines`.

{/* test: fragment-plot */}
```python title="container/main.py (excerpt)"
plot_lines(
    df, out, f"{source.stem}.png",
    x=ANGLE, y=INTENSITY,
    title=header["FILE_SAMPLE"], xlabel="2θ (deg)", ylabel="Intensity (counts)",
    legend=False,
)
```

Pass column names to `x` and `y`. There is only one series, so the legend is turned off, and the title is the sample name from the header. The image in `main_image/` is shown as the representative image on the RDE data detail screen. Arguments such as logarithmic axes and axis ranges are in [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes#plotting-graphs).

## 7. Put everything together

Gather the parts so far into a flow. Replace `container/main.py` with the following content. You do not use the `main.py` that `init` created.

{/* test: main-basic */}
```python title="container/main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import build_meta, plot_lines, read_lines, save_csv, save_meta
from rdetoolkit.types import InputPaths, OutputContext

from modules.ras import ANGLE, INTENSITY, parse_ras


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    source = paths.rawfiles[0]
    header, df = parse_ras(read_lines(source))

    metadata = build_meta(header, paths.tasksupport / "metadata-def.json")
    save_meta(metadata, out)

    save_csv(df, out, f"{source.stem}.csv")

    plot_lines(
        df, out, f"{source.stem}.png",
        x=ANGLE, y=INTENSITY,
        title=header["FILE_SAMPLE"], xlabel="2θ (deg)", ylabel="Intensity (counts)",
        legend=False,
    )


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

`paths.rawfiles` holds the input files of this data tile (the unit for one call of the flow). This time there is one RAS file, so the flow uses the first one. You do not have to search `inputdata/` yourself.

The body of the flow is ordinary Python that runs from top to bottom. The `workflows.run(...)` at the end is the entry point when you run `python main.py`.

## 8. Check, run, and look at the output

### Check before you run

Run `rdetoolkit doctor` in `container/`. With `--ref main:pipeline`, besides the input files, the configuration, and the invoice, it also checks that `pipeline` in `main.py` can be imported and that every argument can be given a value.

{/* test: doctor */}
```bash
rdetoolkit doctor --ref main:pipeline
echo $?
```

```text
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
0
```

If you forgot to put the RAS file in `inputdata/`, `warning: inputs.files` appears here. `doctor` does not run the flow, so passing it does not guarantee that processing succeeds to the end.

### Run it

Run the flow by passing it to `rdetoolkit run`.

{/* test: run-main */}
```bash
rdetoolkit run main:pipeline
echo $?
```

```text
{
  "schema_version": "2",
  "run_id": "6994caddbbb945c9b9dd4645cc1dbf65",
  "status": "success",
  "flow_id": "main.pipeline",
  "mode": "invoice",
  "started_at": "2026-12-19T15:36:15",
  "duration_ms": 82.24105834960938,
  "config_digest": "sha256:c6def27a7dc7a5ede0fd9f7f884e43c965303e2bcc4301dc463a7ad5447e21aa",
  "iterations": [
    {
      "index": 0,
      "datatile_id": "XRD_RIGAKU",
      "status": "completed",
      "node_calls": [
        {
          "call_id": "rdetoolkit.nodes.io.read_lines#1",
          "node_id": "rdetoolkit.nodes.io.read_lines",
          "seq": 1,
          "status": "completed",
          "duration_ms": 2.2882920020492747
        },
        {
          "call_id": "modules.ras.parse_ras#2",
          "node_id": "modules.ras.parse_ras",
          "seq": 2,
          "status": "completed",
          "duration_ms": 2.2336249967338517
        },
        {
          "call_id": "rdetoolkit.nodes.meta.build_meta#3",
          "node_id": "rdetoolkit.nodes.meta.build_meta",
          "seq": 3,
          "status": "completed",
          "duration_ms": 6.88724999781698
        },
        {
          "call_id": "rdetoolkit.nodes.meta.save_meta#4",
          "node_id": "rdetoolkit.nodes.meta.save_meta",
          "seq": 4,
          "status": "completed",
          "duration_ms": 0.2971659996546805
        },
        {
          "call_id": "rdetoolkit.nodes.structured.save_csv#5",
          "node_id": "rdetoolkit.nodes.structured.save_csv",
          "seq": 5,
          "status": "completed",
          "duration_ms": 4.229582991683856
        },
        {
          "call_id": "rdetoolkit.nodes.plot.plot_lines#6",
          "node_id": "rdetoolkit.nodes.plot.plot_lines",
          "seq": 6,
          "status": "completed",
          "duration_ms": 52.740708997589536
        }
      ],
      "error": null,
      "title": "XRD_RIGAKU",
      "target": "data/inputdata",
      "stacktrace": null
    }
  ],
  "warnings": [],
  "error": null
}
0
```

What you see is the RunReport, the summary of the run. The same content is saved to `data/logs/run_report_<run_id>.json`. The run succeeded if `status` is `success` and the exit code is 0. `node_calls` lists the nodes called in the flow in the order they were called. The `parse_ras` you wrote is recorded with the ID `modules.ras.parse_ras`.

### Look at the output

The following files appear under `data/` (not counting the files you put there as input).

```text
data/
├── invoice/invoice.json
├── meta/metadata.json
├── structured/XRD_RIGAKU.csv
├── main_image/XRD_RIGAKU.png
├── thumbnail/XRD_RIGAKU.png
├── nonshared_raw/XRD_RIGAKU.ras
└── logs/
    ├── run_report_<run_id>.json
    ├── events_<run_id>.jsonl
    └── iterations/iteration_0.json
```

`thumbnail/XRD_RIGAKU.png` and `nonshared_raw/XRD_RIGAKU.ras` are written by the Runner, not by the flow. Following the configuration from step 2, it made the thumbnail and copied the input file. In invoice mode, `invoice/invoice.json` is the same file for input and output. Empty directories such as `raw/` and `other_image/` are also created. The roles of the directories are summarized in [Supported directory structure](/rdetoolkit/en/usage/structured_process/directory).

`meta/metadata.json` holds the 19 defined items with their types and units.

```json title="data/meta/metadata.json"
{
    "constant": {
        "meas_cond_xg_voltage": {
            "value": 40,
            "unit": "kV"
        },
        "meas_cond_xg_current": {
            "value": 30,
            "unit": "mA"
        },
        "hw_xg_target_name": {
            "value": "Cu"
        },
        "hw_xg_wave_length_alpha1": {
            "value": 1.540593,
            "unit": "Angstrom"
        },
        "hw_xg_wave_length_alpha2": {
            "value": 1.544414,
            "unit": "Angstrom"
        },
        "meas_scan_start": {
            "value": 25.0,
            "unit": "deg"
        },
        "meas_scan_stop": {
            "value": 60.0,
            "unit": "deg"
        },
        "meas_scan_step": {
            "value": 0.01,
            "unit": "deg"
        },
        "meas_scan_speed": {
            "value": 8.0,
            "unit": "deg/min"
        },
        "meas_scan_mode": {
            "value": "CONTINUOUS"
        },
        "file_sample": {
            "value": "Test Sample"
        },
        "file_comment": {
            "value": "XRD example"
        },
        "file_memo": {
            "value": "Rigaku XRD memo"
        },
        "file_operator": {
            "value": "English"
        },
        "file_usergroup": {
            "value": "Academic"
        },
        "meas_scan_start_time": {
            "value": "2017-11-21T08:32:31"
        },
        "meas_scan_end_time": {
            "value": "2017-11-21T08:37:42"
        },
        "meas_data_count": {
            "value": 3501
        },
        "file_version": {
            "value": "1"
        }
    },
    "variable": []
}
```

Look at the beginning of the CSV.

{/* test: csv-head */}
```bash
head -n 4 data/structured/XRD_RIGAKU.csv
```

```text
2theta (deg),intensity (counts)
25.0,13.0
25.01,7.0
25.02,12.0
```

The first line holds the column names, and the measurement data starts on the second line. There are 3501 data lines.

`main_image/XRD_RIGAKU.png` is the following graph.

![Graph made from XRD_RIGAKU.ras. The x axis is 2θ from 25° to 60°; the y axis is the intensity](/rdetoolkit/blume-assets/content/img/tutorial_xrd_rigaku.png)

### When something goes wrong

When an exception occurs in the flow, `rdetoolkit run` ends with exit code 1 and writes the error code and the message to `data/job.failed`. For example, if you run without the RAS file, `paths.rawfiles[0]` fails with `tuple index out of range`. To find the cause, see these pages.

- [Find the cause of a failed run](/rdetoolkit/en/tutorials/debugging): follow `job.failed`, `rdetoolkit report diagnose`, and `rdetoolkit report explain` down to the line that caused the failure.
- [Test your flow and nodes](/rdetoolkit/en/tutorials/testing): add pytest tests to nodes and flows, using a temperature CSV as the example.

`main.py` is an ordinary Python script. If you run `main.py` from `container/` in your editor's debugger, you can set breakpoints in the flow and in the nodes.

## 9. Write the measurement date into the invoice (advanced)

A structuring process can not only write output files but also change values in the invoice. Here, when the person registering the data did not enter a measurement date, the flow fills `custom.measurement_date` of the invoice from the scan start time in the RAS file.

Replace `container/main.py` with the following content. Compared with step 7, three places change: the imports, the argument `invoice` of `pipeline`, and the `if` at the end.

{/* test: main-invoice */}
```python title="container/main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import (
    build_meta,
    plot_lines,
    read_lines,
    save_csv,
    save_invoice,
    save_meta,
    set_custom_fields,
)
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext

from modules.ras import ANGLE, INTENSITY, parse_ras


@flow
def pipeline(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    source = paths.rawfiles[0]
    header, df = parse_ras(read_lines(source))

    metadata = build_meta(header, paths.tasksupport / "metadata-def.json")
    save_meta(metadata, out)

    save_csv(df, out, f"{source.stem}.csv")

    plot_lines(
        df, out, f"{source.stem}.png",
        x=ANGLE, y=INTENSITY,
        title=header["FILE_SAMPLE"], xlabel="2θ (deg)", ylabel="Intensity (counts)",
        legend=False,
    )

    if not invoice.raw["custom"].get("measurement_date"):
        updated = set_custom_fields(invoice, {"measurement_date": header["MEAS_SCAN_START_TIME"]})
        save_invoice(updated, out)


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

- When you add the argument `invoice: InvoiceData`, the Runner passes the invoice of this tile. `invoice.raw` is the dictionary of the content of `invoice.json`.
- `set_custom_fields` converts `custom` values to the type and format in `invoice.schema.json` and returns a new invoice. `measurement_date` has `format: date`, so `"11/21/2017 08:32:31"` becomes `2017-11-21`. The original `invoice` does not change.
- `save_invoice` writes the invoice to `invoice/invoice.json` of this tile.

Run it and print `custom` of the invoice.

{/* test: run-invoice */}
```bash
rdetoolkit run main:pipeline > /dev/null
python -c "import json; print(json.load(open('data/invoice/invoice.json'))['custom'])"
```

```text
{'measurement_temperature': 25.0, 'measurement_date': '2017-11-21'}
```

The measurement date is filled in from the RAS file. When the person registering the data entered a measurement date, the flow keeps that value.

:::note[In invoice mode, the input invoice.json is rewritten]
In invoice mode, `data/invoice/invoice.json` is both the input and the output. After one run, it holds the measurement date. To try this behavior again, set `measurement_date` back to `null`.
:::

The conversion rules of `set_custom_fields` and the details of `save_invoice` are in [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes#rewriting-the-invoice).

## Next steps

- [Test your flow and nodes](/rdetoolkit/en/tutorials/testing): write tests up to running a flow through the Runner, using a temperature CSV as the example.
- [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes): look up the reading, image, and graph nodes that this page did not use.
- [RDE_XRD: turning per-region state into values passed between nodes](/rdetoolkit/en/migration/cases/xrd): a case study that rewrites a public template that also handles formats other than RAS (rasx, TXT, uxd).
- [Using the CLI](/rdetoolkit/en/usage/cli): explains how to bundle the finished structuring process into a zip for submission with `rdetoolkit package`.
