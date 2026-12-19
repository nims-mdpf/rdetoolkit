---
title: rdetoolkit.validation
slug: rdetoolkit/validation
---

`rdetoolkit.validation` は `invoice.json` を `invoice.schema.json` に照らして検証し、`metadata.json` をメタデータ定義に照らして検証します。v2 では実装が内部モジュールへ移り、このモジュールは同じ名前で再エクスポートしています。CLI の `rdetoolkit validate` のサブコマンド(`validate invoice`、`validate metadata` など)も同じ検証を行います。

---

<include>/_api/src.rdetoolkit.validation.InvoiceValidator.md</include>

---

<include>/_api/src.rdetoolkit.validation.invoice_validate.md</include>

---

<include>/_api/src.rdetoolkit.validation.MetadataValidator.md</include>

---

<include>/_api/src.rdetoolkit.validation.metadata_validate.md</include>

---

<include>/_api/src.rdetoolkit.validation.MetadataDefinitionValidator.md</include>
