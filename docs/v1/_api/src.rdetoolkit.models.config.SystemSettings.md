## `SystemSettings` [#src.rdetoolkit.models.config.SystemSettings]

```python
class SystemSettings()
```

SystemSettings is a configuration model for the RDEtoolkit system settings.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `extended_mode` | `str \| None` | The mode to run the RDEtoolkit in. Options include 'rdeformat' and 'MultiDataTile'. Default is None. |
| `save_raw` | `bool` | Indicates whether to automatically save raw data to the raw directory. Default is False. |
| `save_nonshared_raw` | `bool` | Indicates whether to save nonshared raw data. If True, non-shared raw data will be saved. Default is True. |
| `save_thumbnail_image` | `bool` | Indicates whether to automatically save the main image to the thumbnail directory. Default is False. |
| `magic_variable` | `bool` | A feature where specifying '$\{filename\}' as the data name results in the filename being transcribed as the data name. Default is False. |
| `save_invoice_to_structured` | `bool` | Indicates whether to store invoice.json under the structured directory. Default is False. |
| `feature_description` | `bool` | Automatically transfer metadata fields marked with '_feature' to the invoice description. Default is True. |

### `extended_mode` [#src.rdetoolkit.models.config.SystemSettings.extended_mode]

```python
extended_mode: str | None = Field(default=None, description='The mode to run the RDEtoolkit in. select: rdeformat, MultiDataTile')
```

### `feature_description` [#src.rdetoolkit.models.config.SystemSettings.feature_description]

```python
feature_description: bool = Field(default=True, description="Automatically transfer metadata fields marked with '_feature' to the invoice description.")
```

### `magic_variable` [#src.rdetoolkit.models.config.SystemSettings.magic_variable]

```python
magic_variable: bool = Field(default=False, description="The feature where specifying '${filename}' as the data name results in the filename being transcribed a ...
```

### `save_invoice_to_structured` [#src.rdetoolkit.models.config.SystemSettings.save_invoice_to_structured]

```python
save_invoice_to_structured: bool = Field(default=False, description='Store invoice.json inside the structured directory after processing.')
```

### `save_nonshared_raw` [#src.rdetoolkit.models.config.SystemSettings.save_nonshared_raw]

```python
save_nonshared_raw: bool = Field(default=True, description='Specifies whether to save nonshared raw data. If True, non-shared raw data will be saved.')
```

### `save_raw` [#src.rdetoolkit.models.config.SystemSettings.save_raw]

```python
save_raw: bool = Field(default=False, description='Auto Save raw data to the raw directory')
```

### `save_thumbnail_image` [#src.rdetoolkit.models.config.SystemSettings.save_thumbnail_image]

```python
save_thumbnail_image: bool = Field(default=False, description='Auto Save main image to the thumbnail directory')
```

### `validate_extended_mode` *classmethod* [#src.rdetoolkit.models.config.SystemSettings.validate_extended_mode]

```python
def validate_extended_mode(cls, v: str | None) -> str | None
```

Validate extended_mode to only allow exact matches for 'rdeformat' and 'MultiDataTile'.
