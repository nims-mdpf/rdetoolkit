---
title: InvoiceFile API
slug: rdetoolkit/invoicefile
---

## Purpose

This module handles processing of invoice files (invoice.json) and Excel invoice files in RDEToolKit. It provides functionality for data file management, metadata extraction, and file path operations.

## Key Features

### Invoice File Management
- Loading and manipulation of JSON format invoice files
- Processing of Excel format invoice files
- Path management and listing of raw data files

### Data Processing
- Application and replacement of magic variables
- Updating descriptions with feature information
- File existence verification and validation
- Rule-based replacement processing

---

## `read_excelinvoice` [#src.rdetoolkit.invoicefile.read_excelinvoice]

```python
def read_excelinvoice(
    excelinvoice_filepath: RdeFsPath,
) -> tuple[pd.DataFrame, pd.DataFrame | None, pd.DataFrame | None]
```

---

## `check_exist_rawfiles` [#src.rdetoolkit.invoicefile.check_exist_rawfiles]

```python
def check_exist_rawfiles(
    dfexcelinvoice: pd.DataFrame,
    excel_rawfiles: list[Path],
) -> list[Path]
```

---

## `_assign_invoice_val` [#src.rdetoolkit.invoicefile._assign_invoice_val]

```python
def _assign_invoice_val(
    invoiceobj: MutableMapping[str, Any],
    key1: str,
    key2: str,
    valobj: Any,
    invoiceschema_obj: Mapping[str, Any],
) -> None
```

When the destination key, which is the first key 'keys1', is 'custom', valobj is cast according to the invoiceschema_obj. In all other cases, valobj is assigned without changing its type.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoiceobj` | `MutableMapping[str, Any]` | The invoice object to mutate (performs assignments). | *required* |
| `key1` | `str` | The first-level key (e.g., 'basic', 'custom'). | *required* |
| `key2` | `str` | The second-level key within key1. | *required* |
| `valobj` | `Any` | The value to assign. | *required* |
| `invoiceschema_obj` | `Mapping[str, Any]` | The invoice schema for type casting (read-only). | *required* |

---

## `overwrite_invoicefile_for_dpfterm` [#src.rdetoolkit.invoicefile.overwrite_invoicefile_for_dpfterm]

```python
def overwrite_invoicefile_for_dpfterm(
    invoiceobj: dict[str, Any],
    invoice_dst_filepath: RdeFsPath,
    invoiceschema_filepath: RdeFsPath,
    invoice_info: Mapping[str, Any],
) -> None
```

---

## `InvoiceFile` [#src.rdetoolkit.invoicefile.InvoiceFile]

```python
class InvoiceFile(invoice_path: Path)
```

### `invoice_obj` *property* [#src.rdetoolkit.invoicefile.InvoiceFile.invoice_obj]

```python
invoice_obj: dict[str, Any]
```

### `invoice_path` [#src.rdetoolkit.invoicefile.InvoiceFile.invoice_path]

```python
invoice_path
```

### `__delitem__` [#src.rdetoolkit.invoicefile.InvoiceFile.__delitem__]

```python
def __delitem__(self, key: str) -> None
```

### `__getitem__` [#src.rdetoolkit.invoicefile.InvoiceFile.__getitem__]

```python
def __getitem__(self, key: str) -> Any
```

### `__setitem__` [#src.rdetoolkit.invoicefile.InvoiceFile.__setitem__]

```python
def __setitem__(self, key: str, value: Any) -> None
```

### `copy_original_invoice` *classmethod* [#src.rdetoolkit.invoicefile.InvoiceFile.copy_original_invoice]

```python
def copy_original_invoice(cls, src_file_path: Path, dst_file_path: Path) -> None
```

### `overwrite` [#src.rdetoolkit.invoicefile.InvoiceFile.overwrite]

```python
def overwrite(self, dst_file_path: Path, *, src_obj: Path | None = None) -> None
```

### `read` [#src.rdetoolkit.invoicefile.InvoiceFile.read]

```python
def read(self, *, target_path: Path | None = None) -> dict
```

---

## `ExcelInvoiceFile` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile]

```python
class ExcelInvoiceFile(invoice_path: Path)
```

### `df_general` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.df_general]

```python
df_general: pd.DataFrame | None
```

### `df_specific` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.df_specific]

```python
df_specific: pd.DataFrame | None
```

### `dfexcelinvoice` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.dfexcelinvoice]

```python
dfexcelinvoice: pd.DataFrame
```

### `invoice_path` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.invoice_path]

```python
invoice_path
```

### `template_generator` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.template_generator]

```python
template_generator
```

### `check_intermittent_empty_rows` *staticmethod* [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.check_intermittent_empty_rows]

```python
def check_intermittent_empty_rows(df: pd.DataFrame) -> None
```

### `generate_template` *classmethod* [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.generate_template]

```python
def generate_template(
    cls,
    invoice_schema_path: str | Path,
    save_path: str | Path,
    file_mode: Literal['file', 'folder'] = 'file',
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]
```

### `overwrite` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.overwrite]

```python
def overwrite(
    self,
    invoice_org: Path,
    dist_path: Path,
    invoice_schema_path: Path,
    idx: int,
) -> None
```

### `read` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.read]

```python
def read(
    self,
    *,
    target_path: Path | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame | None, pd.DataFrame | None]
```

### `save` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.save]

```python
def save(
    self,
    save_path: str | Path,
    *,
    invoice: pd.DataFrame | None = None,
    sheet_name: str = 'invoice_form',
    index: list[str] | None = None,
    header: list[str] | None = None,
) -> None
```

---

## `ExcelInvoiceTemplateGenerator` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator]

```python
class ExcelInvoiceTemplateGenerator(fixed_header: FixedHeaders)
```

### `CUSTOM_PREFIX` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.CUSTOM_PREFIX]

```python
CUSTOM_PREFIX: str
```

### `GENERAL_PREFIX` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.GENERAL_PREFIX]

```python
GENERAL_PREFIX: str
```

### `SPECIFIC_PREFIX` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.SPECIFIC_PREFIX]

```python
SPECIFIC_PREFIX: str
```

### `fixed_header` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.fixed_header]

```python
fixed_header
```

### `generate` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.generate]

```python
def generate(
    self,
    config: TemplateConfig,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]
```

### `save` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.save]

```python
def save(self, dataframes: Mapping[str, pd.DataFrame], save_path: str) -> None
```

---

## `backup_invoice_json_files` [#src.rdetoolkit.invoicefile.backup_invoice_json_files]

```python
def backup_invoice_json_files(
    excel_invoice_file: Path | None,
    mode: str | None,
) -> Path
```

---

## `update_description_with_features` [#src.rdetoolkit.invoicefile.update_description_with_features]

```python
def update_description_with_features(
    rde_resource: RdeOutputResourcePath,
    dst_invoice_json: Path,
    metadata_def_json: Path,
) -> None
```

---

## `RuleBasedReplacer` [#src.rdetoolkit.invoicefile.RuleBasedReplacer]

```python
class RuleBasedReplacer(*, rule_file_path: str | Path | None = None)
```

### `last_apply_result` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.last_apply_result]

```python
last_apply_result
```

### `rules` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.rules]

```python
rules
```

### `get_apply_rules_obj` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.get_apply_rules_obj]

```python
def get_apply_rules_obj(
    self,
    replacements: Mapping[str, Any],
    source_json_obj: MutableMapping[str, Any] | None,
    *,
    mapping_rules: Mapping[str, str] | None = None,
) -> dict[str, Any]
```

### `load_rules` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.load_rules]

```python
def load_rules(self, filepath: str | Path) -> None
```

### `set_rule` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.set_rule]

```python
def set_rule(self, path: str, variable: str) -> None
```

### `write_rule` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.write_rule]

```python
def write_rule(
    self,
    replacements_rule: dict[str, Any],
    save_file_path: str | Path,
) -> str
```

---

## `apply_default_filename_mapping_rule` [#src.rdetoolkit.invoicefile.apply_default_filename_mapping_rule]

```python
def apply_default_filename_mapping_rule(
    replacement_rule: dict[str, Any],
    save_file_path: str | Path,
) -> dict[str, Any]
```

---

## `apply_magic_variable` [#src.rdetoolkit.invoicefile.apply_magic_variable]

```python
def apply_magic_variable(
    invoice_path: str | Path,
    rawfile_path: str | Path,
    *,
    save_filepath: str | Path | None = None,
    dataset_paths: RdeDatasetPaths | None = None,
) -> dict[str, Any]
```

---

## Practical Usage

### Basic Invoice File Operations

```python title="basic_invoice.py"
from rdetoolkit.invoicefile import InvoiceFile
from pathlib import Path

# Load invoice file with optional schema validation
invoice_path = Path("data/invoice/invoice.json")
schema_path = Path("data/tasksupport/invoice.schema.json")
invoice = InvoiceFile(invoice_path, schema_path=schema_path)

# Read invoice data
invoice_data = invoice.read()
print(f"Data name: {invoice_data.get('basic', {}).get('dataName')}")

# Overwrite invoice file
updated_data = invoice_data.copy()
updated_data['basic']['description'] = "Updated description"
invoice.overwrite(src_obj=updated_data)
```

### Excel Invoice File Processing

```python title="excel_invoice.py"
from rdetoolkit.invoicefile import ExcelInvoiceFile, read_excelinvoice
from pathlib import Path

# Load Excel invoice file
excel_path = Path("data/invoice/invoice.xlsx")
excel_invoice = ExcelInvoiceFile(excel_path)

# Read data
excel_data = excel_invoice.read()
print(f"Loaded data: {excel_data}")

# Generate template
template_data = excel_invoice.generate_template()
excel_invoice.save(template_data, Path("data/invoice/template.xlsx"))

# Read as dataframes
dataframes = read_excelinvoice(excel_path)
print(f"Number of sheets: {len(dataframes)}")
```

### File Existence Verification and Validation

```python title="file_validation.py"
from rdetoolkit.invoicefile import check_exist_rawfiles
from pathlib import Path

# Check existence of raw data files
rawfiles_dir = Path("data/rawfiles")
file_list = ["data1.csv", "data2.txt", "image.png"]

missing_files = check_exist_rawfiles(rawfiles_dir, file_list)
if missing_files:
    print(f"Missing files: {missing_files}")
else:
    print("All files exist")
```

### Magic Variables and Rule-Based Replacement

```python title="magic_variables_and_rules.py"
from rdetoolkit.invoicefile import apply_magic_variable, RuleBasedReplacer
from rdetoolkit.models.rde2types import RdeOutputResourcePath
from pathlib import Path

# Apply magic variables
resource_paths = RdeOutputResourcePath(
    rawfiles=Path("data/rawfiles"),
    thumbnail=Path("data/thumbnail"),
    meta=Path("data/meta"),
    invoice=Path("data/invoice")
)

invoice_path = resource_paths.invoice / "invoice.json"
apply_magic_variable(resource_paths, invoice_path)

# Use rule-based replacer
replacer = RuleBasedReplacer()
replacer.load_rules(Path("config/replacement_rules.json"))

# Apply replacement rules
apply_rules_obj = replacer.get_apply_rules_obj()
replacer.set_rule("temperature", "Temperature")
replacer.write_rule(Path("config/updated_rules.json"))
```
