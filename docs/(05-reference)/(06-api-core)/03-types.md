---
title: rdetoolkit.types
slug: rdetoolkit/types
---

`rdetoolkit.types` は v2 のスキーマ型をまとめたモジュールです。flow の引数に型注釈として書くと Runner が値を注入する 5 つの予約型(`InputPaths`、`OutputContext`、`RdeConfig`、`InvoiceData`、`IterationInfo`)と、設定モデル `RdeConfig` の子モデルを定義しています。注入の規則は [予約型と依存性注入](/concepts/reserved-types)、設定項目の一覧は [設定ファイル仕様](<../03-config.mdx>) にあります。

`RunContext`、`RunReport`、`Event`、`EventSink`、`NodeCallRecord`、`TypeSummary` もこのモジュールから import できます。`RunReport` と `Event` / `EventSink` は [rdetoolkit.report](<./09-report.mdx>) で説明しています。

`OutputContext` は Runner や `OutputContext.from_resource_paths()` が作ります。コンストラクタを直接呼ぶことはできません。

---

<include>/_api/src.rdetoolkit.types.InputPaths.md</include>

---

<include>/_api/src.rdetoolkit.types.OutputContext.md</include>

---

<include>/_api/src.rdetoolkit.types.OutputKind.md</include>

---

<include>/_api/src.rdetoolkit.types.Metadata.md</include>

---

<include>/_api/src.rdetoolkit.types.InvoiceData.md</include>

---

<include>/_api/src.rdetoolkit.types.IterationInfo.md</include>

---

<include>/_api/src.rdetoolkit.types.RdeConfig.md</include>

---

<include>/_api/src.rdetoolkit.types.V2SystemSettings.md</include>

---

<include>/_api/src.rdetoolkit.types.V2ExecutionSettings.md</include>

---

<include>/_api/src.rdetoolkit.types.V2RecordingSettings.md</include>

---

<include>/_api/src.rdetoolkit.types.V2SmartTableSettings.md</include>

---

<include>/_api/src.rdetoolkit.types.V2MultiDataTileSettings.md</include>

`V2MultiDataTileSettings` と `RdeConfig.multidata_tile` は develop/v2 の未リリース分(#597)で追加されたもので、PyPI の 2.0.0rc1 にはありません。

---

<include>/_api/src.rdetoolkit.types.RunContext.md</include>

---

<include>/_api/src.rdetoolkit.types.NodeCallRecord.md</include>

---

<include>/_api/src.rdetoolkit.types.TypeSummary.md</include>
