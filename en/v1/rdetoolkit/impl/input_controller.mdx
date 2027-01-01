---
title: Input Controller API
slug: rdetoolkit/impl/input_controller
sidebar:
  label: Input Controller
---

## Purpose

This module provides input data management functionality for RDEToolKit. It handles input data validation, preprocessing, and coordination with structured processing workflows.

## Key Features

### Input Data Management
- Input data validation and preprocessing
- File type detection and classification
- Integration with processing workflows

### Data Coordination
- Input path management
- Resource allocation
- Error handling and validation

---

## `input_controller` [#src.rdetoolkit.impl.input_controller]

### `logger` [#src.rdetoolkit.impl.input_controller.logger]

```python
logger = get_logger(__name__)
```

### `ExcelInvoiceChecker` [#src.rdetoolkit.impl.input_controller.ExcelInvoiceChecker]

```python
class ExcelInvoiceChecker(unpacked_dir_basename: Path)
```

A checker class to determine and parse the ExcelInvoice mode.

This class is used to identify, group, and validate the files in ExcelInvoice mode. The primary focus is on
determining the presence and validity of ZIP files, Excel Invoice files, and other file types.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `out_dir_temp` | `Path` | Temporary directory for unpacked content. |

[\<griffe._internal.docstrings.models.DocstringFunction object at 0x1077ceba0\>]

#### `checker_type` *property* [#src.rdetoolkit.impl.input_controller.ExcelInvoiceChecker.checker_type]

```python
checker_type: str
```

Return the type identifier for this checker.

#### `out_dir_temp` [#src.rdetoolkit.impl.input_controller.ExcelInvoiceChecker.out_dir_temp]

```python
out_dir_temp = unpacked_dir_basename
```

#### `get_index` [#src.rdetoolkit.impl.input_controller.ExcelInvoiceChecker.get_index]

```python
def get_index(self, paths: Path, sort_items: Sequence) -> int
```

Retrieves the index of the `divided` folder.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `paths` | `pathlib.Path` | Directory path of the raw files. | *required* |
| `sort_items` | `Sequence` | A list of files sorted in the order described in the Excel invoice. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `int` | The index number. |

#### `parse` [#src.rdetoolkit.impl.input_controller.ExcelInvoiceChecker.parse]

```python
def parse(self, src_dir_input: Path) -> tuple[RawFiles, Path | None]
```

Parse the source input directory, group files by their type, validate the groups, and return the raw files and Excel Invoice file.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_dir_input` | `Path` | Source directory containing the input files. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[RawFiles, Path \| None]` | tuple[RawFiles, Optional[Path]]: - RawFiles: List of tuples containing paths of raw files. - Optional[Path]: Path to the Excel Invoice file. |

**Note:**

This method uses legacy InputFilesGroup for backward compatibility.
New implementations should consider FileGroup for enhanced type safety.
Migration path: RawFiles -\> list[FileGroup] in future version.

### `InvoiceChecker` [#src.rdetoolkit.impl.input_controller.InvoiceChecker]

```python
class InvoiceChecker(unpacked_dir_basename: Path)
```

A checker class to determine and parse the invoice mode.

This class groups and checks invoice files, specifically identifying zip files, Excel invoice files,
and other types of files.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `out_dir_temp` | `Path` | Temporary directory for the unpacked content. |

**Note:**

For the purpose of this checker, notable files are primarily Excel invoices with a specific naming convention.

#### `checker_type` *property* [#src.rdetoolkit.impl.input_controller.InvoiceChecker.checker_type]

```python
checker_type: str
```

Return the type identifier for this checker.

#### `out_dir_temp` [#src.rdetoolkit.impl.input_controller.InvoiceChecker.out_dir_temp]

```python
out_dir_temp = unpacked_dir_basename
```

#### `parse` [#src.rdetoolkit.impl.input_controller.InvoiceChecker.parse]

```python
def parse(self, src_dir_input: Path) -> tuple[RawFiles, Path | None]
```

Parses the source input directory, grouping files based on their type.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_dir_input` | `Path` | Source directory containing the input files. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[RawFiles, Path \| None]` | tuple[RawFiles, Optional[Path]]: - RawFiles: A list of tuples where each tuple contains file paths grouped as 'other files'. - Optional[Path]: This is always None for this implementation. |

**Note:**

This method uses legacy InputFilesGroup for backward compatibility.
New implementations should consider FileGroup for enhanced type safety.
Migration path: RawFiles -\> list[FileGroup] in future version.

### `MultiFileChecker` [#src.rdetoolkit.impl.input_controller.MultiFileChecker]

```python
class MultiFileChecker(unpacked_dir_basename: Path)
```

A checker class to identify and parse the MultiFile mode.

This class is designed to handle multiple file modes. It checks the files in the source input
directory, groups them, and retrieves the raw files.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `out_dir_temp` | `Path` | Temporary directory used for certain operations. |

#### `checker_type` *property* [#src.rdetoolkit.impl.input_controller.MultiFileChecker.checker_type]

```python
checker_type: str
```

Return the type identifier for this checker.

#### `out_dir_temp` [#src.rdetoolkit.impl.input_controller.MultiFileChecker.out_dir_temp]

```python
out_dir_temp = unpacked_dir_basename
```

#### `parse` [#src.rdetoolkit.impl.input_controller.MultiFileChecker.parse]

```python
def parse(self, src_dir_input: Path) -> tuple[RawFiles, Path | None]
```

Parse the source input directory, group ZIP files and other files, and return the raw files.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_dir_input` | `Path` | Source directory containing the input files. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[RawFiles, Path \| None]` | tuple[RawFiles, Optional[Path]]: - RawFiles: List of tuples containing paths of raw files. - Optional[Path]: This will always return None for this implementation. |

**Note:**

This method uses legacy RawFiles type for backward compatibility.
New implementations should consider FileGroup for enhanced type safety.
Migration path: RawFiles -\> list[FileGroup] in future version.

### `RDEFormatChecker` [#src.rdetoolkit.impl.input_controller.RDEFormatChecker]

```python
class RDEFormatChecker(unpacked_dir_basename: Path)
```

A checker class to identify and parse the RDE Format.

This class is designed to handle files in the RDE Format. It checks the presence of ZIP files,
unpacks them, and retrieves raw files from the unpacked content.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `out_dir_temp` | `Path` | Temporary directory for unpacked content. |

#### `checker_type` *property* [#src.rdetoolkit.impl.input_controller.RDEFormatChecker.checker_type]

```python
checker_type: str
```

Return the type identifier for this checker.

#### `out_dir_temp` [#src.rdetoolkit.impl.input_controller.RDEFormatChecker.out_dir_temp]

```python
out_dir_temp = unpacked_dir_basename
```

#### `parse` [#src.rdetoolkit.impl.input_controller.RDEFormatChecker.parse]

```python
def parse(self, src_dir_input: Path) -> tuple[RawFiles, Path | None]
```

Parse the source input directory, identify ZIP files, unpack the ZIP file, and return the raw files.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_dir_input` | `Path` | Source directory containing the input files. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[RawFiles, Path \| None]` | tuple[RawFiles, Optional[Path]]: - RawFiles: List of tuples containing paths of raw files. - Optional[Path]: This will always return None for this implementation. |

**Note:**

This method uses legacy RawFiles type for backward compatibility.
New implementations should consider FileGroup and ProcessedFileGroup for
enhanced type safety. Migration path: RawFiles -\> list[FileGroup] in future version.

### `SmartTableChecker` [#src.rdetoolkit.impl.input_controller.SmartTableChecker]

```python
class SmartTableChecker(
    unpacked_dir_basename: Path,
    save_table_file: bool = False,
)
```

A checker class to determine and parse the SmartTable invoice mode.

This class handles SmartTable files (Excel/CSV/TSV) and optionally zip files,
processing them for metadata extraction and invoice generation.
The returned ``raw_files`` order is tied to RDE registration order:
index 0 maps to ``data/`` and is registered last, while index 1..N map to
``data/divided/0001``.. and are registered first in ascending index order.
When ``save_table_file`` is ``True``, the original SmartTable file occupies
``data/divided/0001`` (registered first); otherwise the tile for the last
data row occupies ``data/`` (registered last). Special case: when
``save_table_file`` is ``True`` and the table yields zero data rows, the
original file is the only tile and occupies ``data/`` (index 0) itself.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `out_dir_temp` | `Path` | Temporary directory for the unpacked content. |

#### `checker_type` *property* [#src.rdetoolkit.impl.input_controller.SmartTableChecker.checker_type]

```python
checker_type: str
```

Return the type identifier for this checker.

#### `out_dir_temp` [#src.rdetoolkit.impl.input_controller.SmartTableChecker.out_dir_temp]

```python
out_dir_temp = unpacked_dir_basename
```

#### `save_table_file` [#src.rdetoolkit.impl.input_controller.SmartTableChecker.save_table_file]

```python
save_table_file = save_table_file
```

#### `parse` [#src.rdetoolkit.impl.input_controller.SmartTableChecker.parse]

```python
def parse(self, src_dir_input: Path) -> tuple[SmartTableRawFiles, Path | None]
```

Parses the source input directory for SmartTable files and zip files.

Creates individual CSV files for each SmartTable row and maps them to related files.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_dir_input` | `Path` | Source directory containing the input files. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[SmartTableRawFiles, Path \| None]` | tuple[SmartTableRawFiles, Path \| None]: - SmartTableRawFiles: A list of ``(row_csv, user_files)`` pairs. ``row_csv`` is the path to the auto-generated per-row CSV, or ``None`` for the tile that holds only the original SmartTable file (``save_table_file=True`` case). ``user_files`` are the actual data files referenced from the table's related-file columns. - Path \| None: Path to the SmartTable file if found, otherwise None. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If no SmartTable files are found or if multiple SmartTable files are present. |

---

## Practical Usage

### Basic Input Processing

```python title="input_processing.py"
from rdetoolkit.impl.input_controller import InputController
from pathlib import Path

# Process input data
controller = InputController()
input_paths = [Path("data/input1"), Path("data/input2")]

result = controller.process_inputs(input_paths)
print(f"Input processing result: {result}")
```
