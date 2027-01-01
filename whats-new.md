---
title: v2 の新機能
slug: whats-new
sidebar:
  label: 新機能の一覧
---

このページは v1 と比べて v2 で加わったものを分野ごとにまとめた一覧です。v1 の構造化処理を持っている方と、v2 で何ができるかを先に知りたい方を対象にしています。各項目のリンク先に詳しい説明があります。v2 の仕組み(eager 実行、`@node` と `@flow`、予約型、Runner、登録モード、エラーコード、実行記録、処理スケルトン)は、サイドバーでこのページの下に並ぶページで説明しています。

v1 の `workflows.run(custom_dataset_function=...)` は v1 の契約を保ったまま動きます。既存の構造化処理は書き換えなくても v2 で実行できます。

## 2.0.0rc1 から更新する場合

このマニュアルは rdetoolkit 2.0.1 を説明しています。2.0.0rc1 を使っている場合は、`pip install -U rdetoolkit` で更新してください。2.0.0rc1 からの変更は[リリースノート](/rdetoolkit/releases)にあります。

## 処理の書き方

### `@flow` はそのまま実行される

v1 では入力と出力のパスを受け取るコールバック関数を書いていました。v2 では `@flow` を付けた関数を書き、必要な値を型注釈で受け取ります。

```python title="v1 の書き方"
import pandas as pd
from rdetoolkit import workflows


def dataset(srcpaths, resource_paths):
    for src in resource_paths.rawfiles:
        df = pd.read_csv(src)
        df.to_csv(resource_paths.struct / f"{src.stem}.csv", index=False)


if __name__ == "__main__":
    workflows.run(custom_dataset_function=dataset)
```

```python title="v2 の書き方"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    for src in paths.rawfiles:
        df = read_csv_with_header(src)
        save_csv(df, out, f"{src.stem}.csv")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

flow 関数は普通の Python として実行されます(eager 実行)。実行前にグラフを組み立てる段階はありません。理由は[v2 の設計思想と eager 実行](/rdetoolkit/concepts/eager-execution)で説明します。

- `@node`: 関数を登録し、Runner の実行中の呼び出しを記録します。関数の中身は変わらず、pytest から直接呼べます。[`@node` と `@flow`](/rdetoolkit/concepts/node-and-flow)
- 予約型: `InputPaths`、`OutputContext`、`RdeConfig`、`InvoiceData`、`IterationInfo` の 5 つです。引数にこの型注釈を書くと、Runner がタイルごとに値を渡します。[予約型と依存性注入](/rdetoolkit/concepts/reserved-types)
- `@flow(prepare=fn)`: 連結された装置ファイルの分割など、入力の前処理を宣言します。Runner はモードを判定する前に `fn(inputdata, config)` を呼ぶので、前処理で作ったファイルがモードとタイルを決めます。[`@node` と `@flow`](/rdetoolkit/concepts/node-and-flow#入力の前処理を宣言する)
- `@flow(error_code=, error_message=)`: flow 本体の例外を、指定したエラーコードとメッセージにまとめます。[`@node` と `@flow`](/rdetoolkit/concepts/node-and-flow#失敗時のエラーコードとメッセージ)
- `workflows.run(flow=..., exit_on_failure=True)`: 失敗なら終了コード 1、一部のタイルだけ失敗なら 2 でプロセスを終えます。[Runner と実行の流れ](/rdetoolkit/concepts/runner)
- 処理スケルトン(`ProcessingTemplate`): 骨格をドメインパッケージが持ち、利用者は slot だけを書く仕組みです。[処理スケルトンと段階的な書き方](/rdetoolkit/concepts/templates)

### 組込ノードが増えた

読み込み、保存、画像、グラフ、メタデータの部品は `rdetoolkit.nodes` にまとまっています。`read_lines`、`read_key_values`、`list_excel_sheets`、`detect_encoding`、`save_html_figure`、`render_png`、`copy_file`、`remove_raw_copy`、`replace_raw_copy`、`save_image`、`run_program`(外部の変換プログラムの実行)、`artifact_logger`、`describe_features` などが加わり、`save_csv` や `read_csv_with_header` に文字コードや書式の指定が増えました。一覧は `rdetoolkit nodes list` で確認できます。[組込ノード](/rdetoolkit/usage/builtin-nodes)

## 実行の仕組み

### すべての入口が 1 つの Runner を通る

`run(flow=...)`、`rdetoolkit run <モジュール>:<関数>`、v1 の `run(custom_dataset_function=...)` は、同じ Runner で実行されます。Runner は設定の読み込みから `job.failed` の出力までを受け持ち、flow はタイルごとに 1 回呼ばれます。[Runner と実行の流れ](/rdetoolkit/concepts/runner)

v1 の入口では次の契約を v1.7.1 と同じに保ちます。

- コールバックのシグネチャ `(srcpaths, resource_paths)`
- 戻り値の JSON(タイルごとの status の一覧)
- 失敗時の `SystemExit(1)` と、最初の失敗で止まる動作
- `data/job.failed` の書式
- 出力ディレクトリの構成(`raw/`、`structured/`、`divided/NNNN/` など)
- `data/logs/rdesys_<タイムスタンプ>.log`

v1 と結果が変わるケースは[v1 と結果が変わるケース](/rdetoolkit/migration/differences)にまとめています。

### 登録モードの選び方が厳密になった

v2 の flow の入口では、設定 `system.extended_mode` で明示したモードと入力ファイルが食い違うと、知らせずに上書きすることはせず、エラー([E1005](/rdetoolkit/reference/error-catalog#e1005))にします。特殊な入力ファイルが 2 つ以上ある場合は [E1007](/rdetoolkit/reference/error-catalog#e1007)、明示したモードの入力がない場合は [E1008](/rdetoolkit/reference/error-catalog#e1008) です。`extended_mode` を書かなければ、入力ファイルから自動で選びます。v1 の入口は従来の優先順位と警告 W1001 を保ちます。[登録モードの考え方](/rdetoolkit/concepts/registration-modes)

1 つのテンプレートで複数のモードを受け付けたい場合は、`registration` の節で受け付けるモードを宣言します。たとえば SmartTable の表があればスマートテーブル、なければマルチデータタイルで登録できます。宣言していないモードの入力は [E1009](/rdetoolkit/reference/error-catalog#e1009) です。この宣言は v1 の入口にも適用されます。[複数のモードを受け付けるテンプレート](/rdetoolkit/concepts/registration-modes#multi-mode-templates)

### 同じデータルートへの同時実行を拒否する

同じ `data/` で 2 つの実行を同時に始めると、後から始めた実行は何も書かずに [E3008](/rdetoolkit/reference/error-catalog#e3008)(`RunRootBusy`)で止まります。[Runner と実行の流れ](/rdetoolkit/concepts/runner#同じデータルートで同時に実行しない)

### タイルが失敗したときの既定動作

設定項目 `execution.on_iteration_error` は、あるタイルが失敗したときに残りのタイルを続けるか(`continue`)、そこで止めるか(`fail_fast`)を決めます。

:::warning[既定値は設定ファイルの置き場所で変わります]
flow の入口の既定値は `continue` です。ただし、v1 形式の設定ファイル `data/tasksupport/rdeconfig.yaml` を読み込んだ場合は、v1 と同じ `fail_fast` から始まります。この場合に `continue` になるのは、`multidata_tile.ignore_errors: true` を指定したときだけです。

既存の RDE 構造化処理はたいてい `data/tasksupport/` に設定ファイルを持つため、実際には `fail_fast` で動くことが多くなります。どちらの動作が必要かを決めて、設定に明示してください。
:::

### 補間(マジック変数)の v2 仕様

flow の入口では、送り状の `basic.dataName` などに書いた `${filename}` のような変数を、決まった規則で厳密に展開します。`system.magic_variable` を省略すると、展開できる項目を自動で展開します。参照先がない場合は既定でエラーにし、展開に失敗した送り状は書き換えません。v1 の入口は従来の動作のままです。[マジック変数](/rdetoolkit/usage/config/magic_variable)

## 記録と診断

### コールログと RunReport

`@node` の呼び出しは 1 件ずつコールログに記録されます。flow の入口は `RunReport` を返し、同じ内容を `data/logs/run_report_<run_id>.json`(`schema_version` は `"2"`)に書きます。`report.status` は `success`、`partial`、`failed` のいずれかです。[実行記録](/rdetoolkit/concepts/run-records)

### 失敗の原因を調べる手段

失敗の原因は次の手段で調べられます。

- `rdetoolkit doctor`: 実行する前に、入力、設定、モード、送り状とメタデータの定義を点検します。flow は呼びません。
- `rdetoolkit run <REF> --validate-only --explain`: どのモードが選ばれ、どのタイルができるかを、何も書かずに表示します。
- `rdetoolkit report explain`: 失敗した段階、タイル、ノード、例外、ソースの行、対処法を表示します。
- `rdetoolkit report diagnose`: 失敗をタイル、ノード、エラーコード、対処法の形で示します。`--json` でエージェントやスクリプトに渡せます。
- 失敗診断ファイル `data/logs/diagnostics_<run_id>.json`: 失敗した実行でだけ書かれます。失敗した段階と例外の連鎖を記録し、変数の値は記録しません。
- イベント `node.invocation_started` / `node.invocation_finished`: ノードの実行中に書かれるので、プロセスが強制終了されても、どのノードで止まったかが残ります。

使い分けは[診断](/rdetoolkit/usage/diagnostics)で、手順は[失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging)で説明します。JSON の形式は[診断の JSON スキーマ](/rdetoolkit/reference/diagnostics)にあります。

## エラーコード

v2 のエラーは 4 桁の整数コードを持ち、1 つのカタログで管理されます。千の位が分類を表し、1xxx は設定、2xxx は登録と宣言、3xxx は実行、4xxx は検証、5xxx は RDEToolKit 内部の誤りです。すべてのエラーに対処法(remediation)が付きます。[エラーコードの考え方](/rdetoolkit/concepts/error-codes)

このほか、次のものがあります。

- `ProcessingError(message, remediation=...)`: 利用者に伝えたい失敗を、コードを選ばずに報告する例外です。コードは常に 3007 で、`@flow(error_code=)` でも変換されません。[エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)
- 新しいコード: 2007(flow id の重複)、3007(`ProcessingFailed`)、3008(同じデータルートでの同時実行)、4005〜4013(SmartTable の対応付け、入力のグループ化、補間、送り状の `custom` 項目の補助)など。[エラーカタログ](/rdetoolkit/reference/error-catalog)
- `rdetoolkit.errors.catch_exception_with_message` は非推奨になり、使うと `DeprecationWarning` が出ます。代わりに `ProcessingError` を使います。

## テストと再現

### テストキット

`rdetoolkit.testing` は pytest のプラグインとして、`rde_paths`、`rde_out`、`rde_config`、`rde_invoice` などのフィクスチャを提供します。ほかに次のものもあります。

- `rde_runner`: プロジェクトを一時ディレクトリにコピーし、本物の Runner で実行して結果を返します。
- `rde_case`: 入力と期待する結果を宣言して、統合テストを書くマーカーです。
- 成果物のアサーション(`assert_status`、`assert_csv_rows`、`assert_metadata_valid` など)、スナップショット比較 `assert_snapshot`、再利用できるチェック `rde_check`。
- `rdetoolkit test`: pytest を実行するコマンドです。pytest は `pip install "rdetoolkit[testing]"` で入ります。

[テストの書き方(チュートリアル)](/rdetoolkit/tutorials/testing)と[テスト](/rdetoolkit/usage/testing)で説明します。

### 実行の再現

`rdetoolkit repro export` は、実行の RunReport、入力、設定を ZIP にまとめ、`rdetoolkit repro import` は別の場所に展開して再実行できるようにします。さらに、展開前の厳密な検査、全ファイルのチェックサムと実行環境を記録する manifest のバージョン `"3"`、展開せずに中身を確かめる `repro inspect`、回帰テストを生成する `repro to-pytest` が加わりました。[RunReport の活用](/rdetoolkit/usage/run-reports)

## グラフの描画

CSV からグラフを描く機能は、グラフエンジンとして作り直されました。`render_graph(frames, GraphSpec(...))` で描画の仕様を宣言し、ファイル形式を判定する reader や描画エンジンを差し替えられます。コマンドは `rdetoolkit plot` です。[グラフエンジン](/rdetoolkit/usage/structured_process/graph_engine)、[CSV からグラフを描く](/rdetoolkit/usage/structured_process/csv2graph)

## CLI

### `<名詞> <動詞>` 体系

v2 の CLI は `rdetoolkit <名詞> <動詞>` の形に揃い、`rdetoolkit --help` は作業の段階ごとにコマンドを並べます。各コマンドの `--help` には、入力、出力、例、終了コードが載っています。

| コマンド | 用途 |
|---|---|
| `init` | 構造化処理のプロジェクトの雛形を作る |
| `new config` / `invoice` / `excelinvoice` / `processing` | 設定ファイル、送り状、Excel の送り状、処理スケルトンからのコードを生成する |
| `plot` | CSV からグラフを描く |
| `validate` / `doctor` | ファイルを検証する / 実行できるかを点検する |
| `run` | flow(`<モジュール>:<関数>`)を Runner で実行する。v1 の関数は `--legacy` |
| `test` | プロジェクトのテストを pytest で実行する |
| `report show` / `trace` / `diagnose` / `explain` | RunReport を要約する / 呼び出し順を表示する / 失敗を診断する / 原因を説明する |
| `nodes` / `flows` / `skeletons` / `formats` | 登録されたノード、flow、処理スケルトン、ファイル形式を調べる |
| `package` / `repro` | RDE への提出用 ZIP を作る / 実行を再現する |
| `migrate check` / `apply` | v1 のコードから移行が必要な箇所を探し、flow に書き換える |

各コマンドは[CLI](/rdetoolkit/usage/cli)と[CLI リファレンス](/rdetoolkit/reference/cli)で説明します。v1 と 2.0.0rc1 のコマンド名からの対応は[CLI のコマンド名の変更](/rdetoolkit/migration/cli-renames)にあります。v1 由来の旧名(`gen-config` など)は警告を出して動き、v2.1 で削除されます。

`rdetoolkit init` は v2 でも v1 形式の `main.py` を生成します。flow で書く場合は、生成された `main.py` を手で書き換えてください。手順は[クイックスタート](/rdetoolkit/quick-start)にあります。

## AI エージェントとの連携

Claude Code や Codex などのコーディングエージェントに v2 の書き方を教える Agent Skills を、5 つの Skill からなるパック `rdetoolkit-skills-<version>.zip` として配布します。パッケージとは別に GitHub Release からダウンロードします。2.0.0rc1 にあった `agent-guide` コマンドと `rdetoolkit.get_agent_guide()` は削除され、パッケージ内に代わりはありません。[Agent Skills を導入する](/rdetoolkit/usage/agent_skills)

## 削除されたモジュールと API

2.0.0rc1 で次のモジュールと関数が削除されました。

- `rdetoolkit.modeproc`
- `rdetoolkit.processing` パッケージ(`Pipeline`、`ProcessingContext`、`Processor` とその派生クラス)
- `rdetoolkit.workflows` のモード別関数(`invoice_mode_process`、`excel_invoice_mode_process`、`multifile_mode_process`、`rdeformat_mode_process`、`smarttable_invoice_mode_process`)
- `rdetoolkit` パッケージからの `impl` と `interfaces` の公開(Runner の内部実装としては残ります)

これらを直接 import しているコードは、`run(custom_dataset_function=...)` 経由の呼び出しに戻すか、flow 関数へ移行してください。`rdetoolkit.errors.handle_and_exit_on_structured_error` と `rdetoolkit.models.result.WorkflowResultManager` は互換のためだけに残っている非推奨の API です。

文字列のエラーコード(`ErrorCode` の E001 など)と `RdeGraphError`、`RdeCompileError`、`RdeIOError` などの未使用の例外クラスも削除され、エラーは整数のカタログだけになりました。

## バージョン

- バージョン番号 `2.0.0` は PyPI で使えないため欠番になり、v2 の正式版は `2.0.1` です。
- v2 で問題が出た場合は、v1 系の最新版 `rdetoolkit==1.7.1` に固定すると元に戻せます。

各バージョンの変更は[リリースノート](/rdetoolkit/releases)にあります。

## 次のステップ

- [インストール](/rdetoolkit/installation)
- [クイックスタート](/rdetoolkit/quick-start)
- [v1 から v2 への移行](/rdetoolkit/migration)
- [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping)
