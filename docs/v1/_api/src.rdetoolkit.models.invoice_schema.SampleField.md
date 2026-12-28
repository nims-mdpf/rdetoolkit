## `SampleField` [#src.rdetoolkit.models.invoice_schema.SampleField]

```python
class SampleField()
```

Represents a sample field in the invoice schema.

`properties.sample` is an instance of this class.

### `label` [#src.rdetoolkit.models.invoice_schema.SampleField.label]

```python
label: LangLabels
```

### `obj_type` [#src.rdetoolkit.models.invoice_schema.SampleField.obj_type]

```python
obj_type: Literal['object'] = Field(..., alias='type')
```

### `properties` [#src.rdetoolkit.models.invoice_schema.SampleField.properties]

```python
properties: SampleProperties
```

### `required` [#src.rdetoolkit.models.invoice_schema.SampleField.required]

```python
required: list[Literal['names', 'sampleId']] = Field(default=['names', 'sampleId'])
```
