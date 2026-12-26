## `ValidableItems` [#src.rdetoolkit.models.metadata.ValidableItems]

```python
class ValidableItems()
```

A class representing validatable items of metadata.

This class inherits from `RootModel`, and the `root` attribute holds a list of dictionaries,
where each dictionary has a string as a key and a `MetaValue` as a value.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `root` | `list[dict[str, MetaValue]]` | A list of validatable items of metadata. |

### `root` [#src.rdetoolkit.models.metadata.ValidableItems.root]

```python
root: list[dict[str, MetaValue]]
```
