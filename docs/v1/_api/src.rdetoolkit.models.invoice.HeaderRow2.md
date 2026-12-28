## `HeaderRow2` [#src.rdetoolkit.models.invoice.HeaderRow2]

```python
class HeaderRow2()
```

Data class to hold the second header row data of ExcelInvoice.

### `A2` [#src.rdetoolkit.models.invoice.HeaderRow2.A2]

```python
A2: str = 'data_file_names'
```

### `D2_G2` [#src.rdetoolkit.models.invoice.HeaderRow2.D2_G2]

```python
D2_G2: list[str] = Field(default_factory=(lambda: ['basic'] * 4))
```

### `H2_M2` [#src.rdetoolkit.models.invoice.HeaderRow2.H2_M2]

```python
H2_M2: list[str] = Field(default_factory=(lambda: ['sample'] * 6))
```
