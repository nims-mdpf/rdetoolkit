---
title: Config Models API
slug: rdetoolkit/models/config
sidebar:
  label: 設定モデル
---

## Purpose

This module defines configuration data structures for RDEToolKit. It provides configuration models that control the behavior of the entire application, including system settings and MultiDataTile settings.

## Key Features

### Configuration Data Models
- System-wide configuration management
- Detailed settings for MultiDataTile mode
- Type-safe configuration value management

### Data Validation
- Pydantic-based type safety
- Configuration value validity verification
- Automatic application of default values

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

## Practical Usage

### Basic Configuration Creation

```python title="basic_config.py"
from rdetoolkit.models.config import Config, SystemSettings, MultiDataTileSettings

# Create system settings
system_settings = SystemSettings(
    save_raw=True,
    save_thumbnail_image=True,
    extended_mode="MultiDataTile"
)

# Create MultiDataTile settings
multidatatile_settings = MultiDataTileSettings(
    tile_size=256,
    overlap_ratio=0.1,
    compression_level=6
)

# Create integrated configuration
config = Config(
    system=system_settings,
    multidatatile=multidatatile_settings
)

print(f"Configuration created: {config}")
```

### Loading from Configuration File

```python title="config_from_file.py"
from rdetoolkit.models.config import Config
from rdetoolkit.config import parse_config_file
import json

# Load from configuration file
config = parse_config_file()

# Reference configuration values
print(f"Save raw data: {config.system.save_raw}")
print(f"Save thumbnail: {config.system.save_thumbnail_image}")
print(f"Extended mode: {config.system.extended_mode}")

# Reference MultiDataTile settings
if hasattr(config, 'multidatatile') and config.multidatatile:
    print(f"Tile size: {config.multidatatile.tile_size}")
    print(f"Overlap ratio: {config.multidatatile.overlap_ratio}")

# Update configuration
config.system.save_raw = False
if config.multidatatile:
    config.multidatatile.tile_size = 512

# Save updated configuration
config_dict = config.dict()
with open("config/updated_config.json", "w") as f:
    json.dump(config_dict, f, indent=2)
```

### Creating Custom Configuration

```python title="custom_config.py"
from rdetoolkit.models.config import Config, SystemSettings, MultiDataTileSettings
from pathlib import Path

# Custom system settings
custom_system = SystemSettings(
    save_raw=True,
    save_thumbnail_image=False,
    extended_mode="MultiDataTile",
    output_dir=Path("custom_output"),
    temp_dir=Path("custom_temp")
)

# Custom MultiDataTile settings
custom_multidatatile = MultiDataTileSettings(
    tile_size=1024,
    overlap_ratio=0.2,
    compression_level=9,
    enable_caching=True,
    max_memory_usage="2GB"
)

# Integrated configuration
custom_config = Config(
    system=custom_system,
    multidatatile=custom_multidatatile
)

# Configuration validation
try:
    validated_config = Config.parse_obj(custom_config.dict())
    print("Configuration validation successful")
    
    # Display configuration values
    print(f"System settings: {validated_config.system}")
    print(f"MultiDataTile settings: {validated_config.multidatatile}")
    
except Exception as e:
    print(f"Configuration validation error: {e}")
```

### Dynamic Configuration Management

```python title="dynamic_config.py"
from rdetoolkit.models.config import Config, SystemSettings, MultiDataTileSettings
import os

def create_environment_based_config():
    """Create dynamic configuration based on environment"""
    
    # Get configuration values from environment variables
    save_raw = os.getenv("RDE_SAVE_RAW", "true").lower() == "true"
    extended_mode = os.getenv("RDE_EXTENDED_MODE", "MultiDataTile")
    tile_size = int(os.getenv("RDE_TILE_SIZE", "256"))
    
    # System settings
    system_settings = SystemSettings(
        save_raw=save_raw,
        save_thumbnail_image=True,
        extended_mode=extended_mode
    )
    
    # MultiDataTile settings (only if extended mode is MultiDataTile)
    multidatatile_settings = None
    if extended_mode == "MultiDataTile":
        multidatatile_settings = MultiDataTileSettings(
            tile_size=tile_size,
            overlap_ratio=float(os.getenv("RDE_OVERLAP_RATIO", "0.1")),
            compression_level=int(os.getenv("RDE_COMPRESSION", "6"))
        )
    
    # Create configuration
    config = Config(
        system=system_settings,
        multidatatile=multidatatile_settings
    )
    
    return config

# Usage example
env_config = create_environment_based_config()
print(f"Environment-based configuration: {env_config}")

# Configuration validity check
if env_config.system.extended_mode == "MultiDataTile":
    if env_config.multidatatile:
        print(f"MultiDataTile mode enabled: tile_size={env_config.multidatatile.tile_size}")
    else:
        print("Warning: MultiDataTile mode but configuration not found")
```
