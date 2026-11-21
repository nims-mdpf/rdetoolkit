---
title: What is the magic variable feature
slug: usage/config/magic_variable
sidebar:
  label: Magic variables
---

## Purpose

Magic Variables replace variables such as `${filename}`, written in places like the data name in the invoice, with the file name or with values from the invoice or metadata. This page explains which variables you can use, how to enable them, and at which stage of the v2 Runner the replacement happens.

## Problem and background

Structuring processing used to involve chores like these.

- You had to type file names by hand into metadata and data names
- It was hard to write the same file name accurately across many data items
- Registering many files took more working time

The Magic Variable feature was created to solve this.

## Using magic variables

When you register data in RDE, write a variable from the table below in the data name of the invoice (the data tile name in extended modes). Structuring processing then replaces it with a value according to the rules.

To test locally, write the variable in `invoice/invoice.json` (described below).

![magic_filename](../../../img/magic_filename.svg)

## Supported variables

| Variable | Description | Example |
| --- | --- | --- |
| `${filename}` | Original file name, including the extension | `${filename}` → `sample.csv` |
| `${invoice:basic:<field>}` | Value in `basic` of `invoice_org` | `${invoice:basic:experimentId}` → `EXP-42` |
| `${invoice:custom:<field>}` | Value in `custom` of `invoice_org` | `${invoice:custom:batch}` → `B-9` |
| `${invoice:sample:names}` | Non-empty strings in `sample.names` joined with `_` | `["alpha", "", "beta"]` → `alpha_beta` |
| `${metadata:constant:<field>}` | Value of `constant.<field>.value` in the tile's `meta/metadata.json` | `${metadata:constant:project_code}` → `PRJ01` |

`metadata:variable:<field>` values change at run time, so you cannot use them as Magic Variables.

`${filename}` gets the name of the first of the tile's input files in name order. Take care when a tile has several files (for example, when you put several files in `inputdata` in Invoice mode).

### Using invoice variables

Invoice values are always read from `invoice_org` (the original invoice that the Runner secured at the start of the run). The values the user entered are used as is.

- In `basic`, you can use `experimentId`, `dateSubmitted`, and others.
- In `custom`, you can use any key defined in `invoice.schema.json`.
- For `sample.names`, only the non-empty elements are joined with `_`. If the array is empty, you get an error.

### Using metadata constants

`${metadata:constant:<field>}` refers to a `constant` value saved in the tile's `meta/metadata.json`. The replacement happens after the `@flow` function runs, so if the flow writes `meta/metadata.json`, the variable can refer to its values. If the file or the key is missing, you get an error.

## Settings

### 1. Enable it in the settings file

Set `system.magic_variable` to `true`. The default is `false`. The key is the same in the v1-style `data/tasksupport/rdeconfig.yaml` and in the v2-style `rdeconfig.yaml` at the project root.

```yaml title="rdeconfig.yaml"
system:
  magic_variable: true
```

### 2. Write variables in the invoice

You can combine several variables.

```json title="invoice.json"
{
  "basic": {
    "experimentId": "EXP-42",
    "dataName": "${invoice:basic:experimentId}_${metadata:constant:project_code}_${invoice:sample:names}_${filename}"
  },
  "custom": {
    "batch": "B-9"
  },
  "sample": {
    "names": ["alpha", "", "beta"]
  }
}
```

### 3. Check the result

If `meta/metadata.json` has `{"constant": {"project_code": {"value": "PRJ01"}}}` and the input file is `sample.csv`, the tile's `invoice/invoice.json` is replaced as follows.

```json title="invoice.json after processing"
{
  "basic": {
    "experimentId": "EXP-42",
    "dataName": "EXP-42_PRJ01_alpha_beta_sample.csv"
  },
  "custom": {
    "batch": "B-9"
  },
  "sample": {
    "names": ["alpha", "", "beta"]
  }
}
```

When a value is an empty string, a warning is logged and that variable's replacement is skipped. In this case, consecutive underscores such as `__` are suppressed automatically.

## At which Runner stage the replacement happens

In v2, Magic Variable replacement is one of the post-processing steps that the Runner performs after the `@flow` function runs. If you read `invoice/invoice.json` or `InvoiceData` inside the flow, it still holds the values before replacement (such as `${filename}`). Do not write processing that needs the replaced values in the flow. Leave it to the Runner.

The order of the post-processing steps is fixed for each mode and is the same as in v1.

| Mode | Order of post-processing |
| --- | --- |
| Invoice, SmartTableInvoice | Thumbnail → save the invoice to `structured/` → Magic Variable → transcription to the description |
| ExcelInvoice, MultiDataTile | Magic Variable → thumbnail → save the invoice to `structured/` → transcription to the description |
| RDEFormat | Thumbnail → transcription to the description (no Magic Variable) |

## When replacement fails

If a variable cannot be resolved, for example because it refers to a field that does not exist, you get a `StructuredError` and that tile fails. `job.failed` contains error code 1 and the message.

```text title="data/job.failed"
ErrorCode=1
ErrorMessage=Field 'custom.missing' is missing for magic variable 'invoice:custom:missing'
```

If the invoice post-processing (saving to `structured/`, Magic Variable, transcription to the description) fails for a reason other than `StructuredError`, such as an invoice file that cannot be read, you get `ErrorCode=3006` (`InvoiceArtifactFailed`). The flow itself has succeeded. For remedies, see the [Error catalog](/reference/error-catalog).

## What stays the same with the v1 entry point

With a v1-style callback (`run(custom_dataset_function=...)`) too, the available variables, the settings, and the replacement order are the same. The replacement happens after the callback runs.

## Next steps

- Check the `system.*` settings in [Configuration file](/user-guide/config)
- [What is automatic transcription to the data tile description?](/usage/structured_process/feature_description)
- Check the metadata definitions in [Schema files](/usage/metadata_definition_file)
