## `StorageDir` [#src.rdetoolkit.rde2util.StorageDir]

```python
class StorageDir()
```

A class to handle storage directory operations.

It provides methods to generate and create
directories for storing data, with support for dividing data into specific indexes.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `__nDigit` | `int` | The number of digits used for the divided data index. Fixed value. |

**Note:**

In this system, the creation and support of the following folders are accommodated.
Other folders can also be created, but they will not be reflected in the system:

- invoice
- invoice_patch
- inputdata
- invoice_patch
- structured
- temp
- logs
- meta
- thumbnail
- main_image
- other_image
- attachment
- nonshared_raw
- raw
- tasksupport

### `__nDigit` [#src.rdetoolkit.rde2util.StorageDir.__nDigit]

```python
__nDigit = 4
```

### `get_datadir` *classmethod* [#src.rdetoolkit.rde2util.StorageDir.get_datadir]

```python
def get_datadir(cls, is_mkdir: bool, idx: int = 0) -> str
```

Generates a data directory path based on an index and optionally creates it.

This method generates a directory path under 'data' or 'data/divided' based on the provided index.
If `is_mkdir` is True, the directory is created.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `is_mkdir` | `bool` | Flag to indicate whether to create the directory. | *required* |
| `idx` | `int` | The index for the divided data. Default is 0, which refers to the base 'data' directory. | `0` |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The path of the generated data directory. |

**Warning:**

This method is deprecated. Use 'from rdetoolkit.core import DirectoryOps' instead.

### `get_specific_outputdir` *classmethod* [#src.rdetoolkit.rde2util.StorageDir.get_specific_outputdir]

```python
def get_specific_outputdir(
    cls,
    is_mkdir: bool,
    dir_basename: str,
    idx: int = 0,
) -> pathlib.Path
```

Generates and optionally creates a specific output directory based on a base name and index.

This method facilitates creating directories for specific outputs like 'invoice_patch', 'temp', etc.,
within the structured data directories.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `is_mkdir` | `bool` | Flag to indicate whether to create the directory. | *required* |
| `dir_basename` | `str` | The base name of the specific output directory. | *required* |
| `idx` | `int` | The index for the divided data. Default is 0. | `0` |

**Returns:**

| Type | Description |
| --- | --- |
| `pathlib.Path` | pathlib.Path: The path of the specific output directory. |

**Warning:**

This method is deprecated. Use 'from rdetoolkit.core import DirectoryOps' instead.
