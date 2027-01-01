---
title: Validation
slug: usage/validation
---

This page explains how to check that your invoice and metadata files have the correct format. It is for you if you want to avoid failures after you register data in RDE, or if you want to validate templates in CI.

There are four ways to validate.

| Method | When to use it |
|---|---|
| Validation that the Runner performs while a structuring process runs | Runs every time, with no action from you |
| `rdetoolkit run REF --validate-only` | Check whether the same settings and invoice as in production pass, without calling the flow |
| `rdetoolkit validate` | Validate single files or the whole project. Suited to CI |
| Python API (`rdetoolkit.validation`) | Validate from your own scripts or tests |

## What is validated

| File | What is checked |
|---|---|
| `invoice.schema.json` | Whether it has the items required for an invoice schema |
| `invoice.json` | Whether it satisfies `invoice.schema.json` and the rules for RDE's standard fields |
| `metadata-def.json` | Whether it satisfies the metadata definition format |
| `metadata.json` | Whether it satisfies the metadata format |

For the format of each file, see [Schema files](/rdetoolkit/en/usage/metadata_definition_file).

## Validation while a structuring process runs

The Runner validates twice while a structuring process runs.

1. Before it calls the flow, it checks that both `data/tasksupport/invoice.schema.json` and `data/invoice/invoice.json` exist and that the schema itself is valid. With the flow entry point in Invoice, MultiDataTile, and RDEFormat modes, it also validates the content of `invoice.json` against the schema at this point.
2. For each successful tile, it validates that tile's `invoice/invoice.json` against `invoice.schema.json`, and its `meta/metadata.json` against the `metadata.json` format. If a tile did not write `metadata.json`, `metadata.json` is not validated.

In some cases, the content of the invoice is not validated at step 1. In ExcelInvoice and SmartTable modes, table rows can fill in required items, so content validation moves to step 2 with either entry point. With the v1 callback entry point (`run(custom_dataset_function=...)`, `rdetoolkit run --legacy`), the callback can complete the invoice, so content validation moves to step 2 in every mode. Even then, step 1 still validates the schema itself and checks that the files exist, and the final invoice is always validated.

When validation fails, one of the following error codes is written to `data/job.failed`.

| Error code | Name | When it occurs |
|---|---|---|
| 4001 | `InvoiceSchemaInvalid` | `invoice.schema.json` is invalid, or `invoice.json` violates the schema |
| 4002 | `MetadataDefinitionInvalid` | The tile's `metadata.json` violates the format |
| 4003 | `RequiredArtifactMissing` | A required file such as `invoice.json` or `invoice.schema.json` is missing |

With the flow entry point in Invoice mode, if `invoice.json` violates the schema, the flow is not called, and the run fails with error code 4001. No tile outputs are created, but `job.failed`, the logs, and the RunReport remain. With the v1 callback entry point, the Runner validates the final invoice after the callback runs, and fails with 4001 if it violates the schema.

:::note[Fields that contain expressions]
With the flow entry point and magic variables turned on, for `basic.dataName` / `basic.description` values that contain `${...}`, the value-shape checks at step 1 (`pattern`, `maxLength`, and so on) are deferred until after the replacement. Required items and types are checked at step 1. For details, see [Magic variables](/rdetoolkit/en/usage/config/magic_variable).
:::

`metadata-def.json` is not part of the Runner's validation at run time (except when you use `meta/` columns in SmartTable mode with the flow entry point). To check `metadata-def.json`, use `rdetoolkit validate metadata-def`, described below.

## Validating in advance without calling the flow

`rdetoolkit run REF --validate-only` only loads the configuration file, decides the data registration mode, and validates the invoice. It does not call the flow. With the input files in place, you can check whether the same settings and invoice as in production pass. `REF` names the flow in the form `module:function`.

```bash
cd container
rdetoolkit run modules.xrd:xrd_pipeline --validate-only
```

On success, it prints `Validation succeeded` and the exit code is 0. On failure, it prints the reason to standard error and the exit code is 1.

```text
Validation failed: Error in validating invoice.json:
1. Field: custom
   Type: required
   Context: 'toy_data1' is a required property
 Remediation: Fix invoice.schema.json (or the generated invoice.json) so it validates; the reported reason names the failing keyword and path.
```

`--validate-only` writes a RunReport and an event log to `data/logs/` (plus a diagnostics file on failure), but it does not create the structuring process output directories or `data/job.failed`. You can also override settings with `--config`. `--validate-only` works only with v2 flows and cannot be combined with `--legacy`.

Add `--explain` as well to show the mode decision, how the input is split into tiles, and the expected magic variable replacement, without writing files. For details, see [Data registration modes](/rdetoolkit/en/usage/mode/mode#check-the-mode-and-tiles-before-you-run).

## CLI validation commands

`rdetoolkit validate` has five subcommands.

| Subcommand | What it does |
|---|---|
| `invoice-schema` | Validates the structure of `invoice.schema.json` |
| `metadata-def` | Validates the structure of `metadata-def.json` |
| `invoice` | Validates `invoice.json` against the schema given with `--schema` |
| `metadata` | Validates `metadata.json`. Pass `metadata-def.json` to `--schema` |
| `all` | Finds the files in the standard locations in the project and validates them all |

`all` assumes the project layout that `rdetoolkit init` creates. It looks for the following files and validates the ones it finds.

- `container/data/tasksupport/invoice.schema.json`
- `container/data/tasksupport/metadata-def.json`
- `template/tasksupport/invoice.schema.json`
- `template/tasksupport/metadata-def.json`
- `input/invoice/invoice.json` (validated against the schema)
- `input/metadata/metadata.json` (if present)

Every subcommand has these common options.

| Option | What it does |
|---|---|
| `--format` (`-f`) | Output format. `text` or `json`. The default is `text` |
| `--strict` | Treat warnings as failures too |
| `--quiet` (`-q`) | Show only errors (`text` format only) |

`all` also has `--require-files`.

| Option | What it does |
|---|---|
| `--require-files` | Fail when no file to validate is found (exit code 1, error type `no_target_files`) |

### Fail with --require-files when no files are found

Without `--require-files`, `all` exits with code 0 even when it finds no file to validate. If a path is wrong or a checkout is incomplete, CI passes without validating anything. In CI, add `--require-files`.

```bash
$ rdetoolkit validate all --require-files
✗ INVALID: /path/to/empty

Errors:
  1. Field: 
     Type: no_target_files
     Message: No standard RDE file was found to validate (--require-files). Searched under the project directory: container/data/tasksupport/, template/tasksupport/, input/invoice/, input/metadata/. Remediation: pass the project root created by 'rdetoolkit init' (the directory that contains container/, template/ and input/); for a Runner data/ directory use 'rdetoolkit doctor'.

$ echo $?
1
```
With `--format json`, this failure is output as one element of the same JSON array as the other validation results. To check a Runner `data/` directory, use [`rdetoolkit doctor`](/rdetoolkit/en/usage/diagnostics) instead of `validate all`.

### Legacy templates/ directory

The directory that `rdetoolkit init` creates is `template/tasksupport/` (singular). If there is no `template/tasksupport/` and only `templates/tasksupport/` exists, as in projects created with v1, `all` reads `templates/tasksupport/` and issues the warning `deprecated_layout`.

```text
Warnings:
  1. Field: 
     Type: deprecated_layout
     Message: templates/tasksupport/ is deprecated and was read because template/tasksupport/ does not exist. Run 'rdetoolkit migrate apply' to rename templates/ to template/.
```
This warning causes a failure (exit code 1) only with `--strict`. `rdetoolkit migrate apply --no-dry-run -o <output>` renames `templates/` to `template/` when it writes a copy of the project to the output location. You can also rename `templates/` to `template/` by hand. Even with `--require-files`, this warning alone does not count as a "validated file".

### Exit codes

| Exit code | State | Description |
|---|---|---|
| 0 | Success | All validations succeeded |
| 1 | Validation failure | There is a problem with the data or the schema |
| 2 | Usage error | Invalid arguments, or a file is missing |

### Examples

When schema validation succeeds (exit code 0)

```bash
$ rdetoolkit validate invoice-schema container/data/tasksupport/invoice.schema.json
✓ VALID: container/data/tasksupport/invoice.schema.json

$ echo $?
0
```

When the invoice violates the schema (exit code 1)

```bash
$ rdetoolkit validate invoice container/data/invoice/invoice.json --schema container/data/tasksupport/invoice.schema.json
✗ INVALID: container/data/invoice/invoice.json

Errors:
  1. Field: custom
     Type: required
     Message: 'toy_data1' is a required property

$ echo $?
1
```

When a file is missing (exit code 2)

```bash
$ rdetoolkit validate invoice-schema /nonexistent/schema.json
Usage: rdetoolkit validate invoice-schema [OPTIONS] SCHEMA_PATH
Try 'rdetoolkit validate invoice-schema --help' for help.
╭─ Error ──────────────────────────────────────────────────────────────────────╮
│ Invalid value for 'SCHEMA_PATH': File '/nonexistent/schema.json' does not    │
│ exist.                                                                       │
╰──────────────────────────────────────────────────────────────────────────────╯

$ echo $?
2
```

Validating metadata

```bash
rdetoolkit validate metadata-def container/data/tasksupport/metadata-def.json
rdetoolkit validate metadata container/data/meta/metadata.json --schema container/data/tasksupport/metadata-def.json
```

Validating the whole project

```bash
rdetoolkit validate all ./rde-project
```

The paths shown are actually absolute paths.

### Using it in CI

A job fails when the exit code is not 0, so in CI you only need to run the command to validate. In CI, add `--strict --require-files` to also treat warnings and the "nothing was validated" state as failures.

```yaml title=".github/workflows/rde-validation.yml"
name: RDE Validation

on: [push, pull_request]

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install rdetoolkit
        run: pip install rdetoolkit

      - name: Validate the RDE project
        run: rdetoolkit validate all ./rde-project --strict --require-files
```

```yaml title=".gitlab-ci.yml"
validate:
  stage: test
  image: python:3.12
  script:
    - pip install rdetoolkit
    - rdetoolkit validate all ./rde-project --strict --require-files
```

## Validating from Python

The validation functions and classes are in `rdetoolkit.validation`. When validation fails, `InvoiceSchemaValidationError` is raised for invoices and `MetadataValidationError` for metadata. Both are in `rdetoolkit.exceptions`.

| API | What it does |
|---|---|
| `InvoiceValidator(schema_path)` | Loads `invoice.schema.json` and creates a validator. Validates an invoice with `validate(path=...)` or `validate(obj=...)` |
| `invoice_validate(path, schema)` | Validates an `invoice.json` file |
| `MetadataDefinitionValidator()` | Validates `metadata-def.json` with `validate(path=...)` or `validate(json_obj=...)` |
| `metadata_validate(path)` | Validates a `metadata.json` file |

### Validating invoice.schema.json and invoice.json

`InvoiceValidator` validates `invoice.schema.json` itself when it is created, and validates the invoice with `validate()`. The schema itself is validated when its file name is `invoice.schema.json`.

```python title="validate_invoice.py"
import json
from pathlib import Path

from rdetoolkit.exceptions import InvoiceSchemaValidationError
from rdetoolkit.validation import InvoiceValidator

schema = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "https://rde.nims.go.jp/rde/dataset-templates/dataset_template_custom_sample/invoice.schema.json",
    "description": "RDEデータセットテンプレートサンプル固有情報invoice",
    "type": "object",
    "required": ["custom", "sample"],
    "properties": {
        "custom": {
            "type": "object",
            "label": {"ja": "固有情報", "en": "Custom Information"},
            "required": ["sample1"],
            "properties": {
                "sample1": {
                    "label": {"ja": "サンプル１", "en": "sample1"},
                    "type": "string",
                    "format": "date",
                    "options": {"unit": "A"},
                },
                "sample2": {
                    "label": {"ja": "サンプル２", "en": "sample2"},
                    "type": "number",
                    "options": {"unit": "b"},
                },
            },
        },
        "sample": {
            "type": "object",
            "label": {"ja": "試料情報", "en": "Sample Information"},
            "properties": {
                "generalAttributes": {
                    "type": "array",
                    "items": [
                        {
                            "type": "object",
                            "required": ["termId"],
                            "properties": {
                                "termId": {"const": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e"}
                            },
                        }
                    ],
                },
                "specificAttributes": {"type": "array", "items": []},
            },
        },
    },
}

data = {
    "datasetId": "1s1199df4-0d1v-41b0-1dea-23bf4dh09g12",
    "basic": {
        "dateSubmitted": "",
        "dataOwnerId": "0c233ef274f28e611de4074638b4dc43e737ab993132343532343430",
        "dataName": "test-dataset",
        "instrumentId": None,
        "experimentId": None,
        "description": None,
    },
    "custom": {"sample1": "2023-01-01", "sample2": 1.0},
    "sample": {
        "sampleId": "",
        "names": ["test"],
        "composition": None,
        "referenceUrl": None,
        "description": None,
        "generalAttributes": [
            {"termId": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e", "value": None}
        ],
        "specificAttributes": [],
        "ownerId": "de17c7b3f0ff5126831c2d519f481055ba466ddb6238666132316439",
    },
}

schema_path = Path("tasksupport/invoice.schema.json")
schema_path.parent.mkdir(parents=True, exist_ok=True)
schema_path.write_text(json.dumps(schema, ensure_ascii=False, indent=2), encoding="utf-8")

validator = InvoiceValidator(schema_path)
try:
    validator.validate(obj=data)
    print("Validation successful")
except InvoiceSchemaValidationError as error:
    print(error)
```

If you put a non-numeric value in `custom.sample2`, you get the following error.

```text
Error in validating invoice.json:
1. Field: custom.sample2
   Type: type
   Context: 'abc' is not of type 'number'
```

### Reading invoice.schema.json errors

If `invoice.schema.json` itself has a problem, `InvoiceSchemaValidationError` is raised when the `InvoiceValidator` is created. The message shows the field that caused the error, the kind of error, and the details.

```text
Validation Errors in invoice.schema.json. Please correct the following fields
1. Field: required.1
   Type: literal_error
   Context: Input should be 'custom' or 'sample'
```

This example shows that `required` contains a value other than `custom` and `sample`.

A common mistake is defining `sample` in `properties` without including it in `required`. In that case, you get the following error.

```text
Validation Errors in invoice.schema.json. Please correct the following fields
1. Field:
   Type: value_error
   Context: Value error, sample is required but is None
```
```json title="Problematic schema"
{
    "required": ["custom"],
    "properties": {
        "custom": { "...": "..." },
        "sample": { "...": "..." }
    }
}
```

```json title="Corrected schema"
{
    "required": ["custom", "sample"],
    "properties": {
        "custom": { "...": "..." },
        "sample": { "...": "..." }
    }
}
```

### Validating sample information

When you develop a structuring process locally, you prepare `invoice.json` (the invoice) in advance. When you write sample information, it takes one of the following two forms.

#### 1. Adding new sample information

`sampleId`, `names`, and `ownerId` in `sample` are required.

```json title="New sample information"
"sample": {
    "sampleId": "de1132316439",
    "names": ["test"],
    "composition": null,
    "referenceUrl": null,
    "description": null,
    "generalAttributes": [
        {"termId": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e", "value": null}
    ],
    "specificAttributes": [],
    "ownerId": "de17c7b3f0ff5126831c2d519f481055ba466ddb6238666132316439"
}
```

#### 2. Referencing existing sample information

`sampleId` in `sample` is required.

```json title="Reference to existing sample information"
"sample": {
    "sampleId": "de1132316439",
    "names": [],
    "composition": null,
    "referenceUrl": null,
    "description": null,
    "generalAttributes": [
        {"termId": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e", "value": null}
    ],
    "specificAttributes": [],
    "ownerId": "de17c7b3f0ff5126831c2d519f481055ba466ddb6238666132316439"
}
```

If neither is satisfied, you get an error like the following.

```text title="Example of a sample information error"
Error in validating system standard field.
Please correct the following fields in invoice.json
Field: sample
Type: anyOf
Context: {'sampleId': '', 'names': 'test', 'generalAttributes': [...], 'specificAttributes': [], 'ownerId': ''} is not valid under any of the given schemas
```

If the `basic` fields have missing or extra items, or invalid values, you get an error in the same format.

```text title="Example of a basic information error"
Error in validating system standard field.
Please correct the following fields in invoice.json
Field: basic.dataOwnerId
Type: pattern
Context: String does not match expected pattern
```

### Validating metadata-def.json and metadata.json

```python title="validate_metadata.py"
from rdetoolkit.exceptions import MetadataValidationError
from rdetoolkit.validation import MetadataDefinitionValidator, metadata_validate

try:
    MetadataDefinitionValidator().validate(path="data/tasksupport/metadata-def.json")
    metadata_validate("data/meta/metadata.json")
    print("Validation successful")
except MetadataValidationError as error:
    print(error)
```

For example, a definition without `schema` and without an English name gives the following error.

```text
Validation Errors in metadata-def.json. Please correct the following fields
1. Field: x.name.en
   Type: missing
   Context: Field required
2. Field: x.schema
   Type: missing
   Context: Field required
```

## Workflow during development

- Validate the schema files (`invoice.schema.json`, `metadata-def.json`) first, then the data files (`invoice.json`, `metadata.json`).
- Run `rdetoolkit validate all --strict --require-files` in CI to validate every time a file changes.
- Before running a structuring process, check with `rdetoolkit run REF --validate-only` that the settings and invoice pass.
- Handle exit code 1 (a data or schema problem) and exit code 2 (an argument or file problem) separately.

## Next steps

- [Schema files](/rdetoolkit/en/usage/metadata_definition_file): look up the schema formats
- [How to handle errors](/rdetoolkit/en/usage/structured_process/errorhandling): handle error codes at run time
- [Error catalog](/rdetoolkit/en/reference/error-catalog): look up how to handle errors 4001 through 4004
- [API reference](/rdetoolkit/en/api): details of `rdetoolkit.validation`
