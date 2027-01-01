---
title: Keeping logs
slug: usage/logging
sidebar:
  label: Log output
---

This page explains the kinds of records that RDEToolKit writes to `data/logs/` on every run, and how to keep your own logs from a structuring process. It is for readers who want to keep the progress of processing in a file, and for readers who want to know where the run records are.

There are two ways to keep your own logs.

| Method | Where it writes | When to use it |
| --- | --- | --- |
| The built-in node `artifact_logger` | The tile's output directory (`structured/` by default) | Register the log in RDE together with the data. Each tile gets its own file |
| `rdetoolkit.rdelogger.get_logger` | The path you specify (for example, `data/logs/`) | Logs for checking during development. Used the same way as in v1 |

## Logs that RDEToolKit writes

On every run, the Runner writes the following files to `data/logs/`. `data/logs/` is not registered in the dataset.

| File | Content | Entry points that write it |
| --- | --- | --- |
| `events_<run_id>.jsonl` | Events during the run (start and end of the run, tiles, and nodes, plus warnings), one JSON object per line | The flow entry point and the v1 entry point |
| `run_report_<run_id>.json` | The RunReport with the run result (status, the result of each tile, warnings, errors) | The flow entry point and the v1 entry point |
| `iterations/iteration_<N>.json` | Detailed result of each tile | The flow entry point and the v1 entry point |
| `diagnostics_<run_id>.json` | Failure diagnostics (the stage that failed, the exception chain, `file:line:function`). Written only by failed runs | The flow entry point and the v1 entry point |
| `rdesys_<timestamp>.log` | System log in the same format as v1 | The v1 entry point only |

`<run_id>` is an ID assigned to each run. The `events_*.jsonl`, `run_report_*.json`, and `diagnostics_*.json` of the same run share the same ID.

The flow entry point (`workflows.run(flow=...)`, `rdetoolkit run REF`) does not create `rdesys_*.log`. Check how the run went in `run_report_*.json` and `events_*.jsonl`. Only the v1 entry point (`workflows.run(custom_dataset_function=...)`) writes `rdesys_<timestamp>.log`, for compatibility with v1.

### Across runs

- `job.failed`, `run_report_*.json`, `events_*.jsonl`, and `diagnostics_*.json` remain across runs. Each run gets its own files, so they do not mix with the records of earlier runs.
- `iterations/` is emptied when tile processing starts. It holds only the content of the last run.

### Contents of the event log

The event log is a sequence of lines like these (some fields are omitted). The first line is the run information (`run.meta`), followed by the start and end of the run, tiles, and nodes.

```json
{"schema_version": "1", "type": "run.meta", "run_id": "2bbcf9cb...", "timestamp": 1795226480.79}
{"schema_version": "1", "run_id": "2bbcf9cb...", "name": "iteration.started", "timestamp": 1795226480.82, "node_id": null, "payload": {"iteration_index": 0}}
{"schema_version": "1", "run_id": "2bbcf9cb...", "name": "node.invocation_started", "timestamp": 1795226480.82, "node_id": "rdetoolkit.nodes.io.read_lines", "payload": {"invocation_id": "inv-3", "iteration_index": 0}}
```

`node.invocation_started` is written to the file just before the node body is called. So even if the process is stopped partway, the event log shows which node was in progress.

`events_<run_id>.jsonl` is limited to 64 MiB per run. When the limit is exceeded, the warning W1002 (`EventsLogTruncated`) is recorded once, and from then on only node-level events are left out. Run-level and tile-level events and warnings remain.

For the RunReport and event fields, see [RunReport / events schema](/rdetoolkit/en/reference/run-report). For how to read them, see [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports). For how to investigate failures, see [Finding the cause of a failed run](/rdetoolkit/en/tutorials/debugging).

## Registering a log file for each tile

To register the processing log in RDE together with the data, use the built-in node `artifact_logger` in a `with` statement. Replace v1 processing that used `rdelogger.get_logger(name, file_path=...)` to write logs to `structured/` with this node.

```python
from rdetoolkit import flow
from rdetoolkit.nodes import artifact_logger
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    with artifact_logger(out, "process_log.txt", name="xrd") as logger:
        logger.info("processing %s", paths.rawfiles[0].name)
        ...
        logger.info("done")
```

When you run this flow, lines like the following are written to each tile's `structured/process_log.txt`. For the second and later tiles, each tile gets its own file, such as `divided/0001/structured/process_log.txt`.

```text
2026-11-21 11:01:20,823 - [xrd](INFO) - processing sample.csv
2026-11-21 11:01:21,997 - [xrd](INFO) - done
```

The arguments of `artifact_logger(out, filename, *, name=None, kind="struct", fmt=..., level=logging.DEBUG, mode="a", encoding="utf-8")` are as follows.

| Argument | Default | Meaning |
| --- | --- | --- |
| `filename` | (required) | A file name without a directory |
| `name` | The file name without its extension | The logger name |
| `kind` | `"struct"` | The output directory (such as `"logs"` or `"attachment"`) |
| `fmt` | The same format as v1's `get_logger` | The format of one line (in `logging.Formatter` form) |
| `level` | `logging.DEBUG` | The lowest level written to the file |
| `mode` | `"a"` | `"a"` appends to an existing file (the same as v1). `"w"` empties the file at the first record |
| `encoding` | `"utf-8"` | The character encoding of the file |

Only the logs recorded inside the `with` block are written to the file. When the block exits, the file handler is removed, so logs from another tile that uses the same logger do not mix in. If an exception occurs inside the block, the ERROR logs recorded while handling the exception are still written to the file. Like other nodes, the call is kept in the run record.

## How `get_logger` behaves


`rdetoolkit.rdelogger.get_logger` is a function that creates a logger, unchanged from v1. Use it for logs for checking that you do not register in the dataset.

- `name`: the name that identifies the logger. Usually you pass `__name__` to get a separate logger for each module.
- `level`: the default is `logging.DEBUG`. You can give `logging.INFO` and others.
- `file_path`: the path of the log file, as a string or a `Path` (a keyword argument). `get_logger` creates the directory right away, and the file is created at the first log output by `logging.FileHandler(delay=True)`.
- No duplicate handlers: when you call `get_logger` repeatedly, it removes the file handler that RDEToolKit added and registers it again, so handlers do not pile up. Other handlers stay as they are.
- With `file_path=None`: no handler is added. To output to standard output or elsewhere, set up a handler separately, for example with `logging.basicConfig()`.

The log format is `%(asctime)s - [%(name)s](%(levelname)s) - %(message)s`.

## Writing logs with a minimal get_logger setup

The following example records messages at INFO and above in `data/logs/structured_process.log`.

```python
import logging

from rdetoolkit.rdelogger import get_logger

logger = get_logger(__name__, file_path="data/logs/structured_process.log", level=logging.INFO)

logger.info("構造化処理を開始しました")
logger.warning("入力ファイルが不足しています")
```

`data/logs/structured_process.log` is created at the first log output, and lines like these are appended.

```text
2024-06-14 10:21:35,147 - [my_module](INFO) - 構造化処理を開始しました
2024-06-14 10:21:35,148 - [my_module](WARNING) - 入力ファイルが不足しています
```

## Using a get_logger logger inside a flow

Create the logger once at the top of the module and use it inside `@flow` and `@node` functions.

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.rdelogger import get_logger
from rdetoolkit.types import InputPaths, IterationInfo

logger = get_logger(__name__, file_path="data/logs/structured_process.log")


@flow
def pipeline(paths: InputPaths, iteration: IterationInfo) -> None:
    logger.info("タイル %d / %d を処理します", iteration.index + 1, iteration.total)
    for src in paths.rawfiles:
        logger.debug("入力ファイル: %s", src.name)


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    logger.info("実行結果: %s", report.status)
    if report.status != "success":
        raise SystemExit(1)
```

The Runner catches exceptions raised inside the `@flow` function and records them in `job.failed` and the RunReport, so you do not need to wrap code in `try` / `except` for logging. If you also want the exception in your own log, call `logger.exception()` and then re-raise the exception. `logger.exception()` adds the exception information automatically.

## Choosing log levels

| Level | Typical use |
| --- | --- |
| `DEBUG` | Detailed debug information. Use during development and verification |
| `INFO` | Progress and results of normal processing |
| `WARNING` | Something worth noting happened, but processing can continue |
| `ERROR` | An error that makes it hard to continue processing |
| `CRITICAL` | A serious failure that needs immediate action |

- In production, use `INFO` or `WARNING` as the baseline, and switch to `DEBUG` only when you need to investigate in detail.
- If you need log rotation or forwarding to an external system, add a handler from the standard `logging` module (such as `RotatingFileHandler`).

## Output to standard output

If you omit `file_path`, no file handler is registered. To output to standard output, set up a handler with `logging.basicConfig()` and then call `get_logger`.

```python
import logging

from rdetoolkit.rdelogger import get_logger

logging.basicConfig(level=logging.INFO)
logger = get_logger(__name__)

logger.info("コンソールにログを出力します")
```

## FAQ

**Q. If I initialize the same logger many times, is the output duplicated?**
A. No. `get_logger` removes the file handler that RDEToolKit added and registers it again, so the output is not duplicated.

**Q. What happens if the directory of `file_path` does not exist?**
A. `get_logger` creates the directory. The file is created at the first log output.

**Q. Which one should I use to register logs in RDE?**
A. Use `artifact_logger`. It writes to the tile's output directory, so the log is registered together with the data. Logs written to `data/logs/` with `get_logger` are not registered.

**Q. Why is there no `rdesys_*.log` with the flow entry point?**
A. The flow entry point writes the run record to `run_report_*.json` and `events_*.jsonl`. Only the v1 entry point writes `rdesys_*.log`.

## Next steps

- [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports)
- [How to handle errors](/rdetoolkit/en/usage/structured_process/errorhandling)
- [Supported directory structure](/rdetoolkit/en/usage/structured_process/directory)
