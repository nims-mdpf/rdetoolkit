## `Properties` [#src.rdetoolkit.models.invoice_schema.Properties]

```python
class Properties()
```

Represents the properties of an invoice.

`properties` is an instance of this class.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `custom` | `Optional[CustomField]` | The custom field of the invoice. |
| `sample` | `Optional[str]` | A sample field of the invoice. |

### `custom` [#src.rdetoolkit.models.invoice_schema.Properties.custom]

```python
custom: CustomField | None = Field(default=None)
```

### `sample` [#src.rdetoolkit.models.invoice_schema.Properties.sample]

```python
sample: SampleField | None = Field(default=None)
```
