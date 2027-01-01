---
title: Runner と実行の流れ
slug: concepts/runner
sidebar:
  label: Runner と実行の流れ
---

RDE の構造化処理に必要な手続き(設定の読み込み、モードの決定、検証、タイルの反復、`job.failed` の出力など)は、すべて Runner が受け持ちます。利用者の flow はその中の 1 ステップとしてタイルごとに 1 回呼ばれる関数です。このページでは、Runner が 1 回の実行で何をどの順に行うかと、実行の結果がどう決まるかを説明します。

## どの入口も同じ Runner を通る

構造化処理を実行する入口は 3 つあり、どれも同じ Runner を通ります。

| 入口 | 書き方 |
|---|---|
| Python から flow を実行する | `workflows.run(flow=pipeline)` |
| コマンドラインから flow を実行する | `rdetoolkit run main:pipeline`(`<モジュール>:<関数>`) |
| v1 のコールバックを実行する | `workflows.run(custom_dataset_function=dataset)`、`rdetoolkit run --legacy main.py::dataset` |

入口は 1 回の実行に 1 つだけです。`run()` に `flow` と `custom_dataset_function` を両方渡すと、Runner は動かず、何も書かずに [E1001](/rdetoolkit/reference/error-catalog#e1001)(`RunArgumentUsageError`)を送出します。

このマニュアルでは、`@flow` の関数を渡す入口(表の 1 行目と 2 行目)をまとめて「flow の入口」と呼びます。v1 のコールバック関数を渡す入口(表の 3 行目)は「v1 の入口」または「コールバックの入口」と呼びます。flow の入口と v1 の入口では、登録モードの選び方とタイルが失敗したときの既定動作が違います。v1 の入口に固有の規則は[登録モードの考え方](/rdetoolkit/concepts/registration-modes)と[v1 と結果が変わるケース](/rdetoolkit/migration/differences)を参照してください。

## 1 回の実行の流れ

```mermaid
flowchart TD
    S1["1. 設定の読み込み"] --> S2["2. 入力の前処理<br/>(@flow(prepare=...) があるとき)"]
    S2 --> S3["3. 登録モードの決定"]
    S3 --> S4["4. 事前検証"]
    S4 -->|"--validate-only"| S7
    S4 --> S5["5. タイルごとの反復<br/>(タイルごとに flow を呼ぶ)"]
    S5 --> S6["6. 事後検証"]
    S6 --> S7["7. 確定<br/>RunReport と job.failed"]
```

1. 設定の読み込み: 設定ファイルを探して読み込み、`RdeConfig` に正規化します。探す順は、プロジェクト直下の `rdeconfig.yaml`、プロジェクト直下の `pyproject.toml` の `[tool.rdetoolkit]`、`data/tasksupport/` の `rdeconfig.yaml`・`rdeconfig.yml`・`pyproject.toml`(v1 形式)です。どれもなければ既定値を使います。書き方は[設定ファイル](/rdetoolkit/user-guide/config)を参照してください。
2. 入力の前処理: flow が `@flow(prepare=fn)` を宣言していれば、`fn(inputdata, config)` を 1 回呼びます。前処理が `inputdata/` に書いたファイルは、次のモードの決定とタイルの切り方に使われます。詳しくは[`@node` と `@flow`](/rdetoolkit/concepts/node-and-flow#入力の前処理を宣言する)を参照してください。
3. 登録モードの決定: 入力ファイルと設定から、データ登録モードを 1 つに決めます。決まり方は[登録モードの考え方](/rdetoolkit/concepts/registration-modes)で説明します。
4. 事前検証: `invoice/invoice.json` と `tasksupport/invoice.schema.json` が存在することを確かめ、スキーマ自体を検証します。どちらかのファイルがなければ [E4003](/rdetoolkit/reference/error-catalog#e4003)(`RequiredArtifactMissing`)です。flow の入口の invoice・MultiDataTile・RDEFormat モードでは、送り状の内容もここでスキーマと照合します(違反は [E4001](/rdetoolkit/reference/error-catalog#e4001))。
5. タイルごとの反復: モードに応じて入力をタイルに分け、タイルごとに flow を呼びます。開始時に `data/logs/iterations/` を空にします。
6. 事後検証: 成功したタイルについて、タイルの `invoice.json` をスキーマで検証し、`metadata.json` があれば `metadata.json` の書式で検証します。
7. 確定: `data/logs/run_report_<run_id>.json` を書き、実行全体が `failed` なら `data/job.failed` を書きます。失敗した実行では失敗診断ファイル `data/logs/diagnostics_<run_id>.json` も書きます。

1 から 6 のどこかで失敗した場合も、7 で失敗の RunReport と `job.failed` が書かれます。失敗した段階は失敗診断ファイルの `phase`(`config_load`、`mode_resolution`、`pre_validate`、`node_execution`、`post_validate` など)に記録され、`rdetoolkit report explain` で確かめられます。

ExcelInvoice と SmartTable では、送り状の内容を表の行で補えるので、4 では内容を照合せず、6 で各タイルの送り状を検証します。v1 の入口では、コールバックが必須項目を補えるように、どのモードでも内容の照合を 6 まで遅らせます。

### `--validate-only` で実行の前に確かめる

`rdetoolkit run main:pipeline --validate-only` を使うと、4 の後でタイルを作らずに 7 へ進みます。flow は呼ばれません。RunReport とイベントログは書きますが、成果物と `job.failed` は書きません。前処理(2)は `--validate-only` でも実行されるので、`inputdata/` が書き換わることがあります。

何も書かずにモードとタイルを確かめたいときは、`--validate-only --explain` を使います。この確認では前処理も flow も呼ばれません。

## 1 タイルの中で起きること

タイルは flow を 1 回呼ぶ単位です。Runner はタイルごとに `InputPaths` と `OutputContext` をそのタイル用に作って渡すので、flow は「1 タイル分の処理」として書けます。何番目のタイルかが必要なときだけ、`IterationInfo` の引数を書いてください。

```mermaid
flowchart TD
    P["タイルの送り状を用意する"] --> R["raw をコピーする"]
    R --> Q{"flow を呼ばないタイルか<br/>(SmartTable の元テーブル)"}
    Q -->|はい| V["invoice と metadata を検証する"]
    V --> OK["completed"]
    Q -->|いいえ| I["型注釈から注入する値を決める"]
    I -->|"E2003 / E2006"| NG["failed"]
    I --> F["flow を呼ぶ<br/>(@node の呼び出しを記録する)"]
    F -->|例外| NG
    F --> A["モードごとの成果物処理"]
    A -->|失敗| NG
    A --> OK
```

raw のコピーは flow より前に行います。そのため、flow が失敗したタイルでも `raw/` と `nonshared_raw/` には入力が残ります。これは v1 と同じ順序です。

### flow の後に Runner が行う成果物処理

flow が正常に終わったタイルについて、Runner は次の処理をモードごとに決まった順で行います。flow が失敗したタイルでは行いません。

| 処理 | 内容 | 有効にする設定 |
|------|------|----------------|
| thumbnail | `main_image/` の画像を `thumbnail/` にコピー | `system.save_thumbnail_image` |
| structured | 送り状を `structured/` にコピー | `system.save_invoice_to_structured` |
| magic | 送り状のマジック変数の展開([説明](/rdetoolkit/usage/config/magic_variable)) | `system.magic_variable` |
| description | メタデータ項目をデータタイル説明欄に転記([説明](/rdetoolkit/usage/structured_process/feature_description)) | `system.feature_description` |

| モード | 順序 |
|--------|------|
| invoice、SmartTable | thumbnail → structured → magic → description |
| MultiDataTile、ExcelInvoice | magic → thumbnail → structured → description |
| RDEFormat | thumbnail → description |

順序は v1 のモード別処理と同じです。途中の処理が失敗したとき、どの成果物が残るかもこの順序で決まります。

### タイルごとの出力ディレクトリ

タイル 0 の出力は `data/` 直下(`data/structured/` など)に、タイル 1 以降は `data/divided/0001/structured/` のように `divided/` の下に書かれます。ディレクトリの構成は v1 の `RdeOutputResourcePath` と同じです。詳しくは[ディレクトリ構造](/rdetoolkit/usage/structured_process/directory)を参照してください。

Runner は v1 と同じく、タイルごとに `temp/` と `invoice_patch/` も作ります。ただしこの 2 つは `OutputContext` のフィールドには含まれません。

## タイルが失敗したとき

タイルが失敗した後の動きは、設定 `execution.on_iteration_error` で決まります。

| 値 | 動き | 実行全体の結果 |
|----|------|----------------|
| `continue` | 残りのタイルを続けて処理する | 一部が失敗なら `partial`、すべて失敗なら `failed` |
| `fail_fast` | 最初の失敗で反復をやめる | `failed` |

1 つでもタイルが失敗すると、Runner は標準エラーに `N iteration(s) failed` と出し、RunReport の `warnings` にも失敗したタイル数を入れます。

:::warning[既定値は入口と設定ファイルの形式で変わります]
flow の入口では、`on_iteration_error` の既定値は `continue` です。ただし、設定を v1 形式の `data/tasksupport/rdeconfig.yaml`(または `rdeconfig.yml`、`pyproject.toml`)から読み込んだ場合、正規化は `fail_fast` から始まります。この場合に `continue` になるのは、v1 の設定 `multidata_tile.ignore_errors: true` を書いたときだけです。

`execution` セクションは v2 形式の設定にだけ書けます。v1 形式の tasksupport の設定ファイルに書いた `execution` は Runner の設定にならず、`custom` の下に入ります。確実に指定したいときは、プロジェクト直下の v2 形式の `rdeconfig.yaml` か、`run(flow=..., config={"execution": {"on_iteration_error": "fail_fast"}})` で指定してください。

v1 の入口 `run(custom_dataset_function=...)` は、v1 と同じく最初の失敗で止まります。
:::

## 実行の結果と終了コード

実行全体の結果(`RunReport.status`)は 3 つのどれかです。

| `status` | 意味 | `RunReport.exit_code` | `job.failed` |
|---|---|---|---|
| `success` | すべてのタイルが成功した | 0 | 書かない |
| `partial` | `continue` で、一部のタイルだけ失敗した | 2 | 書かない |
| `failed` | すべてのタイルが失敗した、`fail_fast` で反復を止めた、または反復の前後の段階で失敗した | 1 | 書く |

`rdetoolkit run` は `exit_code` をそのまま終了コードにします。flow の参照(`main:pipeline`)が見つからないなどの使い方の誤りは、終了コード 3 です。

Python から `workflows.run(flow=...)` を呼んだ場合、既定では失敗してもプロセスは終了せず、`RunReport` が返ります。本番の `main.py` では `workflows.run(flow=pipeline, exit_on_failure=True)` と書くと、RunReport と成果物を確定した後に `exit_code` で終了します。

### `job.failed` が書かれる条件

`data/job.failed` は、RDE 基盤に構造化処理の失敗を伝えるファイルです。v1 と同じ 2 行の形式で、エラーコードとメッセージが入ります。

- 実行全体の `status` が `failed` のときだけ書かれます。`partial` では、失敗したタイルがあっても書かれず、失敗は RunReport と失敗診断ファイルにだけ残ります。
- `--validate-only` の実行では書かれません。
- 後から成功した実行でも、前の実行が書いた `job.failed` は消えません。v1 と同じ動作です。結果は `job.failed` の有無ではなく、最新の RunReport で確かめてください。

Runner は失敗したタイルの成果物を削除しません。入力やコードを直したら、何も消さずに同じデータルートで再実行してください。再実行には新しい run id が付き、実行したタイルの送り状、成果物、`iterations/iteration_<n>.json` が書き直されます。flow が自分で書くファイルは、毎回同じパスに上書きするように書いてください。

## 同じデータルートで同時に実行しない

1 回の実行は、始まってから RunReport を書き終えるまで、そのデータルート(通常は `data/`)を占有します。同じデータルートで別の実行を始めると、後から始めた実行はすぐに [E3008](/rdetoolkit/reference/error-catalog#e3008)(`RunRootBusy`)で拒否され、そのデータルートに何も書きません。RunReport のファイルも `job.failed` も書かれず、`rdetoolkit run` は拒否の RunReport を標準出力に表示して終了コード 1 で終わります。

```text title="拒否された実行の error.message"
The run was refused before writing anything: another run is using the data root 'data'. Remediation: Wait for the other run on this data root to finish, or give each concurrent run its own data root. Nothing of the refused run was written.
```

同じプロセスの中でも、別のプロセスからでも同じです。並行して実行したいときは、実行ごとに別のデータルートを用意してください。

## 次に読むページ

- [登録モードの考え方](/rdetoolkit/concepts/registration-modes)
- [エラーコードの考え方](/rdetoolkit/concepts/error-codes)
- [実行記録](/rdetoolkit/concepts/run-records)
