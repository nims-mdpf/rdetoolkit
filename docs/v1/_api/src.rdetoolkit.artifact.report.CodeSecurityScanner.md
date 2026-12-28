## `CodeSecurityScanner` [#src.rdetoolkit.artifact.report.CodeSecurityScanner]

```python
class CodeSecurityScanner(source_dir: str | Path)
```

### `results` [#src.rdetoolkit.artifact.report.CodeSecurityScanner.results]

```python
results = []
```

### `source_dir` [#src.rdetoolkit.artifact.report.CodeSecurityScanner.source_dir]

```python
source_dir = Path(source_dir) if isinstance(source_dir, str) else source_dir
```

### `get_results` [#src.rdetoolkit.artifact.report.CodeSecurityScanner.get_results]

```python
def get_results(self) -> list[CodeSnippet]
```

Retrieve the list of code snippets stored in the results.

**Returns:**

| Type | Description |
| --- | --- |
| `list[CodeSnippet]` | list[CodeSnippet]: A list of CodeSnippet objects representing the results. |

### `scan` [#src.rdetoolkit.artifact.report.CodeSecurityScanner.scan]

```python
def scan(self) -> list[CodeSnippet]
```

Scans the source directory for Python files, excluding specific directories, and processes each Python file found.

This method traverses the directory tree starting from `self.source_dir`,
skipping directories named "venv" and "site-packages". For each Python file
(files with a ".py" extension) encountered, it calls the `scan_file` method
with the file's path.

**Returns:**

| Type | Description |
| --- | --- |
| `list[CodeSnippet]` | None |

### `scan_file` [#src.rdetoolkit.artifact.report.CodeSecurityScanner.scan_file]

```python
def scan_file(self, file_path: Path) -> None
```

Scans a file for vulnerabilities based on predefined patterns and stores the results.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `file_path` | `Path` | The path to the file to be scanned. | *required* |

**Behavior:**

- Reads the file line by line.
- Searches each line for matches against vulnerability patterns.
- If a match is found, extracts a snippet of surrounding lines for context.
- Appends the result, including the file path, snippet, and vulnerability description, to the results list.

**Error Handling:**

- Logs an error and exits the function if the file cannot be read.

**Note:**

- The file path in the results is relative to the source directory.
- The snippet includes up to 3 lines before and 4 lines after the matched line.
