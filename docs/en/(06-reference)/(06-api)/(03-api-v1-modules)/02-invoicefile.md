---
title: rdetoolkit.invoicefile
slug: rdetoolkit/invoicefile
---

`rdetoolkit.invoicefile` is a module from v1 that reads and writes `invoice.json`, Excel invoices, and SmartTable files. In v2 it keeps the same usage as a Tier 1 API. When a flow handles the invoice, consider the reserved type `InvoiceData` and the built-in nodes `save_invoice` / `parse_invoice_meta` first ([rdetoolkit.nodes](<../(01-api-core)/04-nodes.mdx>)).

---

<include>/_api/src.rdetoolkit.invoicefile.InvoiceFile.md</include>

---

<include>/_api/src.rdetoolkit.invoicefile.ExcelInvoiceFile.md</include>

---

<include>/_api/src.rdetoolkit.invoicefile.ExcelInvoiceTemplateGenerator.md</include>

---

<include>/_api/src.rdetoolkit.invoicefile.SmartTableFile.md</include>

---

<include>/_api/src.rdetoolkit.invoicefile.read_excelinvoice.md</include>

---

<include>/_api/src.rdetoolkit.invoicefile.check_exist_rawfiles.md</include>

---

<include>/_api/src.rdetoolkit.invoicefile.overwrite_invoicefile_for_dpfterm.md</include>

---

<include>/_api/src.rdetoolkit.invoicefile.backup_invoice_json_files.md</include>

---

<include>/_api/src.rdetoolkit.invoicefile.update_description_with_features.md</include>

---

<include>/_api/src.rdetoolkit.invoicefile.RuleBasedReplacer.md</include>

---

<include>/_api/src.rdetoolkit.invoicefile.apply_default_filename_mapping_rule.md</include>

---

<include>/_api/src.rdetoolkit.invoicefile.apply_magic_variable.md</include>
