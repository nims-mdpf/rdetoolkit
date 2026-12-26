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
