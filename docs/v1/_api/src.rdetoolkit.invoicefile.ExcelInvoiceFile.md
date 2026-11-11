## `ExcelInvoiceFile` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile]

```python
class ExcelInvoiceFile(invoice_path: Path)
```

### `df_general` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.df_general]

```python
df_general: pd.DataFrame | None
```

### `df_specific` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.df_specific]

```python
df_specific: pd.DataFrame | None
```

### `dfexcelinvoice` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.dfexcelinvoice]

```python
dfexcelinvoice: pd.DataFrame
```

### `invoice_path` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.invoice_path]

```python
invoice_path
```

### `template_generator` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.template_generator]

```python
template_generator
```

### `check_intermittent_empty_rows` *staticmethod* [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.check_intermittent_empty_rows]

```python
def check_intermittent_empty_rows(df: pd.DataFrame) -> None
```

### `generate_template` *classmethod* [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.generate_template]

```python
def generate_template(
    cls,
    invoice_schema_path: str | Path,
    save_path: str | Path,
    file_mode: Literal['file', 'folder'] = 'file',
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]
```

### `overwrite` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.overwrite]

```python
def overwrite(
    self,
    invoice_org: Path,
    dist_path: Path,
    invoice_schema_path: Path,
    idx: int,
) -> None
```

### `read` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.read]

```python
def read(
    self,
    *,
    target_path: Path | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame | None, pd.DataFrame | None]
```

### `save` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.save]

```python
def save(
    self,
    save_path: str | Path,
    *,
    invoice: pd.DataFrame | None = None,
    sheet_name: str = 'invoice_form',
    index: list[str] | None = None,
    header: list[str] | None = None,
) -> None
```
