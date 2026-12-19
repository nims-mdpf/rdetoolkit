---
title: rdetoolkit.exceptions
slug: rdetoolkit/exceptions
---

`rdetoolkit.exceptions` は v1 から続く例外を定義します。構造化処理の中で `StructuredError(emsg, ecode)` を送出すると、そのコードとメッセージが `data/job.failed` に書かれます。`@flow(error_code=...)` を指定した flow でも、本体が送出した `StructuredError` のコードとメッセージは保たれます。

v2 で追加された `ProcessingError` もこのモジュールから import できます。定義と使い方は [rdetoolkit.errors](<./01-errors.md>) にあります。利用者に伝えたい処理の失敗には、コードを選ぶ必要のない `ProcessingError` を、RDE 側で決めた独自のコードを返す必要があるときは `StructuredError` を使います。

`SkipRemainingProcessorsError` は v1 の処理パイプライン(v2 で削除)の制御用だったため、このページでは扱いません。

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
