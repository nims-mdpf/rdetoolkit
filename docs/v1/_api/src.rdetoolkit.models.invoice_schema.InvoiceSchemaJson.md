## `InvoiceSchemaJson` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson]

```python
class InvoiceSchemaJson()
```

Invoice schema class.

**Example:**

To generate invoice.schema.json from the model, do as follows:
```python
obj = InvoiceSchemaJson(
    version="https://json-schema.org/draft/2020-12/schema",
    schema_id="https://rde.nims.go.jp/rde/dataset-templates/dataset_template_custom_sample/invoice.schema.json",
    description="RDEデータセットテンプレートテスト用ファイル",
    type="object",
    properties=Properties()
)
print(obj.model_dump_json())
```

### `description` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.description]

```python
description: str | None = Field(default=None)
```

### `model_config` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.model_config]

```python
model_config = ConfigDict(populate_by_name=True)
```

### `properties` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.properties]

```python
properties: Properties
```

### `required` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.required]

```python
required: list[Literal['custom', 'sample']] | None = Field(default=None)
```

### `schema_id` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.schema_id]

```python
schema_id: str = Field(default='https://rde.nims.go.jp/rde/dataset-templates/', validation_alias='$id', serialization_alias='$id')
```

### `value_type` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.value_type]

```python
value_type: Literal['object'] = Field(default='object', alias='type')
```

### `version` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.version]

```python
version: str = Field(default='https://json-schema.org/draft/2020-12/schema', validation_alias='$schema', serialization_alias='$schema')
```

### `__check_custom_fields` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.__check_custom_fields]

```python
def __check_custom_fields(self)
```

### `__check_required_fields` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.__check_required_fields]

```python
def __check_required_fields(self)
```

### `__check_smaple_field` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.__check_smaple_field]

```python
def __check_smaple_field(self)
```

### `find_field` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.find_field]

```python
def find_field(
    self,
    key: str,
    custom_only: bool = False,
) -> dict[str, Any] | None
```

Find and return field definition for the specified key.

Searches for a field definition by key, either in custom properties only
or throughout the entire schema structure using recursive traversal.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `key` | `str` | The field key to search for. | *required* |
| `custom_only` | `bool` | If True, search only in custom properties. If False, search the entire schema structure. Defaults to False. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any] \| None` | dict[str, Any] \| None: The field definition as a dictionary if found, None otherwise. The dictionary contains the field's metadata serialized in JSON mode with aliases. |

**Note:**

When custom_only is True, the method only searches within
self.properties.custom.properties.root. When False, it performs
a recursive search through the entire model structure.
