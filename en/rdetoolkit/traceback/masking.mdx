---
title: rdetoolkit.traceback.masking
slug: rdetoolkit/traceback/masking
---

`rdetoolkit.traceback.masking` defines `SecretsSanitizer`, which removes sensitive information such as passwords and tokens from a formatted traceback. You can add patterns to mask with `TracebackSettings.sensitive_patterns`.

`SecretsSanitizer` matches variable names only. It does not hide values in exception messages, source lines, or file names. Check the output yourself before you pass it to anyone outside.

---

## `SecretsSanitizer` [#src.rdetoolkit.traceback.masking.SecretsSanitizer]

```python
class SecretsSanitizer(custom_patterns: list[str] | None = None)
```

Masks sensitive information in traceback data.

This class provides functionality to detect and mask sensitive
information like passwords, tokens, and API keys in variable names
and values.

### `compiled_patterns` [#src.rdetoolkit.traceback.masking.SecretsSanitizer.compiled_patterns]

```python
compiled_patterns = [(re.compile(pattern)) for pattern in (self.patterns)]
```

### `default_patterns` [#src.rdetoolkit.traceback.masking.SecretsSanitizer.default_patterns]

```python
default_patterns = ['(?i)password', '(?i)passwd', '(?i)pwd', '(?i)token', '(?i)secret', '(?i)apikey', '(?i)api_key', '(?i)auth', '(?i)session', '(?i)cookie', '( ...
```

### `mask_string` [#src.rdetoolkit.traceback.masking.SecretsSanitizer.mask_string]

```python
mask_string: str = '***'
```

### `patterns` [#src.rdetoolkit.traceback.masking.SecretsSanitizer.patterns]

```python
patterns = self.default_patterns.copy()
```

### `check_mask` [#src.rdetoolkit.traceback.masking.SecretsSanitizer.check_mask]

```python
def check_mask(self, variable_name: str) -> bool
```

Check if a variable name should be masked.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `variable_name` | `str` | The name of the variable to check. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | True if the variable name should be masked, False otherwise. |

### `mask_dict` [#src.rdetoolkit.traceback.masking.SecretsSanitizer.mask_dict]

```python
def mask_dict(self, data: dict[str, Any]) -> dict[str, str]
```

Mask all sensitive values in a dictionary.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `data` | `dict[str, Any]` | Dictionary of variable names to values. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, str]` | dict[str, str]: Dictionary of variable names to masked values. |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If the input is not a dictionary. |

### `mask_value` [#src.rdetoolkit.traceback.masking.SecretsSanitizer.mask_value]

```python
def mask_value(self, variable_name: str, value: Any) -> str
```

Mask a value if the variable name indicates sensitive data.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `variable_name` | `str` | The name of the variable to mask. | *required* |
| `value` | `Any` | The value to mask. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The masked value. |

### `process_locals` [#src.rdetoolkit.traceback.masking.SecretsSanitizer.process_locals]

```python
def process_locals(
    self,
    frame_locals: dict[str, Any],
    max_size: int = 50,
) -> dict[str, str]
```

Process frame locals with masking and truncation.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `frame_locals` | `dict[str, Any]` | Dictionary of variable names to values. | *required* |
| `max_size` | `int` | Maximum size for each value in UTF-8 bytes. | `50` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, str]` | dict[str, str]: Dictionary of variable names to truncated string values. |

### `truncate_value` [#src.rdetoolkit.traceback.masking.SecretsSanitizer.truncate_value]

```python
def truncate_value(self, value: str, max_size: int) -> str
```

Truncate a string value to fit within max_size.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `str` | The string value to truncate. | *required* |
| `max_size` | `int` | The maximum size of the truncated string. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The truncated string value. |
