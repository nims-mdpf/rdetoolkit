---
title: Workflows API
slug: rdetoolkit/workflows
---

## Purpose

This module provides core functionality for executing structured processing workflows in RDEToolKit. It manages data classification, folder path generation, and structured processing execution.

## Key Features

### File Classification and Validation
- Determines appropriateness of input file patterns
- Supports Invoice, ExcelInvoice, RDEFormat, and MultiFile modes
- Automatic detection of file mode (single file) and folder mode (multiple files)

### Workflow Execution
- Integration of custom dataset processing functions
- Configuration file-based behavior control
- Error handling and execution status tracking

---

## `check_files` [#src.rdetoolkit.workflows.check_files]

```python
def check_files(
    srcpaths: RdeInputDirPaths,
    *,
    mode: str | None,
    config: Config | None = None,
) -> tuple[RawFiles | SmartTableRawFiles, Path | None, Path | None]
```

Classify input files to determine if the input pattern is appropriate.

1. Invoice
    1. File mode (e.g. sample.txt)
    2. Folder mode (e.g. sample1.txt, sample2.txt)
    3. Input file none
2. ExcelInvoice
    1. File mode (e.g. sample.zip (compressed with only one file) + *_excel_invoice.xlsx)
    2. Folder mode (e.g. sample.zip (folder compressed) + *_excel_invoice.xlsx)
    2-3. None (e.g. *_excel_invoice.xlsx)
3. Format (e.g. *.zip, tasksupport/rdeformat.txt)
4. Multiple Files in a Flat Structure (e.g., sample1.txt, sample2.txt, sample3.txt)

**Returns:**

| Type | Description |
| --- | --- |
| `list[tuple[Path, ...]]), Optional[Path], Optional[Path]` |  |
| `Path \| None` | Registered data file path group, presence of Excel invoice file, presence of SmartTable file. |
| `Path \| None` | In SmartTable mode, the file path group is a ``SmartTableRawFiles`` sequence of |
| `tuple[RawFiles \| SmartTableRawFiles, Path \| None, Path \| None]` | ``(row_csv \| None, user_files)`` pairs instead of a plain ``RawFiles`` sequence. |

**Example:**

```python
# MODE: Invoice / Mode: File / Input: single file
check_files(srcpaths, fmt_flags=format_flags)
tuple([(Path('data/inputdata/sample.txt'),)], None)

# MODE: Invoice / Mode: Folder / Input: multi files
check_files(srcpaths, fmt_flags=format_flags)
tuple([(Path('data/inputdata/sample1.txt'), (Path('data/inputdata/sample2.txt'))], None)

# MODE: Invoice / Mode: None / Input: no files
check_files(srcpaths, fmt_flags=format_flags)
tuple([()], None)

# MODE: ExcelInvoice / Mode: File / Input: zip + *_excel_invoice.xlsx
check_files(srcpaths, fmt_flags=format_flags)
tuple([(Path('data/inputdata/sample.txt'),)], Path("data/inputdata/dataset_excel_invoice.xlsx"))

# MODE: ExcelInvoice / Mode: Folder / Input: zip + *_excel_invoice.xlsx
checkFiles(srcpaths, fmt_flags=format_flags)
tuple([(Path('data/inputdata/sample1.txt'), (Path('data/inputdata/sample2.txt'))], Path("data/inputdata/dataset_excel_invoice.xlsx"))

# MODE: ExcelInvoice / Mode: None / Input: *_excel_invoice.xlsx
check_files(srcpaths, fmt_flags=format_flags)
tuple([], Path("data/inputdata/dataset_excel_invoice.xlsx"))
```

**Note:**

The destination paths for reading input files are different for the shipping label and ExcelInvoice.
invoice: /data/inputdata/\<registered_files\>
excelinvoice: /data/temp/\<registered_files\>

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | When file classification fails |
| `Exception` | Propagates unexpected exceptions from input checker |

---

## `generate_folder_paths_iterator` [#src.rdetoolkit.workflows.generate_folder_paths_iterator]

```python
def generate_folder_paths_iterator(
    raw_files_group: RawFiles | SmartTableRawFiles,
    invoice_org_filepath: Path,
    invoice_schema_filepath: Path,
    *,
    smarttable_mode: bool = False,
) -> Generator[RdeOutputResourcePath, None, None]
```

Generates iterator for RDE output folder paths.

Create data folders for registration in the RDE system.
Excel invoice: Create divided folders according to the number of registered data.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `raw_files_group` | `RawFiles \| SmartTableRawFiles` | A list of tuples containing raw file paths. When ``smarttable_mode`` is True, each element is instead a ``(row_csv \| None, user_files)`` pair as returned by ``SmartTableChecker.parse()``. | *required* |
| `invoice_org_filepath` | `pathlib.Path` | invoice_org.json file path | *required* |
| `invoice_schema_filepath` | `Path` | invoice.schema.json file path | *required* |
| `smarttable_mode` | `bool` | Set to True when running in SmartTable mode. In that case each element of ``raw_files_group`` is unpacked directly into the per-tile row CSV (``smarttable_rawfile``) and the user's data files (``rawfiles``); no heuristic detection of the row CSV is performed. | `False` |

**Yields:**

| Type | Description |
| --- | --- |
| `RdeOutputResourcePath` | A named tuple of output folder paths for RDE resources |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | Occurs when the structured process fails to process correctly. |
| `TypeError` | If an element of ``raw_files_group`` does not match the shape implied by ``smarttable_mode`` (e.g. a flat ``RawFiles`` tuple passed with ``smarttable_mode=True``, or vice versa). |

**Example:**

```python
rawfiles_tplList = [(Path('data/temp/samle1.txt'),), (Path('data/temp/sample2.txt'),), (Path('data/temp/sample3.txt'),)]

excel_invoice_files = Path("data/inputdata/sample_excel_invoice.xlsx")

create_folders(raw_files_group, excel_invoice_files)
```

```python
# SmartTable mode: each element is a (row_csv, user_files) pair.
smarttable_raw_files = [(Path('data/temp/fsmarttable_test_0000.csv'), (Path('data/temp/file0.txt'),))]

list(generate_folder_paths_iterator(smarttable_raw_files, invoice_org, invoice_schema, smarttable_mode=True))
```

---

## `run` [#src.rdetoolkit.workflows.run]

```python
def run(
    *,
    custom_dataset_function: DatasetCallback | None = None,
    config: Config | None = None,
) -> str
```

Execute the RDE workflow pipeline with custom processing.

This is the main entry point for rdetoolkit. It orchestrates the entire RDE workflow:
processing input data, generating invoices, creating thumbnails, and executing custom
data transformations. The workflow supports multiple processing modes (Invoice,
Excelinvoice, MultiDataTile, SmartTable) configured via the Config object.

The workflow pipeline processes data in the following stages:
1. Validation: Verify directory structure and configuration
2. File Processing: Collect and organize input files
3. Invoice Generation: Create/process invoice metadata
4. Custom Processing: Execute user-defined transformations (custom_dataset_function)
5. Thumbnail Generation: Create image thumbnails if configured
6. Output Generation: Produce final RDE-structured output

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `custom_dataset_function` | `DatasetCallback \| None` | Optional user-defined function for data processing. Must have signature: (RdeDatasetPaths) -\> None or (RdeInputDirPaths, RdeOutputResourcePath) -\> None. The recommended signature uses the unified `RdeDatasetPaths` class, which bundles input (`RdeInputDirPaths`) and output (`RdeOutputResourcePath`) directory information. For backward compatibility, callbacks accepting the two legacy arguments are still supported. This function receives input paths (raw data) and output paths (processed data) and should perform domain-specific data transformations. | `None` |
| `config` | `Config \| None` | Optional Config object with system settings. If None, config is loaded from tasksupport/config.toml. The config controls processing mode (extended_mode), output options (save_raw, save_thumbnail_image, save_main_image), and mode-specific settings (multidata_tile, smarttable configurations) | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | JSON representation of workflow execution results containing a list of WorkflowExecutionStatus objects (one per dataset). Each status includes: - run_id: Dataset identifier - title: Processing title - status: "success" or "failed" - mode: Processing mode used (Invoice, Excelinvoice, MultiDataTile, SmartTable) - error_code: Error code if failed (None if success) - error_message: Error message if failed (None if success) - stacktrace: Stack trace if failed (None if success) - target: Target files processed |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | For critical workflow errors: - Configuration file not found or invalid - Required directory structure missing - Invoice schema validation failures - Custom function execution errors |
| `Exception` | For unexpected errors during processing |

**Examples:**

Basic usage with custom processing:
    \>\>\> from rdetoolkit.workflows import run
    \>\>\> from rdetoolkit.models.rde2types import RdeDatasetPaths
    \>\>\>
    \>\>\> def process_csv_data(paths: RdeDatasetPaths) -\> None:
    ...     import pandas as pd
    ...     for csv_file in paths.inputdata.glob("*.csv"):
    ...         df = pd.read_csv(csv_file)
    ...         # Process dataframe
    ...         result_path = paths.struct / f"processed_\{csv_file.name\}"
    ...         df.to_csv(result_path, index=False)
    \>\>\>
    \>\>\> result_json = run(custom_dataset_function=process_csv_data)
    \>\>\> # Result is JSON string with execution statuses

With custom configuration:
    \>\>\> from rdetoolkit.models.config import Config, SystemSettings
    \>\>\>
    \>\>\> config = Config(
    ...     system=SystemSettings(
    ...         extended_mode="MultiDataTile",
    ...         save_thumbnail_image=True
    ...     )
    ... )
    \>\>\> result_json = run(custom_dataset_function=process_csv_data, config=config)

Legacy callback signature (backward compatibility):
    \>\>\> from rdetoolkit.models.rde2types import RdeInputDirPaths, RdeOutputResourcePath
    \>\>\>
    \>\>\> def legacy_process(srcpaths: RdeInputDirPaths, output: RdeOutputResourcePath) -\> None:
    ...     # Process using separate input/output paths
    ...     pass
    \>\>\>
    \>\>\> result_json = run(custom_dataset_function=legacy_process)

With MultiDataTile mode and error handling:
    \>\>\> from rdetoolkit.models.config import Config, SystemSettings, MultiDataTileSettings
    \>\>\>
    \>\>\> config = Config(
    ...     system=SystemSettings(
    ...         extended_mode="MultiDataTile",
    ...         save_raw=False,
    ...         save_nonshared_raw=True,
    ...         save_thumbnail_image=True
    ...     ),
    ...     multidata_tile=MultiDataTileSettings(ignore_errors=False)
    ... )
    \>\>\> result_json = run(custom_dataset_function=process_csv_data, config=config)

**Notes:**

- Processing mode is selected in the following order:
    1. SmartTable CSV is present (smarttable_file is not None) -\> SmartTableInvoice mode
    2. Excel invoice bundle is provided (excel_invoice_files is not None) -\> Excelinvoice mode
    3. extended_mode matches (case-insensitive) "rdeformat" or "MultiDataTile" -\> corresponding extended mode
    4. Otherwise -\> Invoice mode

- Directory structure must follow RDE conventions:
    tasksupport/
        config.toml
        invoice.schema.json
        invoice.json (or invoice.xlsx)
    container/data/
        inputdata/        # Input data
        invoice/          # Output resources
        raw/              # Raw data copies
        structured/       # Processed data
        main_image/       # Main images
        other_image/      # Other images
        thumbnail/        # Thumbnails
        meta/             # Metadata
        logs/             # Log files

- The custom_dataset_function is called once per dataset in the invoice.
  For MultiDataTile mode, it may be called multiple times per dataset.

- Thumbnail generation (if enabled) runs automatically for supported image formats
  (PNG, JPG, JPEG, BMP, GIF, TIFF).

- The workflow creates backups of invoice.json files before processing.

- Use get_agent_guide() or `rdetoolkit agent-guide` for comprehensive usage documentation.

**See Also:**

- Config: Configuration schema and options
- RdeDatasetPaths: Unified input/output path structure
- RdeInputDirPaths: Input path structure (legacy)
- RdeOutputResourcePath: Output path structure (legacy)
- WorkflowExecutionStatus: Execution result details

---

## Practical Usage

### Basic Workflow Execution

```python title="basic_workflow.py"
from rdetoolkit import workflows
from rdetoolkit.models.rde2types import RdeInputDirPaths, RdeOutputResourcePath

def my_dataset_function(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath):
    """Custom data processing function"""
    # Set metadata
    metadata = {
        "experiment_date": "2024-01-01",
        "researcher": "John Doe",
        "status": "completed"
    }
    
    # Create metadata file
    import json
    with open(resource_paths.meta / "metadata.json", "w") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)

# Execute workflow
result = workflows.run(custom_dataset_function=my_dataset_function)
print(f"Execution result: {result}")
```

### Configuration-based Workflow

```python title="config_workflow.py"
from rdetoolkit import workflows
from rdetoolkit.config import Config, SystemSettings

# Create configuration
config = Config(
    system=SystemSettings(
        save_raw=True,
        save_thumbnail_image=True,
        extended_mode="MultiDataTile"
    )
)

# Execute workflow with configuration
result = workflows.run(
    custom_dataset_function=my_dataset_function,
    config=config
)
```

### File Classification Verification

```python title="file_classification.py"
from rdetoolkit.workflows import check_files
from rdetoolkit.models.rde2types import RdeInputDirPaths
from rdetoolkit.rde2util import StorageDir

# Set input paths
srcpaths = RdeInputDirPaths(
    inputdata=StorageDir.get_specific_outputdir(False, "inputdata"),
    invoice=StorageDir.get_specific_outputdir(False, "invoice"),
    tasksupport=StorageDir.get_specific_outputdir(False, "tasksupport"),
)

# Execute file classification
raw_files, excel_invoice = check_files(srcpaths, mode="invoice")

print(f"Classified files: {raw_files}")
print(f"Excel invoice: {excel_invoice}")
```
