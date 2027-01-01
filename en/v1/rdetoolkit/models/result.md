---
title: Result Models API
slug: rdetoolkit/models/result
sidebar:
  label: Result Models
---

## Purpose

This module defines result models for RDEToolKit operations. It provides structured result representations, status tracking, and error reporting for various processing operations.

## Key Features

### Result Structure Models
- Standardized result format definitions
- Status and error tracking
- Operation outcome representation

### Error Reporting
- Detailed error information
- Success/failure status tracking
- Result metadata management

---

## `result` [#src.rdetoolkit.models.result]

### `WorkflowExecutionResults` [#src.rdetoolkit.models.result.WorkflowExecutionResults]

```python
class WorkflowExecutionResults()
```

#### `statuses` [#src.rdetoolkit.models.result.WorkflowExecutionResults.statuses]

```python
statuses: list[WorkflowExecutionStatus]
```

### `WorkflowExecutionStatus` [#src.rdetoolkit.models.result.WorkflowExecutionStatus]

```python
class WorkflowExecutionStatus()
```

#### `error_code` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.error_code]

```python
error_code: int | None = None
```

#### `error_message` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.error_message]

```python
error_message: str | None = None
```

#### `exception_object` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.exception_object]

```python
exception_object: Exception | None = None
```

#### `mode` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.mode]

```python
mode: str
```

#### `model_config` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.model_config]

```python
model_config = ConfigDict(arbitrary_types_allowed=True)
```

#### `run_id` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.run_id]

```python
run_id: str
```

#### `stacktrace` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.stacktrace]

```python
stacktrace: str | None = None
```

#### `status` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.status]

```python
status: str
```

#### `target` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.target]

```python
target: str | None = None
```

#### `title` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.title]

```python
title: str
```

#### `format_run_id` *classmethod* [#src.rdetoolkit.models.result.WorkflowExecutionStatus.format_run_id]

```python
def format_run_id(cls, v: str) -> str
```

### `WorkflowResultManager` [#src.rdetoolkit.models.result.WorkflowResultManager]

```python
class WorkflowResultManager()
```

#### `statuses` [#src.rdetoolkit.models.result.WorkflowResultManager.statuses]

```python
statuses = WorkflowExecutionResults(statuses=[])
```

#### `__getitem__` [#src.rdetoolkit.models.result.WorkflowResultManager.__getitem__]

```python
def __getitem__(self, index: int) -> WorkflowExecutionStatus
```

#### `__iter__` [#src.rdetoolkit.models.result.WorkflowResultManager.__iter__]

```python
def __iter__(self) -> Iterator[WorkflowExecutionStatus]
```

#### `__len__` [#src.rdetoolkit.models.result.WorkflowResultManager.__len__]

```python
def __len__(self) -> int
```

#### `__repr__` [#src.rdetoolkit.models.result.WorkflowResultManager.__repr__]

```python
def __repr__(self) -> str
```

#### `add` [#src.rdetoolkit.models.result.WorkflowResultManager.add]

```python
def add(
    self,
    run_id: str,
    title: str,
    status: str,
    mode: str,
    error_code: int | None = None,
    error_message: str | None = None,
    target: str | None = None,
    stacktrace: str | None = None,
    exception_object: Exception | None = None,
) -> None
```

Adds a new workflow execution status to the statuses list.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `int` | The unique identifier for the run. | *required* |
| `title` | `str` | The title of the workflow execution. | *required* |
| `status` | `str` | The current status of the workflow execution. | *required* |
| `mode` | `str` | Process Mode. | *required* |
| `error_code` | `int` | The error code associated with the workflow execution, if any. Defaults to None. | `None` |
| `error_message` | `str` | The error message associated with the workflow execution, if any. Defaults to None. | `None` |
| `target` | `str` | target directory path, if any. Defaults to None. | `None` |
| `stacktrace` | `str` | The stack trace of the error, if any. Defaults to None. | `None` |
| `exception_object` | `Exception` | The original exception object, if any. Defaults to None. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | None |

#### `add_status` [#src.rdetoolkit.models.result.WorkflowResultManager.add_status]

```python
def add_status(self, status: WorkflowExecutionStatus) -> None
```

Adds an existing WorkflowExecutionStatus object to the statuses list.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `status` | `WorkflowExecutionStatus` | The WorkflowExecutionStatus object to add. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | None |

#### `to_json` [#src.rdetoolkit.models.result.WorkflowResultManager.to_json]

```python
def to_json(self) -> str
```

Return the JSON representation of the workflow execution results.

---

## Practical Usage

### Basic Result Handling

```python title="result_handling.py"
from rdetoolkit.models.result import ProcessingResult

# Create processing result
result = ProcessingResult(
    status="success",
    message="Processing completed successfully",
    data={"processed_files": 10, "errors": 0}
)

print(f"Status: {result.status}")
print(f"Message: {result.message}")
print(f"Data: {result.data}")
```
