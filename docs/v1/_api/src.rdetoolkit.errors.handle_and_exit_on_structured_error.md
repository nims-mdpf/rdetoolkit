## `handle_and_exit_on_structured_error` [#src.rdetoolkit.errors.handle_and_exit_on_structured_error]

```python
def handle_and_exit_on_structured_error(
    e: StructuredError,
    logger: logging.Logger,
    config: Config | None = None,
) -> None
```

Catch StructuredError and write to log file.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `e` | `StructuredError` | StructuredError instance | *required* |
| `logger` | `logging.Logger` | Logger instance | *required* |
| `config` | `Config \| None` | Optional configuration object whose ``traceback`` attribute (``TracebackSettings``) determines how traceback text is produced when ``e.traceback_info`` is missing. If None, traceback settings are resolved from environment variables (fallback behavior) | `None` |
