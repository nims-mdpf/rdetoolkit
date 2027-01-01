---
title: rdetoolkit.cmd.gen_excelinvoice
slug: rdetoolkit/cmd/gen_excelinvoice
---

`rdetoolkit.cmd.gen_excelinvoice` は CLI の `new excelinvoice` の実装です(非推奨の別名 `make-excelinvoice` も同じ処理です)。`invoice.schema.json` から Excel invoice のテンプレートを作ります。

---

## `GenerateExcelInvoiceCommand` [#src.rdetoolkit.cmd.gen_excelinvoice.GenerateExcelInvoiceCommand]

```python
class GenerateExcelInvoiceCommand(
    invoice_schema_file: pathlib.Path,
    output_path: pathlib.Path,
    mode: Literal['file', 'folder'],
)
```

### `invoice_schema_file` [#src.rdetoolkit.cmd.gen_excelinvoice.GenerateExcelInvoiceCommand.invoice_schema_file]

```python
invoice_schema_file = invoice_schema_file
```

### `mode` [#src.rdetoolkit.cmd.gen_excelinvoice.GenerateExcelInvoiceCommand.mode]

```python
mode = mode
```

### `output_path` [#src.rdetoolkit.cmd.gen_excelinvoice.GenerateExcelInvoiceCommand.output_path]

```python
output_path = output_path
```

### `invoke` [#src.rdetoolkit.cmd.gen_excelinvoice.GenerateExcelInvoiceCommand.invoke]

```python
def invoke(self) -> None
```

Generate an Excel invoice template from the provided schema.
