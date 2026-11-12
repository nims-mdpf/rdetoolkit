---
title: rdetoolkit.models.rde2types
slug: rdetoolkit/models/rde2types
---

`rdetoolkit.models.rde2types` defines the path types that v1 callbacks receive. A callback for the v1 entry point `run(custom_dataset_function=...)` receives `(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath)`, or `RdeDatasetPaths`, which bundles the two. A v2 flow uses the reserved types `InputPaths` and `OutputContext` instead ([rdetoolkit.types](<../(06-api-core)/03-types.md>)).

The `smarttable_rowfile=` argument of `RdeOutputResourcePath` is a deprecated alias of `smarttable_rawfile`.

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
