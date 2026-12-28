## `GeneralProperty` [#src.rdetoolkit.models.invoice_schema.GeneralProperty]

```python
class GeneralProperty()
```

Represents a general property in the invoice schema.

`properties.sample.properties.generalAtttirbutes.items` is an instance of this class.

### `object_type` [#src.rdetoolkit.models.invoice_schema.GeneralProperty.object_type]

```python
object_type: Literal['object'] = Field(..., alias='type')
```

### `properties` [#src.rdetoolkit.models.invoice_schema.GeneralProperty.properties]

```python
properties: GeneralChildProperty
```

### `required` [#src.rdetoolkit.models.invoice_schema.GeneralProperty.required]

```python
required: list[Literal['termId', 'value']]
```
