## `MetaProperty` [#src.rdetoolkit.models.invoice_schema.MetaProperty]

```python
class MetaProperty()
```

Represents a meta property in the invoice schema.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `label` | `LangLabels` | The label of the meta property. |
| `value_type` | `Literal['boolean', 'integer', 'number', 'string']` | The type of the value for the meta property. |
| `description` | `Optional[str]` | The description of the meta property. |
| `examples` | `Optional[str]` | Examples of the meta property. |
| `default` | `Optional[Union[bool, int, float, str]]` | The default value for the meta property. |

### `const` [#src.rdetoolkit.models.invoice_schema.MetaProperty.const]

```python
const: bool | int | float | str | None = Field(default=None)
```

### `default` [#src.rdetoolkit.models.invoice_schema.MetaProperty.default]

```python
default: bool | int | float | str | None = Field(default=None)
```

### `description` [#src.rdetoolkit.models.invoice_schema.MetaProperty.description]

```python
description: str | None = Field(default=None)
```

### `enum` [#src.rdetoolkit.models.invoice_schema.MetaProperty.enum]

```python
enum: list[bool | int | float | str] | None = Field(default=None)
```

### `examples` [#src.rdetoolkit.models.invoice_schema.MetaProperty.examples]

```python
examples: list[bool | int | float | str] | None = Field(default=None)
```

### `exclusiveMaximum` [#src.rdetoolkit.models.invoice_schema.MetaProperty.exclusiveMaximum]

```python
exclusiveMaximum: int | None = Field(default=None, description='Declare that the number is less than the specified value. Only applicable when the type is a num ...
```

### `exclusiveMinimum` [#src.rdetoolkit.models.invoice_schema.MetaProperty.exclusiveMinimum]

```python
exclusiveMinimum: int | None = Field(default=None, description='Declare that the number is greater than the specified value. Only applicable when the type is a  ...
```

### `format` [#src.rdetoolkit.models.invoice_schema.MetaProperty.format]

```python
format: Literal['date', 'time', 'uri', 'uuid', 'markdown'] | None = Field(default=None, description='Specify the format of the string. Refer to date, time, uri, ...
```

### `label` [#src.rdetoolkit.models.invoice_schema.MetaProperty.label]

```python
label: LangLabels
```

### `maxLength` [#src.rdetoolkit.models.invoice_schema.MetaProperty.maxLength]

```python
maxLength: int | None = Field(default=None, description='Specify the maximum length of the string.')
```

### `maximum` [#src.rdetoolkit.models.invoice_schema.MetaProperty.maximum]

```python
maximum: int | None = Field(default=None, description='Declare that the number is less than or equal to the specified value. Only applicable when the type is a  ...
```

### `minLength` [#src.rdetoolkit.models.invoice_schema.MetaProperty.minLength]

```python
minLength: int | None = Field(default=None, description='Specify the minimum length of the string. Must be 0 or more.')
```

### `minimum` [#src.rdetoolkit.models.invoice_schema.MetaProperty.minimum]

```python
minimum: int | None = Field(default=None, description='Declare that the number is greater than or equal to the specified value. Only applicable when the type is ...
```

### `model_config` [#src.rdetoolkit.models.invoice_schema.MetaProperty.model_config]

```python
model_config = ConfigDict(extra='allow')
```

### `pattern` [#src.rdetoolkit.models.invoice_schema.MetaProperty.pattern]

```python
pattern: str | None = Field(default=None, description='Declare that it has a pattern specified by a regular expression.')
```

### `value_type` [#src.rdetoolkit.models.invoice_schema.MetaProperty.value_type]

```python
value_type: Literal['boolean', 'integer', 'number', 'string'] = Field(..., alias='type')
```

### `__check_const_type` [#src.rdetoolkit.models.invoice_schema.MetaProperty.__check_const_type]

```python
def __check_const_type(self)
```

### `__check_numeric_type` [#src.rdetoolkit.models.invoice_schema.MetaProperty.__check_numeric_type]

```python
def __check_numeric_type(self)
```

### `__check_string_type` [#src.rdetoolkit.models.invoice_schema.MetaProperty.__check_string_type]

```python
def __check_string_type(self)
```
