## `ExternalConnScanner` [#src.rdetoolkit.artifact.report.ExternalConnScanner]

```python
class ExternalConnScanner(source_dir: str | Path)
```

### `external_comm_packages` [#src.rdetoolkit.artifact.report.ExternalConnScanner.external_comm_packages]

```python
external_comm_packages = ['requests', 'urllib', 'urllib3', 'httplib', 'http.client', 'socket', 'ftplib', 'telnetlib', 'smtplib', 'aiohttp', 'httpx', 'pycurl']
```

### `source_dir` [#src.rdetoolkit.artifact.report.ExternalConnScanner.source_dir]

```python
source_dir = Path(source_dir) if isinstance(source_dir, str) else source_dir
```

### `scan` [#src.rdetoolkit.artifact.report.ExternalConnScanner.scan]

```python
def scan(self) -> list[CodeSnippet]
```

Scans the source directory for Python files and extracts code snippets that match specified patterns for external communication package usage.

**Returns:**

| Type | Description |
| --- | --- |
| `list[CodeSnippet]` | list[CodeSnippet]: A list of `CodeSnippet` objects containing the file |
| `list[CodeSnippet]` | path and the relevant code snippet for each match. |
