## `ValueCaster` [#src.rdetoolkit.rde2util.ValueCaster]

```python
class ValueCaster()
```

A utility class for casting values and converting date formats.

### `convert_to_date_format` *staticmethod* [#src.rdetoolkit.rde2util.ValueCaster.convert_to_date_format]

```python
def convert_to_date_format(value: str, fmt: str) -> str
```

Converts the given value to the specified date format.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `str` | The value to be converted. | *required* |
| `fmt` | `str` | The desired date format. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The converted value in the specified date format. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If the specified format is unknown. |

### `trycast` *staticmethod* [#src.rdetoolkit.rde2util.ValueCaster.trycast]

```python
def trycast(valstr: str, tp: Callable[[str], Any]) -> Any
```

Tries to cast the given value string to the specified type.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `valstr` | `str` | The value string to be casted. | *required* |
| `tp` | `Callable[[str], Any]` | The type to cast the value to. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Any` | The casted value if successful, otherwise None. |
