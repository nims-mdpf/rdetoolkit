## `DockerfileGenerator` [#src.rdetoolkit.cmd.command.DockerfileGenerator]

```python
class DockerfileGenerator(path: Union[str, Path] = 'Dockerfile')
```

### `path` [#src.rdetoolkit.cmd.command.DockerfileGenerator.path]

```python
path = path
```

### `generate` [#src.rdetoolkit.cmd.command.DockerfileGenerator.generate]

```python
def generate(self) -> list[str]
```

Generate a Dockerfile based on the specified path.

**Returns:**

| Type | Description |
| --- | --- |
| `list[str]` | list[str]: The content of the generated Dockerfile. |
