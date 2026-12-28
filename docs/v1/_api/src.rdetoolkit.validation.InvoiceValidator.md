## `InvoiceValidator` [#src.rdetoolkit.validation.InvoiceValidator]

```python
class InvoiceValidator(schema_path: str | Path)
```

### `pre_basic_info_schema` [#src.rdetoolkit.validation.InvoiceValidator.pre_basic_info_schema]

```python
pre_basic_info_schema = os.path.join(os.path.dirname(__file__), 'static', 'invoice_basic_and_sample.schema_.json')
```

### `schema` [#src.rdetoolkit.validation.InvoiceValidator.schema]

```python
schema = self.__pre_validate()
```

### `schema_path` [#src.rdetoolkit.validation.InvoiceValidator.schema_path]

```python
schema_path = schema_path
```

### `__get_data` [#src.rdetoolkit.validation.InvoiceValidator.__get_data]

```python
def __get_data(
    self,
    path: str | Path | None,
    obj: Mapping[str, Any] | None,
) -> dict[str, Any]
```

Get validation data from path or object.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str \| Path \| None` | Path to JSON file | *required* |
| `obj` | `Mapping[str, Any] \| None` | Mapping object to validate (will be normalized to dict) | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: Data to validate (always a concrete dict) |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If neither path nor obj provided, or if both are provided |

### `__pre_validate` [#src.rdetoolkit.validation.InvoiceValidator.__pre_validate]

```python
def __pre_validate(self) -> dict[str, Any]
```

### `__temporarily_modify_json_schema` [#src.rdetoolkit.validation.InvoiceValidator.__temporarily_modify_json_schema]

```python
def __temporarily_modify_json_schema(self) -> dict[str, Any] | None
```

Temporarily modifies the structure of the schema to validate invoice.json using invoice.schema.json.

This method modifies the 'generalAttributes' and 'specificAttributes' sections of the schema by replacing
the 'items' with a new dictionary that has 'oneOf' as the key and the original 'items' as the value.
This allows the schema to validate invoice.json using invoice.schema.json.

**Note:**

- The modifications are temporary and only affect the current instance of the schema.
- If the 'sample' property does not exist in the schema, the method returns the original schema without any modifications.

### `validate` [#src.rdetoolkit.validation.InvoiceValidator.validate]

```python
def validate(
    self,
    *,
    path: str | Path | None = None,
    obj: Mapping[str, Any] | None = None,
    preserve_none_values: bool = False,
) -> dict[str, Any]
```

Validate the provided JSON data against the schema.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `Optional[Union[str, Path]]` | The path to the JSON file to validate. | `None` |
| `obj` | `Optional[Mapping[str, Any]]` | The mapping object to validate. The mapping will be copied to a dict, enabling read-only intent while maintaining internal dict behavior. Accepts any Mapping type including dict, MappingProxyType, ChainMap, etc. | `None` |
| `preserve_none_values` | `bool` | If True, returns original data with None values preserved after successful validation. Validation itself is always performed against a cleaned copy without None values. | `False` |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If neither 'path' nor 'obj' is provided. |
| `ValueError` | If both 'path' and 'obj' are provided. |
| `InvoiceSchemaValidationError` | If validation fails against the schema. |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The validated data as a concrete dict. |
