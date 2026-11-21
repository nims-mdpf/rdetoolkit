---
title: rdetoolkit.core
slug: rdetoolkit/core
---

`rdetoolkit.core` is where `@node` and `@flow` are defined. You normally import them from the top level, as in `from rdetoolkit import node, flow`. For the concepts, see [`@node` and `@flow`](/concepts/node-and-flow).

This package also re-exports the functions and classes of the Rust extension that was named `rdetoolkit.core` in v1 (`DirectoryOps`, `ManagedDirectory`, `detect_encoding`, `read_file_with_encoding`, `resize_image_aspect_ratio`). In v2 the extension module was renamed `rdetoolkit._core`, but you can still import them as in v1, with `from rdetoolkit.core import DirectoryOps`.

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
