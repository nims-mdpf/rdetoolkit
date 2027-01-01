---
title: rdetoolkit.invoice_generator
slug: rdetoolkit/invoice_generator
---

`rdetoolkit.invoice_generator` generates `invoice.json` from `invoice.schema.json`. The CLI command `rdetoolkit new invoice` calls this function ([CLI reference](</rdetoolkit/en/reference/cli>)).

---

## `generate_invoice_from_schema` [#src.rdetoolkit.invoice_generator.generate_invoice_from_schema]

```python
def generate_invoice_from_schema(
    schema_path: Path | str,
    output_path: Path | str | None = None,
    *,
    fill_defaults: bool = True,
    required_only: bool = False,
) -> dict[str, Any]
```

Generate invoice.json from invoice.schema.json.

Creates a valid invoice.json file based on the structure and requirements
defined in invoice.schema.json. Supports both minimal (required fields only)
and complete (with defaults) generation modes.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `schema_path` | `Path \| str` | Path to invoice.schema.json file. | *required* |
| `output_path` | `Path \| str \| None` | Optional path to write generated invoice.json. If None, returns dict without writing to file. | `None` |
| `fill_defaults` | `bool` | If True, populate type-based default values. Honors 'default' and 'examples' from schema when present. | `True` |
| `required_only` | `bool` | If True, only include required fields from schema. If False, include all properties defined in schema. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: Generated invoice data structure. |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If schema_path does not exist. |
| `ValueError` | If schema is invalid or missing required sections. |
| `InvoiceSchemaValidationError` | If generated invoice fails validation. |

**Examples:**

```python
>>> # Generate with all defaults, write to file
>>> invoice = generate_invoice_from_schema(
...     "invoice.schema.json",
...     "invoice.json",
...     fill_defaults=True
... )
```

```python
>>> # Generate required fields only, return dict
>>> invoice = generate_invoice_from_schema(
...     "invoice.schema.json",
...     required_only=True
... )
```
