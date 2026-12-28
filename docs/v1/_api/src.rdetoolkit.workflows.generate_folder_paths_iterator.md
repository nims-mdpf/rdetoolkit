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
