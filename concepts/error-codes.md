---
title: エラーコードの考え方
slug: concepts/error-codes
sidebar:
  label: エラーコードの考え方
search:
  keywords: ["job.failed", "ErrorCode", "StructuredError", "RdeError"]
---

構造化処理が失敗すると、`data/job.failed` と RunReport にエラーコードが書かれます。rdetoolkit 自身が出すコードは 4 桁の整数です。このページでは、コードの番号の読み方、コードがどこから来てどこに届くか、自分の処理で失敗を報告するときにどの方法を選べばよいかを説明します。個々のコードの意味は[エラーカタログ](/rdetoolkit/reference/error-catalog)で引いてください。

## 番号の千の位で分類が分かる

RDEToolKit が出すエラーは、すべて 1 つのカタログ(`rdetoolkit.errors.ERROR_CATALOG`)に、整数のコード、名前、メッセージ、対処法(remediation)の組として登録されています。千の位がエラーの分類を表します。

| 範囲 | 分類 | 何が起きたか | 主なコード |
|---|---|---|---|
| 1xxx | 設定 | 設定ファイルや呼び出し方の誤り。処理を始める前に止まる | 1001 `run()` の引数、1002 設定ファイル、1005〜1009 登録モードと入力の食い違い |
| 2xxx | 登録・宣言 | `@node`、`@flow`、処理スケルトンの書き方の誤り | 2001 ノード id の重複、2003 flow の引数を注入できない、2007 flow id の重複、2101〜2105 処理スケルトン |
| 3xxx | 実行 | 実行中の失敗 | 3001 flow やノードの中の例外、3002 型の不一致、3004 中断、3007 `ProcessingError`、3008 同じデータルートで実行中 |
| 4xxx | 検証 | 入力や出力がスキーマや規則に合わない | 4001 送り状のスキーマ、4002 メタデータ定義、4003 必要なファイルがない、4005 SmartTable の対応付け、4007〜4010 補間、4011〜4013 送り状の `custom` 項目 |
| 5xxx | 内部 | RDEToolKit 自身の不具合 | 5001 |

すべてのエラーに対処法が付いていて、`job.failed` と RunReport のメッセージは `<メッセージ> Remediation: <対処法>` の形になります。まず `Remediation:` の後ろを読んでください。

番号は一度決めたら別の意味に使い回しません。使われなくなったコードは欠番として残ります(2002 は廃止、2004 は欠番)。

### `E` と `W` の接頭辞

`job.failed` と RunReport の `error.code` には数字だけが入ります。人が読む表示では、エラーに `E` を付けて `E2001` のように書きます。

警告は、実行を止めずに注意を促すもので、別のカタログ(`WARNING_CATALOG`)で管理され、`W1001` のように `W` を付けて表示します。警告は標準エラーとイベントログに出ます。[E1001](/rdetoolkit/reference/error-catalog#e1001)(`RunArgumentUsageError`)と W1001(`ModeOverriddenByFileDetection`)は番号が同じでも別物です。

## 例外クラスの階層

エラーの分類は Python の例外クラスとしても表されます。`except` で捕まえるときや、テストで種類を確かめるときに使います。

```text
Exception
├── RdeError                      v2 のエラーの基底。code、name、message、detail を持つ
│   ├── RdeConfigError            1xxx
│   ├── RdeRegistryError          2xxx
│   ├── RdeExecutionError         3xxx(失敗した呼び出しの call_id も持つ)
│   │   └── ProcessingError       3007 固定
│   ├── RdeValidationError        4xxx
│   └── RdeInternalError          5xxx
└── StructuredError               v1 からある、作者がコードを決める例外(rdetoolkit.exceptions)
```

`RdeError` とその派生クラスは `rdetoolkit.errors` にあります。`ProcessingError` と `StructuredError` は `rdetoolkit.exceptions` から import できます。

## コードが `job.failed` に届くまで

失敗が起きると、Runner は例外を 1 つのエラーの記録(コード、名前、メッセージ、対処法、`call_id`)に変換します。変換の規則は例外の種類で決まります。

| 送出された例外 | 記録されるコード | メッセージ |
|---|---|---|
| カタログの `RdeError`(例: 設定の誤りの `RdeConfigError`) | その例外のコード | カタログのメッセージと対処法 |
| `ProcessingError(message, remediation=...)` | 3007 | `message` と `remediation` |
| `StructuredError(emsg, ecode)` | `ecode`(省略時は 1) | `emsg` をそのまま |
| それ以外の例外(`ValueError`、`KeyError` など) | 3001 | `Node execution failed for call <call_id>: <例外の文>` と対処法 |

素の例外がノードの中で起きた場合、`<call_id>` は `main.parse#1` のようなノードの呼び出し id になり、flow の本体で起きた場合は `unknown` になります。v1 のコールバックから素の例外が出た場合は、コードは 3001 で、メッセージは `Dataset callback <関数> failed (<例外の型>): <例外の文>` になります。

記録は 3 か所に届きます。

- RunReport: `data/logs/run_report_<run_id>.json` の `error` に、コード、名前、メッセージ、対処法、`call_id` が入ります。失敗したタイルの記録は `iterations[*].error` にも入ります。
- `job.failed`: 実行全体が `failed` のとき、`data/job.failed` に `ErrorCode=<コード>` と `ErrorMessage=<メッセージ>` の 2 行が書かれます。形式は v1 と同じです。
- 終了コード: `rdetoolkit run` の終了コードは、エラーコードではなく実行の結果で決まります。`failed` は 1、`partial` は 2 です。

失敗した実行では、失敗した段階(`phase`)や例外の連鎖を記録した失敗診断ファイル `data/logs/diagnostics_<run_id>.json` も書かれます。どの段階で何が起きたかは `rdetoolkit report explain` で読めます。

## 自分の処理で失敗を報告する

入力が想定と違うなど、構造化処理の作者が失敗を利用者に伝えたい場面では、次の 3 つの方法があります。

| 方法 | コード | 使う場面 |
|---|---|---|
| `ProcessingError(message, remediation=...)` を送出する | 3007(作者は選ばない) | 何が悪く、どうすればよいかを利用者に伝えたいとき。v2 で勧める方法 |
| `StructuredError(emsg, ecode=...)` を送出する | 作者が決めた番号 | RDE 側の運用で、決まった番号が必要なとき |
| `@flow(error_code=..., error_message=...)` を付ける | 作者が決めた番号 | flow の中で起きた素の例外を、まとめて 1 つのコードにしたいとき |

```python title="errs.py"
from rdetoolkit import flow
from rdetoolkit.exceptions import ProcessingError, StructuredError
from rdetoolkit.types import InputPaths


@flow
def proc(paths: InputPaths) -> None:
    raise ProcessingError("測定ファイルの列数が足りません。", remediation="CSV のヘッダー行を確認してください。")


@flow
def structured(paths: InputPaths) -> None:
    raise StructuredError("CSV ファイルが見つかりません", ecode=42)


@flow(error_code=7, error_message="試料データを読めません: {error}")
def mapped(paths: InputPaths) -> None:
    raise ValueError("header row is missing")
```

それぞれを `rdetoolkit run errs:proc` のように実行すると、`data/job.failed` は次のようになります。

```text title="proc"
ErrorCode=3007
ErrorMessage=測定ファイルの列数が足りません。 Remediation: CSV のヘッダー行を確認してください。
```

```text title="structured"
ErrorCode=42
ErrorMessage=CSV ファイルが見つかりません
```

```text title="mapped"
ErrorCode=7
ErrorMessage=試料データを読めません: header row is missing
```

元の例外を残したいときは、`raise ProcessingError(...) from exc` のように `from` で例外をつなげてください。つないだ例外は失敗診断ファイルと `rdetoolkit report explain` で確かめられます。

### `ProcessingError` はほかのコードに変換されない

`@flow(error_code=7, ...)` を付けた flow の中で `ProcessingError` を送出しても、コードは 7 ではなく 3007 のままです。`ProcessingError` は、作者が利用者に向けて書いたメッセージと対処法をすでに持っています。一括変換でそれを上書きすると、伝えたかった内容が失われるため、変換の対象から外しています。同じ理由で、`StructuredError` と SIGTERM による中断(3004)も変換されません。

### カタログのコードと作者のコード

`StructuredError` の `ecode` には任意の番号を書けるので、カタログの番号と重なることがあります。そのため `rdetoolkit report diagnose` は、`StructuredError` から来たコードをカタログで引かず、名前を `ExecutionError` と表示します。メッセージは `job.failed` か RunReport の `error.message` で読んでください。

```text title="report diagnose の出力(ecode=42 のとき)"
iteration 0: no node call: ExecutionError (42)
```

`ProcessingError` に書いた対処法は `job.failed` と RunReport の `error.remediation` に入ります。`report diagnose` と `report explain` が表示する対処法は、カタログの 3007 の一般的な文です。

### `catch_exception_with_message` は非推奨

v1 の `rdetoolkit.errors.catch_exception_with_message` デコレータは今も動きますが、付けた時点で `DeprecationWarning` が出ます。利用者に見せたい失敗には `ProcessingError` を送出し、それ以外の例外は Runner に任せてください。v1 で `catch_exception_with_message` を使っていた flow をまとめて書き換えるときは、`@flow(error_code=..., error_message=...)` が対応します。v1 の既定のコードは 1 だったので、同じ動作にするには `error_code=1` を明示します。

## v1 からの変化

v1 の入口 `workflows.run(custom_dataset_function=...)` でも、いくつかのコードが v1 と変わります。たとえば、コールバックから素の例外が出たときのコードは v1 の 999 から 3001 になります。`StructuredError` のコードとメッセージは、v1 と同じくそのまま `job.failed` に届きます。一覧は[v1 と結果が変わるケース](/rdetoolkit/migration/differences)にあります。

## 次に読むページ

- [エラーカタログ](/rdetoolkit/reference/error-catalog): すべてのコードの名前、メッセージ、対処法
- [診断](/rdetoolkit/usage/diagnostics): `doctor`、`report diagnose`、`report explain` の使い分け
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling): flow の中でのエラーの扱い方
- [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging)
