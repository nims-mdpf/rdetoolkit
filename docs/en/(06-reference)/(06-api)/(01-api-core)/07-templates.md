---
title: rdetoolkit.templates
slug: rdetoolkit/templates
---

`rdetoolkit.templates` provides `ProcessingTemplate` and `@slot` for building processing skeletons. In a processing skeleton, a domain package owns the frame of the processing, and you write only the methods that fill its holes (slots). The CLI calls it a skeleton: `rdetoolkit skeletons list` / `rdetoolkit skeletons show` list skeletons and show their details, and `rdetoolkit new processing` creates starter code.

For usage, see [Use and create processing skeletons](/usage/processing-templates). For the concepts, see [Processing skeletons and writing in stages](/concepts/templates).

rdetoolkit itself ships no registered processing skeletons. Install a package that provides skeletons, or pass a module that declares your own with `--module`.

---

<include>/_api/src.rdetoolkit.templates.ProcessingTemplate.md</include>

---

<include>/_api/src.rdetoolkit.templates.slot.md</include>
