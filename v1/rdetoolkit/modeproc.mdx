---
title: ModeProc API
slug: rdetoolkit/modeproc
---

## Purpose

This module defines processing for various input modes in RDEToolKit's structured processing. It provides dedicated processing flows for Invoice, ExcelInvoice, RDEFormat, and MultiFile modes.

## Key Features

### Input Mode Processing
- **Invoice Mode**: Processing using JSON format invoice files
- **Excel Invoice Mode**: Processing using Excel format invoice files
- **RDEFormat Mode**: Processing in RDE standard format
- **MultiFile Mode**: Batch processing of multiple files

### File Operations
- Copying input files to raw data directory
- Generation and placement of thumbnail images
- Metadata validation and updates

---

## `invoice_mode_process` [#src.rdetoolkit.modeproc.invoice_mode_process]

```python
def invoice_mode_process(
    index: str,
    srcpaths: RdeInputDirPaths,
    resource_paths: RdeOutputResourcePath,
    datasets_process_function: DatasetCallback | None = None,
) -> WorkflowExecutionStatus
```

Run the standard invoice pipeline and optional dataset callback.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `index` | `str` | Workflow execution identifier. | *required* |
| `srcpaths` | `RdeInputDirPaths` | Directories containing input data. | *required* |
| `resource_paths` | `RdeOutputResourcePath` | Destination directories for structured outputs. | *required* |
| `datasets_process_function` | `DatasetCallback \| None` | Optional hook executed before validation. | `None` |

**Raises:**

| Type | Description |
| --- | --- |
| `Exception` | Propagates failures raised by the dataset callback or pipeline validation steps. Errors from the description update stage are swallowed by the pipeline implementation. |

**Returns:**

| Type | Description |
| --- | --- |
| `WorkflowExecutionStatus` | Execution metadata including status, target, |
| `WorkflowExecutionStatus` | and optional error information. |

---

## `excel_invoice_mode_process` [#src.rdetoolkit.modeproc.excel_invoice_mode_process]

```python
def excel_invoice_mode_process(
    srcpaths: RdeInputDirPaths,
    resource_paths: RdeOutputResourcePath,
    excel_invoice_file: Path,
    idx: int,
    datasets_process_function: DatasetCallback | None = None,
) -> WorkflowExecutionStatus
```

Run the ``ExcelInvoice`` pipeline and optional dataset callback.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `srcpaths` | `RdeInputDirPaths` | Directories containing input data. | *required* |
| `resource_paths` | `RdeOutputResourcePath` | Destination directories for structured outputs. | *required* |
| `excel_invoice_file` | `Path` | Source Excel invoice file. | *required* |
| `idx` | `int` | Index of the workbook row to process. | *required* |
| `datasets_process_function` | `DatasetCallback \| None` | Optional hook executed before validation. | `None` |

**Raises:**

| Type | Description |
| --- | --- |
| `Exception` | Propagates failures raised by the dataset callback or pipeline validation steps. Errors from the description update stage are swallowed by the pipeline implementation. |

**Returns:**

| Type | Description |
| --- | --- |
| `WorkflowExecutionStatus` | Execution metadata including status, target, |
| `WorkflowExecutionStatus` | and optional error information. |

---

## `rdeformat_mode_process` [#src.rdetoolkit.modeproc.rdeformat_mode_process]

```python
def rdeformat_mode_process(
    index: str,
    srcpaths: RdeInputDirPaths,
    resource_paths: RdeOutputResourcePath,
    datasets_process_function: DatasetCallback | None = None,
) -> WorkflowExecutionStatus
```

Run the ``rdeformat`` pipeline and optional dataset callback.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `index` | `str` | Workflow execution identifier. | *required* |
| `srcpaths` | `RdeInputDirPaths` | Directories containing input data. | *required* |
| `resource_paths` | `RdeOutputResourcePath` | Destination directories for structured outputs. | *required* |
| `datasets_process_function` | `DatasetCallback \| None` | Optional hook executed before validation. | `None` |

**Raises:**

| Type | Description |
| --- | --- |
| `Exception` | Propagates failures raised by the dataset callback or pipeline validation steps. Errors from the description update stage are swallowed by the pipeline implementation. |

**Returns:**

| Type | Description |
| --- | --- |
| `WorkflowExecutionStatus` | Execution metadata including status, target, |
| `WorkflowExecutionStatus` | and optional error information. |

---

## `copy_input_to_rawfile_for_rdeformat` [#src.rdetoolkit.modeproc.copy_input_to_rawfile_for_rdeformat]

```python
def copy_input_to_rawfile_for_rdeformat(
    resource_paths: RdeOutputResourcePath,
) -> None
```

Copy the input raw files to their respective directories based on the file's part names.

This function scans through the parts of each file's path in `resource_paths.rawfiles`. If the file path
contains a directory name listed in the `directories` dict, the file will be copied to the corresponding
directory.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `resource_paths` | `RdeOutputResourcePath` | Paths to the resources where data will be written or read from. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | None |

---

## `multifile_mode_process` [#src.rdetoolkit.modeproc.multifile_mode_process]

```python
def multifile_mode_process(
    index: str,
    srcpaths: RdeInputDirPaths,
    resource_paths: RdeOutputResourcePath,
    datasets_process_function: DatasetCallback | None = None,
) -> WorkflowExecutionStatus
```

Run the ``MultiDataTile`` pipeline and optional dataset callback.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `index` | `str` | Workflow execution identifier. | *required* |
| `srcpaths` | `RdeInputDirPaths` | Directories containing input data. | *required* |
| `resource_paths` | `RdeOutputResourcePath` | Destination directories for structured outputs. | *required* |
| `datasets_process_function` | `DatasetCallback \| None` | Optional hook executed before validation. | `None` |

**Raises:**

| Type | Description |
| --- | --- |
| `Exception` | Propagates failures raised by the dataset callback or pipeline validation steps. Errors from the description update stage are swallowed by the pipeline implementation. |

**Returns:**

| Type | Description |
| --- | --- |
| `WorkflowExecutionStatus` | Execution metadata including status, target, |
| `WorkflowExecutionStatus` | and optional error information. |

---

## `copy_input_to_rawfile` [#src.rdetoolkit.modeproc.copy_input_to_rawfile]

```python
def copy_input_to_rawfile(
    raw_dir_path: Path,
    raw_files: tuple[Path, ...],
) -> None
```

Copy the input raw files to the specified directory.

This function takes a list of raw file paths and copies each file to the given `raw_dir_path`.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `raw_dir_path` | `Path` | The directory path where the raw files will be copied to. | *required* |
| `raw_files` | `tuple[Path, ...]` | A tuple of file paths that need to be copied. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | None |

---

## `selected_input_checker` [#src.rdetoolkit.modeproc.selected_input_checker]

```python
def selected_input_checker(
    src_paths: RdeInputDirPaths,
    unpacked_dir_path: Path,
    mode: str | None,
    config: Config | None = None,
) -> IInputFileChecker
```

Determine the appropriate input file checker based on the provided format flags and source paths.

The function scans the source paths to identify the type of input files present. Based on the file type
and format flags provided, it instantiates and returns the appropriate checker.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_paths` | `RdeInputDirPaths` | Paths for the source input files. | *required* |
| `unpacked_dir_path` | `Path` | Directory path for unpacked files. | *required* |
| `mode` | `str \| None` | Format flags indicating which checker mode is enabled. Expected values include "rdeformat", "multidatatile", or None. | *required* |
| `config` | `Config \| None` | Configuration instance for structuring processing execution. Defaults to None. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `IInputFileChecker` | An instance of the appropriate input file checker based on the provided criteria. |

**Note:**

The concrete checker constructors may raise exceptions if their
initialization requirements are not met; those exceptions are not
intercepted here.

---

## Practical Usage

### RDEFormat Mode Processing

```python title="rdeformat_processing.py"
from rdetoolkit.modeproc import rdeformat_mode_process
from rdetoolkit.models.rde2types import RdeInputDirPaths, RdeOutputResourcePath

def custom_dataset_function(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath):
    """Custom dataset processing function"""
    # Set metadata
    metadata = {
        "processing_mode": "rdeformat",
        "timestamp": "2024-01-01T10:00:00Z"
    }
    
    # Create metadata file
    import json
    with open(resource_paths.meta / "metadata.json", "w") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)

# Execute RDEFormat mode processing
result = rdeformat_mode_process(
    index="001",
    srcpaths=srcpaths,
    resource_paths=resource_paths,
    datasets_process_function=custom_dataset_function
)

print(f"Processing result: {result.status}")
print(f"Execution ID: {result.run_id}")
```

### Invoice Mode Processing

```python title="invoice_processing.py"
from rdetoolkit.modeproc import invoice_mode_process
from rdetoolkit.models.rde2types import RdeInputDirPaths, RdeOutputResourcePath

# Execute Invoice mode processing
result = invoice_mode_process(
    index="002",
    srcpaths=srcpaths,
    resource_paths=resource_paths,
    datasets_process_function=custom_dataset_function
)

if result.status == "success":
    print(f"Invoice processing completed successfully: {result.title}")
else:
    print(f"Processing error: {result.error_message}")
```

### Excel Invoice Mode Processing

```python title="excel_invoice_processing.py"
from rdetoolkit.modeproc import excel_invoice_mode_process
from pathlib import Path

# Specify Excel invoice file
excel_invoice_path = Path("data/invoice/invoice.xlsx")

# Execute Excel Invoice mode processing
result = excel_invoice_mode_process(
    index="003",
    srcpaths=srcpaths,
    resource_paths=resource_paths,
    datasets_process_function=custom_dataset_function,
    excel_invoice_file=excel_invoice_path
)

print(f"Excel Invoice processing result: {result.status}")
```

### MultiFile Mode Processing

```python title="multifile_processing.py"
from rdetoolkit.modeproc import multifile_mode_process

# Batch processing of multiple files
result = multifile_mode_process(
    index="004",
    srcpaths=srcpaths,
    resource_paths=resource_paths,
    datasets_process_function=custom_dataset_function
)

print(f"MultiFile processing result: {result.status}")
print(f"Processing target: {result.target}")
```

### Using Input Checker

```python title="input_checker.py"
from rdetoolkit.modeproc import selected_input_checker
from rdetoolkit.models.rde2types import RdeInputDirPaths

# Check appropriateness of input files
srcpaths = RdeInputDirPaths(
    inputdata=Path("data/input"),
    invoice=Path("data/invoice"),
    tasksupport=Path("data/tasksupport")
)

checker_result = selected_input_checker(srcpaths, mode="invoice")
if checker_result:
    print("Input files are appropriate")
else:
    print("There are issues with input files")
```
