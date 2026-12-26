---
title: rdetoolkit.protocols
slug: rdetoolkit/protocols
---

`rdetoolkit.protocols` defines five Protocols for moving v1 class-based components (file reading, metadata extraction, data processing, result writing and visualization) to v2. They exist only for migration. New code should use [rdetoolkit.templates](<../(01-api-core)/07-templates.md>) or plain functions.

All five are `runtime_checkable`, so `isinstance` tells you whether an existing class has methods with the same names. It does not check their parameters or return types. Import them as `from rdetoolkit.protocols import FileReader`.

---

<include>/_api/src.rdetoolkit.protocols.FileReader.md</include>

---

<include>/_api/src.rdetoolkit.protocols.MetadataExtractor.md</include>

---

<include>/_api/src.rdetoolkit.protocols.DataProcessor.md</include>

---

<include>/_api/src.rdetoolkit.protocols.ResultWriter.md</include>

---

<include>/_api/src.rdetoolkit.protocols.Visualizer.md</include>
