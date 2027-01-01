---
title: Invoice Schema Models API
slug: rdetoolkit/models/invoice_schema
sidebar:
  label: Invoice Schema
---

## Purpose

This module defines the data models for invoice schema validation in RDEToolKit. It provides structured schema definitions for validating invoice JSON files against predefined schemas, ensuring data consistency and integrity.

## Key Features

### Schema Validation Models
- Invoice schema structure definitions
- JSONSchema-compliant validation models
- Type-safe schema representation

### Data Integrity
- Comprehensive schema validation
- Error detection and reporting
- Schema compliance verification

---

## `invoice_schema` [#src.rdetoolkit.models.invoice_schema]

### `BasicItems` [#src.rdetoolkit.models.invoice_schema.BasicItems]

```python
class BasicItems()
```

Represents the basic items of an invoice.

`properties.basic` is an instance of this class.

#### `dataOwnerId` [#src.rdetoolkit.models.invoice_schema.BasicItems.dataOwnerId]

```python
dataOwnerId: BasicItemsValue = Field(default=(BasicItemsValue(type='string', pattern='^([0-9a-zA-Z]{56})$')))
```

#### `dateName` [#src.rdetoolkit.models.invoice_schema.BasicItems.dateName]

```python
dateName: BasicItemsValue = Field(default=(BasicItemsValue(type='string', pattern='^([0-9a-zA-Z]{56})$')))
```

#### `dateSubmitted` [#src.rdetoolkit.models.invoice_schema.BasicItems.dateSubmitted]

```python
dateSubmitted: BasicItemsValue = Field(default=(BasicItemsValue(type='string', format='date')))
```

#### `description` [#src.rdetoolkit.models.invoice_schema.BasicItems.description]

```python
description: BasicItemsValue | None = Field(default=None)
```

#### `experimentId` [#src.rdetoolkit.models.invoice_schema.BasicItems.experimentId]

```python
experimentId: BasicItemsValue | None = Field(default=None)
```

#### `instrumentId` [#src.rdetoolkit.models.invoice_schema.BasicItems.instrumentId]

```python
instrumentId: BasicItemsValue | None = Field(default=(BasicItemsValue(type='string', pattern='^$|^([0-9a-zA-Z]{8}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[0-9a-zA-Z]{4}-[ ...
```

### `BasicItemsValue` [#src.rdetoolkit.models.invoice_schema.BasicItemsValue]

```python
class BasicItemsValue()
```

#### `description` [#src.rdetoolkit.models.invoice_schema.BasicItemsValue.description]

```python
description: str | None = Field(default=None)
```

#### `format` [#src.rdetoolkit.models.invoice_schema.BasicItemsValue.format]

```python
format: Literal['date'] | None = Field(default=None)
```

#### `pattern` [#src.rdetoolkit.models.invoice_schema.BasicItemsValue.pattern]

```python
pattern: str | None = Field(default=None)
```

#### `value_type` [#src.rdetoolkit.models.invoice_schema.BasicItemsValue.value_type]

```python
value_type: str | list | None = Field(default=None, alias='type')
```

### `ClassId` [#src.rdetoolkit.models.invoice_schema.ClassId]

```python
class ClassId()
```

Represents the ClassId for an invoice.

`properties.sample.properties.specificAttributes.items.properties.classId` is an instance of this class.

#### `const` [#src.rdetoolkit.models.invoice_schema.ClassId.const]

```python
const: str
```

### `CustomField` [#src.rdetoolkit.models.invoice_schema.CustomField]

```python
class CustomField()
```

Represents a custom field in an invoice schema.

`properties.custom.` is an instance of this class.

#### `label` [#src.rdetoolkit.models.invoice_schema.CustomField.label]

```python
label: LangLabels
```

#### `obj_type` [#src.rdetoolkit.models.invoice_schema.CustomField.obj_type]

```python
obj_type: Literal['object'] = Field(..., alias='type')
```

#### `properties` [#src.rdetoolkit.models.invoice_schema.CustomField.properties]

```python
properties: CustomItems
```

#### `required` [#src.rdetoolkit.models.invoice_schema.CustomField.required]

```python
required: list[str]
```

### `CustomItems` [#src.rdetoolkit.models.invoice_schema.CustomItems]

```python
class CustomItems()
```

A class representing custom items in an invoice schema.

`properties.custom.properties.<custom key>` is an instance of this class.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `root` | `dict[str, MetaProperty]` | A dictionary containing the custom items. |

#### `root` [#src.rdetoolkit.models.invoice_schema.CustomItems.root]

```python
root: dict[str, MetaProperty]
```

#### `__getitem__` [#src.rdetoolkit.models.invoice_schema.CustomItems.__getitem__]

```python
def __getitem__(self, item)
```

#### `__iter__` [#src.rdetoolkit.models.invoice_schema.CustomItems.__iter__]

```python
def __iter__(self)
```

### `DatasetId` [#src.rdetoolkit.models.invoice_schema.DatasetId]

```python
class DatasetId()
```

Represents the dataset ID for an invoice.

`properties.datasetId` is an instance of this class.

#### `value_type` [#src.rdetoolkit.models.invoice_schema.DatasetId.value_type]

```python
value_type: str = Field(default='string', alias='type')
```

### `GeneralAttribute` [#src.rdetoolkit.models.invoice_schema.GeneralAttribute]

```python
class GeneralAttribute()
```

Represents a general attribute in the invoice schema.

`properties.sample.properties.generalAttribute` is an instance of this class.

#### `items` [#src.rdetoolkit.models.invoice_schema.GeneralAttribute.items]

```python
items: SampleGeneralItems
```

#### `obj_type` [#src.rdetoolkit.models.invoice_schema.GeneralAttribute.obj_type]

```python
obj_type: Literal['array'] = Field(..., alias='type')
```

### `GeneralChildProperty` [#src.rdetoolkit.models.invoice_schema.GeneralChildProperty]

```python
class GeneralChildProperty()
```

Represents a general child property.

`properties.sample.properties.generalAtttirbutes.items.properties` is an instance of this class.

#### `term_id` [#src.rdetoolkit.models.invoice_schema.GeneralChildProperty.term_id]

```python
term_id: TermId = Field(..., alias='termId')
```

### `GeneralProperty` [#src.rdetoolkit.models.invoice_schema.GeneralProperty]

```python
class GeneralProperty()
```

Represents a general property in the invoice schema.

`properties.sample.properties.generalAtttirbutes.items` is an instance of this class.

#### `object_type` [#src.rdetoolkit.models.invoice_schema.GeneralProperty.object_type]

```python
object_type: Literal['object'] = Field(..., alias='type')
```

#### `properties` [#src.rdetoolkit.models.invoice_schema.GeneralProperty.properties]

```python
properties: GeneralChildProperty
```

#### `required` [#src.rdetoolkit.models.invoice_schema.GeneralProperty.required]

```python
required: list[Literal['termId', 'value']]
```

### `InvoiceSchemaJson` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson]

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

#### `description` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.description]

```python
description: str | None = Field(default=None)
```

#### `model_config` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.model_config]

```python
model_config = ConfigDict(populate_by_name=True)
```

#### `properties` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.properties]

```python
properties: Properties
```

#### `required` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.required]

```python
required: list[Literal['custom', 'sample']] | None = Field(default=None)
```

#### `schema_id` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.schema_id]

```python
schema_id: str = Field(default='https://rde.nims.go.jp/rde/dataset-templates/', validation_alias='$id', serialization_alias='$id')
```

#### `value_type` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.value_type]

```python
value_type: Literal['object'] = Field(default='object', alias='type')
```

#### `version` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.version]

```python
version: str = Field(default='https://json-schema.org/draft/2020-12/schema', validation_alias='$schema', serialization_alias='$schema')
```

#### `__check_custom_fields` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.__check_custom_fields]

```python
def __check_custom_fields(self)
```

#### `__check_required_fields` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.__check_required_fields]

```python
def __check_required_fields(self)
```

#### `__check_smaple_field` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.__check_smaple_field]

```python
def __check_smaple_field(self)
```

#### `find_field` [#src.rdetoolkit.models.invoice_schema.InvoiceSchemaJson.find_field]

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

### `LangLabels` [#src.rdetoolkit.models.invoice_schema.LangLabels]

```python
class LangLabels()
```

A class representing labels in different languages.

#### `en` [#src.rdetoolkit.models.invoice_schema.LangLabels.en]

```python
en: str
```

#### `ja` [#src.rdetoolkit.models.invoice_schema.LangLabels.ja]

```python
ja: str
```

### `MetaProperty` [#src.rdetoolkit.models.invoice_schema.MetaProperty]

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

#### `const` [#src.rdetoolkit.models.invoice_schema.MetaProperty.const]

```python
const: bool | int | float | str | None = Field(default=None)
```

#### `default` [#src.rdetoolkit.models.invoice_schema.MetaProperty.default]

```python
default: bool | int | float | str | None = Field(default=None)
```

#### `description` [#src.rdetoolkit.models.invoice_schema.MetaProperty.description]

```python
description: str | None = Field(default=None)
```

#### `enum` [#src.rdetoolkit.models.invoice_schema.MetaProperty.enum]

```python
enum: list[bool | int | float | str] | None = Field(default=None)
```

#### `examples` [#src.rdetoolkit.models.invoice_schema.MetaProperty.examples]

```python
examples: list[bool | int | float | str] | None = Field(default=None)
```

#### `exclusiveMaximum` [#src.rdetoolkit.models.invoice_schema.MetaProperty.exclusiveMaximum]

```python
exclusiveMaximum: int | None = Field(default=None, description='Declare that the number is less than the specified value. Only applicable when the type is a num ...
```

#### `exclusiveMinimum` [#src.rdetoolkit.models.invoice_schema.MetaProperty.exclusiveMinimum]

```python
exclusiveMinimum: int | None = Field(default=None, description='Declare that the number is greater than the specified value. Only applicable when the type is a  ...
```

#### `format` [#src.rdetoolkit.models.invoice_schema.MetaProperty.format]

```python
format: Literal['date', 'time', 'uri', 'uuid', 'markdown'] | None = Field(default=None, description='Specify the format of the string. Refer to date, time, uri, ...
```

#### `label` [#src.rdetoolkit.models.invoice_schema.MetaProperty.label]

```python
label: LangLabels
```

#### `maxLength` [#src.rdetoolkit.models.invoice_schema.MetaProperty.maxLength]

```python
maxLength: int | None = Field(default=None, description='Specify the maximum length of the string.')
```

#### `maximum` [#src.rdetoolkit.models.invoice_schema.MetaProperty.maximum]

```python
maximum: int | None = Field(default=None, description='Declare that the number is less than or equal to the specified value. Only applicable when the type is a  ...
```

#### `minLength` [#src.rdetoolkit.models.invoice_schema.MetaProperty.minLength]

```python
minLength: int | None = Field(default=None, description='Specify the minimum length of the string. Must be 0 or more.')
```

#### `minimum` [#src.rdetoolkit.models.invoice_schema.MetaProperty.minimum]

```python
minimum: int | None = Field(default=None, description='Declare that the number is greater than or equal to the specified value. Only applicable when the type is ...
```

#### `model_config` [#src.rdetoolkit.models.invoice_schema.MetaProperty.model_config]

```python
model_config = ConfigDict(extra='allow')
```

#### `pattern` [#src.rdetoolkit.models.invoice_schema.MetaProperty.pattern]

```python
pattern: str | None = Field(default=None, description='Declare that it has a pattern specified by a regular expression.')
```

#### `value_type` [#src.rdetoolkit.models.invoice_schema.MetaProperty.value_type]

```python
value_type: Literal['boolean', 'integer', 'number', 'string'] = Field(..., alias='type')
```

#### `__check_const_type` [#src.rdetoolkit.models.invoice_schema.MetaProperty.__check_const_type]

```python
def __check_const_type(self)
```

#### `__check_numeric_type` [#src.rdetoolkit.models.invoice_schema.MetaProperty.__check_numeric_type]

```python
def __check_numeric_type(self)
```

#### `__check_string_type` [#src.rdetoolkit.models.invoice_schema.MetaProperty.__check_string_type]

```python
def __check_string_type(self)
```

### `Options` [#src.rdetoolkit.models.invoice_schema.Options]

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

#### `placeholder` [#src.rdetoolkit.models.invoice_schema.Options.placeholder]

```python
placeholder: Placeholder | None = Field(default=None)
```

#### `rows` [#src.rdetoolkit.models.invoice_schema.Options.rows]

```python
rows: int | None = Field(default=None)
```

#### `unit` [#src.rdetoolkit.models.invoice_schema.Options.unit]

```python
unit: str | None = Field(default=None)
```

#### `widget` [#src.rdetoolkit.models.invoice_schema.Options.widget]

```python
widget: Literal['textarea'] | None = Field(default=None)
```

#### `__check_row_for_widget_textarea` [#src.rdetoolkit.models.invoice_schema.Options.__check_row_for_widget_textarea]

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

### `Placeholder` [#src.rdetoolkit.models.invoice_schema.Placeholder]

```python
class Placeholder()
```

A class representing placeholders in different languages.

This class inherits from `BaseModel`, and the `ja` and `en` attributes hold the placeholders in Japanese and English, respectively.

`properties.custom.properties.<custom key>.options.placeholder` is an instance of this class.

#### `en` [#src.rdetoolkit.models.invoice_schema.Placeholder.en]

```python
en: str
```

#### `ja` [#src.rdetoolkit.models.invoice_schema.Placeholder.ja]

```python
ja: str
```

### `Properties` [#src.rdetoolkit.models.invoice_schema.Properties]

```python
class Properties()
```

Represents the properties of an invoice.

`properties` is an instance of this class.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `custom` | `Optional[CustomField]` | The custom field of the invoice. |
| `sample` | `Optional[str]` | A sample field of the invoice. |

#### `custom` [#src.rdetoolkit.models.invoice_schema.Properties.custom]

```python
custom: CustomField | None = Field(default=None)
```

#### `sample` [#src.rdetoolkit.models.invoice_schema.Properties.sample]

```python
sample: SampleField | None = Field(default=None)
```

### `SampleField` [#src.rdetoolkit.models.invoice_schema.SampleField]

```python
class SampleField()
```

Represents a sample field in the invoice schema.

`properties.sample` is an instance of this class.

#### `label` [#src.rdetoolkit.models.invoice_schema.SampleField.label]

```python
label: LangLabels
```

#### `obj_type` [#src.rdetoolkit.models.invoice_schema.SampleField.obj_type]

```python
obj_type: Literal['object'] = Field(..., alias='type')
```

#### `properties` [#src.rdetoolkit.models.invoice_schema.SampleField.properties]

```python
properties: SampleProperties
```

#### `required` [#src.rdetoolkit.models.invoice_schema.SampleField.required]

```python
required: list[Literal['names', 'sampleId']] = Field(default=['names', 'sampleId'])
```

### `SampleGeneralItems` [#src.rdetoolkit.models.invoice_schema.SampleGeneralItems]

```python
class SampleGeneralItems()
```

Represents a sample general item.

This class is used as the instance for `properties.sample.properties.generalAtttirbutes.items`.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `root` | `Optional[list[GeneralProperty]]` | The list of general properties. Defaults to None. |

#### `root` [#src.rdetoolkit.models.invoice_schema.SampleGeneralItems.root]

```python
root: list[GeneralProperty] | None = Field(default=None)
```

### `SampleProperties` [#src.rdetoolkit.models.invoice_schema.SampleProperties]

```python
class SampleProperties()
```

Represents the properties of a sample.

`properties.sample.properties` is an instance of this class.

#### `generalAttributes` [#src.rdetoolkit.models.invoice_schema.SampleProperties.generalAttributes]

```python
generalAttributes: GeneralAttribute | None = Field(default=None, alias='generalAttributes')
```

#### `specificAttributes` [#src.rdetoolkit.models.invoice_schema.SampleProperties.specificAttributes]

```python
specificAttributes: SpecificAttribute | None = Field(default=None, alias='specificAttributes')
```

### `SamplePropertiesWhenAdding` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding]

```python
class SamplePropertiesWhenAdding()
```

Represents the properties of a sample.

`properties.sample.properties` is an instance of this class.

#### `composition` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.composition]

```python
composition: str | None = Field(default=None, alias='composition')
```

#### `description` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.description]

```python
description: str | None = Field(default=None, alias='description')
```

#### `generalAttributes` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.generalAttributes]

```python
generalAttributes: GeneralAttribute | None = Field(default=None, alias='generalAttributes')
```

#### `ownerId` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.ownerId]

```python
ownerId: str = Field(pattern='^([0-9a-zA-Z]{56})$', description='sample ownere id', alias='ownerId')
```

#### `referenceUrl` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.referenceUrl]

```python
referenceUrl: str | None = Field(default=None, alias='referenceUrl')
```

#### `sample_id` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.sample_id]

```python
sample_id: str | None = Field(default=None, alias='sampleId')
```

#### `specificAttributes` [#src.rdetoolkit.models.invoice_schema.SamplePropertiesWhenAdding.specificAttributes]

```python
specificAttributes: SpecificAttribute | None = Field(default=None, alias='specificAttributes')
```

### `SampleSpecificItems` [#src.rdetoolkit.models.invoice_schema.SampleSpecificItems]

```python
class SampleSpecificItems()
```

Represents a specificAttirbutes child property.

`properties.sample.properties.specificAttributes.itemss` is an instance of this class.

#### `root` [#src.rdetoolkit.models.invoice_schema.SampleSpecificItems.root]

```python
root: list[SpecificProperty]
```

### `SpecificAttribute` [#src.rdetoolkit.models.invoice_schema.SpecificAttribute]

```python
class SpecificAttribute()
```

Represents a specific attribute in the invoice schema.

`properties.sample.properties.specificAttribute` is an instance of this class.

#### `items` [#src.rdetoolkit.models.invoice_schema.SpecificAttribute.items]

```python
items: SampleSpecificItems
```

#### `obj_type` [#src.rdetoolkit.models.invoice_schema.SpecificAttribute.obj_type]

```python
obj_type: Literal['array'] = Field(..., alias='type')
```

### `SpecificChildProperty` [#src.rdetoolkit.models.invoice_schema.SpecificChildProperty]

```python
class SpecificChildProperty()
```

Represents a specificAttirbutes child property.

`properties.sample.properties.specificAttributes.items.properties` is an instance of this class.

#### `class_id` [#src.rdetoolkit.models.invoice_schema.SpecificChildProperty.class_id]

```python
class_id: ClassId = Field(..., alias='classId')
```

#### `term_id` [#src.rdetoolkit.models.invoice_schema.SpecificChildProperty.term_id]

```python
term_id: TermId = Field(..., alias='termId')
```

### `SpecificProperty` [#src.rdetoolkit.models.invoice_schema.SpecificProperty]

```python
class SpecificProperty()
```

Represents a specificAttirbutes child property.

`properties.sample.properties.specificAttributes.itemss` is an instance of this class.

#### `object_type` [#src.rdetoolkit.models.invoice_schema.SpecificProperty.object_type]

```python
object_type: Literal['object'] = Field(..., alias='type')
```

#### `properties` [#src.rdetoolkit.models.invoice_schema.SpecificProperty.properties]

```python
properties: SpecificChildProperty
```

#### `required` [#src.rdetoolkit.models.invoice_schema.SpecificProperty.required]

```python
required: list[Literal['classId', 'termId', 'value']]
```

### `TermId` [#src.rdetoolkit.models.invoice_schema.TermId]

```python
class TermId()
```

Represents a term identifier.

`properties.sample.properties.generalAtttirbutes.items.properties.termId` is an instance of this class.

#### `const` [#src.rdetoolkit.models.invoice_schema.TermId.const]

```python
const: str
```

---

## Practical Usage

### Basic Schema Validation

```python title="basic_schema_validation.py"
from rdetoolkit.models.invoice_schema import InvoiceSchemaJson
from rdetoolkit.validation import InvoiceValidator
from pathlib import Path

# Load and validate invoice schema
schema_path = Path("data/tasksupport/invoice.schema.json")
validator = InvoiceValidator(schema_path)

# Validate invoice against schema
invoice_path = Path("data/invoice/invoice.json")
try:
    result = validator.validate(path=invoice_path)
    print("Invoice validation successful")
    print(f"Validated data keys: {list(result.keys())}")
except Exception as e:
    print(f"Validation error: {e}")
```
