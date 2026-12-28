## `InvoiceJsonGenerator` [#src.rdetoolkit.cmd.command.InvoiceJsonGenerator]

```python
class InvoiceJsonGenerator(path: Union[str, Path] = 'invoice.json')
```

### `path` [#src.rdetoolkit.cmd.command.InvoiceJsonGenerator.path]

```python
path = path
```

### `generate` [#src.rdetoolkit.cmd.command.InvoiceJsonGenerator.generate]

```python
def generate(self) -> dict[str, Any]
```

Generate a invoice.json file based on the specified path.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The content of the invoice.json file. |
