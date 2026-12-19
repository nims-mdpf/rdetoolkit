---
title: rdetoolkit.models.rde2types
slug: rdetoolkit/models/rde2types
---

`rdetoolkit.models.rde2types` は v1 のコールバックが受け取るパス型を定義します。v1 の入口 `run(custom_dataset_function=...)` のコールバックは `(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath)` か、両者をまとめた `RdeDatasetPaths` を受け取ります。v2 の flow では、これに代わって予約型 `InputPaths` と `OutputContext` を使います([rdetoolkit.types](<../(06-api-core)/03-types.md>))。

`RdeOutputResourcePath` の `smarttable_rowfile=` 引数は `smarttable_rawfile` の非推奨エイリアスです。

---

<include>/_api/src.rdetoolkit.models.rde2types.RdeInputDirPaths.md</include>

---

<include>/_api/src.rdetoolkit.models.rde2types.RdeOutputResourcePath.md</include>

---

<include>/_api/src.rdetoolkit.models.rde2types.RdeDatasetPaths.md</include>

---

<include>/_api/src.rdetoolkit.models.rde2types.RdeFormatFlags.md</include>

---

<include>/_api/src.rdetoolkit.models.rde2types.Name.md</include>

---

<include>/_api/src.rdetoolkit.models.rde2types.Schema.md</include>

---

<include>/_api/src.rdetoolkit.models.rde2types.MetadataDefJson.md</include>

---

<include>/_api/src.rdetoolkit.models.rde2types.ValueUnitPair.md</include>
