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
