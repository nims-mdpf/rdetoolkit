---
title: Invoice Generator API
slug: rdetoolkit/cmd/gen_invoice
sidebar:
  label: Invoice Generation
---

## Purpose

This module defines the command for generating `invoice.json` from `invoice.schema.json`. It automatically generates invoice files based on schema definitions and validates them using InvoiceValidator.

## Key Features

### Invoice Generation
- Automatic invoice.json generation from invoice.schema.json
- Automatic default value assignment (schema default → examples → type-based)
- Option to generate required fields only
- Automatic validation after generation

### Output Options
- Pretty/Compact JSON formatting
- Custom output path specification
- Default value population control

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

---

## Practical Usage

### Basic Command Execution

```python title="basic_invoice_generation.py"
from rdetoolkit.cmd.gen_invoice import GenerateInvoiceCommand
from pathlib import Path

# Create invoice generation command
command = GenerateInvoiceCommand(
    schema_path=Path("tasksupport/invoice.schema.json"),
    output_path=Path("invoice/invoice.json"),
)

# Execute command
try:
    command.invoke()
    print("✓ Invoice generation completed")
except Exception as e:
    print(f"✗ Invoice generation error: {e}")
```

### Generation with Custom Options

```python title="custom_invoice_generation.py"
from rdetoolkit.cmd.gen_invoice import GenerateInvoiceCommand
from pathlib import Path

# Generate with required fields only, compact format
command = GenerateInvoiceCommand(
    schema_path=Path("tasksupport/invoice.schema.json"),
    output_path=Path("invoice/invoice.json"),
    fill_defaults=False,      # Don't fill default values
    required_only=True,       # Required fields only
    output_format="compact",  # Compact JSON
)

try:
    command.invoke()
    print("✓ Minimal invoice.json generated")
except Exception as e:
    print(f"✗ Generation error: {e}")
```

### Batch Processing Usage

```python title="batch_invoice_generation.py"
from rdetoolkit.cmd.gen_invoice import GenerateInvoiceCommand
from pathlib import Path

# Generate invoices from multiple schemas
schemas = [
    ("project_a/invoice.schema.json", "project_a/invoice.json"),
    ("project_b/invoice.schema.json", "project_b/invoice.json"),
    ("project_c/invoice.schema.json", "project_c/invoice.json"),
]

results = {"success": [], "failed": []}

for schema_path, output_path in schemas:
    try:
        command = GenerateInvoiceCommand(
            schema_path=Path(schema_path),
            output_path=Path(output_path),
        )
        command.invoke()
        results["success"].append(output_path)
        print(f"✓ {output_path}")
    except Exception as e:
        results["failed"].append((output_path, str(e)))
        print(f"✗ {output_path}: {e}")

print(f"\nSuccess: {len(results['success'])}, Failed: {len(results['failed'])}")
```

## CLI Usage

When using directly from the command line:

```bash
# Basic usage
rdetoolkit gen-invoice tasksupport/invoice.schema.json

# Specify output path
rdetoolkit gen-invoice tasksupport/invoice.schema.json -o invoice/invoice.json

# Generate required fields only
rdetoolkit gen-invoice tasksupport/invoice.schema.json --required-only

# Don't fill default values
rdetoolkit gen-invoice tasksupport/invoice.schema.json --no-fill-defaults

# Output in compact format
rdetoolkit gen-invoice tasksupport/invoice.schema.json --format compact
```

## Default Value Strategy

Default values are determined in the following priority order:

1. Schema `default` field
2. First item from schema `examples` array
3. Type-based default values:
   - string → `""`
   - number → `0.0`
   - integer → `0`
   - boolean → `false`
   - array → `[]`
   - object → `{}`
