---
title: rdetoolkit.core
slug: rdetoolkit/core
---

`rdetoolkit.core` is where `@node` and `@flow` are defined. You normally import them from the top level, as in `from rdetoolkit import node, flow`. For the concepts, see [`@node` and `@flow`](/concepts/node-and-flow).

`@flow` takes four arguments: `id`, `error_code`, `error_message`, and `prepare`. When you pass `prepare=fn`, the Runner calls `fn(inputdata, config)` after it loads the configuration and before it decides the registration mode. Use it for preparation such as extracting or reordering input files. If you give the same flow id to another flow, the decorator raises 2007 `DuplicateFlowId` when it is evaluated.

`@flow(prepare=...)` (#573) and 2007 `DuplicateFlowId` (#640) are not in 2.0.0rc1 on PyPI.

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
