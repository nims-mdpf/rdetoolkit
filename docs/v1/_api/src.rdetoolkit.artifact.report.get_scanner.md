## `get_scanner` [#src.rdetoolkit.artifact.report.get_scanner]

```python
def get_scanner(
    scanner_type: Literal['vulnerability', 'external'],
    source_dir: str | Path,
) -> ICodeScanner
```

A method to switch the type of scanner (vulnerability or external).

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `scanner_type` | `Literal['vulnerability', 'external']` | Expected to be either "vulnerability" or "external". | *required* |
| `source_dir` | `str \| Path` | The directory to be scanned. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `ICodeScanner` | An instance of the corresponding scanner. |
