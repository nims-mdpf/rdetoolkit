---
title: RunReport / Events スキーマ
slug: reference/run-report
---

Runner が実行ごとに書き出す RunReport(`schema_version` `"2"`)、タイルごとの詳細ファイル(`schema_version` `"1"`)、イベントログ(`schema_version` `"1"`)のフィールドとイベント名の一覧です。実行記録を自分のスクリプトで読むときや、記録の意味を確かめるときに使います。何がどこに記録されるかの考え方は [実行記録: コールログ・RunReport・Events](/rdetoolkit/concepts/run-records)、確認と再現の手順は [実行結果を確認・再現する](/rdetoolkit/usage/run-reports) を参照してください。失敗したときに書かれる診断ファイルは [診断のスキーマ](/rdetoolkit/reference/diagnostics) にあります。

## 出力されるファイル

Runner は実行ごとに次のファイルを `data/logs/` に書きます。`run(flow=...)` と `run(custom_dataset_function=...)` はどちらも同じ Runner を通るので、どちらの入口でも書かれます。`rdetoolkit run REF --validate-only` でも RunReport とイベントログは書かれます。

| ファイル | 内容 |
| --- | --- |
| `run_report_<run_id>.json` | 実行全体の RunReport。実行の終了時に書かれます |
| `events_<run_id>.jsonl` | 実行中のイベントを 1 行 1 件で追記したログ |
| `iterations/iteration_<index>.json` | タイルごとの詳細。タイルが終わるたびに書かれます |
| `diagnostics_<run_id>.json` | 失敗した実行だけが書く診断ファイル([失敗診断ファイル](/rdetoolkit/reference/diagnostics#失敗診断ファイル)) |

`run_report_*`、`events_*`、`diagnostics_*` は実行をまたいで残ります。`iterations/` はタイルの反復を始める前に空にされるので、前の実行の詳細ファイルは残りません。

`run(flow=...)` は RunReport を Python のオブジェクト(`rdetoolkit.report.run_report.RunReport`)として返し、`rdetoolkit run REF` は同じ内容の JSON を標準出力に出します。API は [rdetoolkit.report](/rdetoolkit/rdetoolkit/report) にあります。

## RunReport

次の例は、2 つ目のノード呼び出しで `ValueError` が起きた実行の RunReport です(パスと長い文は省略しています)。

```json title="run_report_<run_id>.json の例"
{
  "schema_version": "2",
  "run_id": "5b5ea49f19784c87822800fe809ef38b",
  "status": "failed",
  "flow_id": "flows.pipeline",
  "mode": "invoice",
  "started_at": "2026-11-21T02:07:42",
  "duration_ms": 5.66,
  "config_digest": "sha256:b8d2bdd4…",
  "iterations": [
    {
      "index": 0,
      "datatile_id": "sample",
      "status": "failed",
      "node_calls": [
        {"call_id": "flows.ok#1", "node_id": "flows.ok", "seq": 1, "status": "completed", "duration_ms": 0.04},
        {"call_id": "flows.parse#2", "node_id": "flows.parse", "seq": 2, "status": "failed", "duration_ms": 0.03}
      ],
      "error": {
        "code": 3001,
        "name": "NodeExecutionFailed",
        "message": "Node execution failed for call flows.parse#2: cannot parse sample Remediation: …",
        "remediation": "Inspect the chained original exception (__cause__) …",
        "call_id": "flows.parse#2"
      },
      "title": "toy dataset",
      "target": "data/inputdata/sample.txt",
      "stacktrace": "Traceback (most recent call last): …"
    }
  ],
  "warnings": [
    {"code": 3001, "message": "1 iteration(s) failed", "failed_count": 1}
  ],
  "error": {
    "code": 3001,
    "name": "NodeExecutionFailed",
    "message": "Node execution failed for call flows.parse#2: cannot parse sample Remediation: …",
    "remediation": "Inspect the chained original exception (__cause__) …",
    "call_id": "flows.parse#2"
  }
}
```

### トップレベル

| フィールド | 型 | 説明 |
| --- | --- | --- |
| `schema_version` | str | `"2"` |
| `run_id` | str | 実行の ID。ファイル名にも使われます |
| `status` | str | `success`、`partial`、`failed` のいずれか |
| `flow_id` | str | 実行した flow(または v1 コールバック)の ID |
| `mode` | str | 判定されたデータ登録モード。小文字の `invoice`、`excelinvoice`、`multidatatile`、`smarttable`、`rdeformat` のいずれか |
| `started_at` | str | 開始時刻(ISO 8601) |
| `duration_ms` | float | 実行時間(ミリ秒) |
| `config_digest` | str | 実効設定のダイジェスト。`sha256:` に続く 64 桁の 16 進数 |
| `iterations` | list | タイルごとの要約。下の「iterations の要素」を参照 |
| `warnings` | list | 警告の要約 |
| `error` | object \| null | `status` が `failed` のときの終了原因のエラー。それ以外は `null` |

`status` は次の規則で決まります。

- 失敗したタイルがなければ `success`。
- `on_iteration_error` が `fail_fast` のとき、タイルが 1 つでも失敗すると `failed`(それまでのタイルが成功していても)。
- `continue` のとき、一部のタイルだけが失敗すると `partial`。flow の入口ですべてのタイルが失敗すると `failed`。v1 の入口は v1 の契約を保ち、すべてのタイルが失敗しても `partial`。
- タイルの処理の前に失敗した場合(設定の読み込み、モードの判定、invoice の事前検証など)は `failed` で、`iterations` は空です。
- すべてのタイルを処理した後の検証(`post_validate`。4001、4002、4003)で失敗した場合も `failed` ですが、処理済みのタイルとノード呼び出しの要約は `iterations` に残ります。

`config_digest` は実効設定を JSON にして、全階層のキーを並べ替え、区切りを詰めた UTF-8 の文字列の SHA-256 です。`system.extended_mode` と `system.magic_variable` は明示したかどうかも区別して含めます。`rdetoolkit repro export` はこの値で設定を照合します。

失敗したタイルがあると、`warnings` に `code` 3001、`message`、`failed_count` を持つ要素が 1 つ入ります。W1001 などの警告コードは `warnings` には入らず、イベントログと標準エラー出力に出ます。

### iterations の要素

`iterations` の各要素は dict です。Python から読むときは `report.iterations[0]["status"]` のようにキーで参照します(属性では参照できません)。

| キー | 型 | 説明 |
| --- | --- | --- |
| `index` | int | タイルの番号(0 始まり) |
| `datatile_id` | str | データタイルの ID。タイルの先頭の入力ファイルの名前から拡張子を除いたもの。入力ファイルがなければ `index` の文字列 |
| `status` | str | `completed` か `failed` |
| `node_calls` | list | このタイルで記録された `@node` 呼び出しの要約 |
| `error` | object \| null | タイルが失敗したときのエラー |
| `title` | str | v1 形式のステータスに使うタイトル |
| `target` | str \| null | v1 形式のステータスに使う入力の対象 |
| `stacktrace` | str \| null | 失敗したときの Python のトレースバック |

`node_calls` の各要素は `call_id`、`node_id`、`seq`(実行全体での呼び出し順)、`status`(`completed` か `failed`)、`duration_ms` を持ちます。`call_id` は `<node_id>#<seq>` の形です。記録されるのは `@node` で登録した関数の呼び出しだけです。flow の中のふつうの関数呼び出しは記録されません。

### エラーオブジェクト

トップレベルの `error` とタイルの `error` は次のキーを持つオブジェクトです。

| キー | 型 | 説明 |
| --- | --- | --- |
| `code` | int | エラーコード。[エラーカタログ](/rdetoolkit/reference/error-catalog) の番号、または `StructuredError` や `@flow(error_code=...)` で指定したコード |
| `name` | str | エラー名(`NodeExecutionFailed` など)。`StructuredError` のときは `"StructuredError"` |
| `message` | str | メッセージ。カタログのエラーには、対処法が `Remediation:` に続けて付きます |
| `remediation` | str | 対処法。`StructuredError` のときは入りません |
| `call_id` | str | 失敗した `@node` 呼び出しの ID。特定できなければ `unknown` |

flow の中で送出された例外は、次のように変換されます。

| 送出された例外 | `code` と `message` |
| --- | --- |
| `StructuredError(emsg, ecode)` | `ecode` と `emsg` をそのまま使います |
| `ProcessingError(message, remediation=...)` | 3007 `ProcessingFailed`。`message` は `<message> Remediation: <remediation>`、`remediation` はその文です |
| カタログのエラー(`RdeError`) | そのコードと名前 |
| それ以外の例外(`@flow(error_code=..., error_message=...)` あり) | 指定したコードとメッセージ |
| それ以外の例外 | 3001 `NodeExecutionFailed`。ノードの中なら `Node execution failed for call <call_id>: <例外の文>`、flow の本体なら `call unknown`。v1 コールバックの本体なら `Dataset callback <module>.<qualname> failed (<例外の型>): <例外の文>` |

## タイルごとの詳細ファイル

`iterations/iteration_<index>.json` は、タイルが終わるたびに書かれる詳細です。`report diagnose` と `report explain` は、`run_id` が RunReport と一致するときだけ、このファイルを根拠として使います。

| キー | 型 | 説明 |
| --- | --- | --- |
| `schema_version` | str | `"1"` |
| `run_id` | str | このファイルを書いた実行の ID。後の実行が同じ番号のファイルを上書きしても、古い RunReport と取り違えないために使います |
| `iteration_index` | int | タイルの番号 |
| `status` | str | `completed` か `failed` |
| `call_records` | list | ノード呼び出しの記録(下の表) |
| `outputs` | list | タイルの出力の要約 |
| `error` | object \| null | タイルのエラー([エラーオブジェクト](#エラーオブジェクト) と同じ形) |

`call_records` の各要素は `node_calls` の項目に加えて次のキーを持ちます。

| キー | 型 | 説明 |
| --- | --- | --- |
| `parent_flow` | str | 呼び出した flow の ID |
| `iteration_index` | int | タイルの番号 |
| `started_at` | str | 開始時刻(ISO 8601、UTC) |
| `inputs` | object | 引数名ごとの型の要約 |
| `outputs` | list | 戻り値の型の要約 |
| `error` | object \| null | 失敗したときの `type`(例外のクラス名)と `message` |

型の要約は `type_name` と `repr_head` を持ちます。`repr_head` の有無と長さは、設定の `provenance.repr_head` と `provenance.repr_head_len` で決まります([設定ファイル仕様](/rdetoolkit/reference/config#provenance))。

## 終了コード

`RunReport.exit_code` は `status` から決まる終了コードです。JSON には含まれません。

| `status` | `exit_code` |
| --- | --- |
| `success` | 0 |
| `failed` | 1 |
| `partial` | 2 |
| それ以外 | 1 |

`rdetoolkit run` は同じ対応で終了コードを返します([CLI リファレンス](/rdetoolkit/reference/cli#run))。

## v1 形式のステータスへの変換

`RunReport.to_legacy_statuses()` は、`iterations` を v1 の入口が返す JSON(`{"statuses": [...]}`)の形に変換します。タイルごとに次の要素を作ります。

| v1 のキー | 値 |
| --- | --- |
| `run_id` | `index` を 4 桁にゼロ埋めした文字列(`"0000"`、`"0001"` …)。実行全体の `run_id` ではありません |
| `status` | `completed` なら `success`、それ以外は `failed` |
| `mode` | `excelinvoice` は `Excelinvoice`、`multidatatile` は `MultiDataTile`、`smarttable` は `SmartTableInvoice`。ほかは `mode` のまま |
| `title` | 成功したタイルは `title`(なければ `datatile_id`)。失敗したタイルは `Structured Process Failed: <モード名>` |
| `error_code` | タイルの `error.code`。タイルに `error` がなければトップレベルの `error.code` |
| `error_message` | 同様に `error.message`。失敗したタイルでは先頭に `Error: ` が付きます |
| `stacktrace` | `stacktrace` |
| `target` | `target` |

## イベントログ

`events_<run_id>.jsonl` の 1 行目は実行のメタ情報を持つヘッダー行です。

```json title="ヘッダー行"
{"schema_version": "1", "type": "run.meta", "run_id": "…", "timestamp": 1795226862.56976}
```

2 行目以降が 1 行 1 件のイベントです。どのイベントも次のフィールドを持ちます。

| フィールド | 型 | 説明 |
| --- | --- | --- |
| `schema_version` | str | `"1"` |
| `run_id` | str | 実行の ID |
| `name` | str | イベント名 |
| `timestamp` | float | Unix 時刻(秒) |
| `node_id` | str \| null | `node.*` イベントのノード ID。それ以外は `null` |
| `payload` | object | イベントごとの内容 |

### イベント名

| `name` | いつ書かれるか | `payload` |
| --- | --- | --- |
| `run.started` | 実行の開始 | なし |
| `prepare.started` | `@flow(prepare=...)` の関数を呼ぶ直前 | `prepare_id`(関数の `module.qualname`) |
| `prepare.completed` | prepare の関数が正常に戻った | `prepare_id`、`duration_ms` |
| `prepare.failed` | prepare の関数が例外を送出した | `prepare_id`、`error_type`(例外のクラス名)、`error_msg`(例外の文字列) |
| `iteration.started` | タイルの開始 | `iteration_index` |
| `node.invocation_started` | ノードの本体を実行する直前 | `invocation_id`(実行内で一意)、`iteration_index`、`parent_invocation_id`(入れ子の呼び出しなら外側の `invocation_id`、なければ `null`) |
| `node.invocation_finished` | ノードの本体が終わった直後 | `invocation_id`、`iteration_index`、`outcome`(`completed` か `failed`)、`call_id`、`duration_ms`。失敗したときは `error_type` も |
| `node.argument_rejected` | `execution.type_check: strict` でノードの引数が型注釈に合わず、呼び出しを拒否した | `iteration_index`、`parameter`(引数名)、`expected_type`(注釈の文字列)、`actual_type`(渡された値の型名) |
| `node.started` | タイルの終了後に、コールログから 1 呼び出しずつ書く | `call_id` |
| `node.completed` | 同上(成功した呼び出し) | `call_id`、`duration_ms` |
| `node.failed` | 同上(失敗した呼び出し) | `call_id`、`error_type`、`error_msg` |
| `iteration.completed` | タイルの終了 | `iteration_index`。Runner の反復処理が書くものは `status` も持ちます |
| `warning` | 警告の発生 | `code`、`message` |
| `run.completed` | 実行の終了 | `status`(実行の最終状態) |

`node.invocation_started` と `node.invocation_finished` はノードの実行中にその場で書かれます。プロセスが強制終了されても、どのノードの実行中に止まったかは `node.invocation_started` に対応する `finished` がないことでわかります。`node.started`、`node.completed`、`node.failed` は、タイルが終わってからコールログの内容を `seq` の順に書き直したものです。

`warning` イベントの `code` は警告コードの数字です(W1001 なら `1001`)。

### サイズの上限

イベントログは 1 実行あたり 64 MiB が上限です。`node.` で始まるイベントの書き込みでこれを超えると、警告 W1002 `EventsLogTruncated` を 1 回だけ記録し、標準エラー出力にも 1 行出します。以降のその実行の `node.*` イベントは書かれません。`run.*`、`prepare.*`、`iteration.*`、`warning` のイベントは上限を超えても書き続けます。

イベントログは追記型で、1 行ごとにフラッシュされます。実行が中断されても、それまでに書かれた行は完全な JSON として残ります。RunReport はイベントログから作られるのではなく、Runner 内部の記録から作られます。
