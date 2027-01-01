---
title: rdetoolkit.testing
slug: rdetoolkit/testing
search:
  boost: 0.5
---

`rdetoolkit.testing` is the API for testing flows and nodes with pytest. With the same tools, you can write anything from a unit test that checks one node to an integration test that runs the whole project with the real Runner. For the steps, see [Test your flow and nodes](/rdetoolkit/en/tutorials/testing) and [Testing structuring processes](/rdetoolkit/en/usage/testing).

## Test types and the API to use

| Test type | API to use | Goes through the Runner |
| --- | --- | --- |
| Unit | Call the node or flow directly. Fixtures `rde_paths`, `rde_out`, `rde_config`, `rde_invoice`; builders `make_input_paths`, `make_output_context`, `make_invoice` | No |
| Run in a temporary directory | `run_flow`, `assert_output_tree` | Yes |
| Integration | Fixture `rde_runner` (`RdeTestRunner`). The result is an `RdeTestResult` | Yes (on a copy of the project) |
| Declarative | Marker `rde_case(...)` and fixture `rde_run` | Yes (on a copy of the project) |

`RdeTestRunner` copies the project into a temporary directory and runs it with the real Runner. If the run fails, it does not raise an exception; it returns an `RdeTestResult`. `RdeTestResult` has assertions on outputs, such as `assert_success()`, `assert_status()`, `assert_artifact()`, `assert_json_subset()`, `assert_csv_rows()`, `assert_metadata_valid()`, `assert_snapshot()`, and `assert_checks()`. You can also call the same assertions as functions in `rdetoolkit.testing.assertions` (pass the result as the first argument).

`rde_check(id=...)` is a decorator that gives a stable rule ID to a check function that you reuse. The approved files (golden files) that `assert_snapshot()` compares against are updated only when you pass `--rde-update-snapshots` to pytest. When the environment variable `CI` has a true value, the update is refused.

## Fixtures

`rdetoolkit.testing.plugin` is registered as a `pytest11` entry point. In an environment where pytest is installed, you can use the following six fixtures without importing them. pytest is not installed with rdetoolkit, so install it with `pip install "rdetoolkit[testing]"`.

| Fixture | Returns |
| --- | --- |
| `rde_paths` | `InputPaths` created in a temporary directory |
| `rde_out` | `OutputContext` created in a temporary directory |
| `rde_config` | `RdeConfig` with default values |
| `rde_invoice` | A minimal `InvoiceData` |
| `rde_runner` | `RdeTestRunner` |
| `rde_run` | `RdeTestResult` from a run with the contents of the nearest `rde_case` marker |

Importing `rdetoolkit.testing` does not import pytest. `RdeTestRunner` and similar names are loaded the first time you reference them.

---

## `make_input_paths` [#src.rdetoolkit.testing.make_input_paths]

```python
def make_input_paths(
    tmp_path: Path,
    files: Iterable[str] = (),
    *,
    invoice_org: Path | None = None,
) -> InputPaths
```

Create a minimal on-disk input tree for tests.

``invoice_org`` defaults to ``invoice/invoice.json``, the run-level
invoice source the Runner selects outside the backup modes.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tmp_path` | `Path` | Root directory for the test input tree. | *required* |
| `files` | `Iterable[str]` | Relative file names under ``inputdata``. The returned ``rawfiles`` preserves their order and duplicates. | `()` |
| `invoice_org` | `Path \| None` | Optional run-level invoice source; its file is not created. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `InputPaths` | Input paths whose ``rawfiles`` names the requested files. |

**Raises:**

| Type | Description |
| --- | --- |
| `RdeConfigError` | With code 1003 if a name is absolute, names a directory, escapes ``inputdata``, or conflicts with a required parent directory. ``inputdata`` itself must not be a symlink. All names and file/directory roles are checked before creating directories or files. |

---

## `make_output_context` [#src.rdetoolkit.testing.make_output_context]

```python
def make_output_context(tmp_path: Path) -> OutputContext
```

Create a test output context with all canonical directories present.

---

## `make_invoice` [#src.rdetoolkit.testing.make_invoice]

```python
def make_invoice(overrides: Mapping[str, Any] | None = None) -> InvoiceData
```

Create minimal invoice data for tests.

---

## `run_flow` [#src.rdetoolkit.testing.run_flow]

```python
def run_flow(
    flow_fn_or_template: Callable[..., Any],
    fixture_dir: Path | None = None,
    *,
    data_root: Path | None = None,
) -> RunReport
```

Run a flow through the real Runner, on fixture inputs or a full data root.

With ``fixture_dir``, its files are copied into ``inputdata/`` of a
temporary RDE tree with a synthetic invoice and an empty invoice schema;
the tree is deleted afterwards. With ``data_root``, an existing RDE tree
(``inputdata/``, ``invoice/``, ``tasksupport/`` with its real invoice,
schema and metadata definition, or a project directory holding such a
``data/`` child) is run in place, exactly as ``workflows.run(flow=...)``
run from that directory, and every output, including ``job.failed``, is
kept for inspection. The caller's working directory is restored.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `flow_fn_or_template` | `Callable[..., Any]` | Flow callable or processing template to run. | *required* |
| `fixture_dir` | `Path \| None` | Directory whose files become the synthetic tree's inputs. | `None` |
| `data_root` | `Path \| None` | Existing data root or project directory to run in place. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `RunReport` | Run report produced by the Runner. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If neither or both of ``fixture_dir`` and ``data_root`` are given. |
| `FileNotFoundError` | If ``data_root`` does not exist. |
| `NotADirectoryError` | If ``data_root`` is not a directory. |

---

## `assert_output_tree` [#src.rdetoolkit.testing.assert_output_tree]

```python
def assert_output_tree(out: OutputContext, golden_dir: Path) -> None
```

Assert that an output context's directory tree matches ``golden_dir``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `out` | `OutputContext` | Output context to compare. | *required* |
| `golden_dir` | `Path` | Root directory containing the expected tree. | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `AssertionError` | If the relative directory sets differ. |

---

## `RdeTestRunner` [#src.rdetoolkit.testing.runner.RdeTestRunner]

```python
class RdeTestRunner(base_dir: Path)
```

Run a flow on a staged copy of an RDE project through the real Runner.

Every ``run`` copies the project into a new directory below ``base_dir``
(pytest's per-test ``tmp_path`` for the ``rde_runner`` fixture), so the
source fixture is never written and sequential runs never share a root.
The staged copies are kept for inspection after the run.

### `base_dir` [#src.rdetoolkit.testing.runner.RdeTestRunner.base_dir]

```python
base_dir: Path = Path(base_dir)
```

### `results` *property* [#src.rdetoolkit.testing.runner.RdeTestRunner.results]

```python
results: tuple[RdeTestResult, ...]
```

Return the results of every completed ``run``, in order.

### `run` [#src.rdetoolkit.testing.runner.RdeTestRunner.run]

```python
def run(
    self,
    *,
    flow: Callable[..., Any] | type[ProcessingTemplate],
    project: str | os.PathLike[str],
    config: RdeConfig | Mapping[str, Any] | None = None,
) -> RdeTestResult
```

Stage ``project`` and run ``flow`` on the copy, as ``workflows.run(flow=...)`` does.

The data root is resolved from the staged copy with the production
rule (``<project>/data`` or an alias-flat project), the working
directory is the staged project during the run, and the caller's
working directory is restored afterwards, even when the run raises.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `flow` | `Callable[..., Any] \| type[ProcessingTemplate]` | Flow callable or concrete ``ProcessingTemplate`` subclass. | *required* |
| `project` | `str \| os.PathLike[str]` | Project directory (``<project>/data``) or an alias-flat data root. A relative path is resolved against the cwd. | *required* |
| `config` | `RdeConfig \| Mapping[str, Any] \| None` | Optional ``RdeConfig`` or override mapping, passed to the Runner exactly like ``workflows.run(flow=..., config=...)``. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `RdeTestResult` | The inspectable result; a failed run is returned, not raised. |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If ``flow`` is ``None`` (the v1 callback entry is not a flow), or the Runner rejects ``flow``. |
| `FileNotFoundError` | If ``project`` does not exist. |
| `NotADirectoryError` | If ``project`` is not a directory. |

---

## `RdeTestResult` *dataclass* [#src.rdetoolkit.testing.runner.RdeTestResult]

```python
class RdeTestResult(
    report: RunReport,
    project_root: Path,
    data_root: Path,
    report_path: Path | None,
    events_path: Path | None,
    diagnostics_path: Path | None,
    job_failed_path: Path | None,
)
```

Inspectable outcome of one isolated test run.

A failed run is returned, not raised: call ``assert_success`` (or inspect
``report``) to turn it into a test failure.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `report` | `RunReport` | The RunReport the real Runner produced. |
| `project_root` | `Path` | The staged copy of the project the run executed in. |
| `data_root` | `Path` | The staged data root, resolved by the production rule. |
| `report_path` | `Path \| None` | ``logs/run_report_<run_id>.json``, if it was written. |
| `events_path` | `Path \| None` | ``logs/events_<run_id>.jsonl``, if it was written. |
| `diagnostics_path` | `Path \| None` | ``logs/diagnostics_<run_id>.json``, if it was written. |
| `job_failed_path` | `Path \| None` | ``job.failed``, if the run wrote the failure marker. |

### `data_root` [#src.rdetoolkit.testing.runner.RdeTestResult.data_root]

```python
data_root: Path
```

### `diagnostics_path` [#src.rdetoolkit.testing.runner.RdeTestResult.diagnostics_path]

```python
diagnostics_path: Path | None
```

### `events_path` [#src.rdetoolkit.testing.runner.RdeTestResult.events_path]

```python
events_path: Path | None
```

### `iterations` *property* [#src.rdetoolkit.testing.runner.RdeTestResult.iterations]

```python
iterations: tuple[RdeIterationSummary, ...]
```

Return one summary per recorded iteration, in report order.

### `job_failed_path` [#src.rdetoolkit.testing.runner.RdeTestResult.job_failed_path]

```python
job_failed_path: Path | None
```

### `project_root` [#src.rdetoolkit.testing.runner.RdeTestResult.project_root]

```python
project_root: Path
```

### `report` [#src.rdetoolkit.testing.runner.RdeTestResult.report]

```python
report: RunReport
```

### `report_path` [#src.rdetoolkit.testing.runner.RdeTestResult.report_path]

```python
report_path: Path | None
```

### `status` *property* [#src.rdetoolkit.testing.runner.RdeTestResult.status]

```python
status: str
```

Return the run status: ``"success"``, ``"partial"`` or ``"failed"``.

### `artifact_path` [#src.rdetoolkit.testing.runner.RdeTestResult.artifact_path]

```python
def artifact_path(self, name: str | os.PathLike[str]) -> Path
```

Resolve an artifact name relative to the isolated data root.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str \| os.PathLike[str]` | Relative artifact path such as ``"structured/result.csv"``. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | The artifact's path below ``data_root`` (it may not exist). |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If ``name`` is not a string or path. |
| `ValueError` | If ``name`` is empty, absolute, or leaves the data root. |

### `assert_artifact` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_artifact]

```python
def assert_artifact(
    self,
    name: str | os.PathLike[str],
    *,
    exists: bool = True,
) -> None
```

Assert presence or absence; see :func:`rdetoolkit.testing.assertions.assert_artifact`.

### `assert_checks` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_checks]

```python
def assert_checks(self, *checks: Callable[[RdeTestResult], object] = ()) -> None
```

Run reusable output checks explicitly; see :func:`rdetoolkit.testing.checks.run_checks`.

**Raises:**

| Type | Description |
| --- | --- |
| `AssertionError` | Naming every failing check with its rule ID, the artifacts it read and the assertion. |

### `assert_csv_columns` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_csv_columns]

```python
def assert_csv_columns(
    self,
    name: str | os.PathLike[str],
    columns: Iterable[str],
    *,
    exact: bool = False,
) -> None
```

Assert a CSV header; see :func:`rdetoolkit.testing.assertions.assert_csv_columns`.

### `assert_csv_rows` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_csv_rows]

```python
def assert_csv_rows(
    self,
    name: str | os.PathLike[str],
    expected: Sequence[Mapping[str, str]],
) -> None
```

Assert every CSV cell; see :func:`rdetoolkit.testing.assertions.assert_csv_rows`.

### `assert_error_code` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_error_code]

```python
def assert_error_code(self, code: int) -> None
```

Assert a recorded catalog code; see :func:`rdetoolkit.testing.assertions.assert_error_code`.

### `assert_invoice_valid` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_invoice_valid]

```python
def assert_invoice_valid(
    self,
    name: str | os.PathLike[str] = 'invoice/invoice.json',
    *,
    schema: str | os.PathLike[str] = 'tasksupport/invoice.schema.json',
) -> None
```

Assert invoice validity; see :func:`rdetoolkit.testing.assertions.assert_invoice_valid`.

### `assert_json_equal` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_json_equal]

```python
def assert_json_equal(self, name: str | os.PathLike[str], expected: Any) -> None
```

Assert exact JSON content; see :func:`rdetoolkit.testing.assertions.assert_json_equal`.

### `assert_json_subset` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_json_subset]

```python
def assert_json_subset(
    self,
    name: str | os.PathLike[str],
    expected: Mapping[str, Any],
) -> None
```

Assert JSON containment; see :func:`rdetoolkit.testing.assertions.assert_json_subset`.

### `assert_metadata_valid` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_metadata_valid]

```python
def assert_metadata_valid(
    self,
    name: str | os.PathLike[str] = 'meta/metadata.json',
    *,
    definition: str | os.PathLike[str] | None = 'tasksupport/metadata-def.json',
) -> None
```

Assert metadata validity; see :func:`rdetoolkit.testing.assertions.assert_metadata_valid`.

### `assert_snapshot` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_snapshot]

```python
def assert_snapshot(
    self,
    artifact: str | os.PathLike[str],
    golden: str | os.PathLike[str],
    *,
    ignore_fields: Iterable[str] = (),
    ignore_columns: Iterable[str] = (),
    ignore_files: Iterable[str] = (),
    max_bytes: int = DEFAULT_MAX_BYTES,
    allow_raw: bool = False,
) -> None
```

Compare with an approved golden copy; see :func:`rdetoolkit.testing.snapshot.assert_snapshot`.

Changes are approved only by ``pytest --rde-update-snapshots`` (refused
under CI); no argument here can approve one.

### `assert_status` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_status]

```python
def assert_status(self, expected: str) -> None
```

Assert the run status; see :func:`rdetoolkit.testing.assertions.assert_status`.

### `assert_success` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_success]

```python
def assert_success(self) -> None
```

Fail with a readable explanation unless the run succeeded.

**Raises:**

| Type | Description |
| --- | --- |
| `AssertionError` | If ``status`` is not ``"success"``. The message names the status, the run and tile errors (code, name, message, recorded stack trace) and where the artifacts are. |

### `assert_tree` [#src.rdetoolkit.testing.runner.RdeTestResult.assert_tree]

```python
def assert_tree(
    self,
    expected: Iterable[str | os.PathLike[str]],
    *,
    root: str | os.PathLike[str] | None = None,
    ignore: Iterable[str] = (),
) -> None
```

Assert the exact file set; see :func:`rdetoolkit.testing.assertions.assert_tree`.

### `failure_summary` [#src.rdetoolkit.testing.runner.RdeTestResult.failure_summary]

```python
def failure_summary(self, *, expected_status: str) -> str
```

Return a multi-line explanation of this run for an assertion message.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `expected_status` | `str` | The status the test expected. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The status line, run error, failed iterations and artifact paths. |

### `iter_csv` [#src.rdetoolkit.testing.runner.RdeTestResult.iter_csv]

```python
def iter_csv(
    self,
    name: str | os.PathLike[str],
    *,
    encoding: str = 'utf-8',
) -> Iterator[dict[str, str]]
```

Stream a CSV artifact's rows; see :func:`rdetoolkit.testing.assertions.iter_csv`.

### `read_bytes` [#src.rdetoolkit.testing.runner.RdeTestResult.read_bytes]

```python
def read_bytes(
    self,
    name: str | os.PathLike[str],
    *,
    max_bytes: int | None = DEFAULT_MAX_BYTES,
) -> bytes
```

Return an artifact's bytes; see :func:`rdetoolkit.testing.assertions.read_bytes`.

### `read_csv` [#src.rdetoolkit.testing.runner.RdeTestResult.read_csv]

```python
def read_csv(
    self,
    name: str | os.PathLike[str],
    *,
    encoding: str = 'utf-8',
    max_bytes: int | None = DEFAULT_MAX_BYTES,
) -> list[dict[str, str]]
```

Return a CSV artifact's rows; see :func:`rdetoolkit.testing.assertions.read_csv`.

### `read_json` [#src.rdetoolkit.testing.runner.RdeTestResult.read_json]

```python
def read_json(
    self,
    name: str | os.PathLike[str],
    *,
    max_bytes: int | None = DEFAULT_MAX_BYTES,
) -> Any
```

Return an artifact's parsed JSON; see :func:`rdetoolkit.testing.assertions.read_json`.

### `read_text` [#src.rdetoolkit.testing.runner.RdeTestResult.read_text]

```python
def read_text(
    self,
    name: str | os.PathLike[str],
    *,
    encoding: str = 'utf-8',
    max_bytes: int | None = DEFAULT_MAX_BYTES,
) -> str
```

Return an artifact's text; see :func:`rdetoolkit.testing.assertions.read_text`.

---

## `RdeIterationSummary` *dataclass* [#src.rdetoolkit.testing.runner.RdeIterationSummary]

```python
class RdeIterationSummary(
    index: int,
    datatile_id: str,
    status: str,
    error_code: int | None = None,
    error_name: str | None = None,
    error_message: str | None = None,
)
```

One iteration (data tile) of a test run, as recorded in the RunReport.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `index` | `int` | Tile index (``0`` writes below the data root, ``>= 1`` below ``divided/<index:04d>``). |
| `datatile_id` | `str` | The tile identifier the Runner recorded. |
| `status` | `str` | ``"completed"`` or ``"failed"``. |
| `error_code` | `int \| None` | Catalog code of the tile's error, if it failed. |
| `error_name` | `str \| None` | Catalog name of the tile's error, if it failed. |
| `error_message` | `str \| None` | Message of the tile's error, if it failed. |

### `datatile_id` [#src.rdetoolkit.testing.runner.RdeIterationSummary.datatile_id]

```python
datatile_id: str
```

### `error_code` [#src.rdetoolkit.testing.runner.RdeIterationSummary.error_code]

```python
error_code: int | None = None
```

### `error_message` [#src.rdetoolkit.testing.runner.RdeIterationSummary.error_message]

```python
error_message: str | None = None
```

### `error_name` [#src.rdetoolkit.testing.runner.RdeIterationSummary.error_name]

```python
error_name: str | None = None
```

### `index` [#src.rdetoolkit.testing.runner.RdeIterationSummary.index]

```python
index: int
```

### `status` [#src.rdetoolkit.testing.runner.RdeIterationSummary.status]

```python
status: str
```

---

## `rde_case` [#src.rdetoolkit.testing.case.rde_case]

```python
def rde_case(
    *,
    flow: Callable[..., Any] | type[ProcessingTemplate],
    project: str | os.PathLike[str],
    expect_status: str = 'success',
    expect_files: Sequence[str | os.PathLike[str]] = (),
    expect_error_code: int | None = None,
    expect_phase: str | None = None,
    config: RdeConfig | Mapping[str, Any] | None = None,
    checks: Sequence[Callable[[RdeTestResult], object]] = (),
) -> MarkDecorator
```

Declare an RDE integration case for a test that requests ``rde_run``.

The returned object is an ordinary pytest mark: decorate a test with it,
or pass it to ``pytest.param(..., marks=...)`` to give each parameter its
own case. Parameters are validated when the ``rde_run`` fixture is set
up, never at import or collection time.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `flow` | `Callable[..., Any] \| type[ProcessingTemplate]` | Flow callable or concrete ``ProcessingTemplate`` subclass. | *required* |
| `project` | `str \| os.PathLike[str]` | Project directory (``<project>/data``) or alias-flat data root. A relative path is resolved against pytest's rootdir. | *required* |
| `expect_status` | `str` | ``"success"`` (default), ``"partial"`` or ``"failed"``. | `'success'` |
| `expect_files` | `Sequence[str \| os.PathLike[str]]` | Artifact paths relative to the isolated data root that must exist after the run (absolute or ``..`` paths are refused). | `()` |
| `expect_error_code` | `int \| None` | Catalog code the run or one of its tiles must record. Only valid with a non-success ``expect_status``. | `None` |
| `expect_phase` | `str \| None` | Phase that the diagnostics sidecar (``logs/diagnostics_<run_id>.json``) must record as one of its ``diagnostics[*].phase`` values. A file that is not a ``rdetoolkit.failure-diagnostics`` document of a schema version this rdetoolkit reads fails the expectation. Only valid with a non-success ``expect_status``. | `None` |
| `config` | `RdeConfig \| Mapping[str, Any] \| None` | ``RdeConfig`` or override mapping for the run. | `None` |
| `checks` | `Sequence[Callable[[RdeTestResult], object]]` | Reusable output checks (``rde_check`` functions or plain callables taking the ``RdeTestResult``), run after the run once ``expect_status`` holds. Every failing check is reported. | `()` |

**Returns:**

| Type | Description |
| --- | --- |
| `MarkDecorator` | The ``pytest.mark.rde_case`` mark carrying these parameters. |

**Raises:**

| Type | Description |
| --- | --- |
| `ImportError` | If pytest is not installed. |

---

## `rde_check` [#src.rdetoolkit.testing.checks.rde_check]

```python
def rde_check(*, id: str) -> Callable[[_CheckT], _CheckT]
```

Give a check function a stable rule ID, leaving it otherwise unchanged.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `id` | `str` | Rule ID shown in failure messages: letters, digits, ``.``, ``_``, ``:`` and ``-``, starting with a letter or digit, at most 128 characters. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Callable[[_CheckT], _CheckT]` | A decorator that returns the decorated function itself. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If ``id`` is not a valid rule ID. |
| `TypeError` | If the decorated object is not callable or cannot carry an attribute. |

---

## `assert_snapshot` [#src.rdetoolkit.testing.snapshot.assert_snapshot]

```python
def assert_snapshot(
    result: RdeTestResult,
    artifact: str | os.PathLike[str],
    golden: str | os.PathLike[str],
    *,
    ignore_fields: Iterable[str] = (),
    ignore_columns: Iterable[str] = (),
    ignore_files: Iterable[str] = (),
    max_bytes: int = DEFAULT_MAX_BYTES,
    allow_raw: bool = False,
) -> None
```

Assert that an artifact file or directory matches its golden copy.

A difference fails the test unless the run uses ``pytest
--rde-update-snapshots`` locally, which rewrites the golden copy instead.
There is deliberately no argument that approves: a call site must not be
able to bypass the explicit, CI-refused command-line approval.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `result` | `RdeTestResult` | The test run. | *required* |
| `artifact` | `str \| os.PathLike[str]` | File or directory relative to the data root. | *required* |
| `golden` | `str \| os.PathLike[str]` | Golden file or directory; a relative path is resolved against the current working directory (pytest's invocation directory). | *required* |
| `ignore_fields` | `Iterable[str]` | JSON pointers (``/basic/dateSubmitted``; ``*`` matches any key or index) whose values are not compared. | `()` |
| `ignore_columns` | `Iterable[str]` | CSV columns whose cells are not compared. | `()` |
| `ignore_files` | `Iterable[str]` | ``fnmatch`` patterns, relative to ``artifact``, of files left out of a directory comparison (e.g. ``"*.log"``). | `()` |
| `max_bytes` | `int` | Per-file size limit for both sides. | `DEFAULT_MAX_BYTES` |
| `allow_raw` | `bool` | Allow snapshots of ``inputdata/``, ``raw/`` and ``nonshared_raw/`` (golden files are usually committed, so raw data is refused unless explicitly allowed). | `False` |

**Raises:**

| Type | Description |
| --- | --- |
| `SnapshotError` | If the snapshot cannot be taken (missing artifact, a file above ``max_bytes``, a symlink on the artifact or the golden side, raw data, or an update while ``CI`` is set). |
| `AssertionError` | Listing every changed, missing and unexpected file. |

---

## `rde_paths` [#src.rdetoolkit.testing.plugin.rde_paths]

```python
def rde_paths(tmp_path: Path) -> InputPaths
```

Return an isolated minimal ``InputPaths`` tree.

---

## `rde_out` [#src.rdetoolkit.testing.plugin.rde_out]

```python
def rde_out(tmp_path: Path) -> OutputContext
```

Return an isolated ``OutputContext`` with all directories created.

---

## `rde_config` [#src.rdetoolkit.testing.plugin.rde_config]

```python
def rde_config() -> RdeConfig
```

Return the default strict v2 configuration.

---

## `rde_invoice` [#src.rdetoolkit.testing.plugin.rde_invoice]

```python
def rde_invoice() -> InvoiceData
```

Return minimal non-empty invoice data.

---

## `rde_runner` [#src.rdetoolkit.testing.plugin.rde_runner]

```python
def rde_runner(tmp_path: Path) -> RdeTestRunner
```

Return a runner that stages each project copy below this test's ``tmp_path``.

---

## `rde_run` [#src.rdetoolkit.testing.plugin.rde_run]

```python
def rde_run(
    request: pytest.FixtureRequest,
    rde_runner: RdeTestRunner,
) -> RdeTestResult
```

Run the test's ``rde_case`` at fixture setup and return its result.
