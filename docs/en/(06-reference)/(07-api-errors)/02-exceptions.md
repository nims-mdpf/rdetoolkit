---
title: rdetoolkit.exceptions
slug: rdetoolkit/exceptions
---

`rdetoolkit.exceptions` defines the exceptions carried over from v1. When structuring processing raises `StructuredError(emsg, ecode)`, its code and message are written to `data/job.failed`. In a flow declared with `@flow(error_code=...)`, the code and message of a `StructuredError` raised by the body are still kept.

`SkipRemainingProcessorsError` was used to control the v1 processing pipeline (removed in v2), so this page does not cover it.

---

<include>/_api/src.rdetoolkit.exceptions.StructuredError.md</include>

---

<include>/_api/src.rdetoolkit.exceptions.InvoiceModeError.md</include>

---

<include>/_api/src.rdetoolkit.exceptions.ExcelInvoiceModeError.md</include>

---

<include>/_api/src.rdetoolkit.exceptions.MultiDataTileModeError.md</include>

---

<include>/_api/src.rdetoolkit.exceptions.RdeFormatModeError.md</include>

---

<include>/_api/src.rdetoolkit.exceptions.InvoiceSchemaValidationError.md</include>

---

<include>/_api/src.rdetoolkit.exceptions.MetadataValidationError.md</include>

---

<include>/_api/src.rdetoolkit.exceptions.ConfigError.md</include>

---

<include>/_api/src.rdetoolkit.exceptions.DataRetrievalError.md</include>

---

<include>/_api/src.rdetoolkit.exceptions.NoResultsFoundError.md</include>

---

<include>/_api/src.rdetoolkit.exceptions.InvalidSearchParametersError.md</include>
