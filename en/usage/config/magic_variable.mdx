---
title: Fill invoice values automatically with magic variables
slug: usage/config/magic_variable
sidebar:
  label: Magic variables
---

Magic variables replace expressions such as `${filename}`, written in the data name or description of the invoice, with the input file name or with values from the invoice or metadata when a structuring process runs. This page is for you if you want data names filled in consistently without typing them by hand. It explains how to use magic variables with the v2 flow entry point (`rdetoolkit run REF`, `run(flow=...)`) and how they differ from the v1 callback entry point.

When you register a lot of data, typing a file name or experiment ID into every data name takes time and invites typos. Write one expression in the invoice, and the Runner fills in the value for each tile (the unit in which the flow is called once).

## Quick start

With the flow entry point, write `${...}` in `basic.dataName` of the invoice, and replacement is on. However, if the settings file contains `system.magic_variable: false`, nothing is replaced ([see below](#turn-replacement-on-or-off)).

```json title="data/invoice/invoice.json (excerpt)"
{
  "basic": {
    "dataName": "${invoice:custom:toy_data1}_${filename}"
  },
  "custom": {
    "toy_data1": "2023-01-01"
  }
}
```

Put one file, `sample.csv`, in `data/inputdata/` and run the flow. Replace `modules.processing:pipeline` with the `module:function` of your own flow.

```bash
rdetoolkit run modules.processing:pipeline
```

After the run, `data/invoice/invoice.json` looks like this.

```json title="data/invoice/invoice.json after the run (excerpt)"
{
  "basic": {
    "dataName": "2023-01-01_sample.csv"
  }
}
```

![magic_filename](/rdetoolkit/blume-assets/content/img/magic_filename.svg)

To test locally, write the expression in `data/invoice/invoice.json` instead of entering it on the RDE registration screen.

## Fields that are replaced

With the flow entry point, only two fields are replaced: `basic.dataName` and `basic.description`, when their value is a string. Each is read as a template only when it contains `${`. Strings without `${` stay as they are. Other fields, objects, and arrays are not changed. The feature does not replace values throughout the whole invoice.

After the replacement, [automatic transcription to the description](/rdetoolkit/en/usage/structured_process/feature_description) may append text to `basic.description`.

## Available expressions

| Expression | Value |
| --- | --- |
| `${filename}` | The name of the tile's input file, including the extension. Available only when the tile has exactly one input file |
| `${invoice:basic:<key>}` | `basic.<key>` of the original invoice |
| `${invoice:custom:<key>}` | `custom.<key>` of the original invoice |
| `${invoice:sample:names}` | The non-empty strings in `sample.names` of the original invoice, joined with `_` in their original order |
| `${invoice-original:basic:<key>}` | Refers to the original invoice, like `invoice:`. Use it when you want to state the source explicitly. You can write `custom` and `sample:names` in the same form |
| `${invoice-current:basic:<key>}` | Refers to the tile's invoice just before the replacement. You can write `custom` and `sample:names` in the same form |
| `${metadata:constant:<key>}` | `constant.<key>.value` in the tile's `meta/metadata.json` |

The original invoice is the invoice that the Runner read before it created the tiles. In modes that create an invoice per row, such as SmartTable mode, `invoice:` refers to the original invoice and `invoice-current:` refers to the invoice that reflects the values of that row.

Sources and sections that are not in the table, such as `metadata:variable:<key>`, are not available.

### `${filename}` works only with exactly one input file

`${filename}` becomes the file name when the tile has exactly one input file (`paths.rawfiles`). If you write `${filename}` and the tile has zero files or two or more, you get error 4010. In Invoice mode, if you put several files in `inputdata/`, one tile gets several files, so take care. If you do not write `${filename}`, the number of input files does not matter.

The CSV files that the Runner creates per row in SmartTable mode do not count as input files.

### Metadata constants are read from the flow's output

The replacement runs after the flow runs. So `${metadata:constant:<key>}` gets the value from the `meta/metadata.json` that the flow wrote. If the flow did not write `metadata.json`, or the key is missing, you get error 4010.

## Syntax rules for expressions

- Whitespace around an expression is ignored (`${ filename }` is the same as `${filename}`). Whitespace inside an expression, extra separators, empty keys, and nested expressions are errors.
- Keys can contain Unicode letters and digits, `_`, and `-`. You cannot traverse with dots, slashes, or square brackets (such as `custom:a.b`).
- Write `$${filename}` to keep the literal string `${filename}` without replacing it. Plain braces outside an expression (such as `{x}`) stay as they are.
- An unclosed `${` is an error.

Lengths have these limits.

| Target | Limit |
| --- | --- |
| Template in one field | 16,384 characters and 128 expressions |
| One field after replacement | 16,384 characters |
| `basic.dataName` after replacement | 1 to 4,096 characters. Control characters are not allowed |

You can add stricter constraints in `invoice.schema.json`.

## When a value is missing

By default, an expression whose value cannot be found causes error 4010, and the tile fails. A missing source, a missing key, a `null` value, an empty string, and an empty list are all errors, and the error states which reason applies.

To allow missing values, set `custom.interpolation.missing` to `omit`. An expression without a value becomes empty, and if it has `_` on both sides, the two `_` collapse into one.

```yaml title="rdeconfig.yaml"
custom:
  interpolation:
    missing: omit
```

In this case, `A_${invoice:custom:lot}_B` becomes `A_B` when `custom.lot` is missing. `_` characters inside the referenced value itself are not removed. If `dataName` becomes empty after the replacement, it is an error (4007) even with `omit`.

Values are converted to strings as follows.

- Numbers and booleans are converted as is (`0` becomes `0`, `false` becomes `False`).
- `sample.names` joins only the non-empty strings with `_`. An element that is not a string is an error.
- Objects and lists cannot be used and cause an error.
- Unicode characters in values are used as is, without normalization. Values that look like paths are treated as strings and are never opened as files.

## Turn replacement on or off

With the flow entry point, the behavior depends on how you write `system.magic_variable`.

| `system.magic_variable` | Behavior |
| --- | --- |
| Not set (default) | Automatic. Only fields that contain `${` are replaced |
| `true` | On |
| `false` | Off. Strings, including expressions, stay as they are |

When replacement is off and a target field still contains an expression, the Runner records a warning in the event log (code 1102, for example `Field basic.dataName interpolation disabled at tile 0.`).

Use `custom.interpolation` to state the policy and the handling of missing values explicitly.

```yaml title="rdeconfig.yaml"
custom:
  interpolation:
    policy: auto     # auto | enabled | disabled
    missing: error   # error | omit
```

`custom.interpolation` accepts only `policy` and `missing`. If you write any other key, or if `system.magic_variable` and `policy` disagree (for example `magic_variable: true` and `policy: disabled`), the run fails with error 4009 before the flow is called.

:::warning[Settings with `magic_variable: false` do not replace anything]
The `rdeconfig.yaml` that `rdetoolkit new config` creates, and settings carried over from v1, often state `magic_variable: false` explicitly. With the flow entry point, this means "off", and `${...}` stays as is. To use automatic replacement, delete this line.
:::

## When the replacement runs

The replacement is one of the post-processing steps that the Runner performs after the flow runs. If you read `invoice/invoice.json` or `InvoiceData` inside the flow, it still contains expressions such as `${filename}`. Do not write processing that needs the replaced values in the flow. Leave it to the Runner.

The order of the post-processing steps is fixed for each mode and is the same as in v1.

| Mode | Order of post-processing |
| --- | --- |
| Invoice, SmartTable | Thumbnail → save the invoice to `structured/` → magic variables → transcription to the description |
| ExcelInvoice, MultiDataTile | Magic variables → thumbnail → save the invoice to `structured/` → transcription to the description |
| RDEFormat | Thumbnail → transcription to the description (no magic variables) |

In SmartTable mode, the replacement runs on each row's tile. On the tile that registers the original table with `smarttable.save_table_file: true`, neither the flow nor the replacement runs.

## When the replacement fails

There are three error codes for the replacement.

| Code | Name | Condition |
| --- | --- | --- |
| 4009 | `InvalidMagicExpression` | The expression syntax is wrong, or `custom.interpolation` is invalid |
| 4010 | `MissingMagicSource` | A referenced value cannot be found, or `${filename}` is used and the tile does not have exactly one input file |
| 4007 | `InvalidMagicOutput` | The replaced value does not satisfy `invoice.schema.json`, the length limits, or the `dataName` rules |

For example, if you write a key that does not exist, such as `${invoice:custom:nokey}`, `data/job.failed` looks like this.

```text title="data/job.failed"
ErrorCode=4010
ErrorMessage=basic.dataName at tile 0: missing_key from invoice.custom.nokey Remediation: Provide the requested invoice/metadata field or exactly one raw file for filename; use custom.interpolation.missing=omit only for intentionally absent values.
```

The replaced invoice is validated against `invoice.schema.json` and then written in one step. If the expressions, the validation, or the write fails, the tile's `invoice.json` is not changed and keeps its expressions.

Only `invoice.json` is protected, though. Files that the flow wrote (`meta/metadata.json`, files under `structured/`, and so on) and the outputs of post-processing steps that ran before the replacement remain. In Invoice and SmartTable modes, the invoice is saved to `structured/` before the replacement, so that copy contains the unreplaced expressions. `job.failed` is written only when the whole run is `failed`. It is not written for a `partial` run, in which only some tiles failed under `execution.on_iteration_error: continue`. To see which tiles failed, check the RunReport or run `rdetoolkit report explain data/logs/run_report_<run_id>.json`.

After you fix the cause, run again in the same data directory without deleting anything. The rerun is recorded under a new run ID and rewrites the invoices and outputs of the tiles it runs. A `job.failed` from an earlier run is not removed even when the rerun succeeds, so check the result in the latest RunReport.

## Check before you run

`rdetoolkit run REF --validate-only` checks the syntax of the expressions in the original invoice. If the syntax is wrong, it fails with exit code 1. Values are resolved per tile at run time, so this step does not check them.

```text
Validation failed: Field basic.dataName: Expression key must be a direct name without whitespace or traversal syntax at offset 2. Remediation: Use filename, invoice:basic/custom:field, invoice:sample:names, or metadata:constant:key inside ${...}; use $${...} for a literal. Check the reported character offset and parser limits.
```

Add `--explain` to show the expected replacement for each planned tile (`magic_preview`) without writing files or calling the flow. For example, if there are two input files and you wrote `${filename}`, you see this.

```bash
rdetoolkit run modules.processing:pipeline --validate-only --explain
```

```text
Magic preview: previewed (pre_flow_snapshot)
  previewed (pre_flow_snapshot): 1 tile(s)
  tile 0 basic.dataName: unavailable [4010] filename_not_unique. Remedy: Provide the requested invoice/metadata field or exactly one raw file for filename; use custom.interpolation.missing=omit only for intentionally absent values.
  Checked: syntax, source_resolution, normalization, output_limits
  Not checked: invoice_schema, invoice_standard_checks, flow_side_effects
```

`--explain` exits with code 0 even when it finds problems. Read the output and decide. The overall status is one of `previewed`, `disabled` (turned off in the settings), `deferred`, `no_templates`, or `not_applicable` (RDEFormat). Metadata expressions have no value until the flow creates `metadata.json`, so they are always `deferred`. In SmartTable and ExcelInvoice modes, the invoice is created from the table rows, so both the tiles and the overall status are `deferred`. Add `--format json` to get the same content as JSON.

The preview does not check invoice schema validation or changes that the flow makes (the items listed under `Not checked`). Even if the preview shows no problems, the registration can still fail.

To check from Python without writing any files, use `rdetoolkit.domain.magic`.

```python title="preview.py"
from pathlib import Path

from rdetoolkit.domain.magic import ResolutionContext, preview_invoice, resolve_invoice

context = ResolutionContext.from_sources(
    original_invoice={"custom": {"batch": "B-1"}},
    current_invoice={"basic": {"dataName": "${invoice:custom:batch}_${filename}"}},
    rawfiles=(Path("sample.csv"),),
)
print(resolve_invoice(context)["basic"]["dataName"])  # B-1_sample.csv
for diagnostic in preview_invoice(context).diagnostics:
    print(diagnostic.expression, diagnostic.status)    # for example: invoice:custom:batch resolved
```

`preview_invoice` returns only diagnostics, without values. `resolve_invoice` returns the replaced invoice and raises `RdeValidationError` with 4009 / 4010 / 4007 on failure.

## Behavior with the v1 callback entry point

`run(custom_dataset_function=...)` and `rdetoolkit run --legacy` perform the same replacement as v1. The v2 interpolation behavior on this page does not apply.

- Replacement runs only when you write `system.magic_variable: true`. The default is `false`.
- Only `basic.dataName` is replaced. `basic.description` is not.
- The available expressions are `${filename}`, `${invoice:basic:<key>}`, `${invoice:custom:<key>}`, `${invoice:sample:names}`, and `${metadata:constant:<key>}`. `invoice-original:`, `invoice-current:`, and the `$${...}` escape are not available.
- `${filename}` gets the name of the first of the tile's input files in name order. Several files do not cause an error.
- `invoice:` values are read from `invoice_org` (the original invoice that the Runner secured at the start of the run).
- When a value is `null` or an empty string, a warning is logged and that expression is skipped. Consecutive underscores such as `__` then collapse into one.
- A key that does not exist or an unsupported expression causes a failure, and `job.failed` contains error code 1.

```text title="data/job.failed"
ErrorCode=1
ErrorMessage=Field 'custom.nokey' is missing for magic variable 'invoice:custom:nokey'
```

The replacement order (the post-processing table) is the same for both entry points.

## Next steps

- Check how to write `system.*` and `custom` in [Configuration file](/rdetoolkit/en/user-guide/config)
- [Automatic transcription to the data tile description](/rdetoolkit/en/usage/structured_process/feature_description)
- Check the metadata definitions in [Schema files](/rdetoolkit/en/usage/metadata_definition_file)
- Look up remedies for 4007, 4009, and 4010 in the [Error catalog](/rdetoolkit/en/reference/error-catalog)
