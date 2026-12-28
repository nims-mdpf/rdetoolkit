## `MetadataItem` [#src.rdetoolkit.models.metadata.MetadataItem]

```python
class MetadataItem()
```

metadata.json class.

Stores metadata extracted by the data structuring process.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `constant` | `dict[str, MetaValue]` | A set of metadata common to all measurements. |
| `variable` | `ValidableItems` | An array of metadata sets that vary with each measurement. |

### `constant` [#src.rdetoolkit.models.metadata.MetadataItem.constant]

```python
constant: dict[str, MetaValue]
```

### `variable` [#src.rdetoolkit.models.metadata.MetadataItem.variable]

```python
variable: ValidableItems
```
