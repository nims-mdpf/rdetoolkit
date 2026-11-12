---
title: Logging with get_logger
slug: usage/logging
sidebar:
  label: Log output
---

## About this document

This page explains the kinds of logs that RDEToolKit writes to `data/logs/` on every run, and how to keep your own logs in a file from structuring processing with `rdetoolkit.rdelogger.get_logger`.

## Logs that RDEToolKit writes

On every run, the Runner writes the following files to `data/logs/`.

| File | Content | Entry points that write it |
| --- | --- | --- |
| `events_<run_id>.jsonl` | Events during the run (start and end of the run, tiles, and nodes, plus warnings), one JSON object per line | The flow entry point and the v1 entry point |
| `run_report_<run_id>.json` | The RunReport with the run result (status, the result of each tile, warnings, errors) | The flow entry point and the v1 entry point |
| `iterations/iteration_<N>.json` | Detailed result of each tile | The flow entry point and the v1 entry point |
| `rdesys_<timestamp>.log` | System log in the same format as v1 | The v1 entry point only |

`<run_id>` is an ID assigned to each run. The `events_*.jsonl` and `run_report_*.json` of the same run share the same ID.

The flow entry point (`workflows.run(flow=...)`, `python -m rdetoolkit run --flow ...`) does not create `rdesys_*.log`. Check how the run went in `run_report_*.json` and `events_*.jsonl`. Only the v1 entry point (`workflows.run(custom_dataset_function=...)`) writes `rdesys_<timestamp>.log`, for compatibility with v1.

### Across runs

- `job.failed`, `run_report_*.json`, and `events_*.jsonl` remain across runs. Each run gets its own files, so they do not mix with the records of earlier runs.
- `iterations/` is emptied when tile processing starts. It holds only the content of the last run.

### Event log limit

`events_<run_id>.jsonl` is limited to 64 MiB per run. When the limit is exceeded, the warning W1002 (`EventsLogTruncated`) is recorded once, and from then on only node-level events are left out. Run-level and tile-level events and warnings remain.

The event log is a sequence of lines like these.

```json
{"schema_version": "1", "run_id": "ced394c2...", "name": "iteration.started", "timestamp": 1794413701.31, "node_id": null, "payload": {"iteration_index": 0}}
{"schema_version": "1", "run_id": "ced394c2...", "name": "node.completed", "timestamp": 1794413701.31, "node_id": "rdetoolkit.nodes.io.read_text", "payload": {"call_id": "rdetoolkit.nodes.io.read_text#1", "duration_ms": 0.58}}
```

For the RunReport and event fields, see [RunReport / events schema](/reference/run-report). For how to read them, see [Inspecting and reproducing run results](/usage/run-reports).

## How `get_logger` behaves

To keep your own logs inside structuring processing, use `rdetoolkit.rdelogger.get_logger`. This function is unchanged from v1.

- `name`: the name that identifies the logger. Usually you pass `__name__` to get a separate logger for each module.
- `level`: the default is `logging.DEBUG`. You can give `logging.INFO` and others.
- `file_path`: the path of the log file, as a string or a `Path` (a keyword argument). `get_logger` creates the directory right away, and the file is created at the first log output by `logging.FileHandler(delay=True)`.
- No duplicate handlers: when you call `get_logger` repeatedly, it removes the file handler that RDEToolKit added and registers it again, so handlers do not pile up. Other handlers stay as they are.
- With `file_path=None`: no handler is added. To output to standard output or elsewhere, set up a handler separately, for example with `logging.basicConfig()`.

The log format is `%(asctime)s - [%(name)s](%(levelname)s) - %(message)s`.

## 1. Write logs with a minimal setup

The following example records messages at INFO and above in `data/logs/structured_process.log`.

```python
import logging

from rdetoolkit.rdelogger import get_logger

logger = get_logger(__name__, file_path="data/logs/structured_process.log", level=logging.INFO)

logger.info("Structuring processing started")
logger.warning("Input files are missing")
```

`data/logs/structured_process.log` is created at the first log output, and lines like these are appended.

```text
2024-06-14 10:21:35,147 - [my_module](INFO) - Structuring processing started
2024-06-14 10:21:35,148 - [my_module](WARNING) - Input files are missing
```

## 2. Write logs inside a flow

Create the logger once at the top of the module and use it inside `@flow` and `@node` functions.

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.rdelogger import get_logger
from rdetoolkit.types import InputPaths, IterationInfo

logger = get_logger(__name__, file_path="data/logs/structured_process.log")


@flow
def pipeline(paths: InputPaths, info: IterationInfo) -> None:
    logger.info("Processing tile %d / %d", info.index + 1, info.total)
    for src in paths.rawfiles:
        logger.debug("Input file: %s", src.name)


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    logger.info("Run result: %s", report.status)
    if report.status != "success":
        raise SystemExit(1)
```

The Runner catches exceptions raised inside the `@flow` function and records them in `job.failed` and the RunReport, so you do not need to wrap code in `try` / `except` for logging. If you also want the exception in your own log, call `logger.exception()` and then re-raise the exception. `logger.exception()` adds the exception information automatically.

## 3. Log levels and operating tips

| Level | Typical use |
| --- | --- |
| `DEBUG` | Detailed debug information. Use during development and verification |
| `INFO` | Progress and results of normal processing |
| `WARNING` | Something worth noting happened, but processing can continue |
| `ERROR` | An error that makes it hard to continue processing |
| `CRITICAL` | A serious failure that needs immediate action |

- In production, use `INFO` or `WARNING` as the baseline, and switch to `DEBUG` only when you need to investigate in detail.
- If you need log rotation or forwarding to an external system, add a handler from the standard `logging` module (such as `RotatingFileHandler`).

## 4. Output to standard output

If you omit `file_path`, no file handler is registered. To output to standard output, set up a handler with `logging.basicConfig()` and then call `get_logger`.

```python
import logging

from rdetoolkit.rdelogger import get_logger

logging.basicConfig(level=logging.INFO)
logger = get_logger(__name__)

logger.info("Writing logs to the console")
```

## 5. FAQ

**Q. If I initialize the same logger many times, is the output duplicated?**
A. No. `get_logger` removes the file handler that RDEToolKit added and registers it again, so the output is not duplicated.

**Q. What happens if the directory of `file_path` does not exist?**
A. `get_logger` creates the directory. The file is created at the first log output.

**Q. Why is there no `rdesys_*.log` with the flow entry point?**
A. The flow entry point writes the run record to `run_report_*.json` and `events_*.jsonl`. Only the v1 entry point writes `rdesys_*.log`.

## Next steps

- [Inspecting and reproducing run results](/usage/run-reports)
- [How to handle errors](/usage/structured_process/errorhandling)
- [Supported directory structure](/usage/structured_process/directory)
