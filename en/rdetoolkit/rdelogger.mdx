---
title: rdetoolkit.rdelogger
slug: rdetoolkit/rdelogger
---

`rdetoolkit.rdelogger` provides logger retrieval and logging helpers. On every run, the v1 entry point `run(custom_dataset_function=...)` uses this module to create `data/logs/rdesys_<timestamp>.log`. For where logs are written, see [Logging with get_logger](/rdetoolkit/en/usage/logging).

---

## `get_logger` [#src.rdetoolkit.rdelogger.get_logger]

```python
def get_logger(
    name: str,
    *,
    file_path: RdeFsPath | None = None,
    level: int = logging.DEBUG,
) -> logging.Logger
```

Creates and configures a logger using Python's built-in logging module.

This function creates a logger identified by `name`, sets its logging level, and, if a file
path is provided, adds a file handler with lazy file creation to output log messages to that file.
If a file path is provided, file handlers previously added by this function are replaced to
prevent handler accumulation, while preserving other handlers attached to the logger.
The default logging level is DEBUG, but it can be modified via the `level` parameter.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `name` | `str` | The name of the logger (typically the module name, e.g. __name__). | *required* |
| `file_path` | `Optional[RdeFsPath]` | The file path where log messages will be written. If not provided, log output will be directed to the standard output. Defaults to None. | `None` |
| `level` | `int` | The logging level to set for the logger and its handlers, such as logging.DEBUG or logging.INFO. Defaults to logging.DEBUG. | `logging.DEBUG` |

**Returns:**

| Type | Description |
| --- | --- |
| `logging.Logger` | logging.Logger: A configured logger instance. |

**Example:**

```python
from rdetoolkit import rdelogger
import logging

# Create a logger with the default DEBUG level.
logger = rdelogger.get_logger(__name__, "data/logs/rdesys.log")
logger.debug('This is a debug message.')

# Create a logger with a custom logging level (INFO).
logger_info = rdelogger.get_logger(__name__, "data/logs/rdesys.log", level=logging.INFO)
logger_info.info('This is an info message.')
```

---

## `CustomLog` [#src.rdetoolkit.rdelogger.CustomLog]

```python
class CustomLog(name: str = 'rdeuser')
```

The CustomLog class is a class for writing custom logs to a user's log file.

To create an instance of this class, call `CustomLog` with the module name as an argument.
Then, by calling the `get_log` method, you can get a logger for writing logs.

**Example:**

```python
logger = CustomLog(__name__).get_log()

# If you do not want to write a log, pass `False` as an argument to the `get_log` method.
logger = CustomLog(__name__).get_log(False)

#In the above code, a logger is generated, but no log is written.
```

### `logger` [#src.rdetoolkit.rdelogger.CustomLog.logger]

```python
logger = logger
```

### `get_logger` [#src.rdetoolkit.rdelogger.CustomLog.get_logger]

```python
def get_logger(self, needlogs: bool = True) -> Logger
```

Retrieves the logger instance.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `needlogs` | `bool` | Indicates whether logs are needed. Defaults to True. | `True` |

**Returns:**

| Type | Description |
| --- | --- |
| `Logger` | The logger instance. |

---

## `log_decorator` [#src.rdetoolkit.rdelogger.log_decorator]

```python
def log_decorator() -> Callable
```

A decorator function that logs the start and end of a decorated function.

**Returns:**

| Type | Description |
| --- | --- |
| `Callable` | The decorated function. |

**Example:**

```python
@log_decorator()
def my_function():
    print("Hello, World!")
my_function()
# Output:
# my_function     --> Start
# Hello, World!
# my_function     <-- End
```

---

## `generate_log_timestamp` [#src.rdetoolkit.rdelogger.generate_log_timestamp]

```python
def generate_log_timestamp() -> str
```

Generate a filesystem-safe timestamp string for log filenames.

Returns a timestamp string in the format YYYYMMDD_HHMMSS that can be
safely used in filenames across different operating systems.

**Returns:**

| Type | Description |
| --- | --- |
| `str` | Timestamp string in format YYYYMMDD_HHMMSS (e.g., "20260106_092845") |

**Example:**

\>\>\> timestamp = generate_log_timestamp()
\>\>\> timestamp  # doctest: +SKIP
'20260106_092845'
