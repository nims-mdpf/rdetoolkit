## `WorkflowExecutionStatus` [#src.rdetoolkit.models.result.WorkflowExecutionStatus]

```python
class WorkflowExecutionStatus()
```

### `error_code` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.error_code]

```python
error_code: int | None = None
```

### `error_message` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.error_message]

```python
error_message: str | None = None
```

### `exception_object` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.exception_object]

```python
exception_object: Exception | None = None
```

### `mode` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.mode]

```python
mode: str
```

### `model_config` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.model_config]

```python
model_config = ConfigDict(arbitrary_types_allowed=True)
```

### `run_id` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.run_id]

```python
run_id: str
```

### `stacktrace` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.stacktrace]

```python
stacktrace: str | None = None
```

### `status` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.status]

```python
status: str
```

### `target` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.target]

```python
target: str | None = None
```

### `title` [#src.rdetoolkit.models.result.WorkflowExecutionStatus.title]

```python
title: str
```

### `format_run_id` *classmethod* [#src.rdetoolkit.models.result.WorkflowExecutionStatus.format_run_id]

```python
def format_run_id(cls, v: str) -> str
```
