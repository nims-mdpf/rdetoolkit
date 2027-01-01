---
title: AI エージェントで構造化処理を 1 から作る
slug: ai/build-from-scratch
sidebar:
  label: 構造化処理を 1 から作る
---

このページでは、AI コーディングエージェントに v2 の構造化処理を書かせるときの進め方を説明します。人が何を用意し、エージェントに何を頼み、エージェントがどのコマンドで自分の仕事を確かめ、最後に人が何を確認するかを、一つの流れとして示します。

エージェントを使わずに手で作る手順は、[v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow)にあります。エージェントが書いたコードを読むときにも役立つので、先に一度目を通しておくことを勧めます。

:::note[前提]
プロジェクトに Agent Skills パックが入っていることが前提です。導入方法は [Agent Skills を導入する](/rdetoolkit/usage/agent_skills)を参照してください。
:::

## 全体の流れ

人とエージェントは次の順に作業します。

1. 人がプロジェクトの入力一式と、欲しい出力の説明を用意する。
2. 人がエージェントに処理の作成を頼む。
3. エージェントが処理を書き、確認コマンドを自分で実行して、失敗があれば直す。
4. 人が出力ファイル・メタデータ・送り状(invoice)を見て、正しいかを判断する。
5. 人がテストの作成を頼み、同じ確認を繰り返せるようにする。

エージェントが「実行に成功しました」と報告しても、それは処理が最後まで動いたという意味でしかありません。出力の中身が研究上正しいかを判断できるのは人だけです。手順 4 は省略しないでください。

## 1. 人が用意するもの

構造化処理はプロジェクトのルートにある `data/` の決まった場所から入力を読みます。エージェントが処理を書いて実行するには、次のものが必要です。

| 置き場所 | 内容 | 用意の仕方 |
|---|---|---|
| `data/inputdata/` | 測定ファイルのサンプル | 実データのコピーを置く。元のファイルは別に保管する |
| `data/invoice/invoice.json` | 送り状(データ登録時に入力する情報) | `rdetoolkit init` の出力か、`rdetoolkit new invoice` で生成する |
| `data/tasksupport/invoice.schema.json` | 送り状のスキーマ | データセットテンプレートで定義したものを置く。`rdetoolkit init` は雛形を作る |
| `data/tasksupport/metadata-def.json` | メタデータの定義(項目名・型・単位) | データセットテンプレートで定義したものを置く。`rdetoolkit init` は雛形を作る |
| `data/tasksupport/rdeconfig.yaml` | 設定ファイル(省略可) | `rdetoolkit new config --preset <preset>` で生成する |

一式がまだない場合は、`rdetoolkit init` で雛形を作るのが簡単です。`container/` の下に `data/` 一式ができるので、`container/` をプロジェクトのルートとして使います。Skills もここに入れ、エージェントもここで起動します。

```bash
rdetoolkit init
cd container
```

:::warning[init が書く main.py は v1 形式です]
`rdetoolkit init` が生成する `container/main.py` は、v1 の入口 `rdetoolkit.workflows.run()` を呼ぶだけのファイルです。v2 の処理にするには、エージェントに書き換えを頼みます(後述の依頼例を参照)。
:::

雛形の代わりに、生成コマンドで個別に作ることもできます。

```bash
rdetoolkit new config --preset minimal -o data/tasksupport
rdetoolkit new invoice data/tasksupport/invoice.schema.json -o data/invoice/invoice.json
```

`--preset` には `minimal`(既定)、`full`、`multitile`、`rdeformat`、`smarttable`、`interactive` を指定できます。データ登録モード(1 回の登録で入力をどう分けて処理するか)を変えたい場合に選びます。

もう一つ、欲しい出力の説明を文章で用意します。エージェントは入力ファイルの意味も、どの値が研究上大事かも知りません。少なくとも次のことを書いておくと、やり直しが減ります。

- 入力ファイルの形式(例: 先頭 2 行がヘッダの CSV、文字コード)と、どの列が何の量か
- 出力したいファイル名と中身(例: `structured/` に整形した CSV、グラフ画像)
- メタデータに入れる項目と単位。`metadata-def.json` のどの項目に、入力のどこから値を取るか
- データ登録モード。分からなければ「1 ファイル 1 データの invoice モード」と書く

## 2. エージェントに頼む

依頼は普通の日本語で構いません。使ってほしい Skill の名前を書くと、エージェントが該当する手順書を読む手がかりになります。Claude Code では `/rdetoolkit-flow-authoring` のように Skill をスラッシュコマンドとして呼ぶこともできます。

以下は依頼文の作例です。Skills の本文から引用したものではありません。

```text title="処理を新しく作る"
rdetoolkit-flow-authoring に従って、v2 の構造化処理を作ってください。
data/inputdata/ の CSV(1 行目がヘッダ、1 列目が温度 K、2 列目が抵抗 Ω)を読み、
structured/ に同じ列の CSV を、main_image/ に温度-抵抗のグラフを出してください。
処理は processing.py に pipeline という名前の @flow で書き、
既存のノードは nodes list --json で探してから使ってください。
main.py は workflows.run(flow=pipeline, exit_on_failure=True) を呼ぶ形に書き換えてください。
doctor と run を実行して、run report と出力ファイルの一覧を見せてください。
```

```text title="メタデータを足す"
rdetoolkit-metadata に従って、metadata-def.json の定義どおりに
測定温度(constant、単位 K)と各点の抵抗(variable、単位 Ω)を meta/metadata.json に出してください。
単位は推測せず、metadata-def.json にないものは追加しないでください。空のセルは埋めないでください。
```

```text title="テストを書く"
rdetoolkit-testing に従って、正常な入力と壊れた入力の 2 つのケースで
pipeline を実行する pytest を tests/ に書き、rdetoolkit test で実行してください。
出力ファイルの中身、metadata.json の単位、失敗時の job.failed まで確かめてください。
```

```text title="失敗を直す"
直前の rdetoolkit run が失敗しました。rdetoolkit-debugging に従って原因を調べてください。
run_id が一致する run report に report diagnose と report explain をかけ、失敗したノードを特定して、
最小の修正をしてから同じ入力で再実行してください。入力は先にコピーを取り、
job.failed は退避してから再実行してください。データや stack trace は外部に送らないでください。
```

## 3. エージェントが自分で回す確認コマンド

エージェントが自分の仕事を確かめるには、次のコマンドを上から順に使います。Skills が指示しているのは探索、`nodes lint`、`doctor`、`run`、`report show` / `report diagnose` です。`run --validate-only --explain`、`report explain`、`rdetoolkit test` は Skills に書かれていないので、使ってほしいときは依頼文で指示します。どれもプロジェクトのルートで実行します。エージェントの報告を読むときや、自分で確かめるときの目安にしてください。

| 段階 | コマンド | 分かること |
|---|---|---|
| 探す | `rdetoolkit nodes list --json`、`rdetoolkit flows list --json`、`rdetoolkit skeletons list --json` | 使える既存のノード・フロー・処理スケルトン。API を推測する前に調べる |
| 調べる | `rdetoolkit nodes show <id> --json` | 一覧で見つけたノードの引数と戻り値 |
| 静的チェック | `rdetoolkit nodes lint --module processing --json`、`rdetoolkit flows list --module processing --json` | 書いたノードとフローの宣言に問題がないか、`processing.pipeline` が登録されているか |
| 事前診断 | `rdetoolkit doctor --format json --ref processing:pipeline` | 入力・設定・モード・invoice とスキーマ・フローの import と引数の注入ができるか |
| 実行計画 | `rdetoolkit run processing:pipeline --validate-only --explain` | どのモードと判定されたか、その理由、処理されるタイルの一覧 |
| 実行 | `rdetoolkit run processing:pipeline` | 実際の出力と run report |
| 結果を読む | `rdetoolkit report show <report>`、`rdetoolkit report diagnose <report>`、`rdetoolkit report explain <report>` | 成否、失敗したタイル(データの単位)とノード、エラーコード、対処法 |
| テスト | `rdetoolkit test` | テストがすべて通るか |

`nodes lint` は問題がなければ `"status": "passed"` を出して終了コード 0、問題が 1 件でもあれば終了コード 3 で終わります。`skeletons list --json` は、プロジェクトが処理スケルトンを宣言していなければ `[]` を返します。組み込みの処理スケルトンはありません。

`doctor` はフローを実行せず、プロジェクトに何も書き込みません。通っても処理の成功は保証しませんが、入力の置き忘れや設定の誤りを実行前に見つけられます。

```text
$ rdetoolkit doctor --ref processing:pipeline
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
```

`run --validate-only --explain` はユーザーのモジュールを import せず、何も書き込みません。入力を 1 つ置いた invoice モードでは次のように表示されます。

```text
$ rdetoolkit run processing:pipeline --validate-only --explain
Mode: invoice
Reasons: default_invoice
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 1 (filesystem)
  0: sample.txt
...
```

`rdetoolkit run` は run report の JSON を標準出力に出し、同じ内容を `data/logs/run_report_<run_id>.json` に保存します。終了コードは 0 が成功、1 が失敗、2 が一部のタイルだけ失敗(partial)、3 が参照の誤り(`processing:pipeline` が見つからないなど)です。

### 失敗したときに読むもの

実行が失敗すると、`data/job.failed` にエラーコードとメッセージが書かれ、終了コード 1 で終わります。`report explain` を使うと、失敗したタイル、ノード、例外の種類、発生した行がまとめて分かります。

```text
$ rdetoolkit report explain data/logs/run_report_01798b1b6b684300aeb97ce6a6b6f279.json
run_id: 01798b1b6b684300aeb97ce6a6b6f279
status: failed (1 of 1 iterations failed)
mode: invoice
flow: processing.pipeline

failure 1 of 1 (from the failure diagnostics):
  phase: node_execution
  iteration: 0 (input: sample)
  node: processing.to_value
  call_id: processing.to_value#2
  error: 3001 NodeExecutionFailed
  exception: ValueError
  location: processing.py:9 in to_value
  reason: ValueError: could not convert string to float: 'invalid'
  ...
```

失敗の調べ方は [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging) と [診断コマンド](/rdetoolkit/usage/diagnostics) で詳しく説明しています。エージェントに直させる前に、次の 2 点を知っておいてください。

- Runner は、実行が成功しても既存の `data/job.failed` を消しません。`job.failed` があるだけでは、直前の実行が失敗した証拠になりません。再実行の前に `job.failed` を退避するよう、エージェントに頼んでください。
- `report diagnose --json` の出力は、エラーメッセージや入力の値を含みません。一方、`report explain` や `report show` のテキスト出力は、例外のメッセージと値(上の例では `'invalid'`)をそのまま表示します。エージェントがこれを読むと、その内容はエージェントが使うモデルに渡ります。

## 4. 人が確かめること

エージェントの作業が一区切りしたら、次の点を自分の目で確かめます。終了コード 0 や import の成功は、出力が正しいことを意味しません。

- 出力ファイル: `data/structured/`、`data/main_image/` などに、期待したファイル名と中身ができているか。数値の桁、列の順序、文字コードも見る。
- メタデータ: `data/meta/metadata.json` の値と単位が、`metadata-def.json` と元の入力に合っているか。エージェントが単位を補ったり、空の値を作ったりしていないか。
- 送り状: `data/invoice/invoice.json` が意図どおりか。処理が invoice を書き換える場合は、その変更が正しいか。
- データ登録モード: invoice 以外のモード(ExcelInvoice、MultiDataTile、SmartTable、RDEFormat)では、出力が `data/divided/` の下に分かれることがあります。実際の出力の木を確かめてください。
- 失敗時の動き: 壊れた入力を与えたときに、`job.failed` のエラーコードとメッセージが利用者に分かる内容か。
- エラー時の方針: 複数タイルのモードで、1 つのタイルが失敗したら止めるか(`fail_fast`)、残りを続けるか(既定の `continue`)。`rdeconfig.yaml` の `execution.on_iteration_error` で決まります。
- 新しいコードに v1 の書き方(`custom_dataset_function=`、`run --legacy`、v1 のパス型)が混ざっていないか。

確認が済んだら、テストを書くよう頼みます。`rdetoolkit test` は `python -m pytest` を実行する薄いラッパーで、pytest が必要です(`pip install "rdetoolkit[testing]"`)。テストの書き方は [flow とノードをテストする](/rdetoolkit/tutorials/testing) と [構造化処理のテスト](/rdetoolkit/usage/testing) を参照してください。

## 次に読むページ

- [v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow): 同じことを手で行うチュートリアル
- [@node と @flow](/rdetoolkit/concepts/node-and-flow): エージェントが書く `@node` / `@flow` の考え方
- [AI エージェントで v1 の処理を v2 に置き換える](/rdetoolkit/ai/migrate-v1): 既存の v1 の処理がある場合
