## `TemplateMarkdownReportGenerator` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator]

```python
class TemplateMarkdownReportGenerator(template_str: str | None = None)
```

TemplateMarkdownReportGenerator is a class that generates a markdown report for the given template and data.

### `template` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator.template]

```python
template = Template(self.template_str)
```

### `template_str` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator.template_str]

```python
template_str = template_str or '# Execution Report\n\n**Execution Date:** $exec_date\n\n- **Dockerfile:** $dockerfile_status\n- **Requirements:** $requirements_ ...
```

### `text` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator.text]

```python
text: str = ''
```

### `generate` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator.generate]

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

### `save` [#src.rdetoolkit.artifact.report.TemplateMarkdownReportGenerator.save]

```python
def save(self, output_path: str | Path) -> None
```

Saves the generated report to the specified output path.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `output_path` | `str \| Path` | The path where the report will be saved. | *required* |
