---
title: What is a structuring process
slug: user-guide/structured-processing
sidebar:
  label: What is a structuring process
---

This page explains what a structuring process, the core of RDEToolKit, does and how you write it in v2. The first half covers the idea and the overall flow. The second half uses an X-ray diffraction (XRD) RAS file as an example and walks through building a structuring process from scratch and submitting it to RDE.

## What a structuring process does

RDE (Research Data Express) is a platform for registering and sharing research data in a fixed format. Each instrument outputs files in its own format, so to register them in RDE, you need processing that reads the files and puts them into the fixed form. This processing is called a structuring process.

In one registration, a structuring process does the following:

- Reads the input files (`data/inputdata/`) and the invoice (the information entered in the registration form, `data/invoice/invoice.json`)
- Converts the measurement data into structured data such as CSV and saves it to `structured/`
- Extracts metadata (such as measurement conditions) from the instrument's files and saves it to `meta/metadata.json`
- Saves representative images and graphs to `main_image/` and other directories
- Keeps copies of the input files in `raw/` or `nonshared_raw/`

```mermaid
graph LR
    A[Input files and invoice] --> B[Structuring process]
    B --> C[Structured data in structured/]
    B --> D[meta/metadata.json]
    B --> E[Images in main_image/ and other directories]
    B --> F[Copies of the input in raw/]
```

RDEToolKit is a library for writing this structuring process in Python.

## In v2, the Runner and the flow split the work

In v2, the Runner handles RDE's fixed procedure, and you write only the data-specific processing in a function decorated with `@flow`. A flow is an ordinary Python function that processes one data tile (the unit of data registered in RDE; called a tile below). You can use `if`, `for`, and f-strings just as in ordinary Python.

In one run, the Runner proceeds in this order.

1. It loads the configuration file.
2. If you specified a preprocessing function with `@flow(prepare=...)`, it calls that function.
3. It decides the data registration mode (described below) and how to split the input into tiles, from the input files and the settings.
4. It validates `invoice.json` against `invoice.schema.json`. If there is a violation, the flow is not called.
5. For each tile, it repeats the following steps.
   1. It creates the output directories and, according to the settings, copies the input files to `raw/` or `nonshared_raw/`.
   2. It calls the flow once. Calls to `@node` inside the flow are kept in the run record (call log).
   3. For tiles whose flow succeeded, it creates thumbnail images, replaces magic variables, copies values into the description field, and so on, according to the settings.
6. It validates each tile's `invoice.json` and `metadata.json`.
7. It writes the run result to `data/logs/run_report_<run_id>.json`. If the run failed, it also writes `data/job.failed` and `data/logs/diagnostics_<run_id>.json`, which helps you find the cause.

```mermaid
flowchart TD
    A[Load settings] --> P[Preprocessing: prepare]
    P --> B[Decide mode]
    B --> C[Pre-validate invoice.json]
    C --> D[Loop over tiles]
    D --> D1[Create directories, copy raw]
    D1 --> D2[Run the flow]
    D2 --> D3[Thumbnail, magic variables, description]
    D3 --> D
    D --> E[Post-validate outputs]
    E --> F[Write RunReport and job.failed]
```

Each stage is explained in detail in [The Runner and the run flow](/rdetoolkit/en/concepts/runner).

### The basic form of a flow

A flow is a function that declares the values it wants to receive with type annotations. The Runner looks at the type annotations and passes arguments such as the per-tile input paths (`InputPaths`) and output destinations (`OutputContext`).

```python title="modules/process.py"
from rdetoolkit import flow
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    df = read_csv_with_header(paths.rawfiles[0])
    save_csv(df, out, "data.csv")
```

There are five types you can receive through type annotations (reserved types): `InputPaths`, `OutputContext`, `RdeConfig`, `InvoiceData`, and `IterationInfo`. You can name the arguments as you like, but `paths`, `out`, `config`, `invoice`, and `iteration` are recommended. For details, see [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types).

### How to run a flow

You pass the flow you wrote to the Runner in one of two ways.

| Method | How to write it | When to use it |
|---|---|---|
| Call it from `main.py` | `workflows.run(flow=pipeline, exit_on_failure=True)` | The entry point of the structuring process you submit to RDE |
| Call it with a command | `rdetoolkit run modules.process:pipeline` | Checking locally. The RunReport is shown as JSON |

Processing you wrote in v1 with `workflows.run(custom_dataset_function=...)` also works as is in v2. To decide which one to write against, see [How registration modes work](/rdetoolkit/en/concepts/registration-modes).

## Data registration modes

RDEToolKit has five data registration modes for different shapes of input. The mode decides how many tiles one registration creates and which input files go to each tile.

| Mode | When it is chosen | One tile |
|---|---|---|
| invoice | Default | All the input files make one tile |
| ExcelInvoice | The input contains `*_excel_invoice.xlsx` (or `.xls`) | One row of the Excel invoice |
| SmartTableInvoice | The input contains `smarttable_*.xlsx`, `.csv`, or `.tsv` | One row of the table |
| MultiDataTile | `extended_mode: MultiDataTile` in the settings | One input file |
| RDEFormat | `extended_mode: rdeformat` in the settings | One folder inside a ZIP already organized in the RDE format |

If you do not write `extended_mode`, the mode is chosen from the input files. At the flow entry point, it is an error if the mode you wrote and the input files disagree (at the v1 entry point, detection from the input files takes precedence and warning W1001 is issued). In every mode, the flow is called once per tile. For details on each mode, see [What are data registration modes](/rdetoolkit/en/usage/mode/mode). For how to write the setting, see [Configuration file](/rdetoolkit/en/user-guide/config#extended_mode).

## Directory structure

A structuring process assumes a fixed directory layout.

```text
data/
├── inputdata/      # Input data (files uploaded at registration)
├── invoice/        # Invoice (invoice.json)
├── tasksupport/    # Schema files and configuration file
├── raw/            # Copies of input files that are shared
├── nonshared_raw/  # Copies of input files that are not shared
├── structured/     # Structured data
├── meta/           # metadata.json
├── main_image/     # Representative image
├── other_image/    # Other images
├── thumbnail/      # Thumbnail image
├── logs/           # Run records and logs
└── temp/           # Temporary files
```

The second and later tiles are output to numbered directories such as `data/divided/0001/`. For the naming rules, see [Supported directory structure](/rdetoolkit/en/usage/structured_process/directory).

## Implementing a structuring process with real data

From here on, we build a structuring process that processes RAS files output by Rigaku's X-ray diffractometer (XRD) and registers them in RDE.

### Acknowledgments for the data

The sample data and related technical information used on this page are provided by the "NIMS Materials Data Conversion Tools (M-DaC)" project of the National Institute for Materials Science (NIMS).

Acknowledgments:

- Data provided by: National Institute for Materials Science (NIMS)
- Project: NIMS Materials Data Conversion Tools (M-DaC) for XRD
- License: MIT License
- Citation: H. Nagao, S. Matsunami, M. Suzuki, and H. Yoshikawa: "NIMS Materials Data Conversion Tools (M-DaC) ver 1.1"

### RAS files

#### Characteristics of the data format

RAS files are a standard data format output by Rigaku X-ray diffractometers such as SmartLab. They have the following characteristics.

- ASCII format: a text-based, human-readable file format
- Structured metadata: measurement conditions, instrument settings, sample information, and more are recorded systematically
- Three-column data: measurement data consisting of three columns, angle, intensity, and attenuation correction factor
- Delimiter: lines starting with an asterisk (*) indicate metadata and comments

#### File structure

```plaintext
*RAS_DATA_START
*FILE_DATETIME 2023-01-15 10:30:00
*SAMPLE_NAME Al2O3_sample
*TARGET_NAME Cu
*TUBE_VOLTAGE 40.0
*TUBE_CURRENT 30.0
*SCAN_MODE continuous
*SCAN_SPEED 2.0
*SCAN_STEP 0.02
*START_ANGLE 10.0
*STOP_ANGLE 90.0
*RAS_HEADER_START
... (detailed metadata)
*RAS_HEADER_END
*RAS_INT_START
10.0000 1200.0000 1.0000
10.0200 1205.0000 1.0000
10.0400 1198.0000 1.0000
... (measurement data)
*RAS_INT_END
*RAS_DATA_END
```

## Building a structuring process with RDEToolKit

### Development flow

The steps shown here are one example. Adjust them as needed.

```mermaid
flowchart TD
    A[Choose the metadata to extract] --> B[Prepare the environment]
    B --> C[Prepare the template files]
    C --> D[Write the flow]
    D --> E[Check that it works]
```

### Files to define in advance

To register data in RDE, you need the following two files.

- `invoice.schema.json`: defines the input form for information recorded for every experiment, such as sample information (synthesis conditions and so on) and measurement conditions.
- `metadata-def.json`: defines the metadata extracted automatically from the files the measuring instrument outputs.

You can create these files with a tool provided by NIMS. The same tool can also create the `invoice.json` used to develop a structuring process locally.

- [nims-mdpf/RDE_datasettemplate-schemafile-make-tool - GitHub](https://github.com/nims-mdpf/RDE_datasettemplate-schemafile-make-tool)

For the format of each file, see [Schema files](/rdetoolkit/en/usage/metadata_definition_file).

### Preparing the predefined files

#### Selecting the metadata to extract (metadata-def.json)

Decide in advance which metadata to extract from the input data. The number of metadata items defined in advance differs by user and by project.

Here, we extract the following metadata from the viewpoints of measurement conditions, sample information, and time and traceability.

**A. Measurement conditions**

```plaintext
*MEAS_COND_XG_VOLTAGE "40"           # Tube voltage (kV)
*MEAS_COND_XG_CURRENT "30"           # Tube current (mA)
*HW_XG_TARGET_NAME "Cu"              # X-ray source (Cu)
*HW_XG_WAVE_LENGTH_ALPHA1 "1.540593" # Wavelength α1 (Å)
*HW_XG_WAVE_LENGTH_ALPHA2 "1.544414" # Wavelength α2 (Å)
*MEAS_SCAN_START "25.0000"           # Scan start angle
*MEAS_SCAN_STOP "60.0000"            # Scan stop angle
*MEAS_SCAN_STEP "0.0100"             # Scan step
*MEAS_SCAN_SPEED "8.0000"            # Scan speed (deg/min)
*MEAS_SCAN_MODE "CONTINUOUS"         # Scan mode
```

**B. Sample information**

```plaintext
*FILE_SAMPLE "Test Sample"           # Sample name
*FILE_COMMENT "XRD example"          # Comment
*FILE_MEMO "Rigaku XRD memo"         # Memo
*FILE_OPERATOR "English"             # Operator
*FILE_USERGROUP "Academic"           # User group
```

**C. Time and traceability**

```plaintext
*MEAS_SCAN_START_TIME "11/21/2017 08:32:31" # Scan start time
*MEAS_SCAN_END_TIME "11/21/2017 08:37:42"   # Scan end time
*MEAS_DATA_COUNT "3501"                     # Number of data points
*FILE_VERSION "1"                           # File version
```

Based on this information, define them in `metadata-def.json` as follows.

> Because the file is long, only the first two items are shown as an excerpt.

```json
{
    "file_sample": {
        "name": {
            "ja": "試料名",
            "en": "Sample Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_comment": {
        "name": {
            "ja": "ファイルコメント",
            "en": "File Comment"
        },
        "schema": {
            "type": "string"
        }
    },
    ...
}
```

<details>
<summary>Click to view the full `metadata-def.json`</summary>

```json
{
    "file_sample": {
        "name": {
            "ja": "試料名",
            "en": "Sample Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_comment": {
        "name": {
            "ja": "ファイルコメント",
            "en": "File Comment"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_memo": {
        "name": {
            "ja": "ファイルメモ",
            "en": "File Memo"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_operator": {
        "name": {
            "ja": "操作者",
            "en": "Operator"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_usergroup": {
        "name": {
            "ja": "ユーザーグループ",
            "en": "User Group"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_version": {
        "name": {
            "ja": "ファイルバージョン",
            "en": "File Version"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_xg_target_name": {
        "name": {
            "ja": "X線ターゲット名",
            "en": "X-ray Target Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_xg_target_atomic_number": {
        "name": {
            "ja": "ターゲット原子番号",
            "en": "Target Atomic Number"
        },
        "schema": {
            "type": "integer"
        }
    },
    "hw_xg_wave_length_alpha1": {
        "name": {
            "ja": "波長α1",
            "en": "Wavelength Alpha1"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_xg_wave_length_alpha2": {
        "name": {
            "ja": "波長α2",
            "en": "Wavelength Alpha2"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_xg_wave_length_beta": {
        "name": {
            "ja": "波長β",
            "en": "Wavelength Beta"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_xg_wave_length_unit": {
        "name": {
            "ja": "波長単位",
            "en": "Wavelength Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_xg_focus": {
        "name": {
            "ja": "X線フォーカス",
            "en": "X-ray Focus"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_xg_focus_type": {
        "name": {
            "ja": "フォーカスタイプ",
            "en": "Focus Type"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_xg_voltage": {
        "name": {
            "ja": "管電圧",
            "en": "Tube Voltage"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_xg_current": {
        "name": {
            "ja": "管電流",
            "en": "Tube Current"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_xg_voltage_unit": {
        "name": {
            "ja": "電圧単位",
            "en": "Voltage Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_xg_current_unit": {
        "name": {
            "ja": "電流単位",
            "en": "Current Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_start": {
        "name": {
            "ja": "測定開始角度",
            "en": "Scan Start Angle"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_scan_stop": {
        "name": {
            "ja": "測定終了角度",
            "en": "Scan Stop Angle"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_scan_step": {
        "name": {
            "ja": "測定ステップ",
            "en": "Scan Step"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_scan_speed": {
        "name": {
            "ja": "測定速度",
            "en": "Scan Speed"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_scan_speed_unit": {
        "name": {
            "ja": "測定速度単位",
            "en": "Scan Speed Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_mode": {
        "name": {
            "ja": "測定モード",
            "en": "Scan Mode"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_unit_x": {
        "name": {
            "ja": "X軸単位",
            "en": "X-axis Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_unit_y": {
        "name": {
            "ja": "Y軸単位",
            "en": "Y-axis Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_axis_x": {
        "name": {
            "ja": "測定軸X",
            "en": "Scan Axis X"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_resolution_x": {
        "name": {
            "ja": "X軸分解能",
            "en": "X-axis Resolution"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_data_count": {
        "name": {
            "ja": "データ点数",
            "en": "Data Count"
        },
        "schema": {
            "type": "integer"
        }
    },
    "meas_scan_start_time": {
        "name": {
            "ja": "測定開始時刻",
            "en": "Scan Start Time"
        },
        "schema": {
            "type": "string",
            "format": "date-time"
        }
    },
    "meas_scan_end_time": {
        "name": {
            "ja": "測定終了時刻",
            "en": "Scan End Time"
        },
        "schema": {
            "type": "string",
            "format": "date-time"
        }
    },
    "hw_goniometer_name": {
        "name": {
            "ja": "ゴニオメータ名",
            "en": "Goniometer Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_goniometer_id": {
        "name": {
            "ja": "ゴニオメータID",
            "en": "Goniometer ID"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_counter_select_name": {
        "name": {
            "ja": "検出器名",
            "en": "Detector Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_counter_pixel_size": {
        "name": {
            "ja": "検出器ピクセルサイズ",
            "en": "Detector Pixel Size"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_attachment_name": {
        "name": {
            "ja": "アタッチメント名",
            "en": "Attachment Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_attachment_id": {
        "name": {
            "ja": "アタッチメントID",
            "en": "Attachment ID"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_sample_holder_name": {
        "name": {
            "ja": "試料ホルダー名",
            "en": "Sample Holder Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_sample_holder_id": {
        "name": {
            "ja": "試料ホルダーID",
            "en": "Sample Holder ID"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_incident_slit": {
        "name": {
            "ja": "入射スリット",
            "en": "Incident Slit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_divergence_slit": {
        "name": {
            "ja": "発散スリット",
            "en": "Divergence Slit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_receiving_slit": {
        "name": {
            "ja": "受光スリット",
            "en": "Receiving Slit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_soller_slit_incident": {
        "name": {
            "ja": "入射側ソーラースリット",
            "en": "Incident Soller Slit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_soller_slit_receiving": {
        "name": {
            "ja": "受光側ソーラースリット",
            "en": "Receiving Soller Slit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_monochromator": {
        "name": {
            "ja": "モノクロメータ",
            "en": "Monochromator"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_attenuator": {
        "name": {
            "ja": "アッテネータ",
            "en": "Attenuator"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_pha": {
        "name": {
            "ja": "波高分析器",
            "en": "Pulse Height Analyzer"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_offset_theta_s": {
        "name": {
            "ja": "θ試料オフセット",
            "en": "Theta Sample Offset"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_offset_theta_d": {
        "name": {
            "ja": "θ検出器オフセット",
            "en": "Theta Detector Offset"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_offset_two_theta": {
        "name": {
            "ja": "2θオフセット",
            "en": "Two Theta Offset"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_offset_omega": {
        "name": {
            "ja": "ωオフセット",
            "en": "Omega Offset"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_position_z": {
        "name": {
            "ja": "Z位置",
            "en": "Z Position"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_position_zs": {
        "name": {
            "ja": "試料Z位置",
            "en": "Sample Z Position"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_position_zr": {
        "name": {
            "ja": "受光Z位置",
            "en": "Receiving Z Position"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_position_primary_geometry": {
        "name": {
            "ja": "一次光学系幾何",
            "en": "Primary Geometry"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_incident_primary": {
        "name": {
            "ja": "入射光学系",
            "en": "Incident Primary"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_receiving_optics": {
        "name": {
            "ja": "受光光学系",
            "en": "Receiving Optics"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_goniometer_radius_0": {
        "name": {
            "ja": "ゴニオ半径0",
            "en": "Goniometer Radius 0"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_goniometer_radius_1": {
        "name": {
            "ja": "ゴニオ半径1",
            "en": "Goniometer Radius 1"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_goniometer_radius_2": {
        "name": {
            "ja": "ゴニオ半径2",
            "en": "Goniometer Radius 2"
        },
        "schema": {
            "type": "number"
        }
    },
    "disp_line_color": {
        "name": {
            "ja": "表示線色",
            "en": "Display Line Color"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_type": {
        "name": {
            "ja": "ファイルタイプ",
            "en": "File Type"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_part_id": {
        "name": {
            "ja": "ファイル部品ID",
            "en": "File Part ID"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_wave_type": {
        "name": {
            "ja": "X線波長タイプ",
            "en": "X-ray Wave Type"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_unequaly_spaced": {
        "name": {
            "ja": "不等間隔スキャン",
            "en": "Unequally Spaced Scan"
        },
        "schema": {
            "type": "boolean"
        }
    }
}
```

</details>

#### Customizing the registration form (invoice.schema.json)

You can customize the registration form by changing `invoice.schema.json`. Here, we customize it so that the measurement temperature can be entered by hand when registering data. The following is part of an example `invoice.schema.json`.

If you want to check the customized input form in your local environment, see the following document.

- [template_viewer - nims-mdpf/RDE_datasettemplate-schemafile-make-tool](https://github.com/nims-mdpf/RDE_datasettemplate-schemafile-make-tool/tree/main/template_viewer)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "myproject/XRD/project",
  "description": "固有情報と試料情報のスキーマ",
  "type": "object",
  "required": [
      "custom",
      "sample"
  ],
  "properties": {
      "custom": {
        "type": "object",
        "label": {
          "ja": "固有情報",
          "en": "Specific Information"
        },
        "required": [],
        "properties": {
          "measurement_temperature": {
              "type": "number",
              "label": {
                "ja": "測定温度",
                "en": "Measurement Temperature"
              },
              "options": {
                "unit": "C"
              }
          }
        }
      },
      "sample": {
        "type": "object",
        "label": {
          "ja": "試料情報",
          "en": "Sample Information"
        },
        "required": [
          "names"
        ],
        "properties": {
          "generalAttributes": {
              "type": "array",
              "items": [
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "e2d20d02-2e38-2cd3-b1b3-66fdb8a11057"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "efcf34e7-4308-c195-6691-6f4d28ffc9bb"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "7cc57dfb-8b70-4b3a-5315-fbce4cbf73d0"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "1e70d11d-cbdd-bfd1-9301-9612c29b4060"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "5e166ac4-bfcd-457a-84bc-8626abe9188f"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "0d0417a3-3c3b-496a-b0fb-5a26f8a74166"
                      }
                  }
                }
              ]
          }
        }
      }
  }
}
```

### Preparing the environment

#### Creating a project

If you use uv, create the project as follows.

```bash
uv init rde-struct-project
cd rde-struct-project
uv add rdetoolkit
```

If you use pip, create a virtual environment and then install.

```bash
mkdir rde-struct-project
cd rde-struct-project
python3 -m venv .venv
source .venv/bin/activate
pip install rdetoolkit
```

For installation details and the supported Python versions, see [Installation](/rdetoolkit/en/installation). Installing RDEToolKit also installs libraries used for data processing and visualization, such as `pandas`, `numpy`, and `matplotlib`.

#### Creating a structuring process skeleton

Create a structuring process skeleton with `rdetoolkit init`.

```bash
# pip
python3 -m rdetoolkit init
# uv
uv run python -m rdetoolkit init
```

The following directories and files are created.

```text
rde-struct-project/
├── container
│   ├── data
│   │   ├── inputdata
│   │   ├── invoice
│   │   │   └── invoice.json
│   │   └── tasksupport
│   │       ├── invoice.schema.json
│   │       └── metadata-def.json
│   ├── modules
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── input
│   ├── inputdata
│   └── invoice
│       └── invoice.json
└── template
    └── tasksupport
        ├── invoice.schema.json
        └── metadata-def.json
```

| Directory | Purpose |
|---|---|
| `container/` | The structuring process itself. Locally, you run `main.py` here |
| `container/data/` | The data that a structuring process reads and writes |
| `container/modules/` | Modules for the processing you write yourself |
| `input/` | Where input data goes. Not required for local development |
| `template/` | Template files to register in RDE. Not required for local development |

Place the `metadata-def.json` and `invoice.schema.json` you created, and the `invoice.json` created with the tool.

```bash
cp metadata-def.json invoice.schema.json container/data/tasksupport/
cp invoice.json container/data/invoice/
cp metadata-def.json invoice.schema.json template/tasksupport/
```

Download the input data [XRD_RIGAKU.ras](https://github.com/nims-mdpf/M-DaC_XRD/blob/master/source/XRD_RIGAKU.ras) and put it in `container/data/inputdata/`.

```bash
cp XRD_RIGAKU.ras container/data/inputdata/
```

#### Adding a configuration file

Create `container/data/tasksupport/rdeconfig.yml`, and specify that input files are copied to `raw/` and that a thumbnail is created from the representative image.

```yaml title="container/data/tasksupport/rdeconfig.yml"
system:
  save_raw: true
  save_nonshared_raw: false
  magic_variable: false
  save_thumbnail_image: true
```

For the settings, and the difference between the places you can put the configuration file, see [Configuration file](/rdetoolkit/en/user-guide/config).

### Recommended file layout

Put the processing you write yourself in `modules/`, and have `main.py` only call it.

```bash
container
├── data
│   ├── inputdata
│   │   └── XRD_RIGAKU.ras
│   ├── invoice
│   │   └── invoice.json
│   └── tasksupport
│       ├── invoice.schema.json
│       ├── metadata-def.json
│       └── rdeconfig.yml
├── Dockerfile
├── main.py
├── modules
│   ├── __init__.py
│   └── xrd.py
└── requirements.txt
```

| File | Description |
|---|---|
| `main.py` | The entry point of the structuring process. Passes the flow in `modules` to `workflows.run()` |
| `modules/` | The package that holds flows and nodes. Put an empty `__init__.py` in it |
| `requirements.txt` | The Python packages the structuring process needs |
| `data/` | The data that a structuring process reads and writes |

### Rewriting main.py

:::warning[The main.py that init creates is in v1 form]
The `main.py` that `rdetoolkit init` creates is still in v1 form: it calls `rdetoolkit.workflows.run()` with no arguments. To use a v2 flow, rewrite `main.py` by hand with the following content.
:::

```python title="container/main.py"
from rdetoolkit import workflows

from modules.xrd import xrd_pipeline

if __name__ == "__main__":
    workflows.run(flow=xrd_pipeline, exit_on_failure=True)
```

With `exit_on_failure=True`, the process ends with exit code 1 on failure, and with exit code 2 when only some tiles fail. Use it in your production `main.py` so that RDE and containers can detect failures.

### Writing the flow

Write a flow that processes the RAS file in `container/modules/xrd.py`. Most structuring processes consist of the following four steps.

| Step | What it does | What it uses |
|---|---|---|
| Read the input data | Read the RAS file and split it into measurement data and metadata | `read_text` and the custom node `parse_ras` |
| Save metadata | Write `metadata.json` according to `metadata-def.json` | `build_meta`, `save_meta` |
| Create structured files | Save the measurement data as CSV | `save_csv` |
| Create a graph | Create the XRD pattern image shown in RDE | `plot_lines` |

`read_text` and `save_csv` are built-in nodes that RDEToolKit provides in `rdetoolkit.nodes`. For the list of built-in nodes, see [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes).

#### Step1: Read the input data

Define, with `@node`, a function that splits the text of the RAS file into a metadata dictionary and a measurement data DataFrame. A function decorated with `@node` is an ordinary Python function, except that its calls are kept in the run record. You can call it directly from pytest to test it.

```python title="container/modules/xrd.py"
import re

import pandas as pd

from rdetoolkit import flow, node
from rdetoolkit.nodes import read_text
from rdetoolkit.types import InputPaths, OutputContext


@node
def parse_ras(text: str) -> tuple[dict[str, str], pd.DataFrame]:
    """Split RAS text into metadata and measurement data."""
    metadata: dict[str, str] = {}
    rows: list[list[float]] = []
    in_data = False
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("*"):
            if line == "*RAS_INT_START":
                in_data = True
            elif line == "*RAS_INT_END":
                break
            elif not in_data:
                parts = line[1:].split(" ", 1)
                if len(parts) == 2 and parts[1].strip():
                    key = re.sub(r"[^a-zA-Z0-9]+", "_", parts[0].lower()).strip("_")
                    metadata[key] = parts[1].strip().strip('"')
        elif in_data:
            parts = line.split()
            if len(parts) == 3:
                angle, intensity, factor = (float(p) for p in parts)
                rows.append([angle, intensity * factor])
    return metadata, pd.DataFrame(rows, columns=["two_theta", "intensity"])


@flow
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadata, df = parse_ras(read_text(paths.rawfiles[0]))
```

Take the input file from `paths.rawfiles`. `rawfiles` contains only the files to process for the current data tile. In invoice mode, every file placed in `inputdata` goes into one tile. This example expects a single RAS file, so it uses the first element. If you place two or more, only the first one is structured, so Step5 checks the count. To register each file as its own data tile, use [MultiDataTile mode](/rdetoolkit/en/usage/mode/mode_multidatatile). `read_text` detects the character encoding before reading the file.

#### Step2: Save metadata

`build_meta` checks the extracted values against the definitions in `metadata-def.json`, and takes out only the keys that are defined, converting their types. `save_meta` writes the result to `meta/metadata.json`.

```python title="container/modules/xrd.py (flow part)"
from rdetoolkit.nodes import build_meta, read_text, save_meta


@flow
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadata, df = parse_ras(read_text(paths.rawfiles[0]))

    meta = build_meta(metadata, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)
```

Keys defined with `"type": "number"` in `metadata-def.json` are converted to numbers, and keys defined with `"format": "date-time"` are converted to date-time strings. Keys that are not defined are not written to `metadata.json`.

#### Step3: Create structured files

Save the measurement data to `structured/measurement.csv`.

```python title="container/modules/xrd.py (flow part)"
from rdetoolkit.nodes import build_meta, read_text, save_csv, save_meta


@flow
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadata, df = parse_ras(read_text(paths.rawfiles[0]))

    meta = build_meta(metadata, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)

    save_csv(df, out, "measurement.csv")
```

#### Step4: Create a graph

Draw the XRD pattern with `plot_lines` and save it to `main_image/xrd_graph.png`.

```python title="container/modules/xrd.py (flow part)"
from rdetoolkit.nodes import build_meta, plot_lines, read_text, save_csv, save_meta


@flow
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadata, df = parse_ras(read_text(paths.rawfiles[0]))

    meta = build_meta(metadata, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)

    save_csv(df, out, "measurement.csv")
    plot_lines(
        df, out, "xrd_graph.png",
        x="two_theta", y="intensity",
        title="XRD Pattern", xlabel="2Theta (degrees)", ylabel="Intensity",
        grid=True,
    )
```

Because the configuration file sets `save_thumbnail_image: true`, the Runner creates a thumbnail from the image in `main_image/` after the flow finishes.

#### Step5: Decide the error code

When an exception occurs inside a flow, the Runner records that tile as failed and writes the error code and message to `data/job.failed`. If you give `@flow` an `error_code` and an `error_message`, exceptions raised inside the flow are wrapped in the code and message you specified. `{error}` is replaced with the original exception's message.

```python title="container/modules/xrd.py (flow part)"
@flow(error_code=50, error_message="XRD の処理に失敗しました: {error}")
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    ...
```

For example, if a row of measurement data contains a non-numeric value, `job.failed` looks like this.

```text title="container/data/job.failed"
ErrorCode=50
ErrorMessage=XRD の処理に失敗しました: could not convert string to float: 'abc'
```

When there is not exactly one input file, raise `StructuredError` to stop the processing. If you raise `StructuredError` inside the flow, its error code and message are written to `job.failed` as is, regardless of `error_code`. For the error code rules and exit codes, see [How to handle errors](/rdetoolkit/en/usage/structured_process/errorhandling).

The whole `container/modules/xrd.py` so far is as follows.

```python title="container/modules/xrd.py"
import re

import pandas as pd

from rdetoolkit import flow, node
from rdetoolkit.exceptions import StructuredError
from rdetoolkit.nodes import build_meta, plot_lines, read_text, save_csv, save_meta
from rdetoolkit.types import InputPaths, OutputContext


@node
def parse_ras(text: str) -> tuple[dict[str, str], pd.DataFrame]:
    """Split RAS text into metadata and measurement data."""
    metadata: dict[str, str] = {}
    rows: list[list[float]] = []
    in_data = False
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("*"):
            if line == "*RAS_INT_START":
                in_data = True
            elif line == "*RAS_INT_END":
                break
            elif not in_data:
                parts = line[1:].split(" ", 1)
                if len(parts) == 2 and parts[1].strip():
                    key = re.sub(r"[^a-zA-Z0-9]+", "_", parts[0].lower()).strip("_")
                    metadata[key] = parts[1].strip().strip('"')
        elif in_data:
            parts = line.split()
            if len(parts) == 3:
                angle, intensity, factor = (float(p) for p in parts)
                rows.append([angle, intensity * factor])
    return metadata, pd.DataFrame(rows, columns=["two_theta", "intensity"])


@flow(error_code=50, error_message="XRD の処理に失敗しました: {error}")
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    if len(paths.rawfiles) != 1:
        raise StructuredError(f"Place exactly one RAS file ({len(paths.rawfiles)} found)", ecode=51)
    metadata, df = parse_ras(read_text(paths.rawfiles[0]))

    meta = build_meta(metadata, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)

    save_csv(df, out, "measurement.csv")
    plot_lines(
        df, out, "xrd_graph.png",
        x="two_theta", y="intensity",
        title="XRD Pattern", xlabel="2Theta (degrees)", ylabel="Intensity",
        grid=True,
    )
```

#### Step6: Check that it works

Run `main.py` in `container/`.

```bash
cd container
python3 main.py
echo $?
```

On success, the exit code is 0 and the following files are created (empty directories are omitted).

```bash
container/data
├── inputdata
│   └── XRD_RIGAKU.ras
├── invoice
│   └── invoice.json
├── logs
│   ├── events_<run_id>.jsonl
│   ├── iterations
│   │   └── iteration_0.json
│   └── run_report_<run_id>.json
├── main_image
│   └── xrd_graph.png
├── meta
│   └── metadata.json
├── raw
│   └── XRD_RIGAKU.ras
├── structured
│   └── measurement.csv
├── tasksupport
│   ├── invoice.schema.json
│   ├── metadata-def.json
│   └── rdeconfig.yml
└── thumbnail
    └── xrd_graph.png
```

Instead of `main.py`, you can also run the flow by specifying it with a command. In this case, the resulting RunReport is printed to standard output as JSON.

```bash
cd container
rdetoolkit run modules.xrd:xrd_pipeline
```

`rdetoolkit run` adds the current directory to the import path before it loads `modules.xrd`.

### When an error occurs

When a run fails, the error code and message are written to `container/data/job.failed`. `container/data/logs/run_report_<run_id>.json` records the success or failure of each tile, the order and duration of each node call, and the error details. A failed run also writes `container/data/logs/diagnostics_<run_id>.json`, which records at which stage and on which line the run failed.

To find the cause, you can use the following commands.

```bash
rdetoolkit report explain data/logs/run_report_<run_id>.json
rdetoolkit report diagnose data/logs/run_report_<run_id>.json
```

For how to read them, see [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports) and [Finding the cause of a failed run](/rdetoolkit/en/tutorials/debugging).

## Submitting a structuring process to RDE

If everything works, submit the structuring process to RDE. Run the following command in the project directory. It creates a zip file of the contents of `container/` and a Markdown file with the check results (same name, with the `.md` extension). Submit this zip file to RDE.

```bash
rdetoolkit package -s container -o rde_submit_files.zip
```

Files and directories whose names start with `.` (such as `.git`, `.env`, and `.venv`), `venv`, and `site-packages` are left out of the zip. To leave out anything else, use `-e`. Each value is a regular expression, and a path is left out when the value matches anywhere in its path relative to the source directory.

:::warning[Giving `-e` replaces the default exclusions]
If you give any `-e`, the default exclusions (names that start with `.`, `venv`, and `site-packages`) are not used, and only the values you give exclude files. For example, with only `-e '^tests'`, `.env` and `.git` go into the zip as well. To keep hidden files out too, also give `-e '(^|[\\/])\.'`. Check the contents of the zip with `unzip -l` or a similar tool.
:::

## Next steps

- [Test your flow and nodes](/rdetoolkit/en/tutorials/testing)
- [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes)
- [What are data registration modes](/rdetoolkit/en/usage/mode/mode)
- [Configuration file](/rdetoolkit/en/user-guide/config)
- [How to handle errors](/rdetoolkit/en/usage/structured_process/errorhandling)
- [Command line interface](/rdetoolkit/en/usage/cli)
