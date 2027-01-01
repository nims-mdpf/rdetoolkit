---
title: 診断コマンドで原因を調べる
slug: usage/diagnostics
---

このページは構造化処理が動かないときや失敗したときに、原因を探すためのコマンドの使い分けを説明します。実行する前に問題を見つけたい方、失敗した実行のどのタイル・どのノード・ソースのどの行で何が起きたかを知りたい方、結果をスクリプトや AI エージェントに機械的に読ませたい方が対象です。

失敗した実行を調べるときは、まず次のコマンドを実行してください。

```bash
rdetoolkit report explain data/logs/run_report_<run_id>.json
```

失敗したフェーズ、タイル、ノード、例外の型、ソースのファイルと行、対処法が表示されます。

## どのコマンドをいつ使うか

| いつ | コマンド | 分かること |
| --- | --- | --- |
| 実行する前 | `rdetoolkit doctor` | 入力ファイル、設定、モード、送り状とメタデータ定義に問題がないか。`--ref` で flow の引数を注入できるかも |
| 実行する前 | `rdetoolkit run REF --validate-only --explain` | どのモードが選ばれ、どのファイルがどのタイルになるか |
| 実行する前 | `rdetoolkit nodes lint` | `@node` と `@flow` の宣言の誤り |
| 失敗したあと | `rdetoolkit report explain` | なぜ失敗したか(フェーズ、タイル、ノード、例外、ソースの行) |
| 失敗したあと | `rdetoolkit report diagnose` | 失敗したタイル、ノード、エラーコード、対処法の一覧。`--json` で共有しやすい形 |
| 失敗したあと | `data/logs/diagnostics_<run_id>.json` | `report explain` が読む、失敗の詳しい記録 |

結果の要約(`report show`)と呼び出し順(`report trace`)は [実行結果を確認・再現する](/rdetoolkit/usage/run-reports) で説明しています。失敗した実行を最初から最後まで調べる流れは、チュートリアル [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging) で体験できます。

## 実行する前に点検する

### doctor でプロジェクトを点検する

`doctor` は `rdetoolkit run` と同じ規則で `data/` を探し、次の順に点検します。

1. `data/inputdata/`、`data/invoice/invoice.json`、`data/tasksupport/invoice.schema.json` があるか。ない場合は 4003 を報告します。`inputdata/` が空なら警告 `NoInputFiles`、`metadata-def.json` がなければ警告 `MetadataDefinitionMissing` です。
2. 設定を読み込めるか(失敗すると 1002)。
3. JSON を解析でき、メタデータ定義と送り状のスキーマが定義として正しいか(4002 / 4001)。
4. 入力の一時コピーに対して Runner の事前検証(`--validate-only` と同じ処理)を行い、モードを決めて送り状を検証します。設定したモードがファイルの検出結果で上書きされる場合は W1001 を報告します。
5. `--ref` を付けた場合は、flow を import できるか、Runner がすべての引数を注入できるか。
6. `--module` を付けた場合は、そのモジュールの `nodes lint` の指摘。

`doctor` は flow も `prepare=` も呼ばず、プロジェクトには何も書きません。ただし `--ref` と `--module` で指定したモジュールは import するので、モジュールの最上位にあるコードは実行されます。

```bash
rdetoolkit doctor
```

```text
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
```

2 行目のとおり、`doctor` が通っても処理が成功するとは限りません。flow を実行していないからです。

flow の引数に型注釈を付け忘れていると、`--ref` で見つかります。

```bash
rdetoolkit doctor --ref modules.bad:needs_threshold
```

```text
doctor: failed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
error: flow.signature: The Runner cannot inject every flow parameter.
  Remediation: Annotate the parameter with one of the reserved types (InputPaths, OutputContext, RdeConfig, InvoiceData, IterationInfo) or give it a default value.
```

警告だけなら終了コードは 0 です。`--strict` を付けると警告も失敗(終了コード 1)になります。CI では `--strict` を付けてください。

```bash
rdetoolkit doctor --strict
```

```text
doctor: warning (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
warning: inputs.files [data/inputdata]: inputdata/ contains no file, so the run would process no input data.
  Remediation: Add the input files to inputdata/, or pass --strict in CI to fail on this warning.
```

### run --validate-only --explain で処理の計画を見る

`--validate-only --explain` は今の入力でどのモードが選ばれ、どのファイルがどのタイルになるかを説明します。ユーザーのモジュールを import せず、`prepare=` も flow も呼ばず、ファイルも書きません。出力例は [CLI の使い方](/rdetoolkit/usage/cli#実行する前に確かめる) にあります。`--format json` の出力はこのページで説明する共通の JSON とは別の形式です。

### nodes lint で宣言の誤りを見つける

`nodes lint` は `--module` で指定したモジュールを import し、登録されたノードと flow の宣言を検査します。ノード id の重複(2001)、関数の中で定義したノードの不安定な id(2005)、予約型の重複(2006)、処理スケルトンの宣言の誤り(2101〜2105)、型注釈のない引数(`MissingTypeAnnotation`)などを報告します。

```bash
rdetoolkit nodes lint --module modules.bad
```

```text
Missing type annotation: modules.bad.load.path
E2005 unstable node id modules.bad.factory.<locals>.inner. Move the node function to module scope or pass a stable explicit id via @node(id=...).
```

指摘があれば終了コード 3 です。flow の引数を注入できないこと(2003)は `nodes lint` では見つからないので、`doctor --ref` を使ってください。

## 失敗したあとに調べる

### report explain で原因の行を見る

`report explain` は RunReport と、その隣にある失敗の診断ファイル、`iterations/` の詳細、イベントログを読んで、失敗した理由を説明します。ファイルは何も書きません。ノードの中で `ValueError` が起きた実行の例です。

```bash
rdetoolkit report explain data/logs/run_report_<run_id>.json
```

```text
run_id: 567dca7314fc43e7b42c42f7edc6e1df
status: failed (1 of 1 iterations failed)
mode: invoice
flow: modules.flows.plain

failure 1 of 1 (from the failure diagnostics):
  phase: node_execution
  iteration: 0 (input: sample)
  node: modules.flows.parse
  call_id: modules.flows.parse#1
  error: 3001 NodeExecutionFailed
  exception: ValueError
  location: modules/flows.py:15 in parse
  reason: ValueError: cannot parse sample.csv
  remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.

files:
  run report: data/logs/run_report_567dca7314fc43e7b42c42f7edc6e1df.json
  failure diagnostics: data/logs/diagnostics_567dca7314fc43e7b42c42f7edc6e1df.json (verified)
  iteration 0 detail: data/logs/iterations/iteration_0.json (verified)
  events: data/logs/events_567dca7314fc43e7b42c42f7edc6e1df.jsonl
```

読み方は次のとおりです。

- `phase` は実行のどの段階で失敗したかです(値は [失敗の診断ファイル](#失敗の診断ファイル) を参照)。
- `iteration` と `node` はどのタイルのどのノードで失敗したかです。flow の本体で直接送出された例外のように、ノードの外で起きた失敗では `node: not recorded` になります。
- `location` は失敗が始まったソースのファイルと行です。rdetoolkit の中ではなくプロジェクトのコードの行が優先して選ばれます。
- `reason` は例外の連鎖のいちばん深い例外とそのメッセージです。

送り状がスキーマに合わない場合は、flow を呼ぶ前に失敗するので、`phase: pre_validate`、`iteration: none (the failure belongs to the run)`、`artifact: invoice/invoice.json` と表示され、`reason` にスキーマに合わない項目が出ます。

`--iteration N` でタイル N だけを説明し、`--full-traceback` で記録されたすべてのフレーム(ファイル、行、関数)を加えます。テキストの出力には例外のメッセージが含まれます。`--format json` では例外のメッセージをコピーしません。

診断ファイルがない場合(古い実行や、RunReport だけを別の場所にコピーした場合)は、RunReport だけから説明し、診断ファイルを使えないことを表示します。RunReport を移すときは、同じディレクトリのファイルも一緒に移してください。成功した実行には原因を付けません。

### report diagnose で失敗を一覧にする

`report diagnose` は RunReport に記録された失敗を、タイル、ノード、call id、エラーコード、カタログの対処法の形で示します。例外のメッセージや引数の値は表示しないので、結果を他の人やスクリプトに渡しやすい形です。

```bash
rdetoolkit report diagnose data/logs/run_report_<run_id>.json
```

```text
run_id: 567dca7314fc43e7b42c42f7edc6e1df
status: failed
iteration 0: modules.flows.parse#1: NodeExecutionFailed (3001)
  Remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.
```

`--json` を付けると、[共通の JSON](#共通の-json-の形) に `failures` と `evidence` を加えて出力します。

```json title="report diagnose --json(抜粋)"
{
  "command": "report diagnose",
  "status": "failed",
  "failures": [
    {
      "iteration_index": 0,
      "node_id": "modules.flows.parse",
      "call_id": "modules.flows.parse#1",
      "code": 3001,
      "name": "NodeExecutionFailed",
      "message": "Node execution failed for call {call_id}: {reason}",
      "remediation": "Inspect the chained original exception (__cause__) and the call-log entry for the failing call; ...",
      "redacted": [],
      "source": "report"
    }
  ],
  "evidence": {
    "events": { "path": "events_<run_id>.jsonl", "flags": [], "verified_records": 9 },
    "iterations": [
      {
        "iteration_index": 0,
        "iteration_detail": { "path": "iterations/iteration_0.json", "state": "verified", "flags": [] }
      }
    ]
  },
  "format": "rdetoolkit.diagnostics",
  "schema_version": "1",
  "truncated": false
}
```

`message` はエラーカタログのひな形(`{call_id}` などを埋めない文)のままです。`evidence` は RunReport の隣にある `iterations/` の詳細とイベントログが同じ実行のものかを示します。`state` が `verified` なら同じ実行のもので、別の実行のファイルなら `mismatched`、ないときは `missing` などになります。

`report diagnose` は、実行が失敗していても、レポートを読めれば終了コード 0 で終わります。CI で失敗を検出したいときは `--fail-on-error` を付けます。失敗の記録があれば 1 で終わります。

## 失敗の診断ファイル

失敗した実行では、Runner が RunReport の隣に `data/logs/diagnostics_<run_id>.json` を書きます。`format: "rdetoolkit.failure-diagnostics"`、`schema_version: "1"` の、RunReport とは別の文書です。成功した実行では書きません。`report explain` はこのファイルを読んで説明を作ります。

各失敗について、次の情報を記録します。

- `phase`: 失敗した段階。`config_load`(設定の読み込み)、`mode_resolution`(モードの判定。`prepare=` を含む)、`pre_validate`(flow を呼ぶ前の検証)、`tile_prepare`(タイルの準備と flow の引数の注入)、`node_execution`(flow または v1 のコールバックが例外を送出)、`node_argument_validation`(厳密な型チェックがノードの引数を拒否)、`artifact_publish`(raw のコピー、サムネイル、送り状の各段階など)、`post_validate`(flow のあとの送り状とメタデータの検証)、`finalize`(RunReport や `job.failed` の書き込み)のどれかです。
- `code`、`name`、`message`: RunReport の `error` や `job.failed` と同じエラーです。`category` は千の位から `config`、`registry`、`execution`、`validation`、`internal` のどれかで、`StructuredError` のコードは `structured_error` です。
- `iteration_index`、`node_id`、`call_id`、`artifact_path`: 分かっている場合だけ値が入り、それ以外は `null` です。推測で埋めることはありません。
- `location`: 失敗が始まったフレーム(ファイル、行、関数)。
- `exception` と `causes`: 失敗の元になった例外と、その `__cause__` / `__context__` の連鎖。

フレームは `file`、`line`、`function` だけを記録します。ローカル変数、ソースの行、引数の値、環境変数、入力データは書きません。ファイルのパスはプロジェクトからの相対パスか、`rdetoolkit/...` のような `sys.path` からの相対パスです。一方、例外のメッセージは送出されたとおりに(1 件 2000 文字まで)保存するので、コードやライブラリがメッセージに入れたパスや値が含まれることがあります。このファイルを組織の外に渡す前に、中身を確かめてください。

記録の上限は診断 200 件、例外ごとに内側から 64 フレーム、連鎖ごとに 8 個の例外です。

## 実行中のノードを知る

`node.started` や `node.completed` などのイベントは、タイルが終わったあとで呼び出し記録から書き出します。それとは別に、ノードの本体を実行する直前に `node.invocation_started` を、本体が戻ったとき(または例外を送出したとき)に `node.invocation_finished` を、イベントログ `events_<run_id>.jsonl` に書きます。各行は書くたびにディスクへ書き出します。

そのため、長い処理の途中でプロセスが強制終了されたり、メモリ不足で落ちたりしても、どのノードを実行中だったかが残ります。`node.invocation_finished` のない `node.invocation_started` が、最後に実行中だったと確認できたノードです。そのノードが原因だという証拠ではない点に注意してください。

`node.invocation_finished` は `call_id`、`duration_ms`、`outcome`(`completed` か `failed`)を持ち、RunReport の呼び出し記録と結び付けられます。

## 共通の JSON の形

`nodes lint --json`、`doctor --format json`、`report diagnose --json`、`report explain --format json`、`repro inspect --format json` は、同じ形の JSON を 1 つだけ標準出力に書きます。スクリプトや AI エージェントは人向けの文を解析しなくても結果を読めます。

| キー | 内容 |
| --- | --- |
| `format` | `"rdetoolkit.diagnostics"` |
| `schema_version` | `"1"`。読む側はこの値を確かめてください。知らないキーが増えていても無視して構いません |
| `producer` | 出力した rdetoolkit の名前とバージョン |
| `command` | `"nodes lint"`、`"doctor"`、`"report diagnose"`、`"report explain"`、`"repro inspect"` のどれか |
| `status` | エラーの指摘があれば `"failed"`、警告があれば `"warning"`、それ以外は `"passed"` |
| `diagnostics` | 指摘の配列。各要素は `code`(カタログの整数、または `null`)、`severity`(`error`、`warning`、`info`)、`name`、`message`、`remediation`、`subject`、必要なら `location` を持ちます |
| `truncated` | 上限で配列を切り詰めたときに `true` |
| `source` | `report diagnose` と `report explain` で、読んだレポートの形式(`{"format": "rdetoolkit.run-report", "schema_version": "2"}`) |

コマンドごとにキーが加わります。たとえば `doctor` は `checks`(各点検の `check_id`、`status`、`path`)、`data_root`、`mode`、`config`、`flow_executed`(常に `false`)、`strict` を加えます。各キーの定義は [診断 JSON リファレンス](/rdetoolkit/reference/diagnostics) を参照してください。

この形式は研究データや認証情報を外に出さないように作られています。

- 例外のメッセージ、トレースバック、ローカル変数、環境変数、引数の値、送り状や入力ファイルの値、設定値は、どのキーにもコピーしません。`message` はカタログのひな形のままで、`{reason}` などは埋めません。
- 出力するのは、ノード・flow・call の id、モジュール名、run id、相対パスです。絶対パスや入力ファイルの名前は出力しません。
- `diagnostics`、`failures`、`evidence.iterations` は、それぞれ先頭の 200 件までです。切り詰めた場合は `truncated` が `true` になります。`status` と終了コードはすべての指摘をもとに決まります。

この決まりが当てはまるのは、標準出力の JSON だけです。テキストの出力、RunReport、ログ、失敗の診断ファイル、`job.failed`、`repro export` の zip には、生の文やパスが含まれます。また、id から内容が推測できる場合もあります。どのコマンドもネットワークには何も送りません。出力を外部のサービスや AI エージェント、issue に貼る前に、内容を読んで、組織の外に出してよいかを判断してください。

## 終了コード

| コマンド | 0 | 1 | 3 |
| --- | --- | --- | --- |
| `doctor` | すべて合格(`--strict` なしなら警告があっても 0) | 失敗した点検がある。`--strict` では警告も | `PROJECT_DIR` がディレクトリでない、`--format` が不正 |
| `nodes lint` | 指摘なし | — | 指摘あり(警告も含む)、モジュールを import できない |
| `report diagnose` | 診断できた(実行が失敗していても 0) | `--fail-on-error` で失敗の記録がある | レポートがない、または読めない |
| `report explain` | 説明できた(実行が失敗していても 0) | — | レポートがない、`--format` が不正、`--iteration` のタイルがない |

どのコマンドもコマンドラインの誤り(未知のオプションなど)では終了コード 2 です。

## 現在の動作で知っておくこと

次の点は今のバージョンの動作です。結果を読むときに気を付けてください。

- `ProcessingError` に書いた対処法(`remediation`)は、`job.failed` と RunReport の `error.remediation` に入ります。`report diagnose` と `report explain` はその代わりにカタログ 3007 の一般的な対処法を表示します。自分で書いた対処法は `job.failed` か `report show` で読んでください。
- `StructuredError(ecode=...)` で決めた独自のコードは、`report diagnose` では `ExecutionError (42)` のように、番号はそのまま、名前は `ExecutionError` で表示され、対処法も一般的な文になります。独自のコードはカタログの番号と重なることがあるためです。
- 組み込みノード `set_custom_fields()` などが出す 4011〜4013 も、内部で `StructuredError` として送出されるため、`report diagnose` では `ExecutionError (4011)` と表示されます。どの項目が悪いかとその直し方は、`job.failed` のメッセージに入っています。
- 送り状がスキーマに合わない場合、`doctor` は `Invoice schema validation failed: {reason}` と、`{reason}` を埋めずに表示します。どの項目が悪いかは `rdetoolkit run REF --validate-only` か `rdetoolkit validate invoice` で確かめてください。

エラーコードの意味と直し方は、[エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling) と [エラーカタログ](/rdetoolkit/reference/error-catalog) を参照してください。

## 次のステップ

- [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging)
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)
- [診断 JSON リファレンス](/rdetoolkit/reference/diagnostics)
- [従来のトレースバック機能との互換性](/rdetoolkit/usage/structured_process/traceback)
