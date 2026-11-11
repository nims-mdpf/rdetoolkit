## `get_traceback_settings_from_env` [#src.rdetoolkit.config.get_traceback_settings_from_env]

```python
def get_traceback_settings_from_env() -> TracebackSettings | None
```

Get TracebackSettings from environment variables.

Reads TRACE_VERBOSE environment variable and creates TracebackSettings.
TRACE_VERBOSE can contain comma-separated values: context, locals, env
TRACE_FORMAT can specify output format: compact, python, duplex

Special values:
- TRACE_VERBOSE="" (empty): Disabled (returns None)
- TRACE_VERBOSE="off" or "false": Explicitly disabled (returns disabled settings)
- TRACE_VERBOSE="context,locals": Enabled with specified options

**Returns:**

| Type | Description |
| --- | --- |
| `TracebackSettings \| None` | TracebackSettings configured from environment, or None if not set. |
