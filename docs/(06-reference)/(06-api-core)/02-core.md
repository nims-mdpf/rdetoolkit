---
title: rdetoolkit.core
slug: rdetoolkit/core
---

`rdetoolkit.core` は `@node` と `@flow` の定義元です。通常はトップレベルから `from rdetoolkit import node, flow` として使います。考え方は [`@node` と `@flow`](/concepts/node-and-flow) を参照してください。

`@flow` が受け取る引数は `id`、`error_code`、`error_message`、`prepare` の 4 つです。`prepare=fn` を渡すと、Runner は設定を読み込んだあと、登録モードを決める前に `fn(inputdata, config)` を呼びます。入力ファイルの展開や並べ替えのような下準備に使います。同じ flow id を別の flow に付けると、デコレータを評価した時点で 2007 `DuplicateFlowId` になります。

`@flow(prepare=...)`(#573)と 2007 `DuplicateFlowId`(#640)は、PyPI の 2.0.0rc1 にはありません。

このパッケージは、v1 で `rdetoolkit.core` という名前だった Rust 拡張の関数とクラス(`DirectoryOps`、`ManagedDirectory`、`detect_encoding`、`read_file_with_encoding`、`resize_image_aspect_ratio`)も再エクスポートしています。v2 では拡張モジュールの名前が `rdetoolkit._core` に変わりましたが、v1 と同じ `from rdetoolkit.core import DirectoryOps` で import できます。

---

<include>/_api/src.rdetoolkit.core.node.node.md</include>

---

<include>/_api/src.rdetoolkit.core.flow.flow.md</include>

---

<include>/_api/src.rdetoolkit.core.DirectoryOps.md</include>

---

<include>/_api/src.rdetoolkit.core.ManagedDirectory.md</include>

---

<include>/_api/src.rdetoolkit.core.detect_encoding.md</include>

---

<include>/_api/src.rdetoolkit.core.read_file_with_encoding.md</include>

---

<include>/_api/src.rdetoolkit.core.resize_image_aspect_ratio.md</include>
