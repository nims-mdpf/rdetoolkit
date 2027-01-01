---
title: rdetoolkit.workflows
slug: rdetoolkit/workflows
search:
  boost: 0.5
---

`rdetoolkit.workflows` provides `run()`, the entry point that runs a structuring process. `run(flow=...)` and `run(custom_dataset_function=...)` both go through the same Runner. The former returns a `RunReport`. The latter keeps the same JSON string and exit behavior as v1. For the differences between the two entry points, see [The Runner and the flow of a run](/rdetoolkit/en/concepts/runner) and [Migrating from v1 to v2](/rdetoolkit/en/migration).

The per-mode functions of v1 (such as `invoice_mode_process`) were removed in v2.

When `run(flow=..., exit_on_failure=True)` is set, a failed run exits with `SystemExit(1)` and a partially failed run with `SystemExit(2)`.


---

## `run` [#src.rdetoolkit.workflows.run]

```python
def run(
    *,
    flow: Callable[..., Any] | type[ProcessingTemplate] | None = None,
    custom_dataset_function: DatasetCallback | None = None,
    config: Any = None,
    exit_on_failure: bool = False,
) -> str | RunReport
```

Run a structured-processing program through the Runner.

This is the entry point that ``main.py`` calls. It takes either a v2 flow
or a v1 callback and executes it through the same Runner. The Runner
resolves the data directory, loads the configuration, selects the
registration mode, splits the input into tiles, calls the function once
per tile, and writes the RDE artifacts, ``data/logs/run_report_<run_id>.json``
and, for a failed run, ``data/job.failed``.

- ``run(flow=...)`` returns the ``RunReport``. A failed run does not raise
  by default: the report has ``status == "failed"`` (or ``"partial"`` when
  only some tiles failed) and the catalog error code. Pass
  ``exit_on_failure=True`` to end the process with that exit code instead.
- ``run(custom_dataset_function=...)`` keeps the v1 contract: it returns
  the v1 JSON status string, writes ``rdesys_<timestamp>.log``, stops at the
  first failed tile, and raises ``SystemExit(1)`` after writing
  ``data/job.failed``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `flow` | `Callable[..., Any] \| type[ProcessingTemplate] \| None` | A function decorated with ``@flow``, or a ``ProcessingTemplate`` subclass. Its parameters receive the reserved types (``InputPaths``, ``OutputContext``, ``RdeConfig``, ``InvoiceData``, ``IterationInfo``) by their type annotations. | `None` |
| `custom_dataset_function` | `DatasetCallback \| None` | A v1 callback that takes ``RdeDatasetPaths``, or ``RdeInputDirPaths`` and ``RdeOutputResourcePath``. | `None` |
| `config` | `Any` | The configuration. ``None`` reads ``rdeconfig.yaml`` and ``data/tasksupport/rdeconfig.yaml`` for a flow, and uses the v1 defaults for a callback. A ``Config`` or ``RdeConfig`` object is used as the whole configuration without reading any file. A mapping is merged over the configuration read from the files. | `None` |
| `exit_on_failure` | `bool` | For a flow only. When ``True``, a failed run raises ``SystemExit(1)`` and a partial run ``SystemExit(2)`` after the report and artifacts are written. A successful run still returns its report. | `False` |

**Notes:**

The Runner selects the registration mode (invoice, ExcelInvoice,
SmartTable, MultiDataTile or RDEFormat) from the input files and the
configuration before the function is called. The function is called
once per tile, so in MultiDataTile and SmartTable modes it can run
several times in one run.

**Returns:**

| Type | Description |
| --- | --- |
| `str \| RunReport` | For ``run(flow=...)``, the ``RunReport`` (``status``, ``exit_code``, per-tile results and the error code of a failure); for ``run(custom_dataset_function=...)``, a JSON string with one ``WorkflowExecutionStatus`` per tile. |

**Raises:**

| Type | Description |
| --- | --- |
| `RdeConfigError` | E1001 when both ``flow`` and ``custom_dataset_function`` are given, or when ``exit_on_failure=True`` is used with a callback. |
| `SystemExit` | For a failed callback run (1), or with ``exit_on_failure=True`` for a failed (1) or partial (2) flow run. |

**Examples:**

A ``main.py`` for a flow, ending the process with the run's exit code:

```python
>>> from rdetoolkit import flow, workflows
>>> from rdetoolkit.nodes import read_csv_with_header, save_csv
>>> from rdetoolkit.types import InputPaths, OutputContext
>>> @flow
... def pipeline(paths: InputPaths, out: OutputContext) -> None:
...     for path in paths.inputdata.glob("*.csv"):
...         save_csv(read_csv_with_header(path), out, path.name)
>>> workflows.run(flow=pipeline, exit_on_failure=True)
```

Inspecting the report instead of exiting:

```python
>>> report = workflows.run(flow=pipeline)
>>> report.status
'success'
```

A v1 callback, unchanged from v1:

```python
>>> from rdetoolkit.models.rde2types import RdeDatasetPaths
>>> def dataset(paths: RdeDatasetPaths) -> None:
...     pass
>>> workflows.run(custom_dataset_function=dataset)
```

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

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `srcpaths` | `RdeInputDirPaths` | Input directory paths of the run. | *required* |
| `mode` | `str \| None` | ``None`` (or ``""``) to classify by the input files: a SmartTable table selects SmartTable, an ``*_excel_invoice.xlsx`` workbook selects ExcelInvoice, and anything else is Invoice. ``"multidatatile"`` or ``"rdeformat"`` selects that mode (case-insensitive). | *required* |
| `config` | `Config \| None` | v1 configuration; ``smarttable.save_table_file`` is read from it. | `None` |

**Example:**

```python
# Invoice, one file: one group, no ExcelInvoice or SmartTable file
check_files(srcpaths, mode=None)
# ([(Path("data/inputdata/sample.txt"),)], None, None)

# Invoice, several files: all files in one group
check_files(srcpaths, mode=None)
# ([(Path("data/inputdata/sample1.txt"), Path("data/inputdata/sample2.txt"))], None, None)

# MultiDataTile, several files: one group per file
check_files(srcpaths, mode="multidatatile")
# ([(Path("data/inputdata/sample1.txt"),), (Path("data/inputdata/sample2.txt"),)], None, None)

# ExcelInvoice, a ZIP and a workbook: the files come from the unpacked ZIP
check_files(srcpaths, mode=None)
# ([(Path("data/temp/sample.txt"),)], Path("data/inputdata/dataset_excel_invoice.xlsx"), None)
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

## `check_files_result` [#src.rdetoolkit.workflows.check_files_result]

```python
def check_files_result(
    srcpaths: RdeInputDirPaths,
    *,
    mode: str | None,
    config: Config | None = None,
) -> Result[tuple[RawFiles | SmartTableRawFiles, Path | None, Path | None], StructuredError]
```

Classify input files with explicit Result type error handling.

Returns Result type instead of raising exceptions, enabling type-safe error handling.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `srcpaths` | `RdeInputDirPaths` | Input directory paths | *required* |
| `mode` | `str \| None` | Processing mode (invoice, excelinvoice, etc.) | *required* |
| `config` | `Config \| None` | Optional configuration object | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Result[tuple[RawFiles \| SmartTableRawFiles, Path \| None, Path \| None], StructuredError]` | Result containing: Success: tuple of (RawFiles \| SmartTableRawFiles, excel_invoice_path, smarttable_path). In SmartTable mode, the first element is a ``SmartTableRawFiles`` sequence of ``(row_csv \| None, user_files)`` pairs; in other modes it is a plain ``RawFiles`` sequence of file path tuples. Failure: StructuredError with error details |

**Example:**

\>\>\> result = check_files_result(srcpaths, mode="invoice")
\>\>\> if result.is_success():
...     rawfiles, excel_invoice, smarttable = result.unwrap()
... else:
...     error = result.error
...     print(f"Error: \{error.emsg\}")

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
