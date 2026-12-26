## `invoice_validate` [#src.rdetoolkit.validation.invoice_validate]

```python
def invoice_validate(path: str | Path, schema: str | Path) -> None
```

invoice.json validation function.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Union[str, Path]` | invoice.json file path | *required* |
| `schema` | `Union[str, Path]` | invoice.schema.json file path | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If the provided schema file does not exist. |
| `FileNotFoundError` | If the provided invoice.json file does not exist. |
| `InvoiceSchemaValidationError` | If the invoice.json file fails to validate against the schema. |
