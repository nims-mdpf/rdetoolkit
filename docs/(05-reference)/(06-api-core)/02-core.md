---
title: rdetoolkit.core
slug: rdetoolkit/core
---

`rdetoolkit.core` は `@node` と `@flow` の定義元です。通常はトップレベルから `from rdetoolkit import node, flow` として使います。考え方は [`@node` と `@flow`](/concepts/node-and-flow) を参照してください。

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
