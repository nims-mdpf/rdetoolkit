---
title: rdetoolkit.types
slug: rdetoolkit/types
---

`rdetoolkit.types` collects the v2 schema types. It defines the five reserved types whose values the Runner injects when you use them as type annotations on flow arguments (`InputPaths`, `OutputContext`, `RdeConfig`, `InvoiceData`, `IterationInfo`), and the child models of the configuration model `RdeConfig`. The injection rules are in [Reserved types and dependency injection](/concepts/reserved-types), and the list of configuration keys is in [Configuration file specification](<../03-config.mdx>).

`RunContext`, `RunReport`, `Event`, `EventSink`, `NodeCallRecord`, and `TypeSummary` can also be imported from this module. `RunReport` and `Event` / `EventSink` are described in [rdetoolkit.report](<./09-report.mdx>).

`OutputContext` is created by the Runner or by `OutputContext.from_resource_paths()`. You cannot call its constructor directly.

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

`V2MultiDataTileSettings` and `RdeConfig.multidata_tile` were added in the unreleased part of develop/v2 (#597) and are not in 2.0.0rc1 on PyPI.

---

<include>/_api/src.rdetoolkit.types.RunContext.md</include>

---

<include>/_api/src.rdetoolkit.types.NodeCallRecord.md</include>

---

<include>/_api/src.rdetoolkit.types.TypeSummary.md</include>
