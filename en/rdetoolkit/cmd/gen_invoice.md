---
title: rdetoolkit.cmd.gen_invoice
slug: rdetoolkit/cmd/gen_invoice
---

`rdetoolkit.cmd.gen_invoice` implements the CLI command `new invoice` (its deprecated alias `gen-invoice` runs the same code). It delegates the generation to [rdetoolkit.invoice_generator](</rdetoolkit/en/rdetoolkit/invoice_generator>).

---

## `GenerateInvoiceCommand` [#src.rdetoolkit.cmd.gen_invoice.GenerateInvoiceCommand]

```python
class GenerateInvoiceCommand(
    schema_path: Path,
    output_path: Path,
    *,
    fill_defaults: bool = True,
    required_only: bool = False,
    output_format: Literal['pretty', 'compact'] = 'pretty',
)
```

Command to generate invoice.json from invoice.schema.json.

This command provides CLI functionality to create invoice.json files
from invoice schema definitions, supporting various generation modes
and output formats.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `schema_path` | `Path` | Path to invoice.schema.json file. |
| `output_path` | `Path` | Path where invoice.json will be written. |
| `fill_defaults` | `bool` | Whether to populate type-based default values. |
| `required_only` | `bool` | Whether to include only required fields. |
| `output_format` | `Literal['pretty', 'compact']` | Output JSON format ("pretty" or "compact"). |

**Example:**

\>\>\> cmd = GenerateInvoiceCommand(
...     schema_path=Path("invoice.schema.json"),
...     output_path=Path("invoice.json"),
...     fill_defaults=True,
...     required_only=False,
...     output_format="pretty"
... )
\>\>\> cmd.invoke()

### `fill_defaults` [#src.rdetoolkit.cmd.gen_invoice.GenerateInvoiceCommand.fill_defaults]

```python
fill_defaults: bool = fill_defaults
```

### `output_format` [#src.rdetoolkit.cmd.gen_invoice.GenerateInvoiceCommand.output_format]

```python
output_format: Literal['pretty', 'compact'] = output_format
```

### `output_path` [#src.rdetoolkit.cmd.gen_invoice.GenerateInvoiceCommand.output_path]

```python
output_path: Path = output_path
```

### `required_only` [#src.rdetoolkit.cmd.gen_invoice.GenerateInvoiceCommand.required_only]

```python
required_only: bool = required_only
```

### `schema_path` [#src.rdetoolkit.cmd.gen_invoice.GenerateInvoiceCommand.schema_path]

```python
schema_path: Path = schema_path
```

### `invoke` [#src.rdetoolkit.cmd.gen_invoice.GenerateInvoiceCommand.invoke]

```python
def invoke(self) -> None
```

Execute the invoice generation command.

Process flow:
1. Validate schema file exists
2. Generate invoice using generator service
3. Write to output path with appropriate formatting
4. Display success/error messages

**Raises:**

| Type | Description |
| --- | --- |
| `typer.Abort` | If generation or validation fails. |
