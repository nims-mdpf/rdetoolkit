---
title: Schema files
slug: usage/metadata_definition_file
---

This page explains the role and format of the files that make up an RDE dataset template: `invoice.schema.json`, `invoice.json`, `metadata-def.json`, `metadata.json`, and `catalog.schema.json`. The format of these files has not changed since v1.

## Prerequisites

- Basic understanding of JSON Schema
- Knowledge of the RDE dataset structure
- A text editor or JSON editing tool

## Types of template files

| File | Location | Role |
|---|---|---|
| `invoice.schema.json` | `data/tasksupport/` | Schema for the invoice. Used for the RDE input screen and for invoice validation |
| `invoice.json` | `data/invoice/` | The invoice itself |
| `metadata-def.json` | `data/tasksupport/` | Definition of the metadata that a structuring process outputs |
| `metadata.json` | `data/meta/` | The metadata that a structuring process outputs |
| `catalog.schema.json` | Template | Schema for the data catalog |

## How a structuring process uses these files

The v2 Runner and built-in nodes use these files as follows.

- Before the Runner calls the flow, it checks that both `data/invoice/invoice.json` and `data/tasksupport/invoice.schema.json` exist and that the schema itself is valid. If either file is missing, the run fails with 4003. If the schema is invalid, the run fails with 4001. With the flow entry point in Invoice, MultiDataTile, and RDEFormat modes, the Runner also validates the content of `invoice.json` at this point. If validation fails, the flow is not called and the run fails with 4001.
- In ExcelInvoice and SmartTable modes, and with the v1 callback entry point, the invoice can be completed from table rows or by the callback, so the content of `invoice.json` is validated on the final invoice.
- For each successful tile, the Runner validates that tile's `invoice/invoice.json` against `invoice.schema.json`, and its `meta/metadata.json` against the `metadata.json` format. A `metadata.json` format violation is error 4002. If a tile did not write `metadata.json`, it is not validated.
- `metadata-def.json` is not part of the Runner's pre-run validation, except when you use `meta/` columns in SmartTable mode with the flow entry point. To check its format, use `rdetoolkit validate metadata-def`.
- The built-in node `build_meta` converts values to types according to the definitions in `metadata-def.json`, and `save_meta` writes `metadata.json`.

For how to validate, see [Validation](/rdetoolkit/en/usage/validation). For how to use `build_meta`, see [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes).

## invoice.schema.json

### Overview [#overview_1]

This file defines the schema for the invoice. It conforms to the standard JSON Schema specification and is used for invoice screen generation and validation.

:::note[References]
[Creating your first schema - json-schema.org](https://json-schema.org/learn/getting-started-step-by-step)
:::

### Basic structure

```json title="Basic structure of invoice.schema.json"
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://rde.nims.go.jp/rde/dataset-templates/dataset_template_custom_sample/invoice.schema.json",
  "description": "RDEデータセットテンプレートサンプル固有情報invoice",
  "type": "object",
  "required": ["custom", "sample"],
  "properties": {
    "custom": {
      "type": "object",
      "label": {
        "ja": "固有情報",
        "en": "Custom Information"
      },
      "required": ["sample1", "sample2"],
      "properties": {
        "sample1": {
          "label": {
            "ja": "サンプル１",
            "en": "sample1"
          },
          "type": "string",
          "format": "date",
          "options": {
            "unit": "A"
          }
        },
        "sample2": {
          "label": {
            "ja": "サンプル２",
            "en": "sample2"
          },
          "type": "number",
          "options": {
            "unit": "b"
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
      "properties": {
        "generalAttributes": {
          "type": "array",
          "items": [
            {
              "type": "object",
              "required": ["termId"],
              "properties": {
                "termId": {
                  "const": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e"
                }
              }
            }
          ]
        },
        "specificAttributes": {
          "type": "array",
          "items": []
        }
      }
    }
  }
}
```

### Definition of invoice.schema.json

| Field name (JSON Pointer)      | Type    | Format | Req. | Fixed value                                    | Description                                                                                                                                      |
| ------------------------------ | ------- | ------ | ---- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| (Document root)                | object  | -      | ○    | -                                              | Root of the JSON document.                                                                                                                       |
| /$schema                       | string  | uri    | ○    | `https://json-schema.org/draft/2020-12/schema` | ID of the meta-schema (schema of schemas).                                                                                                       |
| /$id                           | string  | uri    | ○    | -                                              | ID of this schema. Must be unique.                                                                                                               |
| /description                   | string  | -      | -    | -                                              | Description of the schema.                                                                                                                       |
| /type                          | string  | -      | ○    | "object"                                       | Value is fixed.                                                                                                                                  |
| /required                      | array   | -      | ○    | -                                              | Include "custom" when entering custom information; include "sample" when entering sample information.                                            |
| /properties                    | object  | -      | ○    | -                                              |                                                                                                                                                  |
| &ensp;&ensp;/custom | object  | -      | -    | -                                              | Object that stores invoice-specific custom information. Omit if custom information is not entered.                                               |
| &ensp;&ensp;&ensp;&ensp;/type | string  | -      | ○    | "object"                                       | Value is fixed.                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;/label | object  | -      | ○    | -                                              | String used as the heading for custom information. Specify per language.                                                                         |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/ja | string  | -      | ○    | -                                              | Japanese label for the heading.                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/en | string  | -      | ○    | -                                              | English label for the heading.                                                                                                                   |
| &ensp;&ensp;&ensp;&ensp;/required | object  | -      | ○    | -                                              | Specify required key names. Multiple allowed.                                                                                                    |
| &ensp;&ensp;&ensp;&ensp;/properties | object  | -      | ○    | -                                              | Map of custom information fields. The display/input order follows the order described in this schema.                                            |
| &ensp;&ensp;&ensp;&ensp;&ensp;/\{name of the first key\} | object  | -      | -    | -                                              | Key name of the first field. Key names must be unique across the file.                                                                           |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/type | string  | -      | ○    | -                                              | Data type of the field value. Specify one of "boolean", "integer", "number", or "string". None of these allow null. *Note 1*                     |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/description | string  | -      | -    | -                                              | Description of the field. Not shown on screen.                                                                                                   |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/examples | array   | -      | -    | -                                              | Example values. Not shown on screen.                                                                                                             |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/default | any     | -      | -    | -                                              | Specify the initial value.                                                                                                                       |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/\{first schema keyword\} | depends | -      | -    | -                                              | Keywords specifying constraints on the field value.                                                                                              |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/\{second schema keyword\} | depends | -      | -    | -                                              | Same as above.                                                                                                                                   |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/... | -       | -      | -    | -                                              |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/label | object  | -      | ○    | -                                              | Label displayed on the screen for the field. Specify per language.                                                                               |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/ja | string  | -      | ○    | -                                              | Label when displayed in Japanese.                                                                                                                |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/en | string  | -      | ○    | -                                              | Label when displayed in English.                                                                                                                 |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/options | object  | -      | -    | -                                              | Options related to the field.                                                                                                                    |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/widget | string  | -      | -    | -                                              | Used when explicitly specifying a UI widget. Only "textarea" can be specified. Normally, a widget is generated according to the value of `type`. |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/rows | integer | -      | -    | -                                              | Number of rows when the widget is a textarea.                                                                                                    |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/unit | string  | -      | -    | -                                              | Unit displayed on the screen.                                                                                                                    |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/placeholder | object  | -      | -    | -                                              | Placeholder set on the UI widget. Specify per language. Optional.                                                                                |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/ja | string  | -      | -    | -                                              | Placeholder when displayed in Japanese.                                                                                                          |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/en | string  | -      | -    | -                                              | Placeholder when displayed in English.                                                                                                           |
| &ensp;&ensp;&ensp;&ensp;&ensp;/\{name of the second key\} | object  | -      | -    | -                                              | Key name of the second field.                                                                                                                    |
| &ensp;&ensp;&ensp;&ensp;&ensp;(repeat below) | -       | -      | -    | -                                              |                                                                                                                                                  |
| &ensp;&ensp;/sample | object  | -      | -    | -                                              | Object that stores sample information for the invoice. Omit if sample information is not entered.                                                |
| &ensp;&ensp;&ensp;&ensp;/type | string  | -      | ○    | "object"                                       | Value is fixed.                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;/label | object  | -      | ○    | -                                              | String used as the heading for sample information. Specify per language.                                                                         |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/ja | string  | -      | ○    | -                                              | Japanese label for the heading.                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/en | string  | -      | ○    | -                                              | English label for the heading.                                                                                                                   |
| &ensp;&ensp;&ensp;&ensp;/properties | object  | -      | ○    | -                                              | Properties of the sample.                                                                                                                        |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/generalAttributes | object  | -      | -    | -                                              | General attributes. Can be omitted if not entering general attributes.                                                                           |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/type | string  | -      | ○    | "array"                                        |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/items | array   | -      | ○    | -                                              |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/0 | object  | -      | -    | -                                              | First general attribute.                                                                                                                         |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/type | string  | -      | ○    | "object"                                       |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/required | array   | -      | ○    | ["termId"]                                     | Required properties of a general attribute. Fixed.                                                                                               |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/properties | object  | -      | ○    | -                                              |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/termId | object  | -      | ○    | -                                              |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/const | string  | -      | ○    | -                                              | Term ID for this general attribute.                                                                                                              |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/1 | object  | -      | -    | -                                              | Second general attribute.                                                                                                                        |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;(repeat below) | -       | -      | -    | -                                              |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/specificAttributes | object  | -      | -    | -                                              | Class-specific attributes. Can be omitted if not entering class-specific attributes.                                                             |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/type | string  | -      | ○    | "array"                                        |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/items | array   | -      | ○    | "string"                                       |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/0 | object  | -      | -    | -                                              | First class-specific attribute.                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/type | string  | -      | ○    | "object"                                       |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/required | array   | -      | ○    | ["classId","termId"]                           | Required properties of a class-specific attribute. Fixed.                                                                                        |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/properties | object  | -      | ○    | -                                              |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/classId | object  | -      | ○    | -                                              |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/const | string  | uuid   | ○    | -                                              | Sample class ID for this class-specific attribute.                                                                                               |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/termId | object  | -      | ○    | -                                              |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/const | string  | -      | ○    | -                                              | Term ID for this class-specific attribute.                                                                                                       |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/1 | object  | -      | -    | -                                              | Second class-specific attribute.                                                                                                                 |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;(repeat below) | -       | -      | -    | -                                              |                                                                                                                                                  |

### Schema keywords available in invoice.schema.json

The following table shows schema keywords that can be specified as constraints on field values.

| type              | Keyword          | Value type | Description                                                                                | Value constraints                    |
| ----------------- | ---------------- | ---------- | ------------------------------------------------------------------------------------------ | ------------------------------------ |
| All               | type             | string     | Specifies the value type. Possible values are "boolean", "integer", "number", or "string". | Only one type can be specified.      |
|                   | const            | depends    | Specifies a constant. When this keyword exists, input/edit is not allowed.                 |                                      |
|                   | enum             | array      | Specifies the allowed values.                                                              |                                      |
| number or integer | maximum          | number     | Declares that the number is less than or equal to the specified value.                     |                                      |
|                   | exclusiveMaximum | number     | Declares that the number is less than the specified value.                                 |                                      |
|                   | minimum          | number     | Declares that the number is greater than or equal to the specified value.                  |                                      |
|                   | exclusiveMinimum | number     | Declares that the number is greater than the specified value.                              |                                      |
| string            | maxLength        | integer    | Specifies the maximum length of the string.                                                | Value must be 2,147,483,647 or less. |
|                   | minLength        | integer    | Specifies the minimum length of the string (0 or more).                                    |                                      |
|                   | pattern          | string     | Declares that the string matches the specified regular expression pattern.                 | Limit to language-agnostic patterns. |
|                   | format           | string     | Specifies the string format. See `List of Formats` for allowable values.                   |                                      |

### Formats available in invoice.schema.json

The following table shows values that the `format` schema keyword can take.

| type     | Keyword                                                                         |
| -------- | ------------------------------------------------------------------------------- |
| date     | Date. RFC 3339 full-date.                                                       |
| time     | Time. RFC 3339 full-time.                                                       |
| uri      | URI                                                                             |
| uuid     | UUID. A raw UUID, not in URN form.                                              |
| markdown | Markdown-formatted string. This format is not part of the JSON Schema standard. |

### Options in invoice.schema.json

Various options related to fields can be specified using the `options` keyword. The following table shows keywords that can be specified as options.

| Keyword     | Value type | Description                                                                    |
| ----------- | ---------- | ------------------------------------------------------------------------------ |
| widget      | string     | Explicitly specify the type of UI widget to generate. Only “textarea” allowed. |
| rows        | integer    | The `rows` attribute value when the widget value is “textarea”.                |
| unit        | string     | Specifies the unit displayed.                                                  |
| placeholder | object     | Placeholder set on the UI widget. Can specify both Japanese and English.       |

## invoice.json

### Overview [#overview_2]

This is the actual data file based on the schema defined in `invoice.schema.json`.

### Basic structure [#basic-structure_1]

```json title="Example of invoice.json"
{
  "datasetId": "1s1199df4-0d1v-41b0-1dea-23bf4dh09g12",
  "basic": {
    "dateSubmitted": "",
    "dataOwnerId": "0c233ef274f28e611de4074638b4dc43e737ab993132343532343430",
    "dataName": "test-dataset",
    "instrumentId": null,
    "experimentId": null,
    "description": null
  },
  "custom": {
    "sample1": "2023-01-01",
    "sample2": 1.0
  },
  "sample": {
    "sampleId": "",
    "names": ["test"],
    "composition": null,
    "referenceUrl": null,
    "description": null,
    "generalAttributes": [
      {
        "termId": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e",
        "value": null
      }
    ],
    "specificAttributes": [],
    "ownerId": "de17c7b3f0ff5126831c2d519f481055ba466ddb6238666132316439"
  }
}
```


### Definition of invoice.json

| Field (JSON Pointer)  | Value type | Format | Req. | Description                                                                                                                                                                                                                                                 |
| --------------------- | ---------- | ------ | ---- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| (Document root)       | object     | -      | ○    |                                                                                                                                                                                                                                                             |
| /datasetId            | string     | uuid   | ○    | ID of the dataset where the data will be registered.                                                                                                                                                                                                        |
| /basic                | object     | -      | ○    | Object that stores the basic information of the invoice.                                                                                                                                                                                                    |
| &ensp;&ensp;/dateSubmitted | string     | date   | ○    | Date when the invoice was submitted. Read-only.                                                                                                                                                                                                             |
| &ensp;&ensp;/dataOwnerId | string     | -      | -    | ID of the user who owns the data.                                                                                                                                                                                                                           |
| &ensp;&ensp;/dataName | string     | -      | ○    | Name of the data.                                                                                                                                                                                                                                           |
| &ensp;&ensp;/instrumentId | string     | uuid   | -    | Instrument ID.                                                                                                                                                                                                                                              |
| &ensp;&ensp;/experimentId | string     | -      | -    | Experiment ID. Users can freely assign this.                                                                                                                                                                                                                |
| &ensp;&ensp;/description | string     | -      | -    | Description of the dataset.                                                                                                                                                                                                                                 |
| /custom               | object     | -      | -    | Object that stores invoice-specific custom information. The properties contained in the object vary depending on the invoice schema.                                                                                                                        |
| &ensp;&ensp;… | -          | -      | -    |                                                                                                                                                                                                                                                             |
| /sample               | object     | -      | -    | Object that stores sample information for the invoice. Properties match the sample attributes of the Sample API except for `sampleId` and `ownerId`. If you do not have permission to view the sample, exclude its child properties from the output fields. |
| &ensp;&ensp;/sampleId | string     | uuid   | -    | Sample ID. If specified at the initial submission of the invoice, the following properties are unnecessary.                                                                                                                                                 |
| &ensp;&ensp;/names | array      | -      | ○    | List of sample names.                                                                                                                                                                                                                                       |
| &ensp;&ensp;&ensp;&ensp;/0 | string     | -      | ○    | Primary name of the sample.                                                                                                                                                                                                                                 |
| &ensp;&ensp;&ensp;&ensp;… | -          | -      | -    | Secondary and subsequent names.                                                                                                                                                                                                                             |
| &ensp;&ensp;/composition | string     | -      | -    | Composition of the sample.                                                                                                                                                                                                                                  |
| &ensp;&ensp;/referenceUrl | string     | uri    | -    | Reference URL of the sample.                                                                                                                                                                                                                                |
| &ensp;&ensp;/description | string     | -      | -    | Description of the sample.                                                                                                                                                                                                                                  |
| &ensp;&ensp;/generalAttributes | array      | -      | -    | List of general sample attributes. Corresponds to the “General” items on screen.                                                                                                                                                                            |
| &ensp;&ensp;&ensp;&ensp;/0 | object     | -      | -    | First attribute. *Note 1:* For "boolean", "integer", "number", and "string", do not output if no value is set. Same applies below.                                                                                                                          |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/termId | string     | uuid   | ○    | Term ID serving as the attribute name.                                                                                                                                                                                                                      |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/value | string     | -      | -    | Attribute value.                                                                                                                                                                                                                                            |
| &ensp;&ensp;&ensp;&ensp;… | -          | -      | ○    | Second and subsequent attributes.                                                                                                                                                                                                                           |
| &ensp;&ensp;/specificAttributes | array      | -      | -    | List of specific sample attributes. Corresponds to the “Class-specific” items on screen.                                                                                                                                                                    |
| &ensp;&ensp;&ensp;&ensp;/0 | object     | -      | -    | First attribute.                                                                                                                                                                                                                                            |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/classId | string     | uuid   | ○    | Sample class ID.                                                                                                                                                                                                                                            |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/termId | string     | uuid   | ○    | Term ID serving as the attribute name.                                                                                                                                                                                                                      |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/value | string     | -      | -    | Attribute value.                                                                                                                                                                                                                                            |
| &ensp;&ensp;&ensp;&ensp;… | -          | -      | -    | Second and subsequent attributes.                                                                                                                                                                                                                           |
| &ensp;&ensp;/ownerId | string     | -      | -    | ID of the sample owner.                                                                                                                                                                                                                                     |

## metadata-def.json

### Overview [#overview_3]

This file declares the names and data types of the metadata that a structuring process outputs. Values entered in the invoice do not need to be defined in `metadata-def.json`.

### Example of metadata-def.json

<details>
<summary>Example construction of metadata-def.json</summary>

```json
{
    "operator_identifier": {
        "name": {
            "ja": "測定者",
            "en": "Operator identifier"
        },
        "schema": {
            "type": "string"
        },
        "order": 1,
        "originalName": "Operator"
    },
    "comment": {
        "name": {
            "ja": "コメント",
            "en": "Comment"
        },
        "schema": {
            "type": "string"
        },
        "order": 2,
        "originalName": "Comment"
    },
    "memo": {
        "name": {
            "ja": "メモ",
            "en": "Memo"
        },
        "schema": {
            "type": "string"
        },
        "order": 3,
        "originalName": "Memo",
        "variable": 1
    },
    "measurement_operator": {
        "name": {
            "ja": "測定実施者",
            "en": "Measurement Operator"
        },
        "schema": {
            "type": "string"
        },
        "order": 4,
        "originalName": "Operator",
        "variable": 1
    },
    "specimen": {
        "name": {
            "ja": "試料",
            "en": "Specimen"
        },
        "schema": {
            "type": "string"
        },
        "order": 5,
        "originalName": "SampleName",
        "variable": 1
    },
    "peak": {
        "name": {
            "ja": "ピーク値",
            "en": "peak value"
        },
        "schema": {
            "type": "number"
        },
        "unit": "V",
        "order": 6,
        "variable": 1
    }
}
```

</details>

### Definition of metadata-def.json

| Field (JSON Pointer)      | Value type | Format | Req. | Description                                                                                                                                           |
| ------------------------- | ---------- | ------ | ---- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| (Root)                    | object     | -      | ○    | Root of the JSON document.                                                                                                                            |
| /\{name of the first key\}  | object     | -      | ○    | Key name of the first metadata item. All key names must be unique within the file.                                                                    |
| &ensp;&ensp;/name | object     | -      | ○    | -                                                                                                                                                     |
| &ensp;&ensp;&ensp;&ensp;/ja | string     | -      | ○    | Japanese representation of the metadata item name.                                                                                                    |
| &ensp;&ensp;&ensp;&ensp;/en | string     | -      | ○    | English representation of the metadata item name.                                                                                                     |
| &ensp;&ensp;/schema | object     | -      | ○    | Use the JSON Schema (2020-12) keywords `type` and `format`. Definitions of these keywords follow JSON Schema.                                         |
| &ensp;&ensp;&ensp;&ensp;/type | string     | -      | ○    | Type of the metadata value. Possible values are "array", "boolean", "integer", "number", "string". For "array", the element type is not specified. |
| &ensp;&ensp;&ensp;&ensp;/format | string     | -      | -    | Format of the metadata value. Possible values are "date-time", "duration".                                                                         |
| &ensp;&ensp;/unit | string     | -      | -    | Unit appended to the metadata value. Omit if there is no unit.                                                                                        |
| &ensp;&ensp;/description | string     | -      | -    | Description of the metadata item.                                                                                                                     |
| &ensp;&ensp;/uri | string     | uri    | -    | URI/URL associated with the key of the metadata item.                                                                                                 |
| &ensp;&ensp;/mode | string     | -      | -    | Measurement modes in which this metadata item is valid. If no measurement mode is specified, this may be omitted.                                  |
| &ensp;&ensp;/order | integer    | -      | -    | Display order of the metadata item. Displayed in ascending order; display order is unspecified when values are equal.                                 |
| /\{name of the second key\} | object     | -      | -    | Key name of the second metadata item.                                                                                                                 |
| &ensp;&ensp;(repeat below) |            | -      | -    |                                                                                                                                                       |


:::note
The construction example has two attributes that are not in the table above: `originalName` and `variable`. RDE does not import `variable`. For details, see "Repeating metadata" below. In `originalName`, write the item name used in the input file. When `build_meta` cannot find a value under the definition key, it looks for a value under the `originalName` name.
:::

## metadata.json

This file stores the metadata that the structuring process extracted.

### Example of metadata.json
For the `metadata-def.json` above, the structuring process outputs a `metadata.json` like this.

<details>
<summary>Example construction of metadata.json</summary>

```json
{
  "constant": {
    "operator_identifier": {
      "value": "Mike"
    },
    "comment": {
      "value": "sample data"
    }
  },
  "variable": [
    {
      "memo": {"value": "test"},
      "measurement_operator": {"value": "Alice"},
      "specimen": {"value": "C"},
      "peak": {"value": 120, "unit": "V"}
    },
    {
      "memo": {"value": "test"},
      "measurement_operator": {"value": "Alice"},
      "specimen": {"value": "H"},
      "peak": {"value": 58, "unit": "V"}
    }
  ]
}
```

</details>

### Definition of metadata.json

| Field (JSON Pointer) | Value type | Format | Req. | Description                                                                                                   |
| -------------------- | ---------- | ------ | ---- | ------------------------------------------------------------------------------------------------------------- |
| /constant            | object     | -      | ○    | Set of metadata common to all measurements. “Measurement” in this file definition includes computations, etc. |
| &ensp;&ensp;/\{key name\} | object     | -      | ○    | Key name of the metadata.                                                                                     |
| &ensp;&ensp;&ensp;&ensp;/value | depends    | -      | ○    | Metadata value.                                                                                               |
| &ensp;&ensp;&ensp;&ensp;/unit | string     | -      | -    | Unit of the metadata value. Optional if there is no unit.                                                     |
| &ensp;&ensp;/\{key name\} | object     | -      | ○    | Key name of the metadata.                                                                                     |
| ...                  | -          | -      | ○    |                                                                                                               |
| /variable            | array      | -      | ○    | Array of metadata sets that differ by measurement.                                                            |
| &ensp;&ensp;/0 | object     | -      | ○    | Set of metadata specific to the first measurement.                                                            |
| &ensp;&ensp;&ensp;&ensp;/\{key name\} | object     | -      | -    | Key name of the metadata. If a key does not exist in an array element, it may be omitted.                     |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/value | depends    | -      | ○    | Metadata value.                                                                                               |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/unit | string     | -      | -    | Unit of the metadata value. Optional if there is no unit.                                                     |
| &ensp;&ensp;&ensp;&ensp;/\{key name\} | object     | -      | -    | Key name of the metadata.                                                                                     |
| &ensp;&ensp;&ensp;&ensp;... | -          | -      | ○    |                                                                                                               |
| &ensp;&ensp;/1 | object     | -      | ○    | Set of metadata specific to the second measurement.                                                           |
| &ensp;&ensp;(repeat below) | -          | -      | ○    |                                                                                                               |

### Repeating metadata

In RDE, you can define a set of metadata that differs for each measurement as repeating metadata. For each item that should be repeating metadata, add `"variable": 1` in `metadata-def.json`. The RDE system does not import the `variable` attribute itself.

Items with `"variable": 1` in `metadata-def.json` are output to the `variable` array in `metadata.json`. With `build_meta`, pass the repeated values to `repeated=` as columns.

```python
from pathlib import Path

from rdetoolkit.nodes import build_meta

meta = build_meta(
    {"Operator": "Mike", "Comment": "sample data"},
    Path("data/tasksupport/metadata-def.json"),
    repeated={
        "memo": ["test", "test"],
        "measurement_operator": ["Alice", "Alice"],
        "specimen": ["C", "H"],
        "peak": [120, 58],
    },
)
```

If you save this `meta` with `save_meta(meta, out)`, the result is a `metadata.json` with the same content as the construction example above.

## catalog.schema.json

Schema file for the data catalog. The schema format conforms to the JSON Schema standard.

### Example of catalog.schema.json

```json
{
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "https://rde.nims.go.jp/rde/dataset-templates/dataset_template_custom_sample/catalog.schema.json",
    "type": "object",
    "required": [
        "catalog"
    ],
    "description": "dataset_template_custom_sample",
    "properties": {
        "catalog": {
            "type": "object",
            "label": {
                "ja": "RDEデータセットテンプレートサンプル固有情報",
                "en": "dataset_template__custom_sample"
            },
            "required": [],
            "properties": {
                "dataset_title": {
                    "label": {
                        "ja": "データセット名",
                        "en": "Dataset Title"
                    },
                    "type": "string"
                },
                "abstract": {
                    "label": {
                        "ja": "概要",
                        "en": "Abstract"
                    },
                    "type": "string"
                },
                "data_creator": {
                    "label": {
                        "ja": "作成者",
                        "en": "Data Creator"
                    },
                    "type": "string"
                },
                "language": {
                    "label": {
                        "ja": "言語",
                        "en": "Language"
                    },
                    "type": "string"
                },
                "experimental_apparatus": {
                    "label": {
                        "ja": "使用装置",
                        "en": "Experimental Apparatus"
                    },
                    "type": "string"
                },
                "data_distribution": {
                    "label": {
                        "ja": "データの再配布",
                        "en": "Data Distribution"
                    },
                    "type": "string"
                },
                "raw_data_type": {
                    "label": {
                        "ja": "データの種類",
                        "en": "Raw Data Type"
                    },
                    "type": "string"
                },
                "stored_data": {
                    "label": {
                        "ja": "格納データ",
                        "en": "Stored Data"
                    },
                    "type": "string",
                    "options": {
                        "widget": "textarea",
                        "rows": 5
                    }
                },
                "remarks": {
                    "label": {
                        "ja": "備考",
                        "en": "Remarks"
                    },
                    "type": "string",
                    "options": {
                        "widget": "textarea",
                        "rows": 5
                    }
                },
                "references": {
                    "label": {
                        "ja": "参考論文",
                        "en": "References"
                    },
                    "type": "string"
                }
            }
        }
    }
}
```

### Definition of catalog.schema.json

| Field (JSON Pointer representation) | Value type | Format | Req. | Description                                                                                                                                      |
| ----------------------------------- | ---------- | ------ | ---- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| (Document root)                     | object     | -      | ○    | Root of the JSON document.                                                                                                                       |
| /$schema                            | string     | uri    | ○    | ID of the meta-schema (schema of schemas). Specify the fixed string `https://json-schema.org/draft/2020-12/schema`.                              |
| /$id                                | string     | uri    | ○    | ID of this schema. Must be unique.                                                                                                               |
| /description                        | string     | -      | -    | Description of this schema.                                                                                                                      |
| /type                               | string     | -      | ○    | Value is fixed.                                                                                                                                  |
| /required                           | array      | -      | -    | Value is fixed.                                                                                                                                  |
| /properties                         | object     | -      | ○    |                                                                                                                                                  |
| &ensp;&ensp;/catalog | object     | -      | ○    | Object that stores data catalog items.                                                                                                           |
| &ensp;&ensp;&ensp;&ensp;/type | string     | -      | ○    | Value is fixed.                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;/label | object     | -      | ○    | String used as a heading. Specify per language.                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/ja | string     | -      | ○    | Japanese label for the heading.                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/en | string     | -      | ○    | English label for the heading.                                                                                                                   |
| &ensp;&ensp;&ensp;&ensp;/required | object     | -      | ○    | Specify required key names. Multiple allowed.                                                                                                    |
| &ensp;&ensp;&ensp;&ensp;/properties | object     | -      | ○    | Map of data catalog items. The display/input order follows the order described in this schema.                                                   |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/\{name of the first key\} | object     | -      | ○    | Key name of the first item. Key names must be unique across the file.                                                                            |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/type | string     | -      | ○    | Data type of the field value. Specify one of "boolean", "integer", "number", or "string".                                                        |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/description | string     | -      | -    | Description of the field. Not shown on screen.                                                                                                   |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/examples | array      | -      | -    | Example values. Not shown on screen.                                                                                                             |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/default | any        | -      | -    | Specify the initial value.                                                                                                                       |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/\{first schema keyword\} | depends    | -      | -    | Keywords specifying constraints on the item’s value.                                                                                             |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/\{second schema keyword\} | depends    | -      | -    | Same as above.                                                                                                                                   |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;… | -          | -      | -    |                                                                                                                                                  |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/label | object     | -      | ○    | Label for the item displayed on screen. Specify per language.                                                                                    |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/ja | string     | -      | ○    | Label when displayed in Japanese.                                                                                                                |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/en | string     | -      | ○    | Label when displayed in English.                                                                                                                 |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/options | object     | -      | -    | Options related to the item.                                                                                                                     |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/widget | string     | -      | -    | Used when explicitly specifying a UI widget. Only "textarea" can be specified. Normally, a widget is generated according to the value of `type`. |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/rows | integer    | -      | -    | Number of rows when the widget is a textarea.                                                                                                    |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/unit | string     | -      | -    | Unit displayed on the screen.                                                                                                                    |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/placeholder | object     | -      | -    | Placeholder set on the UI widget. Specify per language. Optional.                                                                                |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/ja | string     | -      | -    | Placeholder when displayed in Japanese.                                                                                                          |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/en | string     | -      | -    | Placeholder when displayed in English.                                                                                                           |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;/\{name of the second key\} | object     | -      | ○    | Key name of the second item.                                                                                                                     |
| &ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;&ensp;(repeat below) | -          | -      | -    |                                                                                                                                                  |

### Schema keywords available in catalog.schema.json

The following table shows schema keywords that can be specified as constraints on field values.

| type              | Keyword          | Value type | Description                                                                                | Value constraints                    |
| ----------------- | ---------------- | ---------- | ------------------------------------------------------------------------------------------ | ------------------------------------ |
| All               | type             | string     | Specifies the value type. Possible values are "boolean", "integer", "number", or "string". | Only one type can be specified.      |
|                   | const            | depends    | Specifies a constant. When this keyword exists, input/edit is not allowed.                 |                                      |
|                   | enum             | array      | Specifies the allowed values.                                                              |                                      |
| number or integer | maximum          | number     | Declares that the number is less than or equal to the specified value.                     |                                      |
|                   | exclusiveMaximum | number     | Declares that the number is less than the specified value.                                 |                                      |
|                   | minimum          | number     | Declares that the number is greater than or equal to the specified value.                  |                                      |
|                   | exclusiveMinimum | number     | Declares that the number is greater than the specified value.                              |                                      |
| string            | maxLength        | integer    | Specifies the maximum length of the string.                                                | Value must be 2,147,483,647 or less. |
|                   | minLength        | integer    | Specifies the minimum length of the string (0 or more).                                    |                                      |
|                   | pattern          | string     | Declares that the string matches the specified regular expression pattern.                 | Limit to language-agnostic patterns. |
|                   | format           | string     | Specifies the string format. See `List of Formats` for allowable values.                   |                                      |

### Options in catalog.schema.json

Various options related to items can be specified using the `options` keyword. The following table shows keywords that can be specified as options.

| Keyword     | Value type | Description                                                                    |
| ----------- | ---------- | ------------------------------------------------------------------------------ |
| widget      | string     | Explicitly specify the type of UI widget to generate. Only “textarea” allowed. |
| rows        | integer    | The `rows` attribute value when the widget value is “textarea”.                |
| unit        | string     | Specifies the unit displayed.                                                  |
| placeholder | object     | Placeholder set on the UI widget. Can specify both Japanese and English.       |
## Next steps

- [Validation](/rdetoolkit/en/usage/validation): validate these files
- [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes): save metadata with `build_meta` and `save_meta`
- [What is a structuring process](/rdetoolkit/en/user-guide/structured-processing): create `metadata-def.json` and `invoice.schema.json` from real data
