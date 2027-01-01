---
title: API Reference
slug: api
sidebar:
  label: API Guide
---

## Purpose

This section provides technical specifications for all features of RDEToolKit. It is a comprehensive reference including detailed functionality, parameters, return values, and usage examples for each module.

## API Documentation Structure

RDEToolKit's API documentation is structured using a hybrid approach:

- **Auto-generated parts**: Detailed technical specifications generated from docstrings in source code
- **Manually created parts**: Practical usage examples and inter-module collaboration methods

## Core Modules

### Workflow Management

- [workflows](</rdetoolkit/en/v1/rdetoolkit/workflows>) - Structured processing execution and workflow management
- [modeproc](</rdetoolkit/en/v1/rdetoolkit/modeproc>) - Mode processing

### Configuration and File Operations

- [config](</rdetoolkit/en/v1/rdetoolkit/config>) - Configuration file loading and management
- [fileops](</rdetoolkit/en/v1/rdetoolkit/fileops>) - RDE-related file operations

### Data Processing

- [invoicefile](</rdetoolkit/en/v1/rdetoolkit/invoicefile>) - Invoice file processing
- [validation](</rdetoolkit/en/v1/rdetoolkit/validation>) - Data validation
- [rde2util](</rdetoolkit/en/v1/rdetoolkit/rde2util>) - RDE-related utility functions
- [csv2graph](</rdetoolkit/en/v1/rdetoolkit/csv2graph>) - CSV visualization and plotting pipeline

### Representative Image Operations

- [img2thumb](</rdetoolkit/en/v1/rdetoolkit/img2thumb>) - Image to thumbnail conversion

### Error Handling and Logging

- [result](/rdetoolkit/en/v1/api/result) - Type-safe error handling with Result pattern
- [rdelogger](</rdetoolkit/en/v1/rdetoolkit/rdelogger>) - Logging functionality
- [errors](</rdetoolkit/en/v1/rdetoolkit/errors>) - Error handling
- [exceptions](</rdetoolkit/en/v1/rdetoolkit/exceptions>) - Exception handling

## Data Models

### Configuration Models

- [models.config](</rdetoolkit/en/v1/rdetoolkit/models/config>) - Configuration data structure definitions

### RDE-related Models

- [models.rde2types](</rdetoolkit/en/v1/rdetoolkit/models/rde2types>) - RDE-related type definitions
- [models.invoice](</rdetoolkit/en/v1/rdetoolkit/models/invoice_schema>) - Invoice data structure
- [models.metadata](</rdetoolkit/en/v1/rdetoolkit/models/metadata>) - Metadata management

### Processing Result Models

- Processing result management functionality is integrated into each module

## Implementation Modules

### Controllers

- [impl.input_controller](</rdetoolkit/en/v1/rdetoolkit/impl/input_controller>) - Input mode management
- [impl.compressed_controller](</rdetoolkit/en/v1/rdetoolkit/impl/compressed_controller>) - Compressed file management

### Interfaces

- [interface.filechecker](</rdetoolkit/en/v1/rdetoolkit/interface/filechecker>) - File validation interface

### Command Line

- [CLI Commands](/rdetoolkit/en/v1/usage/cli) - Command line interface usage

## Usage Patterns

### Basic Usage

```python title="basic_usage.py"
import rdetoolkit
from rdetoolkit.models.rde2types import RdeDatasetPaths


def my_dataset_function(paths: RdeDatasetPaths) -> None:
    # Implement custom processing here
    pass


# Execute structured processing
result = rdetoolkit.workflows.run(custom_dataset_function=my_dataset_function)
```

> Legacy callbacks that accept `RdeInputDirPaths` and `RdeOutputResourcePath`
> as two separate arguments continue to work during the compatibility period.
> Accessors such as `paths.invoice`, `paths.invoice_org`, and
> `paths.metadata_def_json` mirror the most commonly used paths.

### Configuration File Usage

```python title="config_usage.py"
from rdetoolkit.config import parse_config_file

# Load configuration file
config = parse_config_file()

# Reference configuration values
extended_mode = config.system.extended_mode
save_raw = config.system.save_raw
```

### Error Handling

```python title="error_handling.py"
from rdetoolkit.exceptions import RdeToolkitError
from rdetoolkit import workflows

try:
    result = workflows.run(custom_dataset_function=my_function)
except RdeToolkitError as e:
    print(f"RDEToolKit error: {e}")
    print(f"Error code: {e.error_code}")
```

## API Version Information

| Version | Compatibility | Major Changes |
|---------|---------------|---------------|
| 1.0.x | Stable | Initial release |
| 1.1.x | Backward compatible | New features added |
| 1.2.x | Backward compatible | Performance improvements |
| 1.4.x | Backward compatible | CSV-to-graph API, config generator CLI, SmartTable metadata automation |

:::note[API Stability]
Backward compatibility is maintained within major versions. Breaking changes only occur during major version upgrades.
:::

## Developer Information

### Type Hints

RDEToolKit supports complete type hints:

```python title="type_hints.py"
from typing import Optional
from rdetoolkit.models.rde2types import RdeDatasetPaths


def process_data(paths: RdeDatasetPaths, options: Optional[dict] = None) -> bool:
    # Type-safe implementation
    return True
```


## Next Steps

- Specific module details: Refer to the module links above
- Practical usage examples: [User Guide](/rdetoolkit/en/v1/user-guide)
- Contributing to development: [Developer Guide](/rdetoolkit/en/v1/development)
