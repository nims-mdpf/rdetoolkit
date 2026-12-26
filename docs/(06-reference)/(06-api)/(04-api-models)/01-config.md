---
title: rdetoolkit.models.config
slug: rdetoolkit/models/config
---

`rdetoolkit.models.config` は v1 形式の設定モデル `Config` を定義します。v1 の入口 `run(custom_dataset_function=..., config=...)` はこのモデルをそのまま受け取ります。v2 の Runner はこのモデルを `RdeConfig` に変換して使います。フィールドの対応は [設定ファイル仕様](<../../01-config.mdx>) にあります。

`Config` は未知のキーを受け付けます(`extra="allow"`)。v2 の `RdeConfig` は未知のキーを拒否します。

---

<include>/_api/src.rdetoolkit.models.config.Config.md</include>

---

<include>/_api/src.rdetoolkit.models.config.SystemSettings.md</include>

---

<include>/_api/src.rdetoolkit.models.config.MultiDataTileSettings.md</include>

---

<include>/_api/src.rdetoolkit.models.config.SmartTableSettings.md</include>

---

<include>/_api/src.rdetoolkit.models.config.TracebackSettings.md</include>
