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
