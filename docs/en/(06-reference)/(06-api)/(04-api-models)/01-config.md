---
title: rdetoolkit.models.config
slug: rdetoolkit/models/config
---

`rdetoolkit.models.config` defines the v1 configuration model `Config`. The v1 entry point `run(custom_dataset_function=..., config=...)` accepts this model as is. The v2 Runner converts it to `RdeConfig` before using it. The field mapping is in [Configuration file specification](<../../01-config.mdx>).

`Config` accepts unknown keys (`extra="allow"`). The v2 `RdeConfig` rejects unknown keys.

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
