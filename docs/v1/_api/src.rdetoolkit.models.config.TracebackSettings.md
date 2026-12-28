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
