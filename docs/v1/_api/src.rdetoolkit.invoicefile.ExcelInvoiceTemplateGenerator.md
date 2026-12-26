## `ExcelInvoiceTemplateGenerator` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator]

```python
class ExcelInvoiceTemplateGenerator(fixed_header: FixedHeaders)
```

### `CUSTOM_PREFIX` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.CUSTOM_PREFIX]

```python
CUSTOM_PREFIX: str
```

### `GENERAL_PREFIX` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.GENERAL_PREFIX]

```python
GENERAL_PREFIX: str
```

### `SPECIFIC_PREFIX` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.SPECIFIC_PREFIX]

```python
SPECIFIC_PREFIX: str
```

### `fixed_header` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.fixed_header]

```python
fixed_header
```

### `generate` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.generate]

```python
def generate(
    self,
    config: TemplateConfig,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]
```

### `save` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.save]

```python
def save(self, dataframes: Mapping[str, pd.DataFrame], save_path: str) -> None
```
