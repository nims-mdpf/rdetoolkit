## `SamplePropertiesWhenAdding` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding]

```python
class SamplePropertiesWhenAdding()
```

Represents the properties of a sample.

`properties.sample.properties` is an instance of this class.

### `composition` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.composition]

```python
composition: str | None = Field(default=None, alias='composition')
```

### `description` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.description]

```python
description: str | None = Field(default=None, alias='description')
```

### `generalAttributes` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.generalAttributes]

```python
generalAttributes: GeneralAttribute | None = Field(default=None, alias='generalAttributes')
```

### `ownerId` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.ownerId]

```python
ownerId: str = Field(pattern='^([0-9a-zA-Z]{56})$', description='sample ownere id', alias='ownerId')
```

### `referenceUrl` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.referenceUrl]

```python
referenceUrl: str | None = Field(default=None, alias='referenceUrl')
```

### `sample_id` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.sample_id]

```python
sample_id: str | None = Field(default=None, alias='sampleId')
```

### `specificAttributes` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.specificAttributes]

```python
specificAttributes: SpecificAttribute | None = Field(default=None, alias='specificAttributes')
```
