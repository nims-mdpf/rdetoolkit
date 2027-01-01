---
title: rdetoolkit.types
slug: rdetoolkit/types
---

`rdetoolkit.types` collects the v2 schema types. It defines the five reserved types whose values the Runner injects when you use them as type annotations on flow arguments (`InputPaths`, `OutputContext`, `RdeConfig`, `InvoiceData`, `IterationInfo`), and the child models of the configuration model `RdeConfig`. The injection rules are in [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types), and the list of configuration keys is in [Configuration file specification](</rdetoolkit/en/reference/config>).

`RunContext`, `RunReport`, `Event`, `EventSink`, `NodeCallRecord`, and `TypeSummary` can also be imported from this module. `RunReport` and `Event` / `EventSink` are described in [rdetoolkit.report](</rdetoolkit/en/rdetoolkit/report>).

`OutputContext` is created by the Runner or by `OutputContext.from_resource_paths()`. You cannot call its constructor directly.

---

## `InputPaths` *dataclass* [#src.rdetoolkit.types.InputPaths]

```python
class InputPaths(
    inputdata: Path,
    invoice: Path,
    tasksupport: Path,
    raw: Path | None = None,
    rawfiles: tuple[Path, ...] = (),
    smarttable_rawfile: Path | None = None,
    invoice_org: Path | None = None,
)
```

Immutable input directory paths for v2 workflow processing.

Mirrors the v1 RdeInputDirPaths structure with a simplified interface.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `inputdata` | `Path` | Path to the input data directory. |
| `invoice` | `Path` | Path to the invoice directory. |
| `tasksupport` | `Path` | Path to the task support directory. |
| `raw` | `Path \| None` | Optional raw input directory for tile-oriented modes. |
| `rawfiles` | `tuple[Path, ...]` | The tile's user input files. In SmartTable mode these are only the files the row references (v1.7 #503): the generated row CSV is never part of this tuple. |
| `smarttable_rawfile` | `Path \| None` | The generated per-row SmartTable CSV of this tile, or ``None`` outside SmartTable mode and for the tile holding the original table (``save_table_file``). Mirrors v1.7 ``RdeOutputResourcePath.smarttable_rawfile``. |
| `invoice_org` | `Path \| None` | Run-level invoice source selected by the Runner. Backup modes use ``temp/invoice_org.json``; other modes use the input ``invoice/invoice.json``. Unbound test bundles may leave it unset. It is read-only input: tile invoices are seeded from it, and writing it during processing is not supported (#603). |

### `inputdata` [#src.rdetoolkit.types.InputPaths.inputdata]

```python
inputdata: Path
```

### `invoice` [#src.rdetoolkit.types.InputPaths.invoice]

```python
invoice: Path
```

### `invoice_org` [#src.rdetoolkit.types.InputPaths.invoice_org]

```python
invoice_org: Path | None = None
```

### `raw` [#src.rdetoolkit.types.InputPaths.raw]

```python
raw: Path | None = None
```

### `rawfiles` [#src.rdetoolkit.types.InputPaths.rawfiles]

```python
rawfiles: tuple[Path, ...] = ()
```

### `smarttable_rawfile` [#src.rdetoolkit.types.InputPaths.smarttable_rawfile]

```python
smarttable_rawfile: Path | None = None
```

### `tasksupport` [#src.rdetoolkit.types.InputPaths.tasksupport]

```python
tasksupport: Path
```

---

## `OutputContext` *dataclass* [#src.rdetoolkit.types.OutputContext]

```python
class OutputContext(
    *,
    struct: Path,
    meta: Path,
    main_image: Path,
    other_image: Path,
    thumbnail: Path,
    raw: Path,
    logs: Path,
    attachment: Path,
    nonshared_raw: Path,
    invoice: Path,
    _token: _FactoryToken,
)
```

Immutable output path context with method-based API for saving artifacts.

Provides both directory paths and convenience methods for writing
processed data to the correct output locations.

v1 ``RdeOutputResourcePath`` field coverage:
    ``raw`` -\> ``raw`` included.
    ``nonshared_raw`` -\> ``nonshared_raw`` included.
    ``rawfiles`` excluded because it is an input file reference concept
    handled by ``InputPaths`` or ``IterationInfo``.
    ``struct`` -\> ``struct`` included.
    ``main_image`` -\> ``main_image`` included.
    ``other_image`` -\> ``other_image`` included.
    ``meta`` -\> ``meta`` included.
    ``thumbnail`` -\> ``thumbnail`` included.
    ``logs`` -\> ``logs`` included.
    ``invoice`` -\> ``invoice`` included.
    ``invoice_schema_json`` and ``invoice_org`` are covered under the
    ``invoice`` directory.
    ``smarttable_rowfile`` excluded as a SmartTable runtime artifact for
    Phase D Runner or ``IterationInfo``.
    ``temp`` excluded because Design §4.2 omits it; use ``tempfile``.
    ``invoice_patch`` excluded as an advanced invoice patch feature outside
    ``OutputContext``.
    ``attachment`` -\> ``attachment`` included.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `struct` | `Path` | Path to the structured data directory. |
| `meta` | `Path` | Path to the metadata directory. |
| `main_image` | `Path` | Path to the main image directory. |
| `other_image` | `Path` | Path to the other image directory. |
| `thumbnail` | `Path` | Path to the thumbnail directory. |
| `attachment` | `Path` | Path to the attachment directory. |
| `nonshared_raw` | `Path` | Path to the non-shared raw data directory. |
| `raw` | `Path` | Path to the raw data directory. |
| `invoice` | `Path` | Path to the invoice directory. |
| `logs` | `Path` | Path to the logs directory. |

### `attachment` [#src.rdetoolkit.types.OutputContext.attachment]

```python
attachment: Path
```

### `invoice` [#src.rdetoolkit.types.OutputContext.invoice]

```python
invoice: Path
```

### `logs` [#src.rdetoolkit.types.OutputContext.logs]

```python
logs: Path
```

### `main_image` [#src.rdetoolkit.types.OutputContext.main_image]

```python
main_image: Path
```

### `meta` [#src.rdetoolkit.types.OutputContext.meta]

```python
meta: Path
```

### `nonshared_raw` [#src.rdetoolkit.types.OutputContext.nonshared_raw]

```python
nonshared_raw: Path
```

### `other_image` [#src.rdetoolkit.types.OutputContext.other_image]

```python
other_image: Path
```

### `raw` [#src.rdetoolkit.types.OutputContext.raw]

```python
raw: Path
```

### `struct` [#src.rdetoolkit.types.OutputContext.struct]

```python
struct: Path
```

### `thumbnail` [#src.rdetoolkit.types.OutputContext.thumbnail]

```python
thumbnail: Path
```

### `__post_init__` [#src.rdetoolkit.types.OutputContext.__post_init__]

```python
def __post_init__(self, _token: object | None) -> None
```

### `from_resource_paths` *classmethod* [#src.rdetoolkit.types.OutputContext.from_resource_paths]

```python
def from_resource_paths(cls, resource_paths: Any) -> OutputContext
```

Create an output context from v1 resource paths.

Directory creation is owned by the Runner. This factory only adapts the
path bundle into the canonical v2 output context.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `resource_paths` | `Any` | Object exposing v1 ``RdeOutputResourcePath`` fields. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `OutputContext` | Canonical v2 output context. |

### `path_for` [#src.rdetoolkit.types.OutputContext.path_for]

```python
def path_for(self, kind: OutputKind, filename: str) -> Path
```

Resolve the artifact path for ``filename`` under the ``kind`` directory.

Low-level escape hatch (Design v2.1 §4.2 R3). Domain saving (CSV, meta,
images, plots) is canonical in the builtin nodes (§5.1); this method
only resolves paths and has no side effects.

### `write_bytes` [#src.rdetoolkit.types.OutputContext.write_bytes]

```python
def write_bytes(self, kind: OutputKind, filename: str, content: bytes) -> Path
```

Write raw bytes under the ``kind`` directory (low-level escape hatch).

Builtin nodes use this internally; direct use is legal for formats the
builtin nodes do not cover (Design v2.1 §4.2 R3).

---

## `OutputKind` [#src.rdetoolkit.types.OutputKind]

```python
OutputKind = Literal['struct', 'meta', 'main_image', 'other_image', 'thumbnail', 'attachment', 'nonshared_raw', 'raw', 'invoice', 'logs']
```

---

## `Metadata` *dataclass* [#src.rdetoolkit.types.Metadata]

```python
class Metadata(
    custom: dict[str, Any] = dict(),
    basic: dict[str, Any] | None = None,
    units: dict[str, str] = dict(),
    variable: list[dict[str, dict[str, Any]]] = list(),
)
```

Mutable metadata container with custom and basic sections.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `custom` | `dict[str, Any]` | User-defined metadata key-value pairs. |
| `basic` | `dict[str, Any] \| None` | Optional basic/system metadata. |
| `units` | `dict[str, str]` | Optional unit for each constant custom field. |
| `variable` | `list[dict[str, dict[str, Any]]]` | Repeated rows of RDE cells, each shaped as ``{"value": value, "unit": optional_unit}``. |

### `basic` [#src.rdetoolkit.types.Metadata.basic]

```python
basic: dict[str, Any] | None = None
```

### `custom` [#src.rdetoolkit.types.Metadata.custom]

```python
custom: dict[str, Any] = field(default_factory=dict)
```

### `units` [#src.rdetoolkit.types.Metadata.units]

```python
units: dict[str, str] = field(default_factory=dict)
```

### `variable` [#src.rdetoolkit.types.Metadata.variable]

```python
variable: list[dict[str, dict[str, Any]]] = field(default_factory=list)
```

### `get` [#src.rdetoolkit.types.Metadata.get]

```python
def get(self, key: str, default: Any = None) -> Any
```

Get a custom metadata entry.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `key` | `str` | Metadata key. | *required* |
| `default` | `Any` | Value to return if key is not found. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Any` | The value for the key, or *default*. |

### `set` [#src.rdetoolkit.types.Metadata.set]

```python
def set(self, key: str, value: Any, *, unit: str | None = None) -> None
```

Set a custom metadata entry.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `key` | `str` | Metadata key. | *required* |
| `value` | `Any` | Metadata value. | *required* |
| `unit` | `str \| None` | Unit to retain with the value. Omission preserves an existing unit; remove it from ``units`` explicitly to clear it. | `None` |

---

## `InvoiceData` *dataclass* [#src.rdetoolkit.types.InvoiceData]

```python
class InvoiceData(
    raw: dict[str, Any] = dict(),
    mode: str = '',
    schema: dict[str, Any] | None = None,
)
```

Container for parsed invoice data injected by the Runner.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `raw` | `dict[str, Any]` | The raw invoice content dict. |
| `mode` | `str` | Processing mode (e.g. ``"invoice"``, ``"excelinvoice"``). |
| `schema` | `dict[str, Any] \| None` | Optional JSON schema for the invoice. |

### `mode` [#src.rdetoolkit.types.InvoiceData.mode]

```python
mode: str = ''
```

### `raw` [#src.rdetoolkit.types.InvoiceData.raw]

```python
raw: dict[str, Any] = field(default_factory=dict)
```

### `schema` [#src.rdetoolkit.types.InvoiceData.schema]

```python
schema: dict[str, Any] | None = None
```

### `get_custom_fields` [#src.rdetoolkit.types.InvoiceData.get_custom_fields]

```python
def get_custom_fields(self) -> dict[str, Any]
```

Extract the custom section from the raw invoice data.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | Custom fields, or an empty dict if the section is not an object. |

### `get_field` [#src.rdetoolkit.types.InvoiceData.get_field]

```python
def get_field(self, key: str, default: Any = None) -> Any
```

Get a top-level field from the raw invoice data.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `key` | `str` | Field name. | *required* |
| `default` | `Any` | Value to return if key is not found. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Any` | The value for the key, or *default*. |

---

## `IterationInfo` *dataclass* [#src.rdetoolkit.types.IterationInfo]

```python
class IterationInfo(index: int, total: int, mode: str)
```

Information about the current processing iteration.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `index` | `int` | Zero-based iteration index. |
| `total` | `int` | Total number of iterations. |
| `mode` | `str` | Processing mode name (e.g. 'invoice', 'excelinvoice'). |

### `index` [#src.rdetoolkit.types.IterationInfo.index]

```python
index: int
```

### `mode` [#src.rdetoolkit.types.IterationInfo.mode]

```python
mode: str
```

### `total` [#src.rdetoolkit.types.IterationInfo.total]

```python
total: int
```

---

## `RdeConfig` [#src.rdetoolkit.types.RdeConfig]

```python
class RdeConfig()
```

Strict v2 Runner configuration.

This model is separate from the v1 ``models.config.Config`` contract.
``registration`` and an explicit ``system.extended_mode`` are mutually
exclusive: neither silently overrides the other.

### `custom` [#src.rdetoolkit.types.RdeConfig.custom]

```python
custom: dict[str, Any] = Field(default_factory=dict)
```

### `execution` [#src.rdetoolkit.types.RdeConfig.execution]

```python
execution: V2ExecutionSettings = Field(default_factory=V2ExecutionSettings)
```

### `model_config` [#src.rdetoolkit.types.RdeConfig.model_config]

```python
model_config: ConfigDict = ConfigDict(extra='forbid')
```

### `multidata_tile` [#src.rdetoolkit.types.RdeConfig.multidata_tile]

```python
multidata_tile: V2MultiDataTileSettings = Field(default_factory=V2MultiDataTileSettings)
```

### `provenance` [#src.rdetoolkit.types.RdeConfig.provenance]

```python
provenance: V2RecordingSettings = Field(default_factory=V2RecordingSettings)
```

### `registration` [#src.rdetoolkit.types.RdeConfig.registration]

```python
registration: V2RegistrationSettings | None = None
```

### `smarttable` [#src.rdetoolkit.types.RdeConfig.smarttable]

```python
smarttable: V2SmartTableSettings = Field(default_factory=V2SmartTableSettings)
```

### `system` [#src.rdetoolkit.types.RdeConfig.system]

```python
system: V2SystemSettings = Field(default_factory=V2SystemSettings)
```

---

## `V2SystemSettings` [#src.rdetoolkit.types.V2SystemSettings]

```python
class V2SystemSettings()
```

Strict v2 system settings normalized by the Runner.

``extended_mode`` is always a ``str`` after validation. Omitting it means
"not set": the ``"invoice"`` default applies and the field stays out of
``model_fields_set``, which keeps it distinct from an explicit
``"invoice"`` in mode resolution, the config digest and ``repro``.
Mapping and YAML input may spell "not set" as ``None`` / ``null``
(Design §6.2). Typed Python code omits the argument instead; ``None`` is
not part of the typed constructor signature (#609).

### `extended_mode` [#src.rdetoolkit.types.V2SystemSettings.extended_mode]

```python
extended_mode: str = 'invoice'
```

### `feature_description` [#src.rdetoolkit.types.V2SystemSettings.feature_description]

```python
feature_description: bool = True
```

### `magic_variable` [#src.rdetoolkit.types.V2SystemSettings.magic_variable]

```python
magic_variable: bool = False
```

### `model_config` [#src.rdetoolkit.types.V2SystemSettings.model_config]

```python
model_config: ConfigDict = ConfigDict(extra='forbid')
```

### `save_invoice_to_structured` [#src.rdetoolkit.types.V2SystemSettings.save_invoice_to_structured]

```python
save_invoice_to_structured: bool = False
```

### `save_nonshared_raw` [#src.rdetoolkit.types.V2SystemSettings.save_nonshared_raw]

```python
save_nonshared_raw: bool = True
```

### `save_raw` [#src.rdetoolkit.types.V2SystemSettings.save_raw]

```python
save_raw: bool = False
```

### `save_thumbnail_image` [#src.rdetoolkit.types.V2SystemSettings.save_thumbnail_image]

```python
save_thumbnail_image: bool = False
```

---

## `V2ExecutionSettings` [#src.rdetoolkit.types.V2ExecutionSettings]

```python
class V2ExecutionSettings()
```

Strict v2 execution settings.

### `model_config` [#src.rdetoolkit.types.V2ExecutionSettings.model_config]

```python
model_config: ConfigDict = ConfigDict(extra='forbid')
```

### `on_iteration_error` [#src.rdetoolkit.types.V2ExecutionSettings.on_iteration_error]

```python
on_iteration_error: Literal['continue', 'fail_fast'] = 'continue'
```

### `type_check` [#src.rdetoolkit.types.V2ExecutionSettings.type_check]

```python
type_check: Literal['off', 'warn', 'strict'] = 'off'
```

---

## `V2RecordingSettings` [#src.rdetoolkit.types.V2RecordingSettings]

```python
class V2RecordingSettings()
```

Strict v2 call-log recording settings (Design v2.1 R2).

Only ``repr_head`` capture is configurable. Value-lineage settings do not
exist in v2.0 (ADR-022); ``extra="forbid"`` rejects them at load time.

### `model_config` [#src.rdetoolkit.types.V2RecordingSettings.model_config]

```python
model_config: ConfigDict = ConfigDict(extra='forbid')
```

### `repr_head` [#src.rdetoolkit.types.V2RecordingSettings.repr_head]

```python
repr_head: Literal['on', 'off'] = 'on'
```

### `repr_head_len` [#src.rdetoolkit.types.V2RecordingSettings.repr_head_len]

```python
repr_head_len: int = 80
```

---

## `V2SmartTableSettings` [#src.rdetoolkit.types.V2SmartTableSettings]

```python
class V2SmartTableSettings()
```

Strict v2 SmartTable artifact settings.

### `model_config` [#src.rdetoolkit.types.V2SmartTableSettings.model_config]

```python
model_config: ConfigDict = ConfigDict(extra='forbid')
```

### `save_table_file` [#src.rdetoolkit.types.V2SmartTableSettings.save_table_file]

```python
save_table_file: bool = False
```

---

## `V2MultiDataTileSettings` [#src.rdetoolkit.types.V2MultiDataTileSettings]

```python
class V2MultiDataTileSettings()
```

Strict v2 MultiDataTile settings (issue #597).

``order`` selects how tiles are numbered: ``name`` (default) sorts the
input files by name, as the v1 framework did; ``filesystem`` keeps the
order ``Path.glob("*")`` lists ``inputdata/`` in. The error policy is not
here: v1's ``multidata_tile.ignore_errors`` is ``execution.on_iteration_error``.

### `model_config` [#src.rdetoolkit.types.V2MultiDataTileSettings.model_config]

```python
model_config: ConfigDict = ConfigDict(extra='forbid')
```

### `order` [#src.rdetoolkit.types.V2MultiDataTileSettings.order]

```python
order: Literal['name', 'filesystem'] = 'name'
```

---

## `RunContext` [#src.rdetoolkit.types.RunContext]

```python
class RunContext(
    *,
    paths: InputPaths | None = None,
    out: OutputContext | None = None,
    config: RdeConfig | None = None,
    input_paths: InputPaths | None = None,
    output_context: OutputContext | None = None,
    invoice: InvoiceData | None = None,
    iteration: IterationInfo | None = None,
)
```

Runtime context providing Runner reserved types for DI resolution.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `paths` | `InputPaths \| None` | Input directory paths (if available). |
| `out` | `OutputContext \| None` | Output directory context (if available). |
| `config` | `RdeConfig \| None` | Strict v2 config (if available). |
| `invoice` | `InvoiceData \| None` | Parsed invoice data (if available). |
| `iteration` | `IterationInfo \| None` | Current iteration info (if available). |

### `__slots__` [#src.rdetoolkit.types.RunContext.__slots__]

```python
__slots__ = ('config', 'invoice', 'iteration', 'out', 'paths')
```

### `config` [#src.rdetoolkit.types.RunContext.config]

```python
config: RdeConfig | None = config
```

### `input_paths` *property* [#src.rdetoolkit.types.RunContext.input_paths]

```python
input_paths: InputPaths | None
```

Backward-compatible alias for the canonical ``paths`` slot.

### `invoice` [#src.rdetoolkit.types.RunContext.invoice]

```python
invoice: InvoiceData | None = invoice
```

### `iteration` [#src.rdetoolkit.types.RunContext.iteration]

```python
iteration: IterationInfo | None = iteration
```

### `out` [#src.rdetoolkit.types.RunContext.out]

```python
out: OutputContext | None = out if out is not None else output_context
```

### `output_context` *property* [#src.rdetoolkit.types.RunContext.output_context]

```python
output_context: OutputContext | None
```

Backward-compatible alias for the canonical ``out`` slot.

### `paths` [#src.rdetoolkit.types.RunContext.paths]

```python
paths: InputPaths | None = paths if paths is not None else input_paths
```

### `reserved_values` [#src.rdetoolkit.types.RunContext.reserved_values]

```python
def reserved_values(self) -> dict[str, Any]
```

Return a mapping of reserved param-name -\> value.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | Dict with reserved parameter names as keys and their instances as |
| `dict[str, Any]` | values. ``None``-valued entries are excluded. |

---

## `NodeCallRecord` *dataclass* [#src.rdetoolkit.types.NodeCallRecord]

```python
class NodeCallRecord(
    call_id: str,
    node_id: str,
    parent_flow: str | None,
    seq: int,
    iteration_index: int,
    started_at: str,
    duration_ms: float,
    status: Literal['completed', 'failed'],
    inputs: dict[str, TypeSummary],
    outputs: tuple[TypeSummary, ...],
    error: dict[str, Any] | None,
)
```

One observed ``@node`` call in an active run.

### `call_id` [#src.rdetoolkit.types.NodeCallRecord.call_id]

```python
call_id: str
```

### `duration_ms` [#src.rdetoolkit.types.NodeCallRecord.duration_ms]

```python
duration_ms: float
```

### `error` [#src.rdetoolkit.types.NodeCallRecord.error]

```python
error: dict[str, Any] | None
```

### `inputs` [#src.rdetoolkit.types.NodeCallRecord.inputs]

```python
inputs: dict[str, TypeSummary]
```

### `iteration_index` [#src.rdetoolkit.types.NodeCallRecord.iteration_index]

```python
iteration_index: int
```

### `node_id` [#src.rdetoolkit.types.NodeCallRecord.node_id]

```python
node_id: str
```

### `outputs` [#src.rdetoolkit.types.NodeCallRecord.outputs]

```python
outputs: tuple[TypeSummary, ...]
```

### `parent_flow` [#src.rdetoolkit.types.NodeCallRecord.parent_flow]

```python
parent_flow: str | None
```

### `seq` [#src.rdetoolkit.types.NodeCallRecord.seq]

```python
seq: int
```

### `started_at` [#src.rdetoolkit.types.NodeCallRecord.started_at]

```python
started_at: str
```

### `status` [#src.rdetoolkit.types.NodeCallRecord.status]

```python
status: Literal['completed', 'failed']
```

---

## `TypeSummary` *dataclass* [#src.rdetoolkit.types.TypeSummary]

```python
class TypeSummary(type_name: str, repr_head: str | None)
```

Serializable summary of a runtime value's type and optional repr.

### `repr_head` [#src.rdetoolkit.types.TypeSummary.repr_head]

```python
repr_head: str | None
```

### `type_name` [#src.rdetoolkit.types.TypeSummary.type_name]

```python
type_name: str
```
