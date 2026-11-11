## `Meta` [#src.rdetoolkit.rde2util.Meta]

```python
class Meta(
    metadef_filepath: RdeFsPath,
    *,
    metafilepath: RdeFsPath | None = None,
)
```

This class initializes metadata from a definition file, with existing metadata loading not currently supported.

### `actions` [#src.rdetoolkit.rde2util.Meta.actions]

```python
actions = []
```

### `metaConst` [#src.rdetoolkit.rde2util.Meta.metaConst]

```python
metaConst = {}
```

### `metaDef` [#src.rdetoolkit.rde2util.Meta.metaDef]

```python
metaDef = self._read_metadef_file(metadef_filepath)
```

### `metaVar` [#src.rdetoolkit.rde2util.Meta.metaVar]

```python
metaVar = []
```

### `referedmap` [#src.rdetoolkit.rde2util.Meta.referedmap]

```python
referedmap = {}
```

### `__convert_to_str` [#src.rdetoolkit.rde2util.Meta.__convert_to_str]

```python
def __convert_to_str(
    self,
    value: str | float | list | datetime.datetime,
) -> str | list[str]
```

Convert the given value to string or list of strings.

### `__get_source_key` [#src.rdetoolkit.rde2util.Meta.__get_source_key]

```python
def __get_source_key(
    self,
    kdef: str,
    vdef: MetadataDefJson,
    entry_dict_meta: MetaType | RepeatedMetaType,
) -> str | None
```

### `__process_meta_value` [#src.rdetoolkit.rde2util.Meta.__process_meta_value]

```python
def __process_meta_value(
    self,
    kdef: str,
    vdef: MetadataDefJson,
    _vsrc: str | list[str],
    ignore_empty_strvalue: bool,
) -> None
```

### `__register_refered_values` [#src.rdetoolkit.rde2util.Meta.__register_refered_values]

```python
def __register_refered_values(
    self,
    entry_dict_meta: MetaType | RepeatedMetaType,
) -> None
```

Register referred values in the reference table.

This method converts the values from the input metadata dictionary to strings
and registers them in the referred values table using the original keys.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `entry_dict_meta` | `MetaType \| RepeatedMetaType` | Metadata dictionary containing key-value pairs to register. | *required* |

### `__registerd_refered_table` [#src.rdetoolkit.rde2util.Meta.__registerd_refered_table]

```python
def __registerd_refered_table(self, key: str, value: str | list[str]) -> None
```

Registers the referenced value in the referred value table for actions and referred units, using the raw name.

This method updates the referred value table with the provided key and value. If the key already exists in the table,
its value is replaced. If the key does not exist and is found within any of the actions, it is added to the table.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `key` | `str` | The key to be registered in the referred value table. Typically represents an action or unit name. | *required* |
| `value` | `str \| list[str]` | The value to be registered in the referred value table. This can be a single string or a list of strings, representing the raw names to be associated with the key. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | This method does not return anything. It updates the referredmap attribute of the class. |

**Note:**

This method is intended for internal use and not covered by automated testing (as indicated by 'pragma: no cover').

### `__set_const_metadata` [#src.rdetoolkit.rde2util.Meta.__set_const_metadata]

```python
def __set_const_metadata(
    self,
    key: str,
    metavalue: str | list[str],
    metadefvalue: MetadataDefJson,
) -> None
```

### `__set_variable_metadata` [#src.rdetoolkit.rde2util.Meta.__set_variable_metadata]

```python
def __set_variable_metadata(
    self,
    key: str,
    metavalues: str | list[str],
    metadefvalue: MetadataDefJson,
    opt_ignore_emptystr: bool,
) -> None
```

### `__sort_by_metadef` [#src.rdetoolkit.rde2util.Meta.__sort_by_metadef]

```python
def __sort_by_metadef(self, data_dict: dict[str, Any]) -> dict[str, Any]
```

### `assign_vals` [#src.rdetoolkit.rde2util.Meta.assign_vals]

```python
def assign_vals(
    self,
    entry_dict_meta: MetaType | RepeatedMetaType,
    *,
    ignore_empty_strvalue: bool = True,
) -> dict[str, set]
```

Register the value of metadata.

Perform validation and casting on the input metadata value in the specified format, and register it.
The target format is validated using the key, format, and Unit specified in metadata-def.json.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `entry_dict_meta` | `MetaType \| RepeatedMetaType` | Metadata key/value pairs to register. | *required* |
| `ignore_empty_strvalue` | `bool` | When True, empty-string values are still registered. When False, empty strings are skipped. Defaults to True. | `True` |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | an exception is raised when the 'action' is included in the metadata-def.json. |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, set]` | dict[str, set]: The key that could be registered as metadata is added to the object ret for storing the registration result. |

Caution!
/ Items with a metadata value of None to be registered are excluded from assignment.

### `metadata_validation` [#src.rdetoolkit.rde2util.Meta.metadata_validation]

```python
def metadata_validation(
    self,
    vsrc: str,
    outtype: str | None,
    outfmt: str | None,
    orgtype: str | None,
    outunit: str | None,
) -> dict[str, bool | int | float | str]
```

Casts the input metadata to the specified format and performs validation to check.

if it can be cast to the specified data type. The formats for various metadata are described in metadata-def.json.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vsrc` | `str` | The value of the input metadata. | *required* |
| `outtype` | `Optional[str]` | The data type of the converted metadata. | *required* |
| `outfmt` | `Optional[str]` | The format of the converted metadata. | *required* |
| `orgtype` | `Optional[str]` | The data type of the original metadata. | *required* |
| `outunit` | `Optional[str]` | The unit of the converted metadata. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, bool \| int \| float \| str]` | dict[str, bool \| int \| float \| str]: Returns the conversion result in the form of metadata for metadata.json. |

**Note:**

original func: _vDict()

### `writefile` [#src.rdetoolkit.rde2util.Meta.writefile]

```python
def writefile(self, meta_filepath: str, enc: str = 'utf_8') -> dict[str, Any]
```

Writes the metadata to a file after processing units and actions.

This method serializes the metadata into JSON format and writes it to the specified file.
It processes units and actions for each metadata entry, sorts items according to 'metaDef',
and outputs the sorted data to a file.

The method also returns a list of keys from 'metaDef' that were not assigned values in the output.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `meta_filepath` | `str` | The file path where the metadata will be written. | *required* |
| `enc` | `str` | The encoding for the output file. Default is "utf_8". | `'utf_8'` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | A dictionary with keys 'assigned' and 'unknown'. 'assigned' contains the set of keys that were assigned values, and 'unknown' contains the set of keys from 'metaDef' that were not used. |

**Raises:**

| Type | Description |
| --- | --- |
| `CustomException` | If the metadata generation fails, with a custom error message and error code. |
