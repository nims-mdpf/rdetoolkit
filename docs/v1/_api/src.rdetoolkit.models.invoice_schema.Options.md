## `Options` [#src.rdetoolkit.models.invoice_schema.Options]

```python
class Options()
```

Represents the options for a widget in the invoice schema.

`properties.custom.properties.<custom key>.options` is an instance of this class.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `widget` | `Optional[Literal['textarea']]` | The type of widget. Defaults to None. |
| `rows` | `Optional[int]` | The number of rows for a textarea widget. Defaults to None. |
| `unit` | `Optional[str]` | The unit of measurement for the widget. Defaults to None. |
| `placeholder` | `Optional[Placeholder]` | The placeholder text for the widget. Defaults to None. |

### `placeholder` [#src.rdetoolkit.models.invoice_schema.Options.placeholder]

```python
placeholder: Placeholder | None = Field(default=None)
```

### `rows` [#src.rdetoolkit.models.invoice_schema.Options.rows]

```python
rows: int | None = Field(default=None)
```

### `unit` [#src.rdetoolkit.models.invoice_schema.Options.unit]

```python
unit: str | None = Field(default=None)
```

### `widget` [#src.rdetoolkit.models.invoice_schema.Options.widget]

```python
widget: Literal['textarea'] | None = Field(default=None)
```

### `__check_row_for_widget_textarea` [#src.rdetoolkit.models.invoice_schema.Options.__check_row_for_widget_textarea]

```python
def __check_row_for_widget_textarea(self) -> 'Options'
```

Validates that the 'row' field is set when the 'widget' field is set to 'textarea'.

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If the widget is set to 'textarea' and the 'row' is not set (None or not provided). |

**Returns:**

| Type | Description |
| --- | --- |
| `'Options'` | The validated value of the 'row' field. Returns the input value (v) if there are no issues. |
