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
