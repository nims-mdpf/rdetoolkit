---
title: rdetoolkit.invoicefile
slug: rdetoolkit/invoicefile
---

`rdetoolkit.invoicefile` is a module from v1 that reads and writes `invoice.json`, Excel invoices, and SmartTable files. In v2 it keeps the same usage as a Tier 1 API. When a flow handles the invoice, consider the reserved type `InvoiceData` and the built-in nodes `save_invoice` / `parse_invoice_meta` first ([rdetoolkit.nodes](</rdetoolkit/en/rdetoolkit/nodes>)).

---

## `InvoiceFile` [#src.rdetoolkit.invoicefile.InvoiceFile]

```python
class InvoiceFile(invoice_path: Path, *, schema_path: Path | None = None)
```

Represents an invoice file and provides utilities to read and overwrite it.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `invoice_path` | `Path` | Path to the invoice file. |
| `schema_path` | `Path \| None` | Optional path to the invoice schema file used for validation. |
| `invoice_obj` | `dict` | Dictionary representation of the invoice JSON file. |

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoice_path` | `Path` | The path to the invoice file. | *required* |
| `schema_path` | `Path \| None` | Optional path to the invoice schema for validation when overwriting. | `None` |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If `invoice_obj` is not a dictionary. |

**Example:**

# Usage
invoice = InvoiceFile(Path("invoice.json"), schema_path=Path("invoice.schema.json"))
invoice.invoice_obj["basic"]["dataName"] = "new_data_name"
invoice.overwrite(Path("invoice_new.json"))
invoice.invoice_obj["basic"]["dataName"] = "updated"
invoice.overwrite(schema_path=Path("invoice.schema.json"))

### `invoice_obj` *property* [#src.rdetoolkit.invoicefile.InvoiceFile.invoice_obj]

```python
invoice_obj: dict[str, Any]
```

Gets the invoice object.

### `invoice_path` [#src.rdetoolkit.invoicefile.InvoiceFile.invoice_path]

```python
invoice_path: Path = Path(invoice_path)
```

### `schema_path` [#src.rdetoolkit.invoicefile.InvoiceFile.schema_path]

```python
schema_path: Path | None = Path(schema_path) if schema_path is not None else None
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

Copies the original invoice file from the source file path to the destination file path.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_file_path` | `Path` | The source file path of the original invoice file. | *required* |
| `dst_file_path` | `Path` | The destination file path where the original invoice file will be copied to. | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If the source file path does not exist. |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | None |

### `overwrite` [#src.rdetoolkit.invoicefile.InvoiceFile.overwrite]

```python
def overwrite(
    self,
    dst_file_path: Path | None = None,
    *,
    src_obj: dict[str, Any] | Path | str | None = None,
    schema_path: Path | None = None,
) -> None
```

Persist invoice data to disk.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `dst_file_path` | `Path \| None` | Destination file path. Defaults to `self.invoice_path` when omitted. | `None` |
| `src_obj` | `dict[str, Any] \| Path \| str \| None` | Source invoice data. Accepts a dict to overwrite with explicit data or a path to a JSON file. Defaults to the current `invoice_obj`. | `None` |
| `schema_path` | `Path \| None` | Optional path to `invoice.schema.json` for validation. Falls back to the instance level `schema_path` when provided at construction time. | `None` |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If `src_obj` is not a dict or path-like object. |
| `InvoiceSchemaValidationError` | When validation fails against the provided schema. |
| `StructuredError` | If writing the file fails. |

**Note:**

When `dst_file_path` targets the instance's own `invoice_path`, the in-memory `invoice_obj` is updated with
the sanitized data after a successful write to keep state in sync. Writing to a different destination leaves
the instance state untouched.

### `read` [#src.rdetoolkit.invoicefile.InvoiceFile.read]

```python
def read(self, *, target_path: Path | None = None) -> dict
```

Reads the content of the invoice file and returns it as a dictionary.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `target_path` | `Optional[Path]` | Path to the target invoice file. If not provided, uses the path from `self.invoice_path`. Defaults to None. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict` | Dictionary representation of the invoice JSON file. |

---

## `ExcelInvoiceFile` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile]

```python
class ExcelInvoiceFile(invoice_path: Path)
```

Class representing an invoice file in Excel format. Provides utilities for reading and overwriting the invoice file.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `invoice_path` | `Path` | Path to the excel invoice file (.xlsx). |
| `dfexcelinvoice` | `pd.DataFrame` | Dataframe of the invoice. |
| `df_general` | `pd.DataFrame \| None` | Dataframe of general data (None if the sheet is absent). |
| `df_specific` | `pd.DataFrame \| None` | Dataframe of specific data (None if the sheet is absent). |
| `self.template_generator` | `ExcelInvoiceTemplateGenerator` | Template generator for the Excelinvoice. |

### `df_general` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.df_general]

```python
df_general
```

### `df_specific` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.df_specific]

```python
df_specific
```

### `dfexcelinvoice` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.dfexcelinvoice]

```python
dfexcelinvoice
```

### `invoice_path` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.invoice_path]

```python
invoice_path = invoice_path
```

### `template_generator` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.template_generator]

```python
template_generator = None
```

### `__is_empty_row` *staticmethod* [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.__is_empty_row]

```python
def __is_empty_row(row: pd.Series) -> bool
```

### `check_intermittent_empty_rows` *staticmethod* [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.check_intermittent_empty_rows]

```python
def check_intermittent_empty_rows(df: pd.DataFrame) -> None
```

Function to detect if there are empty rows between data rows in the ExcelInvoice (in DataFrame format).

If an empty row exists, an exception is raised.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `df` | `pd.DataFrame` | Information of Sheet 1 of ExcelInvoice. | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | An exception is raised if an empty row exists. |

### `generate_template` *classmethod* [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.generate_template]

```python
def generate_template(
    cls,
    invoice_schema_path: str | Path,
    save_path: str | Path,
    file_mode: Literal['file', 'folder'] = 'file',
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]
```

Generates a template DataFrame based on the provided invoice schema and saves it to the specified path.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoice_schema_path` | `str \| Path` | The path to the invoice schema file. | *required* |
| `save_path` | `str \| Path` | The path where the generated template will be saved. | *required* |
| `file_mode` | `Literal['file', 'folder']` | The mode indicating whether the input is a file or a folder. Defaults to "file". | `'file'` |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]` | tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]: - A DataFrame representing the generated template. - A DataFrame containing references for general terms. - A DataFrame containing references for specific terms. |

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

Overwrites the content of the original invoice file based on the data from the Excel invoice and saves it as a new file.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoice_org` | `Path` | Path to the original invoice file. | *required* |
| `dist_path` | `Path` | Path to where the overwritten invoice file will be saved. | *required* |
| `invoice_schema_path` | `Path` | Path to the invoice schema. | *required* |
| `idx` | `int` | Index of the target row in the invoice dataframe. | *required* |

### `read` [#src.rdetoolkit.invoicefile.ExcelInvoiceFile.read]

```python
def read(
    self,
    *,
    target_path: Path | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame | None, pd.DataFrame | None]
```

Reads the content of the Excel invoice file and returns it as three dataframes.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `target_path` | `Optional[Path]` | Path to the excelinvoice file(.xlsx) to be read. If not provided, uses the path from `self.invoice_path`. Defaults to None. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[pd.DataFrame, pd.DataFrame \| None, pd.DataFrame \| None]` | tuple[pd.DataFrame, pd.DataFrame \| None, pd.DataFrame \| None]: Three dataframes (dfexcelinvoice, df_general, df_specific). The general and specific sheets are ``None`` when the source workbook does not define the corresponding sheet. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If the invoice file is missing, if multiple invoice-list sheets exist, or if no |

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

Save the invoice DataFrame to an Excel file.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `save_path` | `str \| Path` | The path where the Excel file will be saved. | *required* |
| `invoice` | `pd.DataFrame \| None` | The DataFrame containing the invoice data. Defaults to None. | `None` |
| `sheet_name` | `str` | The name of the sheet in the Excel file. Defaults to "invoice_form". | `'invoice_form'` |
| `index` | `list[str] \| None` | The list of index labels to use. If None, index will not be written. Defaults to None. | `None` |
| `header` | `list[str] \| None` | The list of column headers to use. If None, header will not be written. Defaults to None. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | None |

---

## `ExcelInvoiceTemplateGenerator` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator]

```python
class ExcelInvoiceTemplateGenerator(fixed_header: FixedHeaders)
```

Generator for Excel invoice templates.

This class generates Excel invoice templates based on RDE invoice schema
definitions, including support for general and specific terms.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `fixed_header` | `FixedHeaders` | Fixed header configuration for the template. |

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `fixed_header` | `FixedHeaders` | The fixed headers configuration. | *required* |

**Example:**

from rdetoolkit.models.invoice import FixedHeaders, TemplateConfig

headers = FixedHeaders()
generator = ExcelInvoiceTemplateGenerator(headers)
config = TemplateConfig(
    schema_path="invoice.schema.json",
    general_term_path="generalterm.csv",
    specific_term_path="specificterm.csv",
    inputfile_mode="file"
)
template_df, general_df, specific_df, version_df = generator.generate(config)

### `CUSTOM_PREFIX` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.CUSTOM_PREFIX]

```python
CUSTOM_PREFIX: str = 'custom'
```

### `GENERAL_PREFIX` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.GENERAL_PREFIX]

```python
GENERAL_PREFIX: str = 'sample.general'
```

### `SPECIFIC_PREFIX` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.SPECIFIC_PREFIX]

```python
SPECIFIC_PREFIX: str = 'sample.specific'
```

### `fixed_header` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.fixed_header]

```python
fixed_header = fixed_header
```

### `generate` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.generate]

```python
def generate(
    self,
    config: TemplateConfig,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]
```

Generate Excel invoice template from configuration.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `config` | `TemplateConfig` | Template configuration containing schema and term paths. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]` | Tuple of (template_df, general_df, specific_df, version_df). |

**Raises:**

| Type | Description |
| --- | --- |
| `InvoiceSchemaValidationError` | If the invoice schema validation fails. |

### `save` [#src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.save]

```python
def save(self, dataframes: Mapping[str, pd.DataFrame], save_path: str) -> None
```

Save generated templates to an Excel file with styling.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `dataframes` | `Mapping[str, pd.DataFrame]` | Dictionary mapping sheet names to DataFrames. | *required* |
| `save_path` | `str` | Path where Excel file will be saved. | *required* |

**Note:**

The method performs the following operations:
- Writes the DataFrame to an Excel file starting from the 5th row without headers.
- Sets the height of the 5th row to 40.
- Adjusts the width of all columns to 20.
- Applies a thin border to all cells in the range from row 5 to row 40.
- Applies a thick top border and a double bottom border to the cells in the 5th row.

**Example:**

dataframes = \{
    "invoice_form": template_df,
    "generalTerm": general_df,
    "specificTerm": specific_df,
    "_version": version_df,
\}
generator.save(dataframes, "template.xlsx")

---

## `SmartTableFile` [#src.rdetoolkit.invoicefile.SmartTableFile]

```python
class SmartTableFile(smarttable_path: Path)
```

Handles SmartTable files (Excel/CSV/TSV) for invoice generation.

This class reads table files containing metadata and maps them to invoice structure
according to SmartTable format specifications. The first row (display names) is
skipped, and the second row is used as the mapping key headers.

### `smarttable_path` [#src.rdetoolkit.invoicefile.SmartTableFile.smarttable_path]

```python
smarttable_path: Path = smarttable_path
```

### `generate_row_csvs_with_file_mapping` [#src.rdetoolkit.invoicefile.SmartTableFile.generate_row_csvs_with_file_mapping]

```python
def generate_row_csvs_with_file_mapping(
    self,
    output_dir: Path,
    extracted_files: list[Path] | None = None,
) -> list[tuple[Path, tuple[Path, ...]]]
```

Generate individual CSV files for each row with file mapping.

This method creates a CSV file for each data row and maps inputdata\<N\> columns
to actual file paths from extracted zip files.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `output_dir` | `Path` | Directory to save individual CSV files. | *required* |
| `extracted_files` | `list[Path] \| None` | List of extracted files from zip (optional). | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `list[tuple[Path, tuple[Path, ...]]]` | List of tuples where each tuple contains: |
| `list[tuple[Path, tuple[Path, ...]]]` | - Path to the generated CSV file |
| `list[tuple[Path, tuple[Path, ...]]]` | - Tuple of related file paths based on inputdata\<N\> columns |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If CSV generation or file mapping fails. |

### `read_table` [#src.rdetoolkit.invoicefile.SmartTableFile.read_table]

```python
def read_table(self) -> pd.DataFrame
```

Read the SmartTable file and return as DataFrame.

The first row (display names) is skipped, and the second row is used
as column headers (mapping keys).

**Returns:**

| Type | Description |
| --- | --- |
| `pd.DataFrame` | DataFrame containing the table data with mapping key headers. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If file reading fails or format is invalid. |

---

## `read_excelinvoice` [#src.rdetoolkit.invoicefile.read_excelinvoice]

```python
def read_excelinvoice(
    excelinvoice_filepath: Path | str,
) -> tuple[pd.DataFrame, pd.DataFrame | None, pd.DataFrame | None]
```

Deprecated wrapper around :class:`ExcelInvoiceFile`.

This helper will be removed in version 1.5.0. Please instantiate ``ExcelInvoiceFile``
directly and use the ``dfexcelinvoice``, ``df_general``, and ``df_specific`` attributes.

---

## `check_exist_rawfiles` [#src.rdetoolkit.invoicefile.check_exist_rawfiles]

```python
def check_exist_rawfiles(
    dfexcelinvoice: pd.DataFrame,
    excel_rawfiles: list[Path],
) -> list[Path]
```

Checks for the existence of raw file paths listed in a DataFrame against a list of file Paths.

This function compares a set of file names extracted from the `data_file_names/name` column of the provided DataFrame (dfexcelinvoice) with the names of files in the excel_rawfiles list.
If there are file names in the DataFrame that are not present in the excel_rawfiles list, it raises a StructuredError with a message indicating the missing file.
If all file names in the DataFrame are present in the excel_rawfiles list, it returns a list of Path objects from excel_rawfiles, sorted in the order they appear in the DataFrame.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `dfexcelinvoice` | `pd.DataFrame` | A DataFrame containing file names in the 'data_file_names/name' column. | *required* |
| `excel_rawfiles` | `list[Path]` | A list of Path objects representing file paths. | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If any file name in dfexcelinvoice is not found in excel_rawfiles. |

**Returns:**

| Type | Description |
| --- | --- |
| `list[Path]` | list[Path]: A list of Path objects corresponding to the file names in dfexcelinvoice, ordered as they appear in the DataFrame. |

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

A function to overwrite DPF metadata into an invoice file.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoiceobj` | `dict[str, Any]` | The object of invoice.json. | *required* |
| `invoice_dst_filepath` | `RdeFsPath` | The file path for the destination invoice.json. | *required* |
| `invoiceschema_filepath` | `RdeFsPath` | The file path of invoice.schema.json. | *required* |
| `invoice_info` | `Mapping[str, Any]` | Information about the invoice file. | *required* |

---

## `backup_invoice_json_files` [#src.rdetoolkit.invoicefile.backup_invoice_json_files]

```python
def backup_invoice_json_files(
    excel_invoice_file: Path | None,
    mode: str | None,
) -> Path
```

Backs up invoice files and retrieves paths based on the mode specified in the input.

For excelinvoice and rdeformat modes, it backs up invoice.json as the original file in the temp directory in MultiDataTile mode.
For other modes, it treats the files in the invoice directory as the original files.
After backing up, it returns the file paths for invoice_org.json and invoice.schema.json.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `excel_invoice_file` | `Optional[Path]` | File path for excelinvoice mode | *required* |
| `mode` | `str` | mode flags | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | tuple[Path, Path]: File paths for invoice.json and invoice.schema.json |

---

## `update_description_with_features` [#src.rdetoolkit.invoicefile.update_description_with_features]

```python
def update_description_with_features(
    rde_resource: RdeOutputResourcePath,
    dst_invoice_json: Path,
    metadata_def_json: Path,
) -> None
```

Writes the provided features to the description field RDE.

This function takes a dictionary of features and formats them to be written
into the description field(to invoice.json)

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `rde_resource` | `RdeOutputResourcePath` | Path object containing resource paths needed for RDE processing. | *required* |
| `dst_invoice_json` | `Path` | Path to the invoice.json file where the features will be written. | *required* |
| `metadata_def_json` | `Path` | Path to the metadata list JSON file, which may include definitions or schema information. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | The function does not return a value but writes the features to the invoice.json file in the description field. |

---

## `RuleBasedReplacer` [#src.rdetoolkit.invoicefile.RuleBasedReplacer]

```python
class RuleBasedReplacer(*, rule_file_path: str | Path | None = None)
```

A class for changing the rules of data naming.

This compatibility API applies explicit dotted-path assignments. It is
separate from magic-variable interpolation and does not parse templates.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `rules` | `dict[str, str]` | Dictionary holding the mapping rules. |
| `last_apply_result` | `dict[str, Any]` | The result of the last applied rules. |

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `rule_file_path` | `Optional[Union[str, Path]]` | Path to the rule file. If specified, rules are loaded from this path. | `None` |

### `last_apply_result` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.last_apply_result]

```python
last_apply_result: dict[str, Any] = {}
```

### `rules` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.rules]

```python
rules: dict[str, str] = {}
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

Apply dotted-path rules to a mutable JSON object.

An explicit ``mapping_rules`` replaces ``self.rules``, including when
it is empty. Missing replacement keys produce an empty string for v1
compatibility. Missing object ancestors are created. Empty path
segments, scalar ancestors, and overlapping parent/child destinations
fail before any source assignment is published.

Successful calls mutate ``source_json_obj`` as in v1. Replacement
values are copied, so later source edits cannot change ``replacements``.
Failed calls preserve both the source and ``last_apply_result``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `replacements` | `Mapping[str, Any]` | Read-only placeholder-to-value mapping. | *required* |
| `source_json_obj` | `MutableMapping[str, Any] \| None` | Object to update, or None to create an object. | *required* |
| `mapping_rules` | `Mapping[str, str] \| None` | Read-only destination-to-placeholder mapping. None selects the stored rules. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | Updated object, also stored in ``last_apply_result``. |

**Raises:**

| Type | Description |
| --- | --- |
| `RdeValidationError` | If a destination path is malformed or conflicts with the source structure or another rule (4008). |

### `load_rules` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.load_rules]

```python
def load_rules(self, filepath: str | Path) -> None
```

Function to read file mapping rules.

The file containing the mapping rules must be in JSON format.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `filepath` | `Union[str, Path]` | The file path of the JSON file containing the mapping rules. | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | An exception is raised if the file extension is not json. |

### `set_rule` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.set_rule]

```python
def set_rule(self, path: str, variable: str) -> None
```

Sets a new rule.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str` | The path to the target location for replacement. | *required* |
| `variable` | `str` | The rule after replacement. | *required* |

**Example:**

replacer = RuleBasedReplacer()
replacer.set_rule('invoice.basic.dataName', 'filename')
replacer.set_rule('invoice.sample.name', 'dataname')
print(replacer.rules)

### `write_rule` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.write_rule]

```python
def write_rule(
    self,
    replacements_rule: dict[str, Any],
    save_file_path: str | Path,
) -> str
```

Function to write file mapping rules to a target JSON file.

Writes the set mapping rules (in JSON format) to the target file

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `replacements_rule` | `dict[str, str]` | The object containing mapping rules. | *required* |
| `save_file_path` | `Union[str, Path]` | The file path for saving. | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | An exception error occurs if the extension of the save path is not .json. |
| `StructuredError` | An exception error occurs if values cannot be written to the json. |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The result of writing to the target JSON. |

---

## `apply_default_filename_mapping_rule` [#src.rdetoolkit.invoicefile.apply_default_filename_mapping_rule]

```python
def apply_default_filename_mapping_rule(
    replacement_rule: dict[str, Any],
    save_file_path: str | Path,
) -> dict[str, Any]
```

Applies a default filename mapping rule based on the basename of the save file path.

This function creates an instance of RuleBasedReplacer and applies a default mapping rule. If the basename
of the save file path is 'invoice', it sets a specific rule for 'basic.dataName'. After setting the rule,
it writes the mapping rule to the specified file path and returns the result of the last applied rules.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `replacement_rule` | `dict[str, Any]` | The replacement rules to be applied. | *required* |
| `save_file_path` | `Union[str, Path]` | The file path where the replacement rules are saved. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The result of the last applied replacement rules. |

The function assumes the existence of certain structures in the replacement rules and file paths, and it
specifically checks for a basename of 'invoice' to apply a predefined rule.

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

Expand supported magic variables inside ``invoice.json``.

Magic variables can reference the input filename, invoice metadata sourced
from ``invoice_org`` and constants defined in ``metadata.json``.  Only
``basic.dataName`` currently supports substitution.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoice_path` | `str \| Path` | Target invoice file to update. | *required* |
| `rawfile_path` | `str \| Path` | Raw input file supplying ``${filename}``. | *required* |
| `save_filepath` | `str \| Path \| None` | Destination path for the updated invoice. Defaults to ``invoice_path``. | `None` |
| `dataset_paths` | `RdeDatasetPaths \| None` | Dataset paths used to locate ``invoice_org`` and metadata files. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: Updated invoice contents when substitutions occur. An empty dict is returned when |
| `dict[str, Any]` | no magic variables are present. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If required fields or metadata are missing for a referenced magic variable. |
