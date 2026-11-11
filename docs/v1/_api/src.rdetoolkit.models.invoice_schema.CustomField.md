## `CustomField` [#src.rdetoolkit.models.invoice_schema.CustomField]

```python
class CustomField()
```

Represents a custom field in an invoice schema.

`properties.custom.` is an instance of this class.

### `label` [#src.rdetoolkit.models.invoice_schema.CustomField.label]

```python
label: LangLabels
```

### `obj_type` [#src.rdetoolkit.models.invoice_schema.CustomField.obj_type]

```python
obj_type: Literal['object'] = Field(..., alias='type')
```

### `properties` [#src.rdetoolkit.models.invoice_schema.CustomField.properties]

```python
properties: CustomItems
```

### `required` [#src.rdetoolkit.models.invoice_schema.CustomField.required]

```python
required: list[str]
```
