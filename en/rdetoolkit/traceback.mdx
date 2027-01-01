---
title: rdetoolkit.traceback
slug: rdetoolkit/traceback
---

`rdetoolkit.traceback` handles the settings of the formatted traceback carried over from v1. When a structuring process fails, it formats the traceback written to standard error into a short form. Configure it with the `traceback:` section of the v1 configuration file, or with the environment variables `TRACE_VERBOSE` / `TRACE_FORMAT`. In v2, this feature behaves the same and remains for compatibility.

To investigate the cause of a failure, or to hand a failure to an AI agent, use `rdetoolkit report explain` and `rdetoolkit report diagnose --json` instead of this traceback. For when to use which, see [Investigate a failed run](/rdetoolkit/en/tutorials/debugging) and [Traceback compatibility](/rdetoolkit/en/usage/structured_process/traceback).

Only the v1 entry point `run(custom_dataset_function=...)` writes this traceback. The flow entry point (`run(flow=...)`, `rdetoolkit run REF`) does not. Also, writing `traceback:` in a v2 `rdeconfig.yaml` at the project root causes E1002.

The formatter is in [formatter](</rdetoolkit/en/rdetoolkit/traceback/formatter>), and masking of sensitive information is in [masking](</rdetoolkit/en/rdetoolkit/traceback/masking>).

---

## `TracebackSettings` [#src.rdetoolkit.models.config.TracebackSettings]

```python
class TracebackSettings()
```

TracebackSettings is a configuration model for compact stacktrace formatting.

This class defines configuration options for the LLM/AI-friendly traceback formatting system,
providing control over output format, detail level, and security settings.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | `bool` | Enable compact traceback formatting. Default is False. |
| `format` | `str` | Output format. Options: "compact", "python", "duplex". Default is "duplex" |
| `include_context` | `bool` | Include source code context in traceback. Default is True. |
| `include_locals` | `bool` | Include local variables in traceback. Default is False. |
| `include_env` | `bool` | Include environment information in traceback. Default is False. |
| `max_locals_size` | `int` | Maximum size for local variable representation (UTF-8 bytes). Default is 512. |
| `sensitive_patterns` | `list[str]` | Custom patterns for sensitive information masking. Default is empty. |

### `enabled` [#src.rdetoolkit.models.config.TracebackSettings.enabled]

```python
enabled: bool = Field(default=False, description='Enable compact traceback formatting')
```

### `format` [#src.rdetoolkit.models.config.TracebackSettings.format]

```python
format: str = Field(default='duplex', description='Output format: compact, python, duplex')
```

### `include_context` [#src.rdetoolkit.models.config.TracebackSettings.include_context]

```python
include_context: bool = Field(default=False, description='Include source code context')
```

### `include_env` [#src.rdetoolkit.models.config.TracebackSettings.include_env]

```python
include_env: bool = Field(default=False, description='Include environment info')
```

### `include_locals` [#src.rdetoolkit.models.config.TracebackSettings.include_locals]

```python
include_locals: bool = Field(default=False, description='Include local variables')
```

### `max_locals_size` [#src.rdetoolkit.models.config.TracebackSettings.max_locals_size]

```python
max_locals_size: int = Field(default=512, description='Max size for locals (UTF-8 bytes)')
```

### `sensitive_patterns` [#src.rdetoolkit.models.config.TracebackSettings.sensitive_patterns]

```python
sensitive_patterns: list[str] = Field(default_factory=list, description='Custom sensitive patterns')
```

### `validate_format` *classmethod* [#src.rdetoolkit.models.config.TracebackSettings.validate_format]

```python
def validate_format(cls, v: str) -> str
```

Validate format field to only allow valid output formats.

### `validate_max_locals_size` *classmethod* [#src.rdetoolkit.models.config.TracebackSettings.validate_max_locals_size]

```python
def validate_max_locals_size(cls, v: int) -> int
```

Validate max_locals_size to ensure it's a positive integer.

Provide distinct error messages for negative and zero values so tests
and callers can distinguish invalid input (negative) from non-positive
but specific boundary (zero).

---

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
