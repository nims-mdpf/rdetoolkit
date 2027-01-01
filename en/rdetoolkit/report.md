---
title: rdetoolkit.report
slug: rdetoolkit/report
search:
  boost: 0.5
---

`rdetoolkit.report` defines `RunReport`, which holds the result of a run, and the types of the events emitted during a run. The JSON fields and event names are listed in [RunReport / Events schema](</rdetoolkit/en/reference/run-report>).

`RunReport`, `Event`, and `EventSink` can also be imported from `rdetoolkit.types`.

`rdetoolkit report diagnose` and `rdetoolkit report explain`, which investigate the cause of a failed run, are implemented in internal modules of this package, but they are not a public Python API. Use their results as command output (text or JSON). The JSON shape is in [Diagnostics JSON schema](/rdetoolkit/en/reference/diagnostics). Each element of `RunReport.iterations` is a dict, so you access it by key, as in `report.iterations[0]["status"]`.

`config_digest` is computed in a way that does not depend on key order.

---

## `RunReport` *dataclass* [#src.rdetoolkit.report.run_report.RunReport]

```python
class RunReport(
    run_id: str,
    status: str,
    flow_id: str,
    mode: str,
    started_at: str,
    duration_ms: float,
    config_digest: str,
    iterations: list[dict[str, Any]],
    warnings: list[dict[str, Any]],
    error: dict[str, Any] | None = None,
    schema_version: str = RUN_REPORT_SCHEMA_VERSION,
)
```

Summary of a v2 run.

RunReport is constructed from primary run results. It is not derived from an
EventSink; aggregation belongs to a later Runner phase.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `run_id` | `str` | Run identifier. |
| `status` | `str` | Final status: ``success``, ``partial``, or ``failed``. |
| `flow_id` | `str` | Flow identifier. |
| `mode` | `str` | Lowercase internal mode name. |
| `started_at` | `str` | ISO-8601 start timestamp. |
| `duration_ms` | `float` | Run duration in milliseconds. |
| `config_digest` | `str` | Digest of the effective config. |
| `iterations` | `list[dict[str, Any]]` | Per-iteration result summaries. |
| `warnings` | `list[dict[str, Any]]` | Warning summaries. |
| `error` | `dict[str, Any] \| None` | Optional terminal error summary. |
| `schema_version` | `str` | RunReport schema version. |
| `exit_code` | `int` | Derived process exit code: 0 success, 1 failed, 2 partial. |

### `config_digest` [#src.rdetoolkit.report.run_report.RunReport.config_digest]

```python
config_digest: str
```

### `duration_ms` [#src.rdetoolkit.report.run_report.RunReport.duration_ms]

```python
duration_ms: float
```

### `error` [#src.rdetoolkit.report.run_report.RunReport.error]

```python
error: dict[str, Any] | None = None
```

### `exit_code` *property* [#src.rdetoolkit.report.run_report.RunReport.exit_code]

```python
exit_code: int
```

Return the shared Python and CLI process status for this outcome.

The value is derived from ``status`` and is not part of the serialized
report schema. Unknown future statuses conservatively signal failure.

**Returns:**

| Type | Description |
| --- | --- |
| `int` | 0 for success, 2 for partial, and 1 for failed or unknown status. |

### `flow_id` [#src.rdetoolkit.report.run_report.RunReport.flow_id]

```python
flow_id: str
```

### `iterations` [#src.rdetoolkit.report.run_report.RunReport.iterations]

```python
iterations: list[dict[str, Any]]
```

### `mode` [#src.rdetoolkit.report.run_report.RunReport.mode]

```python
mode: str
```

### `run_id` [#src.rdetoolkit.report.run_report.RunReport.run_id]

```python
run_id: str
```

### `schema_version` [#src.rdetoolkit.report.run_report.RunReport.schema_version]

```python
schema_version: str = RUN_REPORT_SCHEMA_VERSION
```

### `started_at` [#src.rdetoolkit.report.run_report.RunReport.started_at]

```python
started_at: str
```

### `status` [#src.rdetoolkit.report.run_report.RunReport.status]

```python
status: str
```

### `warnings` [#src.rdetoolkit.report.run_report.RunReport.warnings]

```python
warnings: list[dict[str, Any]]
```

### `from_json` *classmethod* [#src.rdetoolkit.report.run_report.RunReport.from_json]

```python
def from_json(cls, json_str: str) -> RunReport
```

Deserialize a report from JSON.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `json_str` | `str` | JSON string produced by ``to_json()``. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `RunReport` | RunReport instance. |

### `to_dict` [#src.rdetoolkit.report.run_report.RunReport.to_dict]

```python
def to_dict(self) -> dict[str, Any]
```

Serialize the report to a plain dict.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | Dict with ``schema_version`` as the first key. |

### `to_json` [#src.rdetoolkit.report.run_report.RunReport.to_json]

```python
def to_json(self, *, indent: int | None = 2) -> str
```

Serialize the report to JSON.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `indent` | `int \| None` | JSON indentation level. Use ``None`` for compact JSON. | `2` |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | JSON string representation. |

### `to_legacy_statuses` [#src.rdetoolkit.report.run_report.RunReport.to_legacy_statuses]

```python
def to_legacy_statuses(self) -> str
```

Convert iteration results to the v1 workflow-status JSON shape.

This compatibility helper is a total function. For failed runs where
v1 exited before returning a value, the returned status list is the v2
definition of the previously unobservable representation.

**Returns:**

| Type | Description |
| --- | --- |
| `str` | JSON string containing v1-compatible workflow statuses. |

---

## `Event` *dataclass* [#src.rdetoolkit.report.events.Event]

```python
class Event(
    run_id: str,
    name: str,
    timestamp: float = time.time(),
    node_id: str | None = None,
    payload: dict[str, Any] = dict(),
    schema_version: str = '1',
)
```

Observable event emitted during a v2 run.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `run_id` | `str` | Run identifier shared by all events in a run. |
| `name` | `str` | Dot-separated event name. |
| `timestamp` | `float` | Unix timestamp in seconds. |
| `node_id` | `str \| None` | Optional node id for node-scoped events. |
| `payload` | `dict[str, Any]` | Event-specific JSON-serializable payload. |
| `schema_version` | `str` | Event schema version. |

### `kind` *property* [#src.rdetoolkit.report.events.Event.kind]

```python
kind: str
```

Legacy event kind name derived from the canonical dot name.

### `name` [#src.rdetoolkit.report.events.Event.name]

```python
name: str
```

### `node_id` [#src.rdetoolkit.report.events.Event.node_id]

```python
node_id: str | None = None
```

### `payload` [#src.rdetoolkit.report.events.Event.payload]

```python
payload: dict[str, Any] = field(default_factory=dict)
```

### `run_id` [#src.rdetoolkit.report.events.Event.run_id]

```python
run_id: str
```

### `schema_version` [#src.rdetoolkit.report.events.Event.schema_version]

```python
schema_version: str = '1'
```

### `timestamp` [#src.rdetoolkit.report.events.Event.timestamp]

```python
timestamp: float = field(default_factory=(time.time))
```

### `iteration_completed` *classmethod* [#src.rdetoolkit.report.events.Event.iteration_completed]

```python
def iteration_completed(cls, *, run_id: str, index: int) -> Event
```

Create an iteration.completed event.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier. | *required* |
| `index` | `int` | Zero-based iteration index. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``iteration.completed``. |

### `iteration_started` *classmethod* [#src.rdetoolkit.report.events.Event.iteration_started]

```python
def iteration_started(cls, *, run_id: str, index: int) -> Event
```

Create an iteration.started event.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier. | *required* |
| `index` | `int` | Zero-based iteration index. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``iteration.started``. |

### `node_argument_rejected` *classmethod* [#src.rdetoolkit.report.events.Event.node_argument_rejected]

```python
def node_argument_rejected(
    cls,
    *,
    run_id: str,
    node_id: str,
    iteration_index: int,
    parameter: str,
    expected_type: str,
    actual_type: str,
) -> Event
```

Create a node.argument_rejected event (#688, additive).

Strict type checking rejected an argument before the node body ran,
so there is no call and no ``call_id``: this event is not paired with
``node.started``. Only type names are carried, never the value.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier (required, non-empty). | *required* |
| `node_id` | `str` | Rejected node's identifier (required, non-empty). | *required* |
| `iteration_index` | `int` | Zero-based tile index. | *required* |
| `parameter` | `str` | Rejected parameter name. | *required* |
| `expected_type` | `str` | The parameter's annotation, as text. | *required* |
| `actual_type` | `str` | Type name of the rejected argument. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``node.argument_rejected``. |

### `node_completed` *classmethod* [#src.rdetoolkit.report.events.Event.node_completed]

```python
def node_completed(
    cls,
    *,
    run_id: str,
    node_id: str,
    call_id: str,
    duration_ms: float = 0.0,
) -> Event
```

Create a node.completed event.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier (required, non-empty). | *required* |
| `node_id` | `str` | Node identifier (required, non-empty). | *required* |
| `call_id` | `str` | Runtime call identifier (required, non-empty). | *required* |
| `duration_ms` | `float` | Execution duration in milliseconds. | `0.0` |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``node.completed``. |

### `node_failed` *classmethod* [#src.rdetoolkit.report.events.Event.node_failed]

```python
def node_failed(
    cls,
    *,
    run_id: str,
    node_id: str,
    call_id: str,
    error: Exception | None = None,
    error_type: str = '',
    error_msg: str = '',
) -> Event
```

Create a node.failed event.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier (required, non-empty). | *required* |
| `node_id` | `str` | Node identifier (required, non-empty). | *required* |
| `call_id` | `str` | Runtime call identifier (required, non-empty). | *required* |
| `error` | `Exception \| None` | Optional exception; overrides ``error_type``/``error_msg``. | `None` |
| `error_type` | `str` | Exception class name. | `''` |
| `error_msg` | `str` | Exception message. | `''` |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``node.failed``. |

### `node_invocation_finished` *classmethod* [#src.rdetoolkit.report.events.Event.node_invocation_finished]

```python
def node_invocation_finished(
    cls,
    *,
    run_id: str,
    node_id: str,
    invocation_id: str,
    iteration_index: int,
    outcome: str,
    call_id: str,
    duration_ms: float,
    error_type: str = '',
) -> Event
```

Create a node.invocation_finished event (#689, additive).

Closes the ``node.invocation_started`` with the same
``invocation_id`` and names the recorded call, so the in-flight pair
joins the replayed ``node.started`` / ``node.completed`` /
``node.failed`` events and the run report.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier (required, non-empty). | *required* |
| `node_id` | `str` | Invoked node's identifier (required, non-empty). | *required* |
| `invocation_id` | `str` | The started event's correlation id (required). | *required* |
| `iteration_index` | `int` | Zero-based tile index. | *required* |
| `outcome` | `str` | ``completed`` or ``failed``. | *required* |
| `call_id` | `str` | The recorded call's id (required, non-empty). | *required* |
| `duration_ms` | `float` | Body duration in milliseconds. | *required* |
| `error_type` | `str` | Exception class name of a failed call; omitted from the payload when empty. | `''` |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``node.invocation_finished``. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If a required field is empty or ``outcome`` is not ``completed`` / ``failed``. |

### `node_invocation_started` *classmethod* [#src.rdetoolkit.report.events.Event.node_invocation_started]

```python
def node_invocation_started(
    cls,
    *,
    run_id: str,
    node_id: str,
    invocation_id: str,
    iteration_index: int,
    parent_invocation_id: str | None = None,
) -> Event
```

Create a node.invocation_started event (#689, additive).

Emitted live, right before a node body runs, so an event log cut off
by a crash still names the node that was in flight. ``call_id`` does
not exist yet (it is allocated when the call is recorded, in
post-order), so the event is correlated by ``invocation_id``. An
unmatched start means "last observed in flight", not proof of where a
failure happened.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier (required, non-empty). | *required* |
| `node_id` | `str` | Invoked node's identifier (required, non-empty). | *required* |
| `invocation_id` | `str` | Run-unique correlation id (required, non-empty). | *required* |
| `iteration_index` | `int` | Zero-based tile index. | *required* |
| `parent_invocation_id` | `str \| None` | Enclosing node invocation of a nested call. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``node.invocation_started``. |

### `node_started` *classmethod* [#src.rdetoolkit.report.events.Event.node_started]

```python
def node_started(cls, *, run_id: str, node_id: str, call_id: str) -> Event
```

Create a node.started event.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier (required, non-empty). | *required* |
| `node_id` | `str` | Node identifier (required, non-empty). | *required* |
| `call_id` | `str` | Runtime call identifier (required, non-empty). | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``node.started``. |

### `prepare_completed` *classmethod* [#src.rdetoolkit.report.events.Event.prepare_completed]

```python
def prepare_completed(
    cls,
    *,
    run_id: str,
    prepare_id: str,
    duration_ms: float = 0.0,
) -> Event
```

Create a prepare.completed event.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier (required, non-empty). | *required* |
| `prepare_id` | `str` | Dotted ``module.qualname`` of the preparation callable. | *required* |
| `duration_ms` | `float` | Preparation duration in milliseconds. | `0.0` |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``prepare.completed``. |

### `prepare_failed` *classmethod* [#src.rdetoolkit.report.events.Event.prepare_failed]

```python
def prepare_failed(
    cls,
    *,
    run_id: str,
    prepare_id: str,
    error: BaseException,
) -> Event
```

Create a prepare.failed event.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier (required, non-empty). | *required* |
| `prepare_id` | `str` | Dotted ``module.qualname`` of the preparation callable. | *required* |
| `error` | `BaseException` | Exception raised by the preparation callable. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``prepare.failed``. |

### `prepare_started` *classmethod* [#src.rdetoolkit.report.events.Event.prepare_started]

```python
def prepare_started(cls, *, run_id: str, prepare_id: str) -> Event
```

Create a prepare.started event for ``@flow(prepare=...)``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier (required, non-empty). | *required* |
| `prepare_id` | `str` | Dotted ``module.qualname`` of the preparation callable. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``prepare.started``. |

### `run_completed` *classmethod* [#src.rdetoolkit.report.events.Event.run_completed]

```python
def run_completed(cls, *, run_id: str, status: str | None = None) -> Event
```

Create a run.completed event.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier. | *required* |
| `status` | `str \| None` | Optional final run status. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``run.completed``. |

### `run_started` *classmethod* [#src.rdetoolkit.report.events.Event.run_started]

```python
def run_started(cls, *, run_id: str) -> Event
```

Create a run.started event.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``run.started``. |

### `to_dict` [#src.rdetoolkit.report.events.Event.to_dict]

```python
def to_dict(self) -> dict[str, Any]
```

Serialize the event to a plain dict.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | Dict with ``schema_version`` as the first key. |

### `warning` *classmethod* [#src.rdetoolkit.report.events.Event.warning]

```python
def warning(cls, *, run_id: str, code: int, message: str) -> Event
```

Create a warning event.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier. | *required* |
| `code` | `int` | Warning code. | *required* |
| `message` | `str` | Warning message. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Event` | Event named ``warning``. |

---

## `EventSink` [#src.rdetoolkit.report.events.EventSink]

```python
class EventSink()
```

Protocol for sinks that receive v2 events.

### `close` [#src.rdetoolkit.report.events.EventSink.close]

```python
def close(self) -> None
```

Close the sink.

### `emit` [#src.rdetoolkit.report.events.EventSink.emit]

```python
def emit(self, event: Event) -> None
```

Emit an event.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `event` | `Event` | Event to emit. | *required* |

### `open` [#src.rdetoolkit.report.events.EventSink.open]

```python
def open(self, run_id: str) -> None
```

Open the sink for a run.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier. | *required* |

---

## `MemoryEventSink` [#src.rdetoolkit.report.events.MemoryEventSink]

```python
class MemoryEventSink()
```

In-memory event sink for tests and inspection.

### `closed` [#src.rdetoolkit.report.events.MemoryEventSink.closed]

```python
closed: bool = False
```

### `events` [#src.rdetoolkit.report.events.MemoryEventSink.events]

```python
events: list[Event] = []
```

### `run_id` [#src.rdetoolkit.report.events.MemoryEventSink.run_id]

```python
run_id: str | None = None
```

### `close` [#src.rdetoolkit.report.events.MemoryEventSink.close]

```python
def close(self) -> None
```

Close the sink.

### `emit` [#src.rdetoolkit.report.events.MemoryEventSink.emit]

```python
def emit(self, event: Event) -> None
```

Store an event in memory.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `event` | `Event` | Event to store. | *required* |

### `open` [#src.rdetoolkit.report.events.MemoryEventSink.open]

```python
def open(self, run_id: str) -> None
```

Open the sink for a run.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier. | *required* |

---

## `FileEventSink` [#src.rdetoolkit.report.events.FileEventSink]

```python
class FileEventSink(
    logs_dir: Path,
    *,
    max_bytes: int = DEFAULT_EVENTS_MAX_BYTES,
)
```

JSONL event sink writing ``events_{run_id}.jsonl`` under a logs directory.

The file is an append-only stream, so it is not replaced atomically like
the run report: every line is flushed as it is written and the file is
fsynced on close. An interrupted run therefore leaves a prefix of complete
JSON lines (Session K3 ruling #3).

The stream has a soft size cap (Session K3 ruling #2, Q6). The first
node-level event that would push the file past ``max_bytes`` is dropped
and replaced by a single ``warning`` event with code W1002 plus one stderr
line; every later ``node.*`` event of the run is dropped as well, while
``run.*``, ``iteration.*`` and ``warning`` events keep being written so the
run's outline stays complete. The cap is soft because those coarse events
are never refused.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `logs_dir` | `Path` | Directory that will contain per-run event logs. | *required* |
| `max_bytes` | `int` | Soft cap on the bytes written for node-level events. | `DEFAULT_EVENTS_MAX_BYTES` |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If ``max_bytes`` is not a positive integer. |

### `max_bytes` [#src.rdetoolkit.report.events.FileEventSink.max_bytes]

```python
max_bytes: int = max_bytes
```

### `path` *property* [#src.rdetoolkit.report.events.FileEventSink.path]

```python
path: Path | None
```

Return the events file of the current or last opened run.

### `truncated` *property* [#src.rdetoolkit.report.events.FileEventSink.truncated]

```python
truncated: bool
```

Return whether the current run hit the size cap.

### `close` [#src.rdetoolkit.report.events.FileEventSink.close]

```python
def close(self) -> None
```

Flush, fsync and close the event log if it is open.

The handle is closed and released even when flush or fsync fails, and
that failure is re-raised only afterwards: a leaked handle would keep
the sink "open" and turn the next close into a second fsync attempt on
a descriptor whose state is already unknown (Session K4-F2 ruling #1).
A second close is a no-op.

### `emit` [#src.rdetoolkit.report.events.FileEventSink.emit]

```python
def emit(self, event: Event) -> None
```

Append an event JSON line, honoring the node-level size cap.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `event` | `Event` | Event to write. | *required* |

### `open` [#src.rdetoolkit.report.events.FileEventSink.open]

```python
def open(self, run_id: str) -> None
```

Open the per-run event log and write the run metadata header.

If the header cannot be written the file is closed and the sink is
left unopened before the error is re-raised.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `run_id` | `str` | Run identifier. | *required* |
