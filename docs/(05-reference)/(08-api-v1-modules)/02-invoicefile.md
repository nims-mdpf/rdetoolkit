---
title: rdetoolkit.invoicefile
slug: rdetoolkit/invoicefile
---

`rdetoolkit.invoicefile` は `invoice.json`、Excel invoice、SmartTable ファイルを読み書きする v1 からのモジュールです。v2 でも Tier 1 API として同じ使い方を保ちます。flow から invoice を扱うときは、予約型 `InvoiceData` と組込ノード `save_invoice` / `parse_invoice_meta` を先に検討してください([rdetoolkit.nodes](<../(06-api-core)/04-nodes.mdx>))。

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
