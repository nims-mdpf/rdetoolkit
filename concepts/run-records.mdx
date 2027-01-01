---
title: "実行記録: コールログ・RunReport・Events"
slug: concepts/run-records
sidebar:
  label: 実行記録
---

v2 の Runner は実行のたびに「何が起きたか」をファイルに残します。中心になるのは `@node` の呼び出しを 1 件ずつ記録したコールログで、RunReport とイベントログはそこから作られます。失敗した実行では原因を調べるための失敗診断ファイルも書かれます。このページでは、各記録の中身と、どの記録を何に使うかを説明します。

記録は実行を制御しません。flow とノードの動きは、記録があってもなくても同じです。

## 記録されるファイル

| ファイル | 中身 | 実行をまたいで残るか |
|----------|------|----------------------|
| `data/logs/run_report_<run_id>.json` | 実行全体の結果(RunReport) | 残る |
| `data/logs/events_<run_id>.jsonl` | 実行中のイベントを 1 行 1 件で並べたもの | 残る |
| `data/logs/iterations/iteration_<n>.json` | タイル `n` のコールログの全項目 | 次の実行の反復開始時に消える |
| `data/logs/diagnostics_<run_id>.json` | 失敗した段階と例外の連鎖(失敗診断ファイル) | 残る。失敗した実行でだけ書かれる |
| `data/job.failed` | RDE 基盤に渡す失敗の通知 | 実行が `failed` のときだけ書かれる |

`<run_id>` は実行ごとに振られる 32 桁の 16 進文字列です。`rdetoolkit run` は、同じ RunReport を標準出力にも JSON で出します。flow の入口は `rdesys_*.log` を書きません。`data/logs/` の下は v1 の成果物契約の対象外です。

```mermaid
flowchart LR
    N["@node の呼び出し"] --> C["コールログ<br/>(CallLogRecorder)"]
    C --> I["iterations/iteration_n.json"]
    C --> R["run_report_run_id.json"]
    C --> E["events_run_id.jsonl"]
    R --> J["job.failed<br/>(failed のときだけ)"]
    R --> G["rdetoolkit report trace"]
    R --> D["diagnostics_run_id.json<br/>(失敗したときだけ)"]
```

## コールログ(`NodeCallRecord`)

Runner の実行中に `@node` が呼ばれると、呼び出し 1 件につき 1 つの `NodeCallRecord` が作られます。

| フィールド | 中身 |
|------------|------|
| `call_id` | `ノード id#seq` の形の呼び出し id(例: `main.normalize#2`) |
| `node_id` | ノード id |
| `parent_flow` | その呼び出しを直接囲んでいる `@flow` の id |
| `seq` | 実行全体での通し番号。タイルをまたいで増え続ける |
| `iteration_index` | 呼び出しが属するタイルの番号 |
| `started_at` | 呼び出しの開始時刻(ISO 8601、UTC) |
| `duration_ms` | 所要時間(ミリ秒) |
| `status` | `completed` または `failed` |
| `inputs` | 引数名ごとの型の要約 |
| `outputs` | 戻り値の型の要約(タプルなら要素ごと) |
| `error` | 失敗したときの例外の型名とメッセージ |

`seq` は呼び出しが終わった順に振られます。ノードの中で別のノードを呼んだ場合は、内側のノードが先に番号を受け取ります。

`parent_flow` は、普通の flow なら RunReport の `flow_id` と同じ値です。flow の中から別の flow を呼んだ場合、内側の flow で呼ばれたノードの `parent_flow` は内側の flow の id になります。処理スケルトン(`ProcessingTemplate`)の実行では、slot と hook の記録の `parent_flow` は `null` です(`__flow__` は `@flow` を通らないため。RunReport の `flow_id` はクラスの `モジュール名.クラス名` です)。

型の要約(`inputs` と `outputs` の各要素)は、型名 `type_name` と、値の `repr` の先頭部分 `repr_head` を持ちます。`repr_head` は既定で先頭 80 文字を残します。値の中身を残したくないときは、v2 形式の設定(プロジェクト直下の `rdeconfig.yaml` など)で無効にできます。v1 形式の `data/tasksupport/rdeconfig.yaml` に書いた `provenance` は Runner の設定にならず、`custom` の下に入ります。

```yaml
provenance:
  repr_head: "off"     # on(既定)| off
  repr_head_len: 80
```

コールログが記録するのは、呼び出しの順序、所要時間、成否、型までです。値の同一性は追跡しないので、あるノードの戻り値が別のノードの引数になったかどうかは記録に残りません。設定のキー名は `provenance` ですが、データの来歴(lineage)を記録する機能ではありません。

`iterations/iteration_<n>.json` には、そのタイルの `NodeCallRecord` がすべての項目つきで入ります。ファイルの最上位は次の項目を持ちます。

| フィールド | 中身 |
|---|---|
| `schema_version` | このファイルの形式のバージョン。現在は `"1"` |
| `run_id` | このファイルを書いた実行の id |
| `iteration_index` | タイルの番号 |
| `status` | `completed` または `failed` |
| `call_records` | `NodeCallRecord` のリスト |
| `outputs` | flow の戻り値の型の要約 |
| `error` | タイルが失敗したときのエラー |

このファイルはタイルの番号ごとに次の実行で上書きされます。`run_id` が RunReport と一致するかを見れば、そのファイルがどの実行のものかを確かめられます。`rdetoolkit report diagnose` も、この照合をしてから詳細を使います。

```json title="data/logs/iterations/iteration_0.json(抜粋)"
{
  "schema_version": "1",
  "run_id": "<run_id>",
  "iteration_index": 0,
  "status": "completed",
  "call_records": [
    {
      "call_id": "rdetoolkit.nodes.io.read_csv_with_header#1",
      "node_id": "rdetoolkit.nodes.io.read_csv_with_header",
      "parent_flow": "main.pipeline",
      "seq": 1,
      "iteration_index": 0,
      "started_at": "2026-11-11T16:21:15.791909+00:00",
      "duration_ms": 4.49,
      "status": "completed",
      "inputs": {
        "path": {
          "type_name": "pathlib.PosixPath",
          "repr_head": "PosixPath('data/inputdata/s1.csv')"
        }
      },
      "outputs": [
        {
          "type_name": "pandas.core.frame.DataFrame",
          "repr_head": "   x  y\n0  1  2\n1  2 -8"
        }
      ],
      "error": null
    }
  ]
}
```

## RunReport

RunReport は実行全体の結果です。`run(flow=...)` の戻り値であり、`data/logs/run_report_<run_id>.json` にも保存されます。

| フィールド | 中身 |
|------------|------|
| `schema_version` | スキーマのバージョン。現在は `"2"` |
| `run_id` | 実行 id |
| `status` | `success`、`partial`、`failed` のいずれか |
| `flow_id` | 実行した flow の id |
| `mode` | 決定されたモード名(小文字) |
| `started_at` | 開始時刻 |
| `duration_ms` | 所要時間(ミリ秒) |
| `config_digest` | 実際に使った設定のダイジェスト(`sha256:...`) |
| `iterations` | タイルごとの結果のリスト |
| `warnings` | 警告のリスト |
| `error` | 実行全体が `failed` のときのエラー |

`iterations` の各要素は、`index`、`datatile_id`、`status`、`node_calls`、`error`、`title`、`target`、`stacktrace` を持ちます。`node_calls` はコールログの要約で、`call_id`、`node_id`、`seq`、`status`、`duration_ms` だけを含みます。`parent_flow` や型の要約が必要なときは `iterations/iteration_<n>.json` を読んでください。

`error` は `code`、`name`、`message`、`remediation`(対処法)、`call_id` を持ちます。`code` はエラーカタログの番号です。一覧は [エラーカタログ](/rdetoolkit/reference/error-catalog) を参照してください。

### 終了コード

終了コードは `status` から決まります。

| `status` | `exit_code` |
|----------|-------------|
| `success` | 0 |
| `failed` | 1 |
| `partial` | 2 |

`rdetoolkit run` は、この値を終了コードにします。引数の誤りや flow が見つからないときは、使い方の誤りとして終了コード 3 で終わります。

Python の API では `RunReport.exit_code` で同じ値を読めます(JSON には含まれません)。`run(flow=..., exit_on_failure=True)` を使うと、`failed` と `partial` のときに同じ終了コードでプロセスを終えます。

### `config_digest`

`config_digest` は、実際に使った設定をキーの順に並べ、空白なしの UTF-8 JSON にしたものの sha256 です。YAML のキーの順序を入れ替えても値は変わりません。リストの順序と値の型は区別されます。

:::note[2.0.0rc1 との互換性]
`config_digest` の計算方法は 2.0.1 で変わりました。2.0.0rc1 が書いた RunReport のダイジェストは 2.0.1 の値と一致しないので、`rdetoolkit repro export` はその RunReport を拒否します(終了コード 3)。同じ設定でも、2.0.1 で再実行して RunReport を作り直してください。
:::

## イベントログ

`events_<run_id>.jsonl` は、実行中の出来事を 1 行に 1 件ずつ JSON で並べたファイルです。1 行目は実行の情報を持つ `run.meta` 行で、その後に次のイベントが続きます。

| イベント | 書かれるとき |
|---|---|
| `run.started`、`run.completed` | 実行の開始と終了 |
| `prepare.started`、`prepare.completed`、`prepare.failed` | `@flow(prepare=...)` の前処理の開始と終了 |
| `iteration.started`、`iteration.completed` | タイルの開始と終了 |
| `node.invocation_started`、`node.invocation_finished` | ノードの本体が始まる直前と、戻った直後(実行中に書く) |
| `node.argument_rejected` | `execution.type_check: strict` でノードの引数が拒否されたとき |
| `node.started`、`node.completed`、`node.failed` | flow が戻った後に、コールログから 1 呼び出しずつ |
| `warning` | 警告(W1001、W1002 など)が出たとき |

### 実行中に書かれるイベントと、後から書かれるイベント

`node.invocation_started` は、ノードの本体が始まる直前に書かれ、すぐにファイルへ書き出されます(flush)。本体が戻るか例外を送出すると、対応する `node.invocation_finished` が書かれます。そのため、長いノードの途中でプロセスが強制終了されても、どのノードを実行していたかがイベントログに残ります。

```json title="node.invocation_finished の payload の例"
{"invocation_id": "inv-1", "iteration_index": 0, "outcome": "completed", "call_id": "rdetoolkit.nodes.io.read_csv_with_header#1", "duration_ms": 1.60}
```

`invocation_id` は実行の中で一意の番号で、ノードの中から別のノードを呼んだときは `parent_invocation_id` で外側の呼び出しを指します。`call_id` は、呼び出しが記録されたときのコールログの `call_id` です。

一方、`node.started`、`node.completed`、`node.failed` は、各タイルの flow が戻った後に、コールログから `seq` の順で書き出されます。各行の `timestamp` は書き出した時刻なので、ノードの実行時刻は `node.*` ではなくコールログの `started_at` で確かめてください。

`node.argument_rejected` は、型チェックで引数が拒否されたノードの id、引数名、期待した型、実際の型名を記録します。値そのものは記録しません。引数が拒否されたノードは本体が呼ばれないので、コールログには記録されません。

### イベントログの上限

イベントログには 1 実行あたり 64 MiB の上限があります。上限を超えそうになると、Runner は W1002(`EventsLogTruncated`)の `warning` を 1 回だけ書き、標準エラーにも 1 行出します。それ以降、その実行の `node.` で始まるイベントは書かれません。`run.*`、`prepare.*`、`iteration.*`、`warning` のイベントは書き続けるので、実行の大まかな流れは残ります。

RunReport はイベントログからではなく Runner が持つタイルの結果とコールログから作られます。イベントログは観察用の出力で、書き込みに失敗しても RunReport は変わりません。

## 失敗診断ファイル

失敗した実行でだけ、RunReport の隣に `data/logs/diagnostics_<run_id>.json` が書かれます。RunReport が「何が失敗したか」を記録するのに対し、このファイルは「どの段階で、どの例外が、どのソースの行で起きたか」を記録します。

| 記録する内容 | 例 |
|---|---|
| 失敗した段階(`phase`) | `config_load`、`mode_resolution`、`pre_validate`、`tile_prepare`、`node_execution`、`node_argument_validation`、`artifact_publish`、`post_validate`、`finalize` |
| 公開されたエラーコード | `3001` |
| 例外の型と、`__cause__` / `__context__` でつながった例外の連鎖 | `KeyError` |
| 例外が起きたソースの場所 | `main.py:10 in pipeline` |
| わかっていれば、タイル、ノード、呼び出し、成果物 | `iteration 0`、`main.parse#1` |

スタックのフレームは、ファイル、行番号、関数名だけを記録します。ローカル変数、引数の値、環境変数は記録しません。例外のメッセージは記録されるので、メッセージに入力値を含めて例外を送出した場合は、その値もファイルに残ります。プロジェクトと `sys.path` の外にあるファイルは `<external>/<ファイル名>` と書かれ、絶対パスは残りません。

このファイルは、`format` が `rdetoolkit.failure-diagnostics` で、RunReport とは別に `schema_version: "1"` を持ちます。直接読むより、`rdetoolkit report explain` で読むのが簡単です。

```bash
rdetoolkit report explain data/logs/run_report_<run_id>.json
```

このファイルが書けなくても、実行の結果は変わりません。使い方は[診断](/rdetoolkit/usage/diagnostics)で、形式は[診断の JSON スキーマ](/rdetoolkit/reference/diagnostics#失敗診断ファイル)で説明します。

## `job.failed`

`data/job.failed` は、RDE 基盤に構造化処理の失敗を伝えるファイルです。実行全体が `failed` のときだけ書かれ、`partial` や `success` では書かれません。`--validate-only` の実行でも書かれません。後から成功した実行でも、前の実行が書いた `job.failed` は消えないので、結果は最新の RunReport で確かめてください。

```text title="data/job.failed"
ErrorCode=3001
ErrorMessage=Node execution failed for call main.count_lines#5: cannot parse Remediation: ...
```

形式は v1 と同じです。`ErrorCode` には RunReport の `error.code` が入ります。flow やノードが `StructuredError(emsg, ecode)` を送出した場合は、その `ecode` と `emsg` がそのまま入ります。

## コールログを見る

`rdetoolkit report trace` は RunReport から、タイルごとの呼び出しの順序を表示します。出力の見出しは「Call Sequence」で、データフローのグラフではありません。`--format` には `json`(既定)、`mermaid`、`html` を指定できます。

```bash
rdetoolkit report trace data/logs/run_report_<run_id>.json --format mermaid
```

```text title="出力例"
flowchart TB
    %% Call Sequence
    subgraph tile_0["Tile 0: completed"]
        call_0_0["1. rdetoolkit.nodes.io.read_csv_with_header#1 (rdetoolkit.nodes.io.read_csv_with_header) - completed, 1.952917082235217 ms"]
        call_0_1["2. rdetoolkit.nodes.structured.save_csv#2 (rdetoolkit.nodes.structured.save_csv) - completed, 1.9446669612079859 ms"]
        call_0_0 -->|seq| call_0_1
    end
```

矢印は呼び出しの順序(`seq`)を表し、値の受け渡しは表しません。RunReport の読み方と活用法は [RunReport の活用](/rdetoolkit/usage/run-reports) を、スキーマの全項目は [RunReport リファレンス](/rdetoolkit/reference/run-report) を参照してください。

## 次に読むページ

- [RunReport の活用](/rdetoolkit/usage/run-reports)
- [診断](/rdetoolkit/usage/diagnostics)
- [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging)
