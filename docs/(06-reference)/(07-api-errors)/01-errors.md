---
title: rdetoolkit.errors
slug: rdetoolkit/errors
---

`rdetoolkit.errors` は、v2 のエラーカタログ(`ERROR_CATALOG`、`WARNING_CATALOG`)とその要素型、v2 の例外階層、v1 から続くエラー処理関数を定義します。コードの一覧は [エラーカタログ](<../04-error-catalog.mdx>) にあります。

v2 の例外は `RdeError` を基底とし、コードの帯ごとにサブクラスがあります。コードは `ERROR_CATALOG` に登録された 4 桁の int です。

| 例外 | コードの帯 |
| --- | --- |
| `RdeConfigError` | 1xxx(設定と使い方) |
| `RdeRegistryError` | 2xxx(登録と宣言) |
| `RdeExecutionError` | 3xxx(実行時) |
| `ProcessingError` | 3007 `ProcessingFailed` に固定(`RdeExecutionError` のサブクラス) |
| `RdeValidationError` | 4xxx(検証) |
| `RdeInternalError` | 5xxx(rdetoolkit 内部) |

## 処理できない入力を利用者に伝える: ProcessingError

構造化処理のコードが「この入力は処理できない」と利用者に伝えたいときは、`ProcessingError(message, *, remediation=None)` を送出します。エラーコードを選ぶ必要はありません。Runner はこれを 3007 `ProcessingFailed` として、`message` と `remediation`(対処法)を RunReport、タイルごとの記録、`data/job.failed` に書きます。`remediation` を省略すると、カタログ 3007 の対処法が使われます。元の例外は `raise ProcessingError(...) from exc` でつないでおくと、あとで追跡できます。

`ProcessingError` は `from rdetoolkit.exceptions import ProcessingError` でも import できます。`@flow(error_code=..., error_message=...)` は、この例外のコードとメッセージを置き換えません。

## v1 から続く関数

`skip_exception_context`、`handle_exception`、`handle_generic_error`、`write_job_errorlog_file`、`format_simplified_traceback` は v1 から続く関数で、v2 でも同じ契約で使えます。

`catch_exception_with_message` は非推奨になりました。付けると `DeprecationWarning` が出ます。動作は変わらず、v2 では削除されません。利用者に見せたい失敗は `ProcessingError` で送出し、それ以外の例外は Runner に任せてください。このデコレータも `ProcessingError` はそのまま通します。

`handle_and_exit_on_structured_error` も非推奨です。rdetoolkit 内部からは呼ばれておらず、互換のためだけに残っています。

## 削除された名前

GA 前の設計の名残りだった `ErrorCode`(`E001` からの文字列コード)、`RdeIOError`、`RdeCompileError`、`RdeGraphError`、`UnconnectedInputError`、`E_*` 定数は削除されました(#646)。`RdeError` の `code` に文字列を渡しても実行時には受け付けますが、正式なコードはカタログの int だけです。

PyPI の 2.0.0rc1 には、`ProcessingError` と 3007(#634)、`catch_exception_with_message` の `DeprecationWarning` はまだありません。反対に、上の削除された名前は rc1 には残っています。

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

<include>/_api/src.rdetoolkit.errors.ProcessingError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeValidationError.md</include>

---

<include>/_api/src.rdetoolkit.errors.RdeInternalError.md</include>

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
