---
title: rdetoolkit.validation
slug: rdetoolkit/validation
---

`rdetoolkit.validation` validates `invoice.json` against `invoice.schema.json`, and `metadata.json` against the metadata definition. In v2 the implementation moved to an internal module, and this module re-exports it under the same names. The subcommands of the CLI command `rdetoolkit validate` (`validate invoice`, `validate metadata`, and so on) run the same validation.

---

<include>/_api/src.rdetoolkit.validation.InvoiceValidator.md</include>

---

<include>/_api/src.rdetoolkit.validation.invoice_validate.md</include>

---

<include>/_api/src.rdetoolkit.validation.MetadataValidator.md</include>

---

<include>/_api/src.rdetoolkit.validation.metadata_validate.md</include>

---

<include>/_api/src.rdetoolkit.validation.MetadataDefinitionValidator.md</include>
