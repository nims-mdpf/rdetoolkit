## `BasicItems` [#src.rdetoolkit.models.invoice_schema.BasicItems]

```python
class BasicItems()
```

Represents the basic items of an invoice.

`properties.basic` is an instance of this class.

### `dataOwnerId` [#src.rdetoolkit.models.invoice_schema.BasicItems.dataOwnerId]

```python
dataOwnerId: BasicItemsValue = Field(default=(BasicItemsValue(type='string', pattern='^([0-9a-zA-Z]{56})$')))
```

### `dateName` [#src.rdetoolkit.models.invoice_schema.BasicItems.dateName]

```python
dateName: BasicItemsValue = Field(default=(BasicItemsValue(type='string', pattern='^([0-9a-zA-Z]{56})$')))
```

### `dateSubmitted` [#src.rdetoolkit.models.invoice_schema.BasicItems.dateSubmitted]

```python
dateSubmitted: BasicItemsValue = Field(default=(BasicItemsValue(type='string', format='date')))
```

### `description` [#src.rdetoolkit.models.invoice_schema.BasicItems.description]

```python
description: BasicItemsValue | None = Field(default=None)
```

### `experimentId` [#src.rdetoolkit.models.invoice_schema.BasicItems.experimentId]

```python
experimentId: BasicItemsValue | None = Field(default=None)
```

### `instrumentId` [#src.rdetoolkit.models.invoice_schema.BasicItems.instrumentId]

```python
instrumentId: BasicItemsValue | None = Field(default=(BasicItemsValue(type='string', pattern='^$|^([0-9a-zA-Z]{8}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[ ...
```
