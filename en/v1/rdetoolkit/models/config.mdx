---
title: Configuration Models API
slug: rdetoolkit/models/config
sidebar:
  label: Configuration Models
---

## Purpose

This module defines configuration models for RDEToolKit using Pydantic. It provides structured configuration management with type safety, validation, and automatic default value application for system settings and processing configurations.

## Key Features

### Configuration Data Models
- System settings management with type safety
- MultiDataTile settings for error handling
- Pydantic-based validation and serialization

### Type Safety and Validation
- Automatic type checking and conversion
- Field validation with descriptive error messages
- Default value management

---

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

---

## `MultiDataTileSettings` [#src.rdetoolkit.models.config.MultiDataTileSettings]

```python
class MultiDataTileSettings()
```

### `ignore_errors` [#src.rdetoolkit.models.config.MultiDataTileSettings.ignore_errors]

```python
ignore_errors: bool = Field(default=False, description='If true, errors encountered during processing will be ignored, and the process will continue without sto ...
```

---

## `Config` [#src.rdetoolkit.models.config.Config]

```python
class Config()
```

The configuration class used in RDEToolKit.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `system` | `SystemSettings` | System related settings. |
| `multidata_tile` | `MultiDataTileSettings \| None` | MultiDataTile related settings. |
| `smarttable` | `SmartTableSettings \| None` | SmartTable related settings. |
| `excel_invoice` | `ExcelInvoiceSettings \| None` | ExcelInvoice related settings. |

### `multidata_tile` [#src.rdetoolkit.models.config.Config.multidata_tile]

```python
multidata_tile: MultiDataTileSettings | None = Field(default_factory=MultiDataTileSettings, description='MultiDataTile related settings')
```

### `smarttable` [#src.rdetoolkit.models.config.Config.smarttable]

```python
smarttable: SmartTableSettings | None = Field(default=None, description='SmartTable related settings')
```

### `system` [#src.rdetoolkit.models.config.Config.system]

```python
system: SystemSettings = Field(default_factory=SystemSettings, description='System related settings')
```

### `traceback` [#src.rdetoolkit.models.config.Config.traceback]

```python
traceback: TracebackSettings | None = Field(default=None, description='Traceback formatting settings')
```

---

## Practical Usage

### Basic Configuration Creation

```python title="basic_config.py"
from rdetoolkit.models.config import Config, SystemSettings, MultiDataTileSettings

# Create system settings
system_settings = SystemSettings(
    extended_mode=True,
    save_raw=True,
    save_thumbnail_image=False
)

# Create MultiDataTile settings
multidatatile_settings = MultiDataTileSettings(
    ignore_errors=False
)

# Create complete configuration
config = Config(
    system=system_settings,
    multidatatile=multidatatile_settings
)

print(f"Extended mode: {config.system.extended_mode}")
print(f"Save raw files: {config.system.save_raw}")
print(f"Ignore errors: {config.multidatatile.ignore_errors}")
```

### Configuration from File

```python title="config_from_file.py"
from rdetoolkit.models.config import Config
from rdetoolkit.config import parse_config_file

# Load configuration from file
config = parse_config_file("config.yaml")

# Access configuration values
print(f"System configuration:")
print(f"  Extended mode: {config.system.extended_mode}")
print(f"  Save raw: {config.system.save_raw}")
print(f"  Save thumbnails: {config.system.save_thumbnail_image}")

print(f"MultiDataTile configuration:")
print(f"  Ignore errors: {config.multidatatile.ignore_errors}")
```

### Dynamic Configuration Management

```python title="dynamic_config.py"
from rdetoolkit.models.config import Config
import os

# Create configuration based on environment variables
config_data = {
    "system": {
        "extended_mode": os.getenv("RDE_EXTENDED_MODE", "false").lower() == "true",
        "save_raw": os.getenv("RDE_SAVE_RAW", "true").lower() == "true",
        "save_thumbnail_image": os.getenv("RDE_SAVE_THUMBNAILS", "false").lower() == "true"
    },
    "multidatatile": {
        "ignore_errors": os.getenv("RDE_IGNORE_ERRORS", "false").lower() == "true"
    }
}

# Create configuration object
config = Config(**config_data)

print("Configuration loaded from environment variables:")
print(f"Extended mode: {config.system.extended_mode}")
print(f"Save raw: {config.system.save_raw}")
print(f"Ignore errors: {config.multidatatile.ignore_errors}")
```
