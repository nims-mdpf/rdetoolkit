---
title: rdetoolkit.traceback.formatter
slug: rdetoolkit/traceback/formatter
---

`rdetoolkit.traceback.formatter` defines `CompactTraceFormatter`, which formats an exception in the `compact`, `python`, or `duplex` format. For configuration, see [rdetoolkit.traceback](</rdetoolkit/en/rdetoolkit/traceback>).

---

## `CompactTraceFormatter` [#src.rdetoolkit.traceback.formatter.CompactTraceFormatter]

```python
class CompactTraceFormatter(config: TracebackSettings | None = None)
```

Formats exception traceback in compact format, machine-readable format.

This formatter generates strucured stacktraces optimized for LLMs
consumptions while maintaining human readability through key=value pairs.

### `config` [#src.rdetoolkit.traceback.formatter.CompactTraceFormatter.config]

```python
config = config or TracebackSettings()
```

### `masker` [#src.rdetoolkit.traceback.formatter.CompactTraceFormatter.masker]

```python
masker = SecretsSanitizer(custom_patterns=(self.config.sensitive_patterns))
```

### `format` [#src.rdetoolkit.traceback.formatter.CompactTraceFormatter.format]

```python
def format(self, exc: Exception) -> str
```

Format an exceptino into compact stacktrace format.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `exc` | `Exception` | The exception to format. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | Formatted stacktrace string wrapped in \<STACKTRACE\> sentinels. |
