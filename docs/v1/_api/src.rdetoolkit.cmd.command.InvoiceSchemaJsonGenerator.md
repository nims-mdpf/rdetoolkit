## `InvoiceSchemaJsonGenerator` [#src.rdetoolkit.cmd.command.InvoiceSchemaJsonGenerator]

```python
class InvoiceSchemaJsonGenerator(path: Union[str, Path] = 'invoice.schema.json')
```

### `path` [#src.rdetoolkit.cmd.command.InvoiceSchemaJsonGenerator.path]

```python
path = path
```

### `generate` [#src.rdetoolkit.cmd.command.InvoiceSchemaJsonGenerator.generate]

```python
def generate(self) -> dict[str, Any]
```

Generate a invoice.schema.json file based on the specified path.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The content of the generated invoice.schema.json file. |
