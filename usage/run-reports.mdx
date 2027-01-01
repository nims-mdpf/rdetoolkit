---
title: 実行結果を確認・再現する
slug: usage/run-reports
---

このページは構造化処理を実行したあとに結果を確かめる方法と、同じ入力で実行し直すための一式を書き出す方法を説明します。「成功したのか、どのタイルで失敗したのか、どのノードがどの順に呼ばれたのか」を知りたい方と、実行を別の環境で再現したい方が対象です。

いちばん短い手順は次の 2 つです。

```bash
rdetoolkit report show data/logs/run_report_<run_id>.json   # 結果の要約を見る
rdetoolkit report trace data/logs/run_report_<run_id>.json --format mermaid  # 呼び出し順を見る
```

失敗の原因を調べる方法は [診断コマンドで原因を調べる](/rdetoolkit/usage/diagnostics) で説明します。

## 実行のたびに書かれるファイル

Runner は実行のたびに `data/logs/` に次のファイルを書きます。`rdetoolkit run`、`workflows.run(flow=...)`、v1 形式の `workflows.run(custom_dataset_function=...)` のどれで実行しても同じです。

| ファイル | 内容 |
| --- | --- |
| `run_report_<run_id>.json` | 実行全体の結果(RunReport)。このページで主に扱います |
| `events_<run_id>.jsonl` | 実行中のイベントを 1 行 1 件で記録したログ |
| `iterations/iteration_<N>.json` | タイルごとのノード呼び出しの詳細(引数と戻り値の型、値の先頭部分) |
| `diagnostics_<run_id>.json` | 失敗の診断ファイル。失敗した実行のときだけ書きます([診断コマンド](/rdetoolkit/usage/diagnostics#失敗の診断ファイル) を参照) |
| `rdesys_<タイムスタンプ>.log` | v1 形式の入口だけが書くログ |

`run_id` は実行ごとに変わるので、`run_report_*`、`events_*`、`diagnostics_*` は実行をまたいで残ります。`iterations/` はタイルの処理を始めるときに空にされるため、最後の実行の分だけが残ります。何が記録され、何が記録されないかは [実行記録の考え方](/rdetoolkit/concepts/run-records) を参照してください。

## RunReport を読む

RunReport は実行の状態、タイルごとの結果、失敗したときのエラーをまとめた JSON です。`rdetoolkit run` は同じ内容を標準出力にも書きます。ノードの中で `ValueError` が起きて失敗した実行の例です(長い値は省略しています)。

```json title="data/logs/run_report_<run_id>.json"
{
  "schema_version": "2",
  "run_id": "567dca7314fc43e7b42c42f7edc6e1df",
  "status": "failed",
  "flow_id": "modules.flows.plain",
  "mode": "invoice",
  "started_at": "2026-11-21T01:58:17",
  "duration_ms": 5.160093307495117,
  "config_digest": "sha256:b8d2bdd4...",
  "iterations": [
    {
      "index": 0,
      "datatile_id": "sample",
      "status": "failed",
      "node_calls": [
        {
          "call_id": "modules.flows.parse#1",
          "node_id": "modules.flows.parse",
          "seq": 1,
          "status": "failed",
          "duration_ms": 0.0438750721514225
        }
      ],
      "error": { "code": 3001, "name": "NodeExecutionFailed", "...": "..." },
      "title": "toy dataset",
      "target": "data/inputdata/sample.csv",
      "stacktrace": "Traceback (most recent call last): ..."
    }
  ],
  "warnings": [
    { "code": 3001, "message": "1 iteration(s) failed", "failed_count": 1 }
  ],
  "error": {
    "code": 3001,
    "name": "NodeExecutionFailed",
    "message": "Node execution failed for call modules.flows.parse#1: cannot parse sample.csv Remediation: ...",
    "remediation": "Inspect the chained original exception (__cause__) and the call-log entry for the failing call; ...",
    "call_id": "modules.flows.parse#1"
  }
}
```

主なフィールドの意味は次のとおりです。

- `status`: `success`(全タイル成功)、`partial`(一部のタイルだけ失敗)、`failed`(失敗)のいずれかです。
- `iterations`: タイルごとの結果です。`status` は `completed` か `failed` で、そのタイルで呼ばれたノードの記録 `node_calls`、失敗したときの `error` と Python のトレースバック `stacktrace` を持ちます。
- `error`: 実行を失敗させたエラーです。エラーコード `code`、名前 `name`、メッセージ `message`、対処法 `remediation`、失敗したノード呼び出しの `call_id` を持ちます。`data/job.failed` にも同じ `code` と `message` が書かれます。
- `warnings`: 失敗したタイルがあったときの要約(`failed_count`)が入ります。`W1001` などの警告は標準エラー出力とイベントログに出ます。
- `config_digest`: 実際に使われた設定のダイジェストです。`repro export` が、書き出す設定が実行時と同じかを確かめるのに使います。

`node_calls` には、`@node` を付けた関数の呼び出しだけが、呼び出しが終わった順に並びます。ノードの中から別のノードを呼んだ場合は、内側のノードが外側より先に並びます。各フィールドの定義は [RunReport リファレンス](/rdetoolkit/reference/run-report)、エラーコードの意味は [エラーコードの考え方](/rdetoolkit/concepts/error-codes) を参照してください。

## report show で要点を表示する

`report show` は状態、タイル数、失敗したノード呼び出し、エラーメッセージだけを表示します。

```bash
rdetoolkit report show data/logs/run_report_<run_id>.json
```

```text
run_id: 567dca7314fc43e7b42c42f7edc6e1df
status: failed
iterations: 1
failed call_id: modules.flows.parse#1
error: Node execution failed for call modules.flows.parse#1: cannot parse sample.csv Remediation: ...
```

ファイルがない場合や RunReport として読めない場合は、終了コード 3 で終わります。

## report trace でノードの呼び出し順を表示する

`report trace` は記録されたノードの呼び出し順(Call Sequence)を表示します。これは実行後の呼び出し記録で、データの依存関係を示す図ではありません。2 つのノードを順に呼ぶ flow を実行した例です。

```bash
rdetoolkit report trace data/logs/run_report_<run_id>.json --format mermaid
```

```text
flowchart TB
    %% Call Sequence
    subgraph tile_0["Tile 0: completed"]
        call_0_0["1. modules.flows.count_rows#1 (modules.flows.count_rows) - completed, 0.13562501408159733 ms"]
        call_0_1["2. modules.flows.summarize#2 (modules.flows.summarize) - completed, 0.3029580693691969 ms"]
        call_0_0 -->|seq| call_0_1
    end
```

`--format` には次の値を指定できます。

- `json`(既定): タイルごとの呼び出し記録を、`"title": "Call Sequence"` を持つ JSON で出力します。
- `mermaid`: Mermaid の `flowchart TB` を出力します。タイルごとの `subgraph` の中に呼び出しを順に並べ、`seq` の矢印でつなぎます。Markdown に貼ると図として表示されます。
- `html`: タイルごとに呼び出しを番号付きリストにした HTML ページを出力します。

出力は標準出力に書かれるので、ファイルに保存するときはリダイレクトします。

```bash
rdetoolkit report trace data/logs/run_report_<run_id>.json --format html > trace.html
```

## イベントログで実行の流れを追う

`events_<run_id>.jsonl` には、`run.started`、`iteration.started`、`node.started`、`node.completed`、`iteration.completed`、`run.completed` などのイベントが 1 行ずつ記録されます。イベントの行は `schema_version`、`run_id`、`name`(イベント名)、`timestamp`、`node_id`、`payload` を持ちます。

イベントの中には、ノードの本体を実行する直前と直後に書く `node.invocation_started` と `node.invocation_finished` があります。各行は書くたびにディスクへ書き出されるので、長い処理の途中でプロセスが強制終了されても、どのノードを実行中だったかが残ります。`node.invocation_finished` のない `node.invocation_started` は「最後に実行中だったと確認できたノード」です。そのノードが失敗の原因だという証拠ではありません。詳しくは [診断コマンドで原因を調べる](/rdetoolkit/usage/diagnostics#実行中のノードを知る) を参照してください。

## Python から結果を使う

`workflows.run(flow=...)` は RunReport を返します。既定では、失敗しても例外を送出せず、プロセスの終了コードも変えません。`report.exit_code` は成功で 0、失敗で 1、一部失敗で 2 を返します。`iterations` の各要素は辞書なので、キーで値を取り出します。

```python title="main.py"
from rdetoolkit import workflows

from modules.flows import pipeline

report = workflows.run(flow=pipeline)

for iteration in report.iterations:
    print(iteration["index"], iteration["status"])

if report.error is not None:
    print(report.error["code"], report.error["name"])

raise SystemExit(report.exit_code)
```

`workflows.run(flow=pipeline, exit_on_failure=True)` と書くと、RunReport と `job.failed` を書き終えたあとで、失敗なら 1、一部失敗なら 2 の終了コードでプロセスを終了します。

## repro で実行を再現する

`repro` は終わった実行を zip に書き出し、別のディレクトリや別のマシンで同じ入力と設定のまま実行し直せるようにします。不具合を報告するとき、修正後に同じ入力で確かめるとき、回帰テストを作るときに使います。

:::note[2.0.0rc1 が書いた RunReport]
`config_digest` の計算方法が変わったため、2.0.0rc1 が書いた RunReport は、設定が同じでも `repro export` で拒否されます(終了コード 3)。2.0.1 で実行し直してから書き出してください。
:::

### repro export で zip に書き出す

```bash
rdetoolkit repro export data/logs/run_report_<run_id>.json -o repro.zip
```

完全な zip には、実行の入力(`data/inputdata`、`data/invoice`、`data/tasksupport`)、RunReport、実際に使われた設定(`rdeconfig.yaml`)、中身の一覧 `repro_manifest.json` が入ります。書き出す前に、ディレクトリごとのファイル数とバイト数と、次の警告が標準エラー出力に出ます。

```text
Warning: this archive contains the run's raw input files, invoice, report and effective config. They may hold unpublished research data, personal data or credentials. Review the archive before sharing it; nothing is uploaded. Use --manifest-only for metadata without data.
  data/inputdata/: 1 files, 12 bytes
  data/invoice/: 1 files, 752 bytes
  data/tasksupport/: 2 files, 1338 bytes
  data/logs/run_report_322b255369ea46e2bbe3fca9b6ee6f10.json: 1048 bytes
  rdeconfig.yaml: 3 bytes (effective config)
  total before compression: 3153 bytes
repro.zip
```

zip には未公開の研究データや個人情報が入っているかもしれません。`repro export` は何もアップロードしませんが、zip を外部のサービスや issue、AI エージェントに渡す前に、必ず中身を確かめてください。

書き出しには次の決まりがあります。

- `-o` に既存のファイルを指定すると、置き換えずに終了コード 3 で止まります。
- 入力の中のシンボリックリンクや特殊なファイルは、たどらずに拒否します(終了コード 3)。必要なデータはプロジェクトの中にコピーしてください。
- 設定は RunReport の `config_digest` を再現できるときだけ書き出します。`rdetoolkit run --config` で設定を上書きして実行した場合は、同じ YAML を `--config` で渡してください。渡さないと終了コード 3 で止まります。
- 処理のコード(`main.py` や flow を定義したモジュール)は zip に入りません。
- zip に入る入力は、`repro export` を実行した時点の `data/inputdata`、`data/invoice`、`data/tasksupport` の中身そのままです。実行したときの入力の写しではありません。失敗のあとで入力を書き換えてから書き出すと、zip には書き換えたあとの入力が入ります。失敗した実行をそのまま残したいときは、入力を直す前に書き出してください。

```bash
rdetoolkit repro export data/logs/run_report_<run_id>.json -o repro.zip --config overrides.yaml
```

データを渡したくないときは、`--manifest-only` を付けます。zip には `repro_manifest.json` だけが入り、ファイルのサイズと SHA-256、`config_digest`、記録された環境、`report diagnose` の結果が書かれます。入力の中身もファイル名も入らないので、`repro import` では使えません。同じファイルを持っている人はダイジェストからファイルを特定できるため、匿名化にはならない点に注意してください。

```bash
rdetoolkit repro export data/logs/run_report_<run_id>.json -o meta.zip --manifest-only
```

### repro_manifest.json の中身

`repro_manifest.json` は `schema_version: "3"`、`format: "rdetoolkit.repro-manifest"` の JSON です。完全な zip では `archive_kind` が `"full"`、`replayable` が `true` で、`files` に全メンバーの `path`、`byte_count`、`sha256` が並びます。`--manifest-only` の zip では `archive_kind` が `"manifest-only"`、`replayable` が `false` です。

どちらの zip にも、`repro export` を実行した時点の環境が `provenance` として記録されます。実行したときの環境ではない点に注意してください。

| 項目 | 記録する内容 |
| --- | --- |
| `rdetoolkit` | バージョン |
| `python` | 実装とバージョン |
| `platform` | OS の名前、リリース、マシンの種類 |
| `git` | プロジェクトが git の作業ツリーにあるときのコミットと、追跡中のファイルに変更があるか |
| `lockfile` | プロジェクト直下の `uv.lock`、`poetry.lock`、`pdm.lock`、`Pipfile.lock`、`pylock.toml` のうち最初に見つかったものの名前と SHA-256 |
| `source_code` | 常に `not_included`。処理のコードは zip に入りません |

各項目は `status` が `known`、`unavailable`(理由付き)、`not_included` のどれかです。ホスト名、ユーザー名、絶対パス、git のリモートやブランチ名は記録しません。

### repro inspect で中身を確かめる

`repro inspect` は zip を展開せずに、各ファイルが manifest の SHA-256 と一致するかと、記録された環境を表示します。`--format json` で、[診断コマンドと共通の JSON](/rdetoolkit/usage/diagnostics#共通の-json-の形) を出力します。

```bash
rdetoolkit repro inspect repro.zip
```

```text
Archive: full, manifest schema_version 3, replayable
Config digest: sha256:b8d2bdd4a8ca0559e3cd129368e7804417080dad31886d6ef506ad977fb75825
Verified inputs: 6 of 6 files match the manifest's SHA-256 digests
Known provenance (captured at export):
  rdetoolkit: 2.0.1
  python: CPython 3.13.7
  platform: Darwin 25.5.0 arm64
Unknown or unavailable:
  git: the project is not in a git checkout with a commit
  lockfile: unavailable (no readable reason recorded)
  source_code: repro archives never contain the flow's source code; supply it separately at the recorded commit
Note: matching digests show that the archive is intact and consistent; ...
```

zip の中のファイルが manifest と一致しない場合は、`checksum mismatch:` の行にそのファイル名を示して終了コード 3 で終わります。環境の一部が記録されていないだけなら終了コード 0 です。

### repro import で展開して実行し直す

`repro import` は完全な zip を新しい(または空の)ディレクトリに展開します。

```bash
rdetoolkit repro import repro.zip restored
```

```text
Verified 6 archived files against the SHA-256 digests in repro_manifest.json.
restored
```

`repro import` は展開する前に zip を厳しく検査します。

- 展開先が空でない場合や、シンボリックリンクの場合は拒否します。上書きはしません。
- `repro export` が書く構成以外のファイル、絶対パスや `..` を含む名前、リンクや特殊なエントリー、大きすぎる zip は拒否します。
- manifest が `"3"` の場合は、全ファイルの SHA-256 を照合します。1 つでも一致しなければ、展開先を作らずに止まります。
- 展開は展開先の隣の一時ディレクトリで行い、設定のダイジェストが manifest と RunReport に一致したときだけ展開先の名前に変えます。失敗した場合、展開先は元のままです。
- `--manifest-only` の zip は拒否します。

どの場合も終了コードは 3 です。ダイジェストが一致しても、zip の各部分の組み合わせが正しいことが分かるだけで、誰が作った zip か、データと設定が信頼できるかは分かりません。他の人から受け取った zip は、内容を確かめてから実行してください。schema_version が `"1"` の古い zip も展開できますが、ファイルごとのチェックサムと環境の記録がないことを標準エラー出力に表示します。

zip には処理のコードが入っていないので、展開したディレクトリにコードを置いてから実行します。

```bash
cd restored
rdetoolkit run modules.flows:pipeline
```

:::warning[invoice は実行後の状態で書き出されます]
`repro export` は、書き出す時点の `data/invoice` を zip に入れます。マジック変数の置換や [説明欄の自動転記](/rdetoolkit/usage/structured_process/feature_description) を使っていると、実行中に `invoice/invoice.json` が書き換わります。展開したものをそのまま実行すると、書き換え後の送り状が入力になります。元の送り状で再現したい場合は、実行前の `invoice.json` に置き換えてから実行してください。
:::

### repro to-pytest で回帰テストにする

`repro to-pytest` は完全な zip から、その実行を再現する pytest のテストファイルを作ります。直した不具合が再び起きないことを、以後のテストで確かめ続けるためのものです。実行する flow は `--ref` で必ず指定します。ケースの入力は、`--project`(`repro import` で作ったディレクトリなど)か `--stage-inputs`(新しいディレクトリに展開して使う)のどちらか一方で指定します。

```bash
rdetoolkit repro to-pytest repro.zip --ref modules.flows:pipeline -o tests/test_regression.py --project ./restored
rdetoolkit test tests/test_regression.py
```

生成されたテストは既定で `status == "success"`(修正後の期待)を確かめます。zip に記録された失敗をそのまま期待値にはしません。失敗を期待値にしたいときは、結果を確かめたうえで `--expect-status failed` を付けます。生成されたファイルにはアサーションのひな形と確認手順がコメントで入っているので、内容を見直してからコミットしてください。`--stage-inputs` は測定データをテスト用のディレクトリにコピーするため、そこに置いてよいデータのときだけ使ってください。テストの書き方は [構造化処理をテストする](/rdetoolkit/usage/testing) を参照してください。

各オプションと終了コードは [CLI リファレンスの repro](/rdetoolkit/reference/cli#repro) にあります。

## 次のステップ

- [診断コマンドで原因を調べる](/rdetoolkit/usage/diagnostics)
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)
- [実行記録の考え方](/rdetoolkit/concepts/run-records)
- [CLI の使い方](/rdetoolkit/usage/cli)
