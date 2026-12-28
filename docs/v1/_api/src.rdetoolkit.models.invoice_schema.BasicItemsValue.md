## `BasicItemsValue` [#src.rdetoolkit.models.invoice_schema.BasicItemsValue]

```python
class BasicItemsValue()
```

### `description` [#src.rdetoolkit.models.invoice_schema.BasicItemsValue.description]

```python
description: str | None = Field(default=None)
```

### `format` [#src.rdetoolkit.models.invoice_schema.BasicItemsValue.format]

```python
format: Literal['date'] | None = Field(default=None)
```

### `pattern` [#src.rdetoolkit.models.invoice_schema.BasicItemsValue.pattern]

```python
pattern: str | None = Field(default=None)
```

### `value_type` [#src.rdetoolkit.models.invoice_schema.BasicItemsValue.value_type]

```python
value_type: str | list | None = Field(default=None, alias='type')
```
