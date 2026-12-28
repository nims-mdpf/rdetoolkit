## `gen_excelinvoice` [#src.rdetoolkit.cmd.gen_excelinvoice]

### `logger` [#src.rdetoolkit.cmd.gen_excelinvoice.logger]

```python
logger = get_logger(__name__)
```

### `GenerateExcelInvoiceCommand` [#src.rdetoolkit.cmd.gen_excelinvoice.GenerateExcelInvoiceCommand]

```python
class GenerateExcelInvoiceCommand(
    invoice_schema_file: pathlib.Path,
    output_path: pathlib.Path,
    mode: Literal['file', 'folder'],
)
```

#### `invoice_schema_file` [#src.rdetoolkit.cmd.gen_excelinvoice.GenerateExcelInvoiceCommand.invoice_schema_file]

```python
invoice_schema_file = invoice_schema_file
```

#### `mode` [#src.rdetoolkit.cmd.gen_excelinvoice.GenerateExcelInvoiceCommand.mode]

```python
mode = mode
```

#### `output_path` [#src.rdetoolkit.cmd.gen_excelinvoice.GenerateExcelInvoiceCommand.output_path]

```python
output_path = output_path
```

#### `invoke` [#src.rdetoolkit.cmd.gen_excelinvoice.GenerateExcelInvoiceCommand.invoke]

```python
def invoke(self) -> None
```

Generate an Excel invoice template from the provided schema.
