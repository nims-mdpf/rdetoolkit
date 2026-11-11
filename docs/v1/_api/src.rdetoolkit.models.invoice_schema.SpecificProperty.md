## `SpecificProperty` [#src.rdetoolkit.models.invoice_schema.SpecificProperty]

```python
class SpecificProperty()
```

Represents a specificAttirbutes child property.

`properties.sample.properties.specificAttributes.itemss` is an instance of this class.

### `object_type` [#src.rdetoolkit.models.invoice_schema.SpecificProperty.object_type]

```python
object_type: Literal['object'] = Field(..., alias='type')
```

### `properties` [#src.rdetoolkit.models.invoice_schema.SpecificProperty.properties]

```python
properties: SpecificChildProperty
```

### `required` [#src.rdetoolkit.models.invoice_schema.SpecificProperty.required]

```python
required: list[Literal['classId', 'termId', 'value']]
```
