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
