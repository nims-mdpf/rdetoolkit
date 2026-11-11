## `FixedHeaders` [#src.rdetoolkit.models.invoice.FixedHeaders]

```python
class FixedHeaders()
```

Data class to hold the fixed header rows data of ExcelInvoice.

### `row1` [#src.rdetoolkit.models.invoice.FixedHeaders.row1]

```python
row1: HeaderRow1 = HeaderRow1()
```

### `row2` [#src.rdetoolkit.models.invoice.FixedHeaders.row2]

```python
row2: HeaderRow2 = HeaderRow2()
```

### `row3` [#src.rdetoolkit.models.invoice.FixedHeaders.row3]

```python
row3: HeaderRow3 = HeaderRow3()
```

### `row4` [#src.rdetoolkit.models.invoice.FixedHeaders.row4]

```python
row4: HeaderRow4 = HeaderRow4()
```

### `to_template_dataframe` [#src.rdetoolkit.models.invoice.FixedHeaders.to_template_dataframe]

```python
def to_template_dataframe(self) -> pl.DataFrame
```

Converts the invoice data to a Polars DataFrame formatted for a template.

This method organizes the invoice data into a DataFrame with specific padding
and column structure suitable for template processing.

**Returns:**

| Type | Description |
| --- | --- |
| `pl.DataFrame` | pl.DataFrame: A Polars DataFrame containing the formatted invoice data. |
