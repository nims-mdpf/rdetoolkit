## `InvoiceFile` [#src.rdetoolkit.invoicefile.InvoiceFile]

```python
class InvoiceFile(invoice_path: Path)
```

### `invoice_obj` *property* [#src.rdetoolkit.invoicefile.InvoiceFile.invoice_obj]

```python
invoice_obj: dict[str, Any]
```

### `invoice_path` [#src.rdetoolkit.invoicefile.InvoiceFile.invoice_path]

```python
invoice_path
```

### `__delitem__` [#src.rdetoolkit.invoicefile.InvoiceFile.__delitem__]

```python
def __delitem__(self, key: str) -> None
```

### `__getitem__` [#src.rdetoolkit.invoicefile.InvoiceFile.__getitem__]

```python
def __getitem__(self, key: str) -> Any
```

### `__setitem__` [#src.rdetoolkit.invoicefile.InvoiceFile.__setitem__]

```python
def __setitem__(self, key: str, value: Any) -> None
```

### `copy_original_invoice` *classmethod* [#src.rdetoolkit.invoicefile.InvoiceFile.copy_original_invoice]

```python
def copy_original_invoice(cls, src_file_path: Path, dst_file_path: Path) -> None
```

### `overwrite` [#src.rdetoolkit.invoicefile.InvoiceFile.overwrite]

```python
def overwrite(self, dst_file_path: Path, *, src_obj: Path | None = None) -> None
```

### `read` [#src.rdetoolkit.invoicefile.InvoiceFile.read]

```python
def read(self, *, target_path: Path | None = None) -> dict
```
