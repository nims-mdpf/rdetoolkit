---
title: rdetoolkit.errors
slug: rdetoolkit/errors
---

`rdetoolkit.errors` は、v2 のエラーカタログ(`ERROR_CATALOG`、`WARNING_CATALOG`)とその要素型、v2 の例外階層、v1 から続くエラー処理関数を定義します。コードの一覧は [エラーカタログ](<../04-error-catalog.mdx>) にあります。

v2 の例外は `RdeError` を基底とし、コードの帯ごとにサブクラスがあります。

| 例外 | コードの帯 |
| --- | --- |
| `RdeConfigError` | 1xxx(設定と使い方) |
| `RdeRegistryError` | 2xxx(登録と宣言) |
| `RdeExecutionError` | 3xxx(実行時) |
| `RdeValidationError` | 4xxx(検証) |
| `RdeInternalError` | 5xxx(rdetoolkit 内部) |

`catch_exception_with_message`、`skip_exception_context`、`handle_exception`、`handle_generic_error`、`write_job_errorlog_file`、`format_simplified_traceback` は v1 から続く関数で、v2 でも同じ契約で使えます。`handle_and_exit_on_structured_error` は非推奨です。rdetoolkit 内部からは呼ばれておらず、互換のためだけに残っています。

`RdeError` の docstring には文字列コード(`'E001'` など)の説明が残っていますが、v2 の正式なコードは `ERROR_CATALOG` の int です。文字列コードは互換のために受け付けられます。`RdeCompileError`、`RdeGraphError`、`UnconnectedInputError`、`ErrorCode` は廃止された設計の名残りなので、このページでは扱いません。

---

<include>/_api/src.rdetoolkit.errors.ErrorDef.md</include>

---

<include>/_api/src.rdetoolkit.errors.WarningDef.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeConfigError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeRegistryError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeExecutionError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeValidationError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeInternalError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeIOError.md</include>

---

<include>/_api/src.rdetoolkit.errors.catch_exception_with_message.md</include>

---

<include>/_api/src.rdetoolkit.errors.skip_exception_context.md</include>

---

<include>/_api/src.rdetoolkit.errors.handle_exception.md</include>

---

<include>/_api/src.rdetoolkit.errors.handle_generic_error.md</include>

---

<include>/_api/src.rdetoolkit.errors.write_job_errorlog_file.md</include>

---

<include>/_api/src.rdetoolkit.errors.format_simplified_traceback.md</include>

---

<include>/_api/src.rdetoolkit.errors.handle_and_exit_on_structured_error.md</include>
