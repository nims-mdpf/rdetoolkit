---
title: Configuration File
slug: user-guide/config
sidebar:
  label: Configuration File
---

## Purpose

This guide explains how to create and use configuration files that control the behavior of RDEToolKit. By properly configuring configuration files, you can select processing modes, control file saving, and define custom settings. You can learn everything from basic settings to advanced options step‑by‑step.

## Prerequisites

Before using configuration files, ensure the following:

- RDEToolKit is installed
- Project directory has been created
- Basic knowledge of YAML or TOML format
- Familiarity with the basic usage of RDEToolKit
- Understanding of the directory structure used for structuring processing

## Steps

### 1. Create Configuration File

RDEToolKit automatically searches for configuration files in the following locations and file names:

#### Supported File Names and Locations

| File Name | Location | Format |
|-----------|----------|--------|
| `rdeconfig.yaml` | `tasksupport/` or project root | YAML |
| `rdeconfig.yml` | `tasksupport/` or project root | YAML |
| `pyproject.toml` | project root | TOML |

:::tip[Recommended Placement]
We recommend placing project-specific settings in `tasksupport/rdeconfig.yaml` and development environment-wide settings in `pyproject.toml`.
:::

Put YAML configuration files inside the `data/tasksupport/` directory:

```text
data/
└── tasksupport/
    └── rdeconfig.yaml   # ← place it here
```

### 2. Define Basic Settings

A minimal configuration file looks like this:

```yaml
system:
  save_raw: true
  magic_variable: false
  save_thumbnail_image: true
  extended_mode: null
```

#### Processing Mode Configuration

```yaml title="YAML Format"
system:
  # Extended mode specification
  extended_mode: 'MultiDataTile'  # or 'rdeformat'

  # File saving settings
  save_raw: true
  save_nonshared_raw: true

  # Feature enable/disable
  magic_variable: true
  save_thumbnail_image: true
  save_invoice_to_structured: false
```

```toml title="TOML Format"
[tool.rdetoolkit.system]
extended_mode = 'MultiDataTile'
save_raw = true
save_nonshared_raw = true
magic_variable = true
save_thumbnail_image = true
save_invoice_to_structured = false
```

#### Configuration Item Details

| Setting Item | Type | Default Value | Description |
|--------------|------|---------------|-------------|
| `extended_mode` | string | none | Extended mode ('MultiDataTile' or 'rdeformat') |
| `save_raw` | boolean | false | Save input files to `raw` directory |
| `save_nonshared_raw` | boolean | true | Save input files to `nonshared_raw` directory |
| `magic_variable` | boolean | false | Enable Magic Variable functionality |
| `save_thumbnail_image` | boolean | false | Automatic thumbnail image generation |
| `save_invoice_to_structured` | boolean | false | Store `invoice.json` under the structured directory |

#### save_raw

Controls whether input data are copied to the `raw` directory.

- **type:** `bool`
- **default:** `false`

```yaml
system:
  save_raw: true   # copy input data to the raw directory
  save_raw: false  # do not copy input data
```

:::tip[Save Raw Data]
If you set `save_raw` to **true**, make sure `save_nonshared_raw` is **false**. Enabling both will copy the data to both `raw` **and** `nonshared_raw` directories.
:::

#### save_nonshared_raw

Controls whether input data are copied to the `save_nonshared_raw` directory (a non‑shared location).

- **type:** `bool`
- **default:** `true`

```yaml
system:
  save_nonshared_raw: true   # copy input data to save_nonshared_raw (recommended)
  save_nonshared_raw: false  # do not copy input data
```

:::tip[Save Raw Data]
If you set `save_nonshared_raw` to **true**, make sure `save_raw` is **false**. Enabling both will copy the data to both `raw` **and** `nonshared_raw` directories.
:::

#### magic_variable

Enables dynamic substitution inside `invoice.json`. Besides `${filename}`, you can reference values from `invoice_org` (`${invoice:basic:<field>}`, `${invoice:custom:<field>}`, `${invoice:sample:names}`) and constants in `metadata.json` (`${metadata:constant:<field>}`).

- **type:** `bool`
- **default:** `false`

```yaml
system:
  magic_variable: true   # enable ${filename} etc.
  magic_variable: false  # disable substitution (default)
```

**Example** – Combining invoice, metadata, and filename:

*Invoice before processing* (`20250101_sample_data.dat` is the file being registered)

```json
{
  "datasetId": "e66233bf-821a-404c-a584-083ff36bb825",
  "basic": {
    "dateSubmitted": "2025-01-01",
    "dataOwnerId": "010z27x4095x7fx10x5614428108ce53e5628a0b3830987098664533",
    "experimentId": "EXP-42",
    "dataName": "${invoice:basic:experimentId}_${metadata:constant:project_code}_${invoice:sample:names}_${filename}"
  },
  "custom": {
    "project_code": "PRJ01",
    "batch": "B-9"
  },
  "sample": {
    "names": ["alpha", "", "beta"]
  }
  /* … */
}
```

*After structuring processing*

```json
{
  "datasetId": "e66233bf-821a-404c-a584-083ff36bb825",
  "basic": {
    "dateSubmitted": "2025-01-01",
    "dataOwnerId": "010z27x4095x7fx10x5614428108ce53e5628a0b3830987098664533",
    "experimentId": "EXP-42",
    "dataName": "EXP-42_PRJ01_alpha_beta_20250101_sample_data.dat"
  },
  "custom": {
    "project_code": "PRJ01",
    "batch": "B-9"
  }
  /* … */
}
```

Use magic variables when you need dataset names or metadata entries to include runtime information (for example `${filename}`). See the [Magic Variable Feature](/rdetoolkit/en/v1/usage/config/magic_variable) guide for advanced patterns and safeguards.

#### save_thumbnail_image

Controls automatic generation of thumbnail images from the main image (`main_image` directory).

- **type:** `bool`
- **default:** `false`

```yaml
system:
  save_thumbnail_image: true   # generate thumbnails automatically (recommended)
  save_thumbnail_image: false  # disable thumbnail generation
```

#### extended_mode

Specifies an extended data‑registration mode.

- **type:** `str` | `null`
- **default:** `null`
- **Available options:**
  - `null` → Standard mode
  - `"rdeformat"` → RDE format mode
  - `"MultiDataTile"` → Multi‑data‑tile mode

```yaml
system:
  extended_mode: null               # standard mode
  extended_mode: "rdeformat"        # RDE format mode
  extended_mode: "MultiDataTile"    # Multi-data-tile mode
```

Choose the `extended_mode` value that matches your workflow. The [Data Registration Modes](/rdetoolkit/en/v1/usage/mode/mode) documentation describes prerequisites, inputs, and expected outputs for every mode.

### 3. Processing Mode-Specific Settings

#### Invoice Mode (Default)

```yaml title="tasksupport/rdeconfig.yaml"
system:
  magic_variable: true
  save_thumbnail_image: true
```

#### Multi Data Tile Mode

```yaml title="tasksupport/rdeconfig.yaml"
system:
  extended_mode: 'MultiDataTile'

multidata_tile:
  ignore_errors: true  # Continue processing on errors
```

`ignore_errors` is only effective when `extended_mode: "MultiDataTile"` is set.

Continues processing even if an error occurs for a particular data tile (the faulty tile is simply not registered).

- **type:** `bool`
- **default:** `false`

#### RDE Format Mode

```yaml title="tasksupport/rdeconfig.yaml"
system:
  extended_mode: 'rdeformat'
  save_raw: false
  save_nonshared_raw: false
```

#### SmartTable

> *Only effective when the SmartTable feature is enabled.*

When enabled, table data files that are uploaded are saved as data tiles.

- **type:** `bool`
- **default:** `false`

```yaml
smarttable:
  save_table_file: true
```

:::note
As of v1.7.0, `rdetoolkit gen-config smarttable` also generates
`save_table_file: false` in the template it produces, matching this
default. See [SmartTableInvoice Mode](/rdetoolkit/en/v1/usage/mode/mode_smarttableinvoice#registering-the-table-data-file-with-rde)
for the registration-order change that applies when this is set to
`true`.
:::

### 4. Add Custom Settings

Define custom configuration values that can be referenced within structured processing:

```yaml title="YAML Format"
custom:
  # Image processing settings
  thumbnail_image_name: "inputdata/sample_image.png"
  image_quality: 85
  max_image_size: 1920

  # Data processing settings
  analysis_parameters:
    threshold: 0.5
    iterations: 100

  # Output settings
  output_format: "csv"
  include_metadata: true
```

```toml title="TOML Format"
[tool.rdetoolkit.custom]
thumbnail_image_name = "inputdata/sample_image.png"
image_quality = 85
max_image_size = 1920
output_format = "csv"
include_metadata = true

[tool.rdetoolkit.custom.analysis_parameters]
threshold = 0.5
iterations = 100
```

### 5. Reference Settings in Structuring Processing

How to use created configuration values within structured processing functions:

```python title="modules/process.py"
from rdetoolkit.models.rde2types import RdeInputDirPaths, RdeOutputResourcePath

def dataset(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath):
    # Reference system settings
    extended_mode = srcpaths.config.system.extended_mode
    save_raw = srcpaths.config.system.save_raw
    magic_variable = srcpaths.config.system.magic_variable

    print(f"Processing mode: {extended_mode}")
    print(f"Save raw: {save_raw}")
    print(f"Magic Variable: {magic_variable}")

    # Reference custom settings
    if hasattr(srcpaths.config, 'custom'):
        custom_config = srcpaths.config.custom

        # Get image settings
        thumbnail_name = custom_config.get('thumbnail_image_name')
        image_quality = custom_config.get('image_quality', 75)

        # Get analysis parameters
        analysis_params = custom_config.get('analysis_parameters', {})
        threshold = analysis_params.get('threshold', 0.5)

        print(f"Thumbnail image: {thumbnail_name}")
        print(f"Image quality: {image_quality}")
        print(f"Threshold: {threshold}")
```

### 6. Add Logging / Stack‑Trace Settings

#### Traceback

Controls an LLM/AI‑friendly stack‑trace feature.

- **type:** `bool`
- **default:** `false`

```yaml
traceback:
  enabled: true   # turn the traceback feature on or off
```

When `enabled: true`, the following additional options become available:

| Option                 | Description                                         | Type        | Default    |
| ---------------------- | --------------------------------------------------- | ----------- | ---------- |
| **format**             | Output format (`"compact"`, `"python"`, `"duplex"`) | `str`       | `"duplex"` |
| **include_context**    | Show source‑code lines                              | `bool`      | `true`     |
| **include_locals**     | Show local variables (may expose sensitive data)    | `bool`      | `false`    |
| **include_env**        | Show environment information                        | `bool`      | `true`     |
| **max_locals_size**    | Maximum size (bytes) for variable output            | `int`       | `512`      |
| **sensitive_patterns** | Custom patterns that should be redacted             | `list[str]` | `[]`       |

```yaml
traceback:
  enabled: true
  format: "duplex"                 # output: compact, python, or duplex
  include_context: true            # show source lines
  include_locals: false            # hide locals for security
  include_env: true                # show environment info
  max_locals_size: 512             # limit size of variable dump
  sensitive_patterns:              # custom redaction patterns
    - "database_url"
    - "private_key"
    - "connection_string"
```

## Configuration Example Collection

Use the following examples as a starting point and adapt them to your needs.

### Standard (Invoice‑Registration) Settings

```yaml
system:
  save_raw: true
  magic_variable: false
  save_thumbnail_image: true
```

### Register Raw Data to a Non‑Shared Directory

```yaml
system:
  save_nonshared_raw: true
  magic_variable: false
  save_thumbnail_image: true
```

### Multi‑Data‑Tile Registration Mode

```yaml
system:
  save_raw: true
  magic_variable: true
  save_thumbnail_image: true
  extended_mode: "MultiDataTile"
```

### System‑wide Integration (RDEFormat Mode)

```yaml
system:
  extended_mode: "rdeformat"
```

### AI‑Agent Integration

```yaml
system:
  save_raw: true
  magic_variable: false
  save_thumbnail_image: true

traceback:
  enabled: true
  format: "compact"            # machine‑readable only
  include_context: true        # source code for AI analysis
  include_locals: false        # security‑first
  include_env: false           # minimal info
  max_locals_size: 0           # no variables in production
  sensitive_patterns:
    - "database_url"
    - "private_key"
    - "connection_string"
    - "encryption_key"
```

## Verification

### Verify Configuration File Loading

How to verify that settings are loaded correctly:

```python title="test_config.py"
from rdetoolkit.config import parse_config_file

# Test configuration file loading
config = parse_config_file()

print("=== Configuration Check ===")
print(f"Extended mode: {config.system.extended_mode}")
print(f"Save raw: {config.system.save_raw}")
print(f"Magic Variable: {config.system.magic_variable}")

if hasattr(config, 'custom'):
    print(f"Custom settings: {config.custom}")
```

### Configuration Priority

Priority when multiple configuration files exist:

1. `tasksupport/rdeconfig.yaml`
2. `tasksupport/rdeconfig.yml`
3. `./rdeconfig.yaml`
4. `./rdeconfig.yml`
5. `./pyproject.toml`

:::warning[Configuration Conflicts]
When the same configuration item is defined in multiple files, the setting from the higher priority file is used.
:::

## Troubleshooting

### Common Issues and Solutions

#### YAML Syntax Error

```
ERROR: YAML parsing failed
```

**Solution**: Check YAML syntax
```yaml
# Correct example
system:
  extended_mode: 'MultiDataTile'
  save_raw: true

# Incorrect example (indentation error)
system:
extended_mode: 'MultiDataTile'
save_raw: true
```

#### Configuration Values Not Applied

**Check items**:
1. File name spelling mistakes
2. File placement location
3. YAML/TOML syntax errors
4. Incorrect configuration item names

#### Cannot Access Custom Settings

```python title="safe_config_access.py"
def safe_get_custom_config(config, key, default=None):
    """Safely get custom configuration"""
    if hasattr(config, 'custom') and key in config.custom:
        return config.custom[key]
    return default

# Usage example
thumbnail_name = safe_get_custom_config(
    srcpaths.config,
    'thumbnail_image_name',
    'default_thumbnail.png'
)
```

## Related Information

To learn more about configuration files, consult the following documents:

- [Processing Modes](/rdetoolkit/en/v1/usage/mode/mode) - Details on each `extended_mode`
- [Magic Variable Feature](/rdetoolkit/en/v1/usage/config/magic_variable) - How dynamic substitution works
- [What Is Structuring Processing](/rdetoolkit/en/v1/user-guide/structured-processing) - How configuration influences the processing flow
- [LLM/AI‑Friendly Traceback Settings](/rdetoolkit/en/v1/usage/structured_process/traceback) - Deep dive into stack‑trace customization
- [API Reference](/rdetoolkit/en/v1/api) - Configuration-related API specifications
