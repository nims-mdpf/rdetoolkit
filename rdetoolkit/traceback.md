---
title: rdetoolkit.traceback
slug: rdetoolkit/traceback
---

`rdetoolkit.traceback` は、v1 から続く整形トレースバックの設定を扱います。構造化処理が失敗したとき、標準エラー出力へ出すトレースバックを短い形式に整えます。設定は v1 の設定ファイルの `traceback:` セクションか、環境変数 `TRACE_VERBOSE` / `TRACE_FORMAT` で行います。v2 でもこの機能の動作は変わらず、互換のために残っています。

失敗の原因を調べるときや、AI エージェントに渡すときは、このトレースバックではなく `rdetoolkit report explain` と `rdetoolkit report diagnose --json` を使ってください。使い分けは [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging) と [トレースバックの互換性](/rdetoolkit/usage/structured_process/traceback) を参照してください。

このトレースバックを出すのは v1 の入口 `run(custom_dataset_function=...)` だけです。flow の入口(`run(flow=...)`、`rdetoolkit run REF`)は出力しません。また、プロジェクト直下の v2 形式 `rdeconfig.yaml` に `traceback:` を書くと E1002 になります。

整形器は [formatter](</rdetoolkit/rdetoolkit/traceback/formatter>)、機密情報のマスクは [masking](</rdetoolkit/rdetoolkit/traceback/masking>) にあります。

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
