---
title: Find the cause of a failed run
slug: tutorials/debugging
---

In this tutorial, you make a structuring process fail on purpose and trace the records that rdetoolkit leaves back to the line that caused the failure. This page is for people who want to know which files and which commands to look at first when a run fails.

You start from `my-first-flow/container/` after finishing [Build a structuring process from scratch with v2](/rdetoolkit/en/tutorials/first-flow) and [Test your flow and nodes](/rdetoolkit/en/tutorials/testing). The output on this page is from rdetoolkit 2.0.1.

## The order to read the records in when a run fails

When a run fails, rdetoolkit leaves the following records under `data/`.

| Record | Contents | Reader |
|---|---|---|
| `data/job.failed` | Two lines: the error code and the message. The file that tells RDE about the failure | RDE, and the person who registers the data |
| `data/logs/run_report_<run_id>.json` | The result of the whole run: the failed tile and node, and the error details | The author of the structuring process |
| `data/logs/diagnostics_<run_id>.json` | The failure diagnosis file: the phase that failed, the exception chain, and the source locations. Only a failed run writes it | The author of the structuring process, and tools |

Reading these records in the following order makes it easier to reach the cause.

1. Read the error code and the message in `job.failed`
2. Use `rdetoolkit report diagnose` to see which node in which tile failed
3. Use `rdetoolkit report explain` to see the exception type and the source line

## 1. Make it fail on purpose

Change the CSV column name `temperature_K` to `temp` and run the process. The RunReport that `rdetoolkit run` prints to standard output is also saved in `data/logs/`, so here you discard the printed output and look only at the message on standard error and the exit code.

{/* test: break-input */}
```bash
printf 'time_s,temp\n0,300.0\n10,305.2\n' > data/inputdata/sample.csv
rdetoolkit run main:pipeline > /dev/null
echo $?
```

```text
1 iteration(s) failed
1
```

The exit code is 1 (failure).

## 2. Read job.failed

A failed run writes `data/job.failed`.

{/* test: read-job-failed */}
```bash
cat data/job.failed
```

```text
ErrorCode=3001
ErrorMessage=Node execution failed for call main.summarize#3: 'temperature_K' Remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.
```

The first line is the error code, and the second line is the message. `3001` means that a Python exception was raised inside a node or a flow. The message contains the failed call `main.summarize#3` (the node `main.summarize`, the third call) and the content of the original exception, `'temperature_K'`. The text after `Remediation:` gives the steps to fix it. Every error in the [Error catalog](/rdetoolkit/en/reference/error-catalog) comes with remediation steps. [Error codes](/rdetoolkit/en/concepts/error-codes) explains what the codes mean.

## 3. Find where it failed with report diagnose

When you pass a RunReport to `rdetoolkit report diagnose`, it prints the failed tile, the call, and the error code, one per line. The run ID in the file name changes on every run, so specify the newest `run_report_<run_id>.json` in `data/logs/`.

{/* test: report-diagnose */}
```bash
rdetoolkit report diagnose data/logs/run_report_e520259a8de54d0d9f8568ae53d9d1f1.json
```

```text
run_id: e520259a8de54d0d9f8568ae53d9d1f1
status: failed
iteration 0: main.summarize#3: NodeExecutionFailed (3001)
  Remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.
```

`iteration 0` is tile 0, and `main.summarize#3` is the failed call. `report diagnose` does not print the exception text or the traceback. So you can pass its output as is to other people or to an AI agent. With `--json`, it prints JSON that is easy for machines to read.

`report diagnose` exits with code 0 even when the run failed. To detect failures in CI, add `--fail-on-error`; the exit code is then 1 when there was a failure.

## 4. Find the line that caused it with report explain

`rdetoolkit report explain` prints the phase that failed, the exception type, the source location, and the reason.

{/* test: report-explain */}
```bash
rdetoolkit report explain data/logs/run_report_e520259a8de54d0d9f8568ae53d9d1f1.json
```

```text
run_id: e520259a8de54d0d9f8568ae53d9d1f1
status: failed (1 of 1 iterations failed)
mode: invoice
flow: main.pipeline

failure 1 of 1 (from the failure diagnostics):
  phase: node_execution
  iteration: 0 (input: sample)
  node: main.summarize
  call_id: main.summarize#3
  error: 3001 NodeExecutionFailed
  exception: KeyError
  location: pandas/_libs/hashtable_class_helper.pxi:7096 in pandas._libs.hashtable.PyObjectHashTable.get_item
  reason: KeyError: 'temperature_K'
  remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.

files:
  run report: data/logs/run_report_e520259a8de54d0d9f8568ae53d9d1f1.json
  failure diagnostics: data/logs/diagnostics_e520259a8de54d0d9f8568ae53d9d1f1.json (verified)
  iteration 0 detail: data/logs/iterations/iteration_0.json (verified)
  events: data/logs/events_e520259a8de54d0d9f8568ae53d9d1f1.jsonl
```

Read the following lines.

- `phase: node_execution`: The run failed while a node was running. If it fails while loading the settings or validating the invoice, this shows `config_load` or `pre_validate`.
- `iteration: 0 (input: sample)`: The tile for the input `sample` failed.
- `exception: KeyError` and `reason: KeyError: 'temperature_K'`: The code tried to read `temperature_K`, a column that does not exist.

`location` is the last source location that the exception passed through. In this example, it is inside pandas (the line number changes with the pandas version). To find which line of your own code it was, add `--full-traceback` to print every recorded location. Here, you extract only the lines of your own file, `main.py`.

{/* test: explain-own-frames */}
```bash
rdetoolkit report explain data/logs/run_report_e520259a8de54d0d9f8568ae53d9d1f1.json --full-traceback | grep main.py
```

```text
      main.py:20 in pipeline
      main.py:11 in summarize
```

The locations are listed from the outermost call inward. They show that `summarize`, called on line 20 of `pipeline`, failed on its line 11, `df["temperature_K"]`.

## 5. The contents of the failure diagnosis file

`report explain` reads the failure diagnosis file `data/logs/diagnostics_<run_id>.json`, which only a failed run writes. In `data/logs/`, the records of the earlier successful run and of this failed run sit side by side.

{/* test: list-logs */}
```bash
ls data/logs
```

```text
diagnostics_e520259a8de54d0d9f8568ae53d9d1f1.json
events_0619df457ccc4e71b45b3136be2e4ec8.jsonl
events_e520259a8de54d0d9f8568ae53d9d1f1.jsonl
iterations
run_report_0619df457ccc4e71b45b3136be2e4ec8.json
run_report_e520259a8de54d0d9f8568ae53d9d1f1.json
```

The main items of the failure diagnosis file are as follows (excerpt).

```json title="data/logs/diagnostics_e520259a8de54d0d9f8568ae53d9d1f1.json (excerpt)"
{
  "schema_version": "1",
  "format": "rdetoolkit.failure-diagnostics",
  "run_id": "e520259a8de54d0d9f8568ae53d9d1f1",
  "run_status": "failed",
  "diagnostics": [
    {
      "phase": "node_execution",
      "code": 3001,
      "name": "NodeExecutionFailed",
      "category": "execution",
      "iteration_index": 0,
      "node_id": "main.summarize",
      "call_id": "main.summarize#3",
      "exception": {
        "relation": "primary",
        "type": "KeyError",
        "message": "'temperature_K'",
        "frames": [
          {"file": "main.py", "line": 20, "function": "pipeline"},
          {"file": "main.py", "line": 11, "function": "summarize"}
        ]
      }
    }
  ]
}
```

`frames` holds only the source file name, the line number, and the function name. Variable values are not recorded. In the actual file, `frames` also lists locations inside rdetoolkit and pandas, but they are omitted here. [Failure diagnosis file schema](/rdetoolkit/en/reference/diagnostics) describes each item.

## 6. Choose the error code and message

`job.failed` is the file that tells RDE about the failure, so you may want a code and a message that the person who registers the data can understand. When you specify `error_code` and `error_message` in `@flow`, an exception raised inside the flow is replaced with the code and message you specified. They correspond to v1's `@catch_exception_with_message(error_code=..., error_message=...)`. Change the decorator in `main.py` as follows.

{/* test: main-error-code */}
```python title="container/main.py (changed lines)"
@flow(error_code=50, error_message="入力 CSV を処理できません ({error_type}: {error})")
def pipeline(paths: InputPaths, out: OutputContext) -> None:
```

`{error_type}` is replaced with the exception's class name, and `{error}` with the exception's message. (The example message is Japanese for "Cannot process the input CSV".) With the CSV still broken, run the process again.

{/* test: rerun-broken */}
```bash
rdetoolkit run main:pipeline > /dev/null
cat data/job.failed
```

```text
1 iteration(s) failed
ErrorCode=50
ErrorMessage=入力 CSV を処理できません (KeyError: 'temperature_K')
```

This replacement happens only when the Runner runs the flow. If a test calls `pipeline(...)` directly, the original `KeyError` is raised as is. Even after the replacement, the `reason` in `report explain` shows the original exception, `KeyError: 'temperature_K'`.

:::tip[To tell users about input errors, use ProcessingError]
When your code finds an input error itself, you can also raise `ProcessingError(message, remediation=...)`. Its error code is fixed at 3007, and the message and remediation steps you write go into `job.failed` as is. It is also not replaced by `@flow(error_code=...)`. [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling) explains when to use which.
:::

## 7. Fix it and run again

The cause was the column name in the input. Restore the CSV to its original content and run the process; the exit code goes back to 0.

{/* test: restore-input */}
```bash
cat > data/inputdata/sample.csv <<'EOF'
time_s,temperature_K
0,300.0
10,305.2
20,311.8
30,318.1
40,322.5
EOF
rdetoolkit run main:pipeline > /dev/null
echo $?
cat data/job.failed
```

```text
0
ErrorCode=50
ErrorMessage=入力 CSV を処理できません (KeyError: 'temperature_K')
```

The run succeeded, but `data/job.failed` still holds the content of the previous failure.

:::warning[A successful rerun does not delete job.failed]
`job.failed` is only written when a run fails; a successful run does not delete it. When you fix and rerun repeatedly on your machine, do not judge the result by whether `job.failed` exists. Look at the `status` of the latest `run_report_<run_id>.json`, or delete `data/job.failed` before each run. Partial outputs written by a failed tile also remain.
:::

{/* test: remove-job-failed */}
```bash
rm data/job.failed
```

## Next steps

- [Diagnostic commands](/rdetoolkit/en/usage/diagnostics): How to read the output of `doctor`, `report diagnose`, and `report explain`, and their JSON formats.
- [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling): When to use `ProcessingError`, `StructuredError`, or `@flow(error_code=...)`.
- [Error catalog](/rdetoolkit/en/reference/error-catalog): The list of error codes that rdetoolkit raises.
- [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports): How to export a failed run with `repro export` and reproduce it in another environment.
