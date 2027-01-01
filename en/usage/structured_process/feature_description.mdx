---
title: What is automatic transcription to the data tile description?
slug: usage/structured_process/feature_description
sidebar:
  label: Data tile description transcription
---

This page explains the feature that automatically appends metadata values to the data tile description (`basic.description` in `invoice.json`), and how to configure it. It is for readers who want measurement conditions and similar values to be visible in the RDE data list. You choose the items to transcribe in `metadata-def.json`. If you want to build the description yourself in a flow, read [Writing the description field in a flow](#writing-the-description-field-in-a-flow).

## Problem and background

Writing dataset descriptions by hand causes extra work and omissions such as these:

- You have to write a description for each dataset
- Important metadata does not make it into the description
- You enter the same information in several places
- It is hard to grasp dataset overviews in a list

With automatic transcription, the items you mark in `metadata-def.json` are written into the description from the results of the structuring process.

## Key concepts

### How automatic transcription works

```mermaid
flowchart LR
    A[metadata-def.json] --> B[Items with _feature set to true]
    C[meta/metadata.json] --> D[Actual values]
    B --> E[Update the description]
    D --> E
    E --> F[basic.description in invoice/invoice.json]
```

The Runner performs the transcription. It runs at the last stage of the per-tile output processing, after the `@flow` (or a v1-style callback) finishes. The order of output processing is fixed for each mode, and in every mode the description update comes last.

| Mode | Order of output processing |
|--------|------------------|
| invoice / SmartTable | Thumbnails → save the structured invoice → magic variables → description |
| MultiDataTile / ExcelInvoice | Magic variables → thumbnails → save the structured invoice → description |
| RDE format | Thumbnails → description |

So if your processing writes `meta/metadata.json`, its values are reflected in the description.

### Configurable items

Each item in `metadata-def.json` uses the following keys.

| Setting | Description | Required |
|----------|------|------|
| `"_feature": true` | Marks the item for transcription to the description | ○ |
| `"ja"` in `"name"` | The name shown in the description | ○ |
| `"unit"` | The unit added in parentheses after the name | - |

### Display rules

- Only items with `_feature: true` are transcribed.
- If the item is in `constant` in `metadata.json`, that value is used. Otherwise, values are collected from each row of `variable`: a single value is written as is, and several values are written as `[A,B,C]`.
- Items that are not in `metadata.json`, and items whose value is `null`, are not written. An empty string value is written as `name:`.
- Items are listed in the order they appear in `metadata-def.json`.
- Each item is one line in the form `name(unit):value`. Without a unit, it is `name:value`.
- If there is an existing description, the lines are appended after it on a new line.

### Enabling and disabling

Turn this feature on or off with `system.feature_description` in the configuration file. The default is `true`.

```yaml title="rdeconfig.yaml"
system:
  feature_description: false
```

As in v1, errors raised during transcription are ignored, because the description is supplementary information, not an output. However, an abort of the run (error code 3004) is not ignored.

## Configuration

### 1. Settings in metadata-def.json

Add `"_feature": true` to each item you want to show in the description.

```json title="metadata-def.json"
{
    "length": {
        "name": {
            "ja": "長さ",
            "en": "length"
        },
        "schema": {
            "type": "number"
        },
        "unit": "nm",
        "_feature": true
    },
    "weight": {
        "name": {
            "ja": "重さ",
            "en": "weight"
        },
        "schema": {
            "type": "number"
        },
        "unit": "g",
        "_feature": true
    },
    "height": {
        "name": {
            "ja": "高さ",
            "en": "height"
        },
        "schema": {
            "type": "number"
        },
        "unit": "nm"
    }
}
```

### 2. Setting values in the structuring process

Inside `@flow`, write `meta/metadata.json` with the built-in node `save_meta`. `save_meta` saves each value in `custom` of `Metadata` in the RDE `metadata.json` format (`constant` / `variable`).

```python title="main.py"
from rdetoolkit import flow
from rdetoolkit.nodes import save_meta
from rdetoolkit.types import InputPaths, Metadata, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadata = Metadata(custom={
        "length": 100,
        "weight": 250,
        "height": 50,  # no _feature, so it does not appear in the description
    })
    save_meta(metadata, out)
```

```bash
rdetoolkit run main:pipeline
```

:::note[Converting value types with build_meta]
To convert value types according to `metadata-def.json` and then build `Metadata`, use the built-in node `build_meta`.

```python
from rdetoolkit.nodes import build_meta

metadata = build_meta(values, paths.tasksupport / "metadata-def.json")
```

By default, `build_meta` leaves items whose value is `None` and items with an empty string out of `metadata.json`. So these items do not appear in the description either.
:::

### 3. Checking the result

If the original description is empty, `basic.description` in `invoice/invoice.json` becomes:

```text
長さ(nm):100
重さ(g):250
```

## Practical examples

### Multiple data types

```json title="metadata-def.json"
{
    "experiment_id": {
        "name": {
            "ja": "実験ID",
            "en": "Experiment ID"
        },
        "schema": {
            "type": "string"
        },
        "_feature": true
    },
    "temperature": {
        "name": {
            "ja": "温度",
            "en": "Temperature"
        },
        "schema": {
            "type": "number"
        },
        "unit": "°C",
        "_feature": true
    },
    "is_validated": {
        "name": {
            "ja": "検証済み",
            "en": "Validated"
        },
        "schema": {
            "type": "boolean"
        },
        "_feature": true
    }
}
```

### Conditional metadata generation

`@flow` runs as ordinary Python, so you can choose values with `if`. Items that get no value do not appear in the description.

```python title="main.py"
import json

from rdetoolkit import flow
from rdetoolkit.nodes import save_meta
from rdetoolkit.types import InputPaths, Metadata, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    data = json.loads(paths.rawfiles[0].read_text(encoding="utf-8"))
    metadata = Metadata(custom={
        "experiment_id": data.get("id", "未設定"),
        "temperature": data.get("temp", 25),
    })
    if data.get("validated"):
        metadata.set("is_validated", True)
    save_meta(metadata, out)
```

## Writing the description field in a flow

To build the description text inside a flow, use the built-in node `describe_features(invoice, metadata, metadef_path)`. It returns a new `InvoiceData` in which the `_feature` items are appended to `basic.description`, in the same format as the transcription the Runner does after the flow. It does not modify the original `invoice`. For `metadata`, pass the `Metadata` that `build_meta` returned, or the contents of `metadata.json` (a dictionary with `constant` and `variable`).

If you write and save the description with this node, set `system.feature_description: false` in the configuration file. If it stays `true`, the Runner appends the same lines again to the saved `invoice.json`.

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  feature_description: false
```

```python title="modules/process.py"
from rdetoolkit import flow
from rdetoolkit.nodes import build_meta, describe_features, save_invoice, save_meta
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    metadef = paths.tasksupport / "metadata-def.json"
    meta = build_meta({"temperature": "300"}, metadef)
    save_meta(meta, out)
    save_invoice(describe_features(invoice, meta, metadef), out)
```

If `temperature` in `metadata-def.json` has `"unit": "K"` and `"_feature": true`, and the original description is `measured in lab A`, the saved `basic.description` is as follows.

```text
measured in lab A
温度(K):300
```

You can also append more text after calling `describe_features`. Rewrite `raw["basic"]["description"]` of the returned `InvoiceData`, and then save it with `save_invoice`.

## Troubleshooting

### Items do not appear in the description

The script below checks whether the items marked with `_feature` have values.

```python title="check_feature.py"
import json
from pathlib import Path


def check_feature_settings(metadata_def_path: Path, metadata_path: Path) -> None:
    schema = json.loads(metadata_def_path.read_text(encoding="utf-8"))
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    constant = metadata.get("constant", {})
    variable = metadata.get("variable", [])

    for key, definition in schema.items():
        if not definition.get("_feature"):
            print(f"{key}: 転記対象外")
        elif key in constant or any(key in row for row in variable):
            print(f"{key}: 転記対象")
        else:
            print(f"{key}: metadata.json に値がありません")


check_feature_settings(
    Path("data/tasksupport/metadata-def.json"),
    Path("data/meta/metadata.json"),
)
```

### Common problems and solutions

| Problem | Cause | Solution |
|------|------|----------|
| An item is not shown | `_feature: true` is not set | Add it to `metadata-def.json` |
| An item is not shown | `metadata.json` has no value for it | Save the value with `save_meta` in your processing |
| Nothing is transcribed | `system.feature_description` is `false` | Set it to `true` in the configuration file, or remove the key |
| The same lines are written twice | You use `describe_features` in a flow, and `system.feature_description` is still `true` | Set it to `false` in the configuration file |
| Lines increase every time you run locally | In invoice mode, tile 0's `invoice.json` is the input `data/invoice/invoice.json` itself, so lines are appended to the previous result | Restore `data/invoice/invoice.json` to its original contents before each run |
| The unit is not shown | `unit` is not set | Add `unit` to `metadata-def.json` |

## Next steps

- Learn schema design in [Schema files](/rdetoolkit/en/usage/metadata_definition_file)
- Check the `system` settings in [Configuration file](/rdetoolkit/en/user-guide/config)
- See how values are embedded into the invoice in [Magic variables](/rdetoolkit/en/usage/config/magic_variable)
