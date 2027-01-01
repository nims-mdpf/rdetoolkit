---
title: Report Generation API
slug: rdetoolkit/artifact/report
sidebar:
  label: Report Generation
---

## Purpose

This module provides report generation functionality for RDEToolKit. It creates comprehensive reports from structured processing results, including data summaries, visualizations, and analysis outputs.

## Key Features

### Report Generation
- Comprehensive processing result reports
- Data visualization and charts
- Customizable report templates

### Output Formats
- Support for multiple output formats
- PDF and HTML report generation
- Integration with processing workflows

---

## `report` [#src.rdetoolkit.artifact.report]

### `logger` [#src.rdetoolkit.artifact.report.logger]

```python
logger = get_logger(__name__)
```

### `CodeSecurityScanner` [#src.rdetoolkit.artifact.report.CodeSecurityScanner]

```python
class CodeSecurityScanner(source_dir: str | Path)
```

#### `results` [#src.rdetoolkit.artifact.report.CodeSecurityScanner.results]

```python
results = []
```

#### `source_dir` [#src.rdetoolkit.artifact.report.CodeSecurityScanner.source_dir]

```python
source_dir = Path(source_dir) if isinstance(source_dir, str) else source_dir
```

#### `get_results` [#src.rdetoolkit.artifact.report.CodeSecurityScanner.get_results]

```python
def get_results(self) -> list[CodeSnippet]
```

Retrieve the list of code snippets stored in the results.

**Returns:**

| Type | Description |
| --- | --- |
| `list[CodeSnippet]` | list[CodeSnippet]: A list of CodeSnippet objects representing the results. |

#### `scan` [#src.rdetoolkit.artifact.report.CodeSecurityScanner.scan]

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

#### `scan_file` [#src.rdetoolkit.artifact.report.CodeSecurityScanner.scan_file]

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

### `ExternalConnScanner` [#src.rdetoolkit.artifact.report.ExternalConnScanner]

```python
class ExternalConnScanner(source_dir: str | Path)
```

#### `external_comm_packages` [#src.rdetoolkit.artifact.report.ExternalConnScanner.external_comm_packages]

```python
external_comm_packages = ['requests', 'urllib', 'urllib3', 'httplib', 'http.client', 'socket', 'ftplib', 'telnetlib', 'smtplib', 'aiohttp', 'httpx', 'pycurl']
```

#### `source_dir` [#src.rdetoolkit.artifact.report.ExternalConnScanner.source_dir]

```python
source_dir = Path(source_dir) if isinstance(source_dir, str) else source_dir
```

#### `scan` [#src.rdetoolkit.artifact.report.ExternalConnScanner.scan]

```python
def scan(self) -> list[CodeSnippet]
```

Scans the source directory for Python files and extracts code snippets that match specified patterns for external communication package usage.

**Returns:**

| Type | Description |
| --- | --- |
| `list[CodeSnippet]` | list[CodeSnippet]: A list of `CodeSnippet` objects containing the file |
| `list[CodeSnippet]` | path and the relevant code snippet for each match. |

### `TemplateMarkdownReportGenerator` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator]

```python
class TemplateMarkdownReportGenerator(template_str: str | None = None)
```

TemplateMarkdownReportGenerator is a class that generates a markdown report for the given template and data.

#### `template` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator.template]

```python
template = Template(self.template_str)
```

#### `template_str` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator.template_str]

```python
template_str = template_str or '# Execution Report\n\n**Execution Date:** $exec_date\n\n- **Dockerfile:** $dockerfile_status\n- **Requirements:** $requirements_ ...
```

#### `text` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator.text]

```python
text: str = ''
```

#### `generate` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator.generate]

```python
def generate(self, data: ReportItem) -> str
```

Generates a report string based on the provided detail data.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `data` | `ReportItem` | An object containing the details required to generate the report. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The generated report as a string. |

**The report includes:**

- Dockerfile status (OK or N/A based on the presence of a Dockerfile path).
- Requirements file status (OK or N/A based on the presence of a requirements file path).
- A list of included directories/files.
- Bandit analysis results in JSON format.
- External requests code snippets with file paths and code snippets formatted.

The generated report is created by substituting the provided data into a predefined template.

#### `save` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator.save]

```python
def save(self, output_path: str | Path) -> None
```

Saves the generated report to the specified output path.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `output_path` | `str \| Path` | The path where the report will be saved. | *required* |

### `get_scanner` [#src.rdetoolkit.artifact.report.get_scanner]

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

---

## Practical Usage

### Basic Report Generation

```python title="report_generation.py"
from rdetoolkit.artifact.report import generate_report
from pathlib import Path

# Generate processing report
processing_results = {
    "processed_files": 10,
    "errors": 0,
    "warnings": 2,
    "processing_time": "00:05:30"
}

output_path = Path("data/reports/processing_report.html")
result = generate_report(processing_results, output_path)

print(f"Report generation result: {result}")
```
