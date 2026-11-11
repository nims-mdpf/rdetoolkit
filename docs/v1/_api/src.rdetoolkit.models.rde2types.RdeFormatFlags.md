## `RdeFormatFlags` *dataclass* [#src.rdetoolkit.models.rde2types.RdeFormatFlags]

```python
class RdeFormatFlags()
```

Class for managing flags used in RDE.

This class has two private attributes: _is_rdeformat_enabled and _is_multifile_enabled.
These attributes are set in the __post_init__ method, depending on the existence of certain files.
Additionally, properties and setters are used to get and modify the values of these attributes.
However, it is not allowed for both attributes to be True simultaneously.

**Warning:**

Currently, this class is not used because the `data/tasksupport/rdeformat.txt` and `data/tasksupport/multifile.txt` files are not used. It is scheduled to be deleted in the next update.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `_is_rdeformat_enabled` | `bool` | Flag indicating whether RDE format is enabled |
| `_is_multifile_enabled` | `bool` | Flag indicating whether multi-file support is enabled |

### `is_multifile_enabled` *property* [#src.rdetoolkit.models.rde2types.RdeFormatFlags.is_multifile_enabled]

```python
is_multifile_enabled: bool
```

Property returning whether multi-file support is enabled.

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | Whether multi-file support is enabled |

### `is_rdeformat_enabled` *property* [#src.rdetoolkit.models.rde2types.RdeFormatFlags.is_rdeformat_enabled]

```python
is_rdeformat_enabled: bool
```

Property returning whether the RDE format is enabled.

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | Whether the RDE format is enabled |

### `__post_init__` [#src.rdetoolkit.models.rde2types.RdeFormatFlags.__post_init__]

```python
def __post_init__(self) -> None
```

Method called after object initialization.

This method checks for the existence of files named rdeformat.txt and multifile.txt in the data/tasksupport directory,
and sets the values of _is_rdeformat_enabled and _is_multifile_enabled accordingly.
