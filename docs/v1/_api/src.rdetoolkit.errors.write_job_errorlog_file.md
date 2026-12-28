## `write_job_errorlog_file` [#src.rdetoolkit.errors.write_job_errorlog_file]

```python
def write_job_errorlog_file(
    code: int,
    message: str,
    *,
    filename: str = 'job.failed',
) -> None
```

Write the error log to a file.

This function writes the given error code and message to a specified file.
The file will be saved in a directory determined by `StorageDir.get_datadir(False)`.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `code` | `int` | The error code to be written to the log file. | *required* |
| `message` | `str` | The error message to be written to the log file. | *required* |
| `filename` | `str` | The name of the file to which the error log will be written. Defaults to "job.failed". | `'job.failed'` |

**Example:**

```python
write_job_errorlog_file(404, 'Not Found', filename='error.log')
```
