---
title: rdetoolkit.runner
slug: rdetoolkit/runner
search:
  boost: 0.5
---

`rdetoolkit.runner` provides a function that loads the configuration with the same rules as the Runner, and functions that determine the data registration mode. When you pass the `RdeConfig` returned by `load_run_config()` to `run(flow=..., config=...)`, that value is used as the whole configuration.

`resolve_mode_decision()` returns a `ModeDecision` that also records why the mode was chosen. A `ModeDecision` holds the mode set in the configuration (`configured_mode`), the chosen mode (`chosen_mode`), the evidence for the decision (`evidence`), the reason codes (`reason_codes`), and the selection policy (`selection`). The mode decision that `rdetoolkit run REF --validate-only --explain` shows is also built from this value. `resolve_mode()` returns only the chosen mode.

The `Runner` class can also be imported from `rdetoolkit.runner`, but run a structuring process through `rdetoolkit.workflows.run()`. `run()` resolves the data root, then creates and runs a `Runner`.

---

## `load_run_config` [#src.rdetoolkit.runner.load_run_config]

```python
def load_run_config(
    root: Path | str | None = None,
    *,
    overrides: Mapping[str, Any] | None = None,
) -> RdeConfig
```

Load configuration using the Runner's discovery and override rules.

Uses the shared data-root resolver and config loader (Design §6.3).
Project-root ``rdeconfig.yaml`` and ``pyproject.toml`` take priority over
legacy files in the resolved data root's ``tasksupport`` directory.
Overrides are merged recursively over the discovered settings; their
non-null mode values count as explicit for W1001 (Design §6.2).
Pass the returned object to ``workflows.run(flow=..., config=...)`` to
use these effective settings as the whole configuration.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `root` | `Path \| str \| None` | Project or data directory. Defaults to the current directory. | `None` |
| `overrides` | `Mapping[str, Any] \| None` | Optional mapping merged over the discovered configuration. A null ``system.extended_mode`` clears an explicitly set mode. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `RdeConfig` | Effective configuration without creating any run directories. |

**Raises:**

| Type | Description |
| --- | --- |
| `RdeConfigError` | If a discovered file or override is invalid (E1002). |

---

## `load_config` [#src.rdetoolkit.runner.load_config]

```python
def load_config(
    root: Path,
    overrides: Mapping[str, Any] | None = None,
    *,
    data_root: Path | None = None,
) -> RdeConfig
```

Load strict v2 Runner configuration.

The discovery chain is ``<root>/rdeconfig.yaml``, then ``<root>/pyproject.toml``
``[tool.rdetoolkit]``, then — when ``data_root`` is known — the v1 layout a
real structured program ships,
``<data_root>/tasksupport/{rdeconfig.yaml, rdeconfig.yml, pyproject.toml}``
(Session I-REVIEW-A ruling #4), and finally ``RdeConfig()`` defaults.
Explicit overrides win over file values.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `root` | `Path` | Directory containing optional config files. | *required* |
| `overrides` | `Mapping[str, Any] \| None` | Values merged over the loaded config. | `None` |
| `data_root` | `Path \| None` | The run's resolved data root, enabling tasksupport discovery. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `RdeConfig` | Effective v2 configuration. |

**Raises:**

| Type | Description |
| --- | --- |
| `RdeConfigError` | If a file or override contains unknown or invalid keys for ``RdeConfig`` or its child models. |

---

## `resolve_mode` [#src.rdetoolkit.runner.resolve_mode]

```python
def resolve_mode(
    config: RdeConfig,
    inputdata_path: Path,
    unpacked_dir_path: Path,
    event_sink: EventSink,
    run_id: str,
    *,
    contract: Literal['v1', 'v2'] = 'v2',
) -> ModeKind
```

Resolve the strict v2 mode or the callback compatibility mode.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `config` | `RdeConfig` | Effective run configuration. | *required* |
| `inputdata_path` | `Path` | Input snapshot directory. | *required* |
| `unpacked_dir_path` | `Path` | Compatibility argument; selection never unpacks inputs. | *required* |
| `event_sink` | `EventSink` | Run warning sink. | *required* |
| `run_id` | `str` | Active run identifier. | *required* |
| `contract` | `Literal['v1', 'v2']` | Strict v2 by default; callbacks select the v1 contract. | `'v2'` |

**Returns:**

| Type | Description |
| --- | --- |
| `ModeKind` | Effective canonical mode. |

---

## `resolve_mode_decision` [#src.rdetoolkit.runner.resolve_mode_decision]

```python
def resolve_mode_decision(
    config: RdeConfig,
    inputdata_path: Path,
    event_sink: EventSink,
    run_id: str,
    *,
    contract: Literal['v1', 'v2'] = 'v2',
) -> ModeDecision
```

Resolve one decision and publish compatibility warnings.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `config` | `RdeConfig` | Effective run configuration. | *required* |
| `inputdata_path` | `Path` | Input snapshot directory. | *required* |
| `event_sink` | `EventSink` | Run warning sink. | *required* |
| `run_id` | `str` | Active run identifier. | *required* |
| `contract` | `Literal['v1', 'v2']` | Selection policy determined by the execution target. | `'v2'` |

**Returns:**

| Type | Description |
| --- | --- |
| `ModeDecision` | Immutable mode decision shared with Runner diagnostics. |

---

## `ModeDecision` *dataclass* [#src.rdetoolkit.runner.ModeDecision]

```python
class ModeDecision(
    configured_mode: ModeKind | None,
    chosen_mode: ModeKind,
    candidates: tuple[ModeKind, ...],
    evidence: tuple[ModeEvidence, ...],
    reason_codes: tuple[str, ...],
    selection: ModeSelection,
    ambiguous: bool = False,
    warning_codes: tuple[int, ...] = (),
    schema_version: str = '2',
)
```

Immutable explanation of configured intent and observed input evidence.

Schema version 2 added ``selection``; every version-1 key is unchanged.

### `ambiguous` [#src.rdetoolkit.runner.ModeDecision.ambiguous]

```python
ambiguous: bool = False
```

### `candidates` [#src.rdetoolkit.runner.ModeDecision.candidates]

```python
candidates: tuple[ModeKind, ...]
```

### `chosen_mode` [#src.rdetoolkit.runner.ModeDecision.chosen_mode]

```python
chosen_mode: ModeKind
```

### `configured_mode` [#src.rdetoolkit.runner.ModeDecision.configured_mode]

```python
configured_mode: ModeKind | None
```

### `evidence` [#src.rdetoolkit.runner.ModeDecision.evidence]

```python
evidence: tuple[ModeEvidence, ...]
```

### `reason_codes` [#src.rdetoolkit.runner.ModeDecision.reason_codes]

```python
reason_codes: tuple[str, ...]
```

### `schema_version` [#src.rdetoolkit.runner.ModeDecision.schema_version]

```python
schema_version: str = '2'
```

### `selection` [#src.rdetoolkit.runner.ModeDecision.selection]

```python
selection: ModeSelection
```

### `warning_codes` [#src.rdetoolkit.runner.ModeDecision.warning_codes]

```python
warning_codes: tuple[int, ...] = ()
```

### `to_dict` [#src.rdetoolkit.runner.ModeDecision.to_dict]

```python
def to_dict(self) -> dict[str, Any]
```

Return a deterministic JSON-compatible representation.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | Versioned decision containing names and reason identifiers only. |

---

## `ModeKind` [#src.rdetoolkit.runner.ModeKind]

```python
class ModeKind()
```

Canonical registration modes accepted by the v2 configuration boundary.

### `excelinvoice` [#src.rdetoolkit.runner.ModeKind.excelinvoice]

```python
excelinvoice = 'excelinvoice'
```

### `invoice` [#src.rdetoolkit.runner.ModeKind.invoice]

```python
invoice = 'invoice'
```

### `multidatatile` [#src.rdetoolkit.runner.ModeKind.multidatatile]

```python
multidatatile = 'multidatatile'
```

### `rdeformat` [#src.rdetoolkit.runner.ModeKind.rdeformat]

```python
rdeformat = 'rdeformat'
```

### `smarttable` [#src.rdetoolkit.runner.ModeKind.smarttable]

```python
smarttable = 'smarttable'
```

---

## `Runner` [#src.rdetoolkit.runner.Runner]

```python
class Runner(
    *,
    root: Path | None = None,
    inputdata_path: Path | None = None,
    unpacked_dir_path: Path | None = None,
    event_sink: EventSink | None = None,
    run_id_factory: Callable[[], str] | None = None,
    planner: RunPlanner | None = None,
    executor: TileExecutor | None = None,
    finalizer: RunFinalizer | None = None,
    invoice_service: InvoiceService | None = None,
)
```

Own lifecycle order, cancellation, events, and run-level failure state.

### `data_root` *property* [#src.rdetoolkit.runner.Runner.data_root]

```python
data_root: Path
```

Return the directory that owns this run's RDE inputs and outputs.

The four-tier ``resolve_data_root`` rule is evaluated once per run and
cached, because an alias-flat root gains a ``data`` child as soon as
tile 0 is created: re-resolving later would silently move the run.

### `event_sink` [#src.rdetoolkit.runner.Runner.event_sink]

```python
event_sink: EventSink = event_sink or _RunScopedFileEventSink(lambda: self.data_root / 'logs')
```

### `inputdata_path` [#src.rdetoolkit.runner.Runner.inputdata_path]

```python
inputdata_path: Path = inputdata_path or self.root / 'inputdata'
```

### `mode_decision` [#src.rdetoolkit.runner.Runner.mode_decision]

```python
mode_decision: ModeDecision | None = None
```

### `root` [#src.rdetoolkit.runner.Runner.root]

```python
root: Path = root or Path.cwd()
```

### `run_id` [#src.rdetoolkit.runner.Runner.run_id]

```python
run_id: str = ''
```

### `unpacked_dir_path` [#src.rdetoolkit.runner.Runner.unpacked_dir_path]

```python
unpacked_dir_path: Path = unpacked_dir_path or self.root / 'unpacked'
```

### `finalize` [#src.rdetoolkit.runner.Runner.finalize]

```python
def finalize(self, report: RunReport, config: RdeConfig) -> None
```

Finalize the report and job failure contract (Design §6.1 step 6, §6.3).

Persists the RunReport JSON and, for failed runs, writes ``data/job.failed``
through the v1 contract. This is the production path; tests may still
replace this step through the injectable-step seam.

A **validate-only** run is exempt from the ``job.failed`` half: the RDE
platform reads that file as the job-failure marker, and a pre-flight
check that merely reports "this input would not validate" must not claim
the job failed (Session J2 ruling #4 as amended). It still writes the run
report, which is a log. The skip lives here rather than behind a
``RunFinalizer`` flag so that neither injectable seam changes shape --
``Runner.finalize(report, config)`` is overridden by several test
doubles, and ``finalizer=`` is injected by others.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `report` | `RunReport` | Report produced by iteration. | *required* |
| `config` | `RdeConfig` | Effective configuration. | *required* |

### `iterate` [#src.rdetoolkit.runner.Runner.iterate]

```python
def iterate(
    self,
    target: ExecutionTarget | Callable[..., Any],
    mode: ModeKind,
    config: RdeConfig,
) -> RunReport
```

Execute the target once per tile and return a minimal run report.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `target` | `ExecutionTarget \| Callable[..., Any]` | Normalized execution target, or a bare flow callable. | *required* |
| `mode` | `ModeKind` | Effective mode. | *required* |
| `config` | `RdeConfig` | Effective configuration. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `RunReport` | Minimal successful run report. |

### `load_config` [#src.rdetoolkit.runner.Runner.load_config]

```python
def load_config(self, source: object | None = None) -> RdeConfig
```

Load the effective v2 Runner config.

A config object (``RdeConfig`` or a v1 ``Config``) is the whole
effective config: no file is discovered or merged in, and only the
fields the object set count as explicitly configured. A mapping is a
set of overrides merged over the discovered files.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source` | `object \| None` | Explicit v2 config source or mapping overrides. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `RdeConfig` | Effective configuration. |

### `post_validate` [#src.rdetoolkit.runner.Runner.post_validate]

```python
def post_validate(self, config: RdeConfig, report: RunReport) -> None
```

Validate final artifacts for completed iterations only.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `config` | `RdeConfig` | Effective configuration. | *required* |
| `report` | `RunReport` | Report produced by iteration. | *required* |

### `pre_validate` [#src.rdetoolkit.runner.Runner.pre_validate]

```python
def pre_validate(self, config: RdeConfig) -> None
```

Validate source structure and invoice schema before flow execution.

The source files must exist (4003) and the schema itself must be valid
(4001). The source invoice's content is validated too, except where
rows or a v1 callback may still complete it (``_validate_inputs``);
those runs are checked on their final invoices by ``post_validate``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `config` | `RdeConfig` | Effective configuration. | *required* |

### `prepare_inputs` [#src.rdetoolkit.runner.Runner.prepare_inputs]

```python
def prepare_inputs(self, target: ExecutionTarget, config: RdeConfig) -> None
```

Run the flow's declared input preparation, recorded as run events.

A template that rewrites ``inputdata/`` (splitting a concatenated
instrument file, building a SmartTable CSV and its zip) could only do
so in ``main.py`` before ``workflows.run``, so ``rdetoolkit run REF``
silently ran the unprepared inputs (#573). The Runner now calls
``@flow(prepare=...)`` itself, between config load and mode resolution,
for every v2 entry. The v1 callback entry declares no preparation.

A failure is published exactly like a failure of the flow body: the
flow's ``error_code``/``error_message`` declaration maps it, a v1
``StructuredError`` and the 3004 interruption keep their own codes,
and process-control exceptions are not caught. Without a declaration
a catalogued ``RdeError`` keeps its code and any other exception is an
execution failure (3001) naming the preparation -- not the lifecycle
catch-all's 1002 ``ConfigLoadFailed``.

``--validate-only`` runs it too, so the pre-flight resolves the same
mode as the real run; it may therefore modify ``inputdata``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `target` | `ExecutionTarget` | Normalized execution target. | *required* |
| `config` | `RdeConfig` | Effective configuration. The preparation receives a deep copy, so it cannot change the run's configuration. | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | The flow's declared error, or the preparation's own ``StructuredError``. |
| `RdeExecutionError` | 3001 when the preparation raised an ordinary exception and the flow declares no error options. |

### `resolve_mode` [#src.rdetoolkit.runner.Runner.resolve_mode]

```python
def resolve_mode(self, config: RdeConfig) -> ModeKind
```

Resolve the effective mode for this run.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `config` | `RdeConfig` | Effective configuration. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `ModeKind` | Effective internal mode. |

### `run` [#src.rdetoolkit.runner.Runner.run]

```python
def run(
    self,
    request: RunRequest | Callable[..., Any],
    **overrides: Any = {},
) -> RunReport
```

Execute the six Runner lifecycle steps in Design §6.1 order.

Runner may know only ``RunRequest``, ``ExecutionPlan``, ``TilePlan``,
``RunReport``, ``RdeConfig``, ``ModeKind``, ``EventSink``, and invoker
collaborators. Mode-specific parsing and invoice construction belong
behind the planner/executor boundary (merge-v1 Design §6/§7).

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `request` | `RunRequest \| Callable[..., Any]` | Normalized request or deprecated direct flow callable. | *required* |
| `**overrides` | `Any` | Config values merged over file configuration. | `{}` |

**Returns:**

| Type | Description |
| --- | --- |
| `RunReport` | Run report produced by ``iterate`` and finalized by this Runner. |
