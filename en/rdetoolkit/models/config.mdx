---
title: rdetoolkit.models.config
slug: rdetoolkit/models/config
---

`rdetoolkit.models.config` defines the v1 configuration model `Config`. The v1 entry point `run(custom_dataset_function=..., config=...)` accepts this model as is. The v2 Runner converts it to `RdeConfig` before using it. The field mapping is in [Configuration file specification](</rdetoolkit/en/reference/config>).

`Config` accepts unknown keys (`extra="allow"`). The v2 `RdeConfig` rejects unknown keys.

---

## `Config` [#src.rdetoolkit.models.config.Config]

```python
class Config()
```

The configuration class used in RDEToolKit.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `system` | `SystemSettings` | System related settings. |
| `multidata_tile` | `MultiDataTileSettings \| None` | MultiDataTile related settings. |
| `smarttable` | `SmartTableSettings \| None` | SmartTable related settings. |
| `excel_invoice` | `ExcelInvoiceSettings \| None` | ExcelInvoice related settings. |

### `multidata_tile` [#src.rdetoolkit.models.config.Config.multidata_tile]

```python
multidata_tile: MultiDataTileSettings | None = Field(default_factory=MultiDataTileSettings, description='MultiDataTile related settings')
```

### `smarttable` [#src.rdetoolkit.models.config.Config.smarttable]

```python
smarttable: SmartTableSettings | None = Field(default=None, description='SmartTable related settings')
```

### `system` [#src.rdetoolkit.models.config.Config.system]

```python
system: SystemSettings = Field(default_factory=SystemSettings, description='System related settings')
```

### `traceback` [#src.rdetoolkit.models.config.Config.traceback]

```python
traceback: TracebackSettings | None = Field(default=None, description='Traceback formatting settings')
```

---

## `SystemSettings` [#src.rdetoolkit.models.config.SystemSettings]

```python
class SystemSettings()
```

SystemSettings is a configuration model for the RDEtoolkit system settings.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `extended_mode` | `str \| None` | The mode to run the RDEtoolkit in. Options include 'rdeformat' and 'MultiDataTile'. Default is None. |
| `save_raw` | `bool` | Indicates whether to automatically save raw data to the raw directory. Default is False. |
| `save_nonshared_raw` | `bool` | Indicates whether to save nonshared raw data. If True, non-shared raw data will be saved. Default is True. |
| `save_thumbnail_image` | `bool` | Indicates whether to automatically save the main image to the thumbnail directory. Default is False. |
| `magic_variable` | `bool` | A feature where specifying '$\{filename\}' as the data name results in the filename being transcribed as the data name. Default is False. |
| `save_invoice_to_structured` | `bool` | Indicates whether to store invoice.json under the structured directory. Default is False. |
| `feature_description` | `bool` | Automatically transfer metadata fields marked with '_feature' to the invoice description. Default is True. |

### `extended_mode` [#src.rdetoolkit.models.config.SystemSettings.extended_mode]

```python
extended_mode: str | None = Field(default=None, description='The mode to run the RDEtoolkit in. select: rdeformat, MultiDataTile')
```

### `feature_description` [#src.rdetoolkit.models.config.SystemSettings.feature_description]

```python
feature_description: bool = Field(default=True, description="Automatically transfer metadata fields marked with '_feature' to the invoice description.")
```

### `magic_variable` [#src.rdetoolkit.models.config.SystemSettings.magic_variable]

```python
magic_variable: bool = Field(default=False, description="The feature where specifying '${filename}' as the data name results in the filename being transcribed a ...
```

### `save_invoice_to_structured` [#src.rdetoolkit.models.config.SystemSettings.save_invoice_to_structured]

```python
save_invoice_to_structured: bool = Field(default=False, description='Store invoice.json inside the structured directory after processing.')
```

### `save_nonshared_raw` [#src.rdetoolkit.models.config.SystemSettings.save_nonshared_raw]

```python
save_nonshared_raw: bool = Field(default=True, description='Specifies whether to save nonshared raw data. If True, non-shared raw data will be saved.')
```

### `save_raw` [#src.rdetoolkit.models.config.SystemSettings.save_raw]

```python
save_raw: bool = Field(default=False, description='Auto Save raw data to the raw directory')
```

### `save_thumbnail_image` [#src.rdetoolkit.models.config.SystemSettings.save_thumbnail_image]

```python
save_thumbnail_image: bool = Field(default=False, description='Auto Save main image to the thumbnail directory')
```

### `validate_extended_mode` *classmethod* [#src.rdetoolkit.models.config.SystemSettings.validate_extended_mode]

```python
def validate_extended_mode(cls, v: str | None) -> str | None
```

Validate extended_mode to only allow exact matches for 'rdeformat' and 'MultiDataTile'.

---

## `MultiDataTileSettings` [#src.rdetoolkit.models.config.MultiDataTileSettings]

```python
class MultiDataTileSettings()
```

MultiDataTileSettings is a configuration model for MultiDataTile processing.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `ignore_errors` | `bool` | Continue with the next tile when one tile fails. Default is False. |
| `order` | `str` | Tile numbering order. ``"name"`` (default) sorts the input files by name; ``"filesystem"`` keeps the order in which ``Path.glob("*")`` lists ``inputdata/``. The filesystem order depends on the filesystem and is not guaranteed to be stable across machines. |

### `ignore_errors` [#src.rdetoolkit.models.config.MultiDataTileSettings.ignore_errors]

```python
ignore_errors: bool = Field(default=False, description='If true, errors encountered during processing will be ignored, and the process will continue without sto ...
```

### `order` [#src.rdetoolkit.models.config.MultiDataTileSettings.order]

```python
order: MultiDataTileOrder = Field(default='name', description="Tile numbering order: 'name' sorts input files by name, 'filesystem' keeps the directory listing  ...
```

---

## `SmartTableSettings` [#src.rdetoolkit.models.config.SmartTableSettings]

```python
class SmartTableSettings()
```

SmartTableSettings is a configuration model for SmartTable processing.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `save_table_file` | `bool` | Save original SmartTable file (smarttable_*.xlsx/csv/tsv) to raw/nonshared_raw directories. Default is False. |

### `save_table_file` [#src.rdetoolkit.models.config.SmartTableSettings.save_table_file]

```python
save_table_file: bool = Field(default=False, description='Save original SmartTable file (smarttable_*.xlsx/csv/tsv) to raw/nonshared_raw directories')
```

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
