## `MetadataDefJsonGenerator` [#src.rdetoolkit.cmd.command.MetadataDefJsonGenerator]

```python
class MetadataDefJsonGenerator(path: Union[str, Path] = 'metadata-def.json')
```

### `path` [#src.rdetoolkit.cmd.command.MetadataDefJsonGenerator.path]

```python
path = path
```

### `generate` [#src.rdetoolkit.cmd.command.MetadataDefJsonGenerator.generate]

```python
def generate(self) -> dict[str, Any]
```

Generate a metadata-def.json file based on the specified path.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The content of the metadata-def.json file. |
