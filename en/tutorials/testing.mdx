---
title: Test your flow and nodes
slug: tutorials/testing
---

In this tutorial, you add pytest tests to the `pipeline` and `summarize` you wrote in [Build a structuring process from scratch with v2](/rdetoolkit/en/tutorials/first-flow). Even if you have never written tests, this page lets you write them in order, from a test of a single node to a test that goes through the real Runner.

You start from `my-first-flow/container/` after finishing the previous tutorial. The pytest output on this page is from rdetoolkit 2.0.1.

## Three levels of testing

Tests fall into three levels by how much they check. Choose the smallest level that checks what you want to check. You can write most tests at levels 1 and 2.

| Level | Target | Method | On this page |
|---|---|---|---|
| 1 | Node | Call it directly as a function | Step 2 |
| 2 | Flow | Prepare the input and the output directories yourself and call it directly | Step 3 |
| 3 | Everything including the Runner | Run a copy of the project on the real Runner with `rde_runner` | Steps 4 and 5 |

At level 3, you can also check registration mode detection, invoice validation, and the writing of `job.failed`.

## 1. Get ready

pytest is not a required dependency of rdetoolkit, so install rdetoolkit with the extra `testing`. Put the tests in `container/tests/`. Run every command from here on in `container/`.

{/* test: install-pytest */}
```bash
pip install "rdetoolkit[testing]"
mkdir tests
```

When rdetoolkit and pytest are installed, the rdetoolkit pytest plugin is loaded automatically. Without writing a `conftest.py`, you can use the fixtures `rde_out` and `rde_runner` that later steps use.

## 2. Call a node directly

A function with `@node` can be called as an ordinary function outside the Runner too. Create `tests/test_pipeline.py` and write a test that calls `summarize` directly. All the imports this page uses go at the top here.

{/* test: test-node */}
```python title="container/tests/test_pipeline.py"
import json
import shutil
from pathlib import Path

import pandas as pd
import pytest
from rdetoolkit.errors import RdeConfigError
from rdetoolkit.testing import make_input_paths, run_flow

from main import pipeline, summarize

PROJECT = Path(__file__).resolve().parent.parent
SAMPLE_CSV = "time_s,temperature_K\n0,300.0\n10,305.2\n20,311.8\n"


def test_summarize():
    df = pd.DataFrame({"time_s": [0, 10], "temperature_K": [300.0, 305.2]})

    assert summarize(df) == {"data_points": 2, "max_temperature": 305.2}
```

`PROJECT` points to `container/`. `from main import pipeline, summarize` can load `main.py` because `workflows.run(...)` in `main.py` sits inside `if __name__ == "__main__":`, so importing the module does not run it.

## 3. Call the flow directly

Calling a function with `@flow` directly is also an ordinary function call. The Runner does not run, so you prepare `InputPaths` and `OutputContext` yourself and pass them in.

`rdetoolkit.testing.make_input_paths(tmp_path, files=[...])` creates `inputdata/`, `invoice/`, and `tasksupport/` under `tmp_path`, and creates an empty file in `inputdata/` for each name listed in `files`. The returned `rawfiles` holds the paths of those files in the order you gave them. For the output side, use the fixture `rde_out`, which returns an `OutputContext` with every output directory already created.

{/* test: test-flow-direct */}
```python title="container/tests/test_pipeline.py (continued)"
def test_pipeline_called_directly(tmp_path, rde_out):
    paths = make_input_paths(tmp_path, files=["sample.csv"])
    paths.rawfiles[0].write_text(SAMPLE_CSV, encoding="utf-8")
    shutil.copy(PROJECT / "data" / "tasksupport" / "metadata-def.json", paths.tasksupport)

    pipeline(paths, rde_out)

    metadata = json.loads((rde_out.meta / "metadata.json").read_text(encoding="utf-8"))
    assert metadata["constant"]["data_points"] == {"value": 3}
    assert metadata["constant"]["max_temperature"] == {"value": 311.8, "unit": "K"}
    assert (rde_out.struct / "sample.csv").exists()
    assert (rde_out.main_image / "temperature.png").exists()
```

In a direct call, if an exception is raised inside the flow, the original exception reaches pytest as is.

`files` accepts only file names inside `inputdata/`. Absolute paths, directory names, and names that point outside `inputdata/` are rejected with an `RdeConfigError` with error code 1003 before any file is created.

{/* test: test-1003 */}
```python title="container/tests/test_pipeline.py (continued)"
def test_make_input_paths_rejects_escaping_name(tmp_path):
    with pytest.raises(RdeConfigError) as excinfo:
        make_input_paths(tmp_path, files=["../outside.csv"])

    assert excinfo.value.code == 1003
```

## 4. Run the project on the real Runner

The fixture `rde_runner` copies the project into a temporary test directory and runs the real Runner on the copy. It takes the same path as `rdetoolkit run`: reserved-type injection, data tile iteration, and writing the RunReport and `job.failed`. It writes nothing to the original project and does not copy the outputs of earlier runs.

{/* test: test-rde-runner */}
```python title="container/tests/test_pipeline.py (continued)"
def test_pipeline_with_rde_runner(rde_runner):
    run = rde_runner.run(flow=pipeline, project=PROJECT)

    run.assert_success()
    assert [call["node_id"] for call in run.report.iterations[0]["node_calls"]] == [
        "rdetoolkit.nodes.io.read_csv_with_header",
        "rdetoolkit.nodes.structured.save_csv",
        "main.summarize",
        "rdetoolkit.nodes.meta.build_meta",
        "rdetoolkit.nodes.meta.save_meta",
        "rdetoolkit.nodes.plot.plot_lines",
    ]
    run.assert_artifact("job.failed", exists=False)
    run.assert_json_subset("meta/metadata.json", {"constant": {"data_points": {"value": 5}}})
    run.assert_metadata_valid()
```

`RdeTestResult`, the return value of `rde_runner.run(...)`, returns a failed run as a result instead of raising an exception. If the run did not succeed, `assert_success()` fails the test and adds the error details and the location of the outputs. `assert_artifact`, `assert_json_subset`, and `assert_metadata_valid` are methods that check output files; you write the paths relative to the data root. The list of methods is in [Testing structuring processes](/rdetoolkit/en/usage/testing).

## 5. Use the older helper `run_flow`

`rdetoolkit.testing.run_flow`, which predates `rde_runner`, also runs a flow through the Runner. `run_flow(flow, data_root=...)` runs a directory that has `inputdata/`, `invoice/`, and `tasksupport/` in place. The outputs are also written to that directory, so the following example copies only the three input directories into `tmp_path` before passing it.

In the form `run_flow(flow, fixture_dir)`, you pass a directory that holds only input files. It runs in a temporary directory with a placeholder invoice.json and an empty invoice.schema.json, so there is no metadata-def.json. `pipeline` reads metadata-def.json, so it fails in this form. The second test checks that behavior.

{/* test: test-run-flow */}
```python title="container/tests/test_pipeline.py (continued)"
def test_pipeline_through_runner(tmp_path):
    data_root = tmp_path / "data"
    for name in ("inputdata", "invoice", "tasksupport"):
        shutil.copytree(PROJECT / "data" / name, data_root / name)

    report = run_flow(pipeline, data_root=data_root)

    assert report.status == "success"
    assert report.exit_code == 0
    assert (data_root / "meta" / "metadata.json").exists()
    assert not (data_root / "job.failed").exists()


def test_fixture_dir_tree_has_no_metadata_def(tmp_path):
    fixture_dir = tmp_path / "fixture"
    fixture_dir.mkdir()
    (fixture_dir / "sample.csv").write_text(SAMPLE_CSV, encoding="utf-8")

    report = run_flow(pipeline, fixture_dir)

    assert report.status == "failed"
    assert report.exit_code == 1
    assert "metadata-def.json" in report.error["message"]
```

`run_flow` returns a `RunReport`. `report.error` and each element of `report.iterations` are dictionaries, so read them by key, as in `report.error["message"]`. For new tests, use `rde_runner`, which has a full set of methods for checking outputs.

## 6. Run the tests

Run `rdetoolkit test` in `container/`. `rdetoolkit test` only passes its arguments to `python -m pytest`. As with `python -m pytest`, the current directory is on the import search path, so `from main import ...` resolves.

{/* test: run-pytest */}
```bash
rdetoolkit test -q tests
```

```text
......                                                                   [100%]
=============================== warnings summary ===============================
tests/test_pipeline.py::test_pipeline_with_rde_runner
tests/test_pipeline.py::test_pipeline_with_rde_runner
tests/test_pipeline.py::test_pipeline_through_runner
tests/test_pipeline.py::test_pipeline_through_runner
tests/test_pipeline.py::test_fixture_dir_tree_has_no_metadata_def
  .../site-packages/jsonschema/validators.py:1326: DeprecationWarning: The metaschema specified by $schema was not found. Using the latest draft to validate, but this will raise an error in the future.
    cls = validator_for(schema)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
6 passed, 5 warnings in 0.98s
```

All 6 tests pass. The warnings are jsonschema `DeprecationWarning`s raised in the tests that go through the Runner. This was checked with jsonschema 4.25.1. The warning concerns how `$schema` is written in the schemas bundled with rdetoolkit and does not affect the test results.

When a test that uses `rde_runner` fails, a section named `rdetoolkit: retained runs` follows the pytest failure output. It shows the location of the copied data root, the RunReport, the failure diagnosis file, and `job.failed`, so you can examine the records of the failed run directly. [Find the cause of a failed run](/rdetoolkit/en/tutorials/debugging) explains how.

In CI, you can also run `python -m pytest` directly. The result is the same. Run `rdetoolkit nodes lint` as well. It checks nodes and flows without running them, and returns exit code 3 if it finds violations such as arguments without type annotations or unstable node IDs.

{/* test: nodes-lint */}
```bash
rdetoolkit nodes lint --module main
```

```text
0 violations
```

## Next steps

- [Find the cause of a failed run](/rdetoolkit/en/tutorials/debugging): Break the input on purpose and read the records of the failure.
- [Testing structuring processes](/rdetoolkit/en/usage/testing): Declarative tests with `rde_case`, golden snapshots, and reusable checks.
- [Reserved types and dependency injection](/rdetoolkit/en/concepts/reserved-types): The five types the Runner passes to a flow, and the injection rules.
- [API reference](/rdetoolkit/en/api): The arguments and return values of the `rdetoolkit.testing` functions.
