---
title: rdetoolkit.validation
slug: rdetoolkit/validation
---

`rdetoolkit.validation` は `invoice.json` を `invoice.schema.json` に照らして検証し、`metadata.json` をメタデータ定義に照らして検証します。v2 では実装が内部モジュールへ移り、このモジュールは同じ名前で再エクスポートしています。CLI の `rdetoolkit validate` のサブコマンド(`validate invoice`、`validate metadata` など)も同じ検証を行います。

---

## `InvoiceValidator` [#src.rdetoolkit.validation.InvoiceValidator]

```python
class InvoiceValidator(schema_path: str | Path)
```

### `pre_basic_info_schema` [#src.rdetoolkit.validation.InvoiceValidator.pre_basic_info_schema]

```python
pre_basic_info_schema
```

### `schema` [#src.rdetoolkit.validation.InvoiceValidator.schema]

```python
schema
```

### `schema_path` [#src.rdetoolkit.validation.InvoiceValidator.schema_path]

```python
schema_path
```

### `validate` [#src.rdetoolkit.validation.InvoiceValidator.validate]

```python
def validate(
    self,
    *,
    path: str | Path | None = None,
    obj: Mapping[str, Any] | None = None,
    preserve_none_values: bool = False,
) -> dict[str, Any]
```

---

## `invoice_validate` [#src.rdetoolkit.validation.invoice_validate]

```python
def invoice_validate(path: str | Path, schema: str | Path) -> None
```

---

## `MetadataValidator` [#src.rdetoolkit.validation.MetadataValidator]

```python
class MetadataValidator()
```

### `schema` [#src.rdetoolkit.validation.MetadataValidator.schema]

```python
schema
```

### `validate` [#src.rdetoolkit.validation.MetadataValidator.validate]

```python
def validate(
    self,
    *,
    path: str | Path | None = None,
    json_obj: dict[str, Any] | None = None,
) -> dict[str, Any]
```

---

## `metadata_validate` [#src.rdetoolkit.validation.metadata_validate]

```python
def metadata_validate(path: str | Path) -> None
```

---

## `MetadataDefinitionValidator` [#src.rdetoolkit.validation.MetadataDefinitionValidator]

```python
class MetadataDefinitionValidator()
```

### `schema` [#src.rdetoolkit.validation.MetadataDefinitionValidator.schema]

```python
schema
```

### `validate` [#src.rdetoolkit.validation.MetadataDefinitionValidator.validate]

```python
def validate(
    self,
    *,
    path: str | Path | None = None,
    json_obj: dict[str, Any] | None = None,
) -> dict[str, Any]
```
