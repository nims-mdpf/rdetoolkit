---
title: Testing structuring processes
slug: usage/testing
---

This page shows how to test a structuring process with `rdetoolkit.testing` and its bundled pytest plugin. It covers tests that run a project through the real Runner, declaring a test case for each kind of data, comparing outputs, and building regression tests from recorded failures.

If you are writing tests for the first time, first work through [Test your flow and nodes](/rdetoolkit/en/tutorials/testing). This page continues from there and summarizes the available features.

## Three levels of tests

Tests fall into three levels, depending on whether they run the Runner. Choose the smallest level that covers what you want to check.

| Level | What you use | Runs the Runner | Good for |
|---|---|---|---|
| Unit | Call `@node` / `@flow` functions directly. Fixtures `rde_paths`, `rde_out`, `rde_config`, `rde_invoice` | No | The computation or conversion in one node |
| Integration | Fixture `rde_runner` and the `RdeTestResult` it returns | Yes, on a copy of the project | Running a real project, including invoice and tasksupport |
| Declarative | Marker `rde_case` and fixture `rde_run` | Yes, on a copy of the project | One test case per instrument or kind of data |

The unit level does not go through the Runner, so it cannot check mode detection, invoice validation, or writing `job.failed`. To include those, use the integration or declarative level.

## Set up

pytest is not a required dependency of rdetoolkit. Install rdetoolkit with the `testing` extra.

```bash
pip install "rdetoolkit[testing]"
```

The rdetoolkit pytest plugin is registered through the `pytest11` entry point. When rdetoolkit and pytest are installed, pytest loads it automatically; you do not need a `conftest.py`. The plugin provides the following six fixtures. Each one is created fresh for every test.

| Fixture | Type | Contents |
|---|---|---|
| `rde_paths` | `InputPaths` | A minimal input tree under `tmp_path`. `rawfiles` is empty |
| `rde_out` | `OutputContext` | All output directories, created under `tmp_path / "out"` |
| `rde_config` | `RdeConfig` | The v2 configuration with default values |
| `rde_invoice` | `InvoiceData` | A minimal invoice that has only `basic.dataName` |
| `rde_runner` | `RdeTestRunner` | Copies a project and runs it with the real Runner. See below |
| `rde_run` | `RdeTestResult` | The result of running the case declared with the `rde_case` marker. See below |

The examples below assume the `container/` from [Build a structuring process from scratch with v2](/rdetoolkit/en/tutorials/first-flow). `main.py` has the flow `pipeline` (its `@flow` has no `error_code`), and the tests live in `container/tests/`. Each `tests/cases/<name>/` is a directory for one test case that holds `data/inputdata/`, `data/invoice/`, and `data/tasksupport/`.

## Run a project with the real Runner through rde_runner

`rde_runner.run(flow=..., project=...)` copies the project to a temporary directory and runs the flow on the copy.

```python title="container/tests/test_pipeline.py"
from pathlib import Path

from main import pipeline

PROJECT = Path(__file__).resolve().parent.parent  # container/


def test_pipeline(rde_runner):
    run = rde_runner.run(flow=pipeline, project=PROJECT)

    run.assert_success()
    assert (run.data_root / "structured" / "sample.csv").exists()
```

`rde_runner.run(flow=..., project=..., config=None)` works as follows:

- It copies `project` to a new directory under the test's `tmp_path` (`<tmp_path>/rde_runner/run-NNN/<project name>`). It never writes to the original project. Each call makes a separate copy, so results do not depend on test order.
- It copies only the inputs. It does not copy outputs left by earlier runs (`structured/`, `meta/`, `raw/`, `nonshared_raw/`, `main_image/`, `other_image/`, `thumbnail/`, `attachment/`, `logs/`, `temp/`, `invoice_patch/`, `divided/`, `job.failed`). This way, a file that this run did not write cannot pass an existence check. `invoice/` is an input, so it is copied.
- `project` can be either a project directory that has `data/` (with `inputdata/`, `invoice/`, and `tasksupport/` under it) or a data root that has `inputdata/`, `invoice/`, and `tasksupport/` directly under it. The data root is resolved with the same rules as `rdetoolkit run`. Relative paths are resolved from the current directory.
- It makes the copied project the current directory and runs the flow through the same path as `workflows.run(flow=..., config=...)`. After the run, the current directory is restored.
- `config` takes an `RdeConfig` or a dictionary that overrides settings (for example, `{"system": {"extended_mode": "MultiDataTile"}}`). This lets you test any mode.
- `flow` takes a flow function or a class that inherits from a processing skeleton (`ProcessingTemplate`).

A failed run does not raise an exception; it comes back as a result. Look at the result to decide whether the test fails. Exceptions raised by the Runner itself, such as `KeyboardInterrupt`, propagate unchanged, and the copy is kept for investigation.

To do the same without pytest, use `rdetoolkit.testing.RdeTestRunner(base_dir)`. The `rde_runner` fixture just returns `RdeTestRunner(tmp_path / "rde_runner")`.

### The run result: RdeTestResult

`RdeTestResult`, the return value of `rde_runner.run(...)`, has the following attributes and methods.

| Attribute or method | Meaning |
|---|---|
| `report` | The `RunReport` |
| `status` | One of `"success"`, `"partial"`, or `"failed"` |
| `project_root` | The copied project |
| `data_root` | The data root of the copy |
| `iterations` | One `RdeIterationSummary` per tile (`index`, `datatile_id`, `status`, `error_code`, `error_name`, `error_message`) |
| `report_path` | `logs/run_report_<run_id>.json`, or `None` if it does not exist |
| `events_path` | `logs/events_<run_id>.jsonl`, or `None` if it does not exist |
| `diagnostics_path` | `logs/diagnostics_<run_id>.json` (the failure diagnostics file), or `None` if it was not written |
| `job_failed_path` | `job.failed`, or `None` if it does not exist |
| `artifact_path(name)` | `data_root / name`. A name that is absolute or contains `..` raises `ValueError` |
| `assert_success()` | Raises `AssertionError` unless the run succeeded |
| `assert_*`, `read_*`, `iter_csv` | Output assertions and readers. See the next section |
| `assert_checks(*checks)` | Runs reusable checks. See "Reusable checks" |

The message from `assert_success()` contains the status, the run-level error, the error of each failed tile (code, name, message, and the recorded stack trace), and the locations of the data root, `job.failed`, the RunReport, and the failure diagnostics file.

### rdetoolkit: retained runs

When a test that uses `rde_runner` or `rde_run` fails, pytest's failure output ends with a section named `rdetoolkit: retained runs`. It lists each run made in the test with its status, data root, and RunReport location (and the locations of the failure diagnostics file and `job.failed`, if they exist).

```text
-------------------------- rdetoolkit: retained runs ---------------------------
run 1: status 'success' (flow 'main.pipeline', run 451273d3c47a4745a9304905addf82b3)
  data root: /tmp/pytest-of-user/pytest-0/test_check_fails0/rde_runner/run-000/container/data
  run report: /tmp/pytest-of-user/pytest-0/test_check_fails0/rde_runner/run-000/container/data/logs/run_report_451273d3c47a4745a9304905addf82b3.json
```

Pass the RunReport shown there to `rdetoolkit report explain` to find the cause of the failure. [Debug a failed run](/rdetoolkit/en/tutorials/debugging) explains how.

## Assertions that check outputs

`RdeTestResult` has a set of methods that check output files. Write every name as a path relative to the data root (an absolute path or `..` raises `ValueError`). When an assertion fails, its message contains the file, the difference, and the locations of the data root and the RunReport.

```python
def test_outputs(rde_runner):
    run = rde_runner.run(flow=pipeline, project=PROJECT)

    run.assert_status("success")
    run.assert_artifact("structured/sample.csv")
    run.assert_artifact("job.failed", exists=False)
    run.assert_csv_columns("structured/sample.csv", {"time_s", "temperature_K"})
    run.assert_json_subset("meta/metadata.json", {"constant": {"data_points": {"value": 5}}})
    run.assert_metadata_valid()
```

| Method | What it checks | What a failure shows |
|---|---|---|
| `assert_status(status)` | The status of the run | The status, the run and tile errors, and the output locations |
| `assert_error_code(code)` | An error code recorded by the run or by any tile | The recorded codes |
| `assert_artifact(name, exists=True)` | The file exists (with `exists=False`, it does not) | The path and the files in the same location |
| `assert_tree(files, root=None, ignore=())` | The set of files under the data root (or `root`) matches exactly | Missing files and extra files |
| `assert_json_subset(name, expected)` | The JSON contains `expected` | The differences for each JSON pointer |
| `assert_json_equal(name, expected)` | The JSON matches exactly | Missing, changed, and extra pointers |
| `assert_csv_columns(name, columns, exact=False)` | The CSV header row has the columns (with `exact=True`, exactly those columns) | Missing columns (with `exact`, extra columns too) |
| `assert_csv_rows(name, rows)` | Every data row matches cell by cell (cells are compared as strings) | The row count, and the row numbers and columns that differ |
| `assert_metadata_valid(name="meta/metadata.json", definition="tasksupport/metadata-def.json")` | The metadata structure is valid and every key is in the definition (`definition=None` skips the key check) | The validation error, or the keys missing from the definition |
| `assert_invoice_valid(name="invoice/invoice.json", schema="tasksupport/invoice.schema.json")` | The invoice matches the schema | The validation error |
| `assert_snapshot(artifact, golden, ...)` | The output matches a reviewed golden file | See "Compare with golden snapshots" |

JSON values are compared strictly. `1`, `1.0`, and `true` are different values, and `null` is different from a missing key. In the `ignore=` argument of `assert_tree`, write `fnmatch` patterns such as `"logs/*"`. Nothing else is ignored.

The reader methods `read_bytes`, `read_text`, `read_json`, and `read_csv` (each row is a `{column name: cell}` dictionary, and cells are strings) reject files larger than 16 MiB by default. Pass `max_bytes=None` to remove the limit. To read a large CSV one row at a time, use `iter_csv`. When a CSV header has the same column name twice, a row dictionary keeps only one of the values, so `read_csv`, `iter_csv`, and `assert_csv_rows` reject the file. Compare such a CSV with `assert_snapshot`, which compares cells by column position.

You can also call the same functions as `rdetoolkit.testing.assertions.<name>(run, ...)`.

## Declare test cases with rde_case

With the `rde_case` marker, you write which flow to run, on which project, and which result you expect, as a decorator on the test function. This is useful when you prepare one input directory per instrument or kind of data and list them as cases.

```python title="container/tests/test_cases.py"
from rdetoolkit.testing import rde_case

from main import pipeline


@rde_case(
    flow=pipeline,
    project="tests/cases/valid",
    expect_status="success",
    expect_files=("structured/sample.csv", "main_image/temperature.png"),
)
def test_valid_measurement(rde_run):
    rde_run.assert_csv_columns("structured/sample.csv", {"time_s", "temperature_K"})


@rde_case(
    flow=pipeline,
    project="tests/cases/missing_column",
    expect_status="failed",
    expect_error_code=3001,
    expect_phase="node_execution",
)
def test_missing_column(rde_run):
    assert rde_run.job_failed_path is not None
```

`rde_case(...)` returns an ordinary pytest mark (`pytest.mark.rde_case`). It runs nothing when the test module is imported or collected. `pytest --collect-only` and test discovery in your editor never run the flow or copy data.

During test setup, the `rde_run` fixture reads the nearest `rde_case` marker, runs the case with `rde_runner`, and returns an `RdeTestResult`. It checks the declared expectations before the test body runs. If an expectation is not met, the test fails with the reason.

| Argument | Meaning |
|---|---|
| `flow` | A flow function or a class that inherits from a processing skeleton (required) |
| `project` | A project directory or data root (required). A relative path is resolved from the pytest rootdir |
| `expect_status` | `"success"` (default), `"partial"`, or `"failed"` |
| `expect_files` | Outputs that must exist, as paths relative to the data root |
| `expect_error_code` | An error code that the run or any tile must record. Allowed only for cases that do not succeed |
| `expect_phase` | The phase that the failure diagnostics file must record (such as `node_execution`). Allowed only for cases that do not succeed |
| `config` | An `RdeConfig` or a dictionary that overrides settings |
| `checks` | Reusable checks to run after the run. See "Reusable checks" |

Mistakes in a declaration are reported as test setup errors, naming the argument, before any data is copied. For example: an argument passed by position, an unknown argument, a `project` that does not exist or is not a directory, an unknown status, a single string passed to `expect_files`, an expected path that is absolute or contains `..`, or an error code or phase on a success case. A test that has `rde_case` but does not take `rde_run` is also an error, because the case would never run.

### Give one test function several cases

With `pytest.param(..., marks=...)`, each parameter can carry its own case. The `id` becomes the test ID.

```python
import pytest
from rdetoolkit.testing import rde_case

from main import pipeline


@pytest.mark.parametrize(
    "label",
    [
        pytest.param("valid", marks=rde_case(flow=pipeline, project="tests/cases/valid"), id="valid-measurement"),
        pytest.param(
            "missing_column",
            marks=rde_case(flow=pipeline, project="tests/cases/missing_column", expect_status="failed", expect_error_code=3001),
            id="missing-column",
        ),
    ],
)
def test_measurements(rde_run, label):
    ...
```

Ordinary `pytest.mark.parametrize` arguments also combine with a case attached as a decorator. Each item runs the case on its own copy.

## Compare with golden snapshots

`assert_snapshot` compares an output file or directory with golden files (files saved as the correct answer) that you reviewed and committed. It never derives the expected values from code while the test runs.

```python
GOLDEN = Path(__file__).parent / "golden"


def test_structured_output(rde_runner):
    run = rde_runner.run(flow=pipeline, project=PROJECT)
    run.assert_snapshot(
        "structured",
        GOLDEN / "structured",
        ignore_fields=("/run_id",),     # JSON pointers. '*' matches any key or index
        ignore_columns=("timestamp",),  # CSV column names
        ignore_files=("*.log",),        # files to leave out of the directory comparison
    )
```

The comparison depends on the file type:

- `.json` is compared per JSON pointer.
- `.csv` is compared cell by cell, by column position. Duplicate headers and rows longer or shorter than the header are compared too.
- Other text (`.txt`, `.md`, `.yaml`, and so on) is compared as a line diff.
- Everything else (images and binary formats) is compared by size and sha256.

Only what you specify is ignored. An ignored field or column keeps its key and header (if one disappears, that is reported as a difference); only its value is replaced with `<rde-snapshot:ignored>` on both sides. Missing and extra files, changed cells and values, the difference between `null` and a missing key, the difference between `1` and `1.0`, and changed line endings are all reported. A relative `golden` path is resolved from the current directory, so write it as `Path(__file__).parent / ...`.

### Approve a change

A snapshot that does not match its golden files, or that has no golden files yet, fails and lists the files that would change.

```text
E       AssertionError: golden snapshot /path/to/container/tests/golden/meta for artifact 'meta' does not exist
E         unexpected (produced, not in golden): metadata.json
E       review the artifact, then approve with 'pytest --rde-update-snapshots' locally (refused when CI is set)
```

After you review the change, approve it by running locally with `--rde-update-snapshots`.

```bash
rdetoolkit test --rde-update-snapshots
```

The golden files are rewritten (files that are no longer produced are deleted), and the `rdetoolkit: snapshot updates` section lists every file that changed. When the `CI` environment variable has a true value, this option is refused, so CI cannot approve a change. This option is the only way to approve; `assert_snapshot` has no argument that rewrites golden files.

### Store only what can be published

Golden files are usually committed to the repository and published. For that reason, the following restrictions apply:

- Snapshots of `inputdata/`, `raw/`, and `nonshared_raw/` are refused unless you pass `allow_raw=True`.
- Ignored fields are written as placeholders, so run IDs and timestamps do not remain in golden files.
- Symbolic links are refused on both the output side and the golden side.
- Files larger than `max_bytes` (16 MiB by default) are refused.

Take snapshots only of what you can share.

## Reusable checks

A check is a function that takes an `RdeTestResult` and signals failure with an exception (usually `assert`) when a condition is not met. You can write a condition that many tests use, such as "the output temperature is positive", in one place. `rde_check(id=...)` only attaches a rule ID that appears in the failure message, and returns the same function. Undecorated functions and lambdas work as they are.

```python
from rdetoolkit.testing import rde_case, rde_check

from main import pipeline


@rde_check(id="temperature.positive")
def positive_temperature(run):
    rows = run.read_csv("structured/sample.csv")
    assert all(float(row["temperature_K"]) > 0 for row in rows)


@rde_case(flow=pipeline, project="tests/cases/valid", checks=(positive_temperature,))
def test_valid(rde_run):
    pass


def test_valid_without_case(rde_runner):
    run = rde_runner.run(flow=pipeline, project=PROJECT)
    run.assert_checks(positive_temperature)
```

When a check fails, the message starts with `output contract failed: rde_check '<id>'`. It is followed by the dataset, the outputs the check read and their tiles (`divided/0001/...` is tile 1), and the failed assertion and its line.

```text
AssertionError: output contract failed: rde_check 'temperature.below-300' (test_cases.below_300)
  dataset: container
  artifacts read:
    structured/sample.csv (tile 0, datatile 'sample')
  AssertionError: assert False
```

Checks follow these rules:

- A check runs only after a run with the real Runner, at the place where the test calls it. It is not registered anywhere, and production runs never call it.
- In `rde_case`, the checks run when `expect_status` is met, and every failed check is reported. When the status differs from the expectation, that is reported, along with the fact that the checks did not run.
- A failed check only fails the pytest test. It does not change the run's `RunReport.status` or `job.failed`.
- A check that returns a value (for example, `return all(...)`) is treated as a failure. A forgotten `assert` cannot pass unnoticed.

To confirm that a check catches invalid data, expect the failure explicitly.

```python
import pytest


def test_negative_temperature_is_caught(rde_runner):
    run = rde_runner.run(flow=pipeline, project="tests/cases/negative_temperature")
    with pytest.raises(AssertionError, match="temperature.positive"):
        run.assert_checks(positive_temperature)
```

## Run tests with rdetoolkit test

`rdetoolkit test [PATH] [PYTEST_ARGS]...` runs `python -m pytest` with the same Python and current directory, passes all arguments through unchanged, and exits with pytest's exit code. It is an entry for newcomers and gives the same result as running `pytest` directly. In CI that manages its own plugins and options, run `pytest` directly.

```bash
rdetoolkit test
rdetoolkit test tests/ -k summarize -x
rdetoolkit test -- --help           # everything after '--' always goes to pytest
```

If pytest is not installed, the command shows how to install it and exits with code 2. Other exit codes are the same as pytest's (0 all passed, 1 some failed, 5 no tests were collected, and so on).

## Build regression tests from recorded failures

A failure record taken out with `rdetoolkit repro export` can become a regression test (a test that confirms the same bug does not come back) with `rdetoolkit repro to-pytest`. The generated test uses `rde_case`.

```bash
rdetoolkit repro export data/logs/run_report_<run_id>.json -o ../failure.zip
rdetoolkit repro to-pytest ../failure.zip --ref main:pipeline \
    -o tests/test_regression_failure.py --stage-inputs tests/cases/failure
```

`--ref` (required) names the flow that the test runs, in the same form as `rdetoolkit run`. The flow is never guessed from the archive. Specify the project in one of these ways:

- `--stage-inputs DIR`: extracts the archive into a new (or empty) `DIR` and uses it as the project. The original research data files are copied next to the test, so use this only when the data may be stored with the test.
- `--project DIR`: uses an existing project, such as one extracted with `repro import`. Its inputs and configuration must match the archive.

:::warning[Export before you fix the inputs]
`repro export` puts `data/inputdata/`, `data/invoice/`, and `data/tasksupport/` into the archive as they are at export time, not as they were when the run failed. If you export after fixing the inputs, the archive contains the fixed inputs.
:::

The generated file looks like this (excerpt):

```python title="tests/test_regression_failure.py (excerpt)"
from pathlib import Path

from rdetoolkit.testing import RdeTestResult, rde_case

from main import pipeline as flow_under_test

PROJECT = Path(__file__).parent / "cases/failure"


@rde_case(
    flow=flow_under_test,
    project=PROJECT,
    # The behaviour expected after the fix, not the archived outcome: the
    # archived run ended 'failed' (error code 3001).
    expect_status="success",
    # Artifacts the fixed flow must write, relative to the data root, such as
    # "structured/result.csv". rde_case checks them before the test body runs.
    expect_files=[],
)
def test_regression_f5d4038620cb4731934fa40598f61e83(rde_run: RdeTestResult) -> None:
    """The archived run f5d4038620cb4731934fa40598f61e83 must end 'success'."""
    assert rde_run.status == "success"
```

The name of the test function contains the run ID. Finish the generated test in this order:

1. Run it without fixing anything. `expect_status` is `success`, the behavior after the fix, so the test fails while the bug remains. The recorded failure is never treated as the correct answer. Only when you have confirmed that failing is the correct behavior, generate the test again with `--expect-status failed`.
2. Fix the flow and run the test again until it passes.
3. Add what the fixed flow must output. List the outputs in `expect_files`, and replace the assertion stubs with expectations derived independently of the implementation, such as values you checked by hand or reviewed golden files. Do not copy the current output of the implementation under test into the test. Such a test only shows that the code does what the code does.
4. Commit the test. If you used `--stage-inputs`, that directory contains the original research data files. Commit it only when the data may be stored with the test.

The [CLI reference](/rdetoolkit/en/reference/cli) describes the command's arguments in detail.

## Use without pytest

Importing `rdetoolkit.testing` does not import pytest. The methods of `RdeTestRunner` and `RdeTestResult` also work in an ordinary script without pytest. Only `rde_case(...)` needs pytest; calling it without pytest raises an `ImportError` that explains why.

## Earlier helper functions

The following helper functions, which predate `rde_runner`, still work as before.

| Function | Purpose |
|---|---|
| `run_flow(flow, fixture_dir)` / `run_flow(flow, data_root=...)` | Runs a flow through the Runner and returns a `RunReport`. The `fixture_dir` form runs in a temporary directory with a placeholder invoice.json and an empty invoice.schema.json, and without metadata-def.json |
| `make_input_paths(tmp_path, files=[...])` | Creates `inputdata/`, `invoice/`, and `tasksupport/`, and returns an `InputPaths` whose `rawfiles` holds empty files named in `files`. A name that points outside `inputdata/` is error code 1003 |
| `make_output_context(tmp_path)` | Returns an `OutputContext` with all output directories created |
| `make_invoice({...})` | Builds an invoice. Keys that are not section names such as `basic` go into `custom` |
| `assert_output_tree(out, golden_dir)` | Compares the set of directories under an `OutputContext` with `golden_dir`. It compares only whether directories exist |

For new tests, use `rde_runner`, which has the full set of output-checking methods. [Test your flow and nodes](/rdetoolkit/en/tutorials/testing) has examples.

## Next steps

- [Debug a failed run](/rdetoolkit/en/tutorials/debugging): read the record of a run that failed in a test with `report explain`.
- [Check and reproduce run results](/rdetoolkit/en/usage/run-reports): how to use `repro export` / `import` / `inspect`.
- [API reference](/rdetoolkit/en/api): the arguments of the functions and classes in `rdetoolkit.testing`.
