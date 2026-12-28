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
