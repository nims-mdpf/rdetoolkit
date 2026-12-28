## `TemplateConfig` *dataclass* [#src.rdetoolkit.models.invoice.TemplateConfig]

```python
class TemplateConfig(
    schema_path,
    general_term_path,
    specific_term_path,
    inputfile_mode=...,
)
```

Data class to hold configuration settings for generating ExcelInvoice template files.

### `general_term_path` [#src.rdetoolkit.models.invoice.TemplateConfig.general_term_path]

```python
general_term_path: str | Path
```

### `inputfile_mode` [#src.rdetoolkit.models.invoice.TemplateConfig.inputfile_mode]

```python
inputfile_mode: Literal['file', 'folder'] = 'file'
```

### `schema_path` [#src.rdetoolkit.models.invoice.TemplateConfig.schema_path]

```python
schema_path: str | Path
```

### `specific_term_path` [#src.rdetoolkit.models.invoice.TemplateConfig.specific_term_path]

```python
specific_term_path: str | Path
```
