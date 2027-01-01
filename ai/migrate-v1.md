---
title: AI エージェントで v1 の処理を v2 に置き換える
slug: ai/migrate-v1
sidebar:
  label: v1 の処理を v2 に置き換える
---

このページでは、v1 で書いた構造化処理を、AI コーディングエージェントと `rdetoolkit-v1-migration` Skill を使って v2 に移行する手順を説明します。どのコマンドで何が分かり、何が分からないか、人がどこで判断するかを順に示します。

移行の全体像と v1・v2 の対応は [v1 から v2 への移行](/rdetoolkit/migration) に、`migrate check` の詳しい使い方は [migrate check で移行箇所を探す](/rdetoolkit/migration/migrate-command) にあります。このページはその作業をエージェントに任せるときの進め方です。

:::note[前提]
プロジェクトに Agent Skills パックが入っていることが前提です。導入方法は [Agent Skills を導入する](/rdetoolkit/usage/agent_skills)を参照してください。移行の作業はすべて手元で完結し、外部の LLM サービスや API キーは要りません。
:::

## 移行が終わったと言える条件

移行用の Skill はエージェントに次の考え方で作業させます。

> A successful source rewrite is not a migration; only matching artifacts and outcomes on representative inputs are.
>
> (ソースの書き換えに成功しただけでは移行ではない。代表的な入力で、成果物と結果が一致して初めて移行である。)

v1 の処理と v2 の処理を同じ入力で実行し、出力ファイルと成否が一致することを確かめるまでは、移行は終わっていません。一致を示せないときは、v1 のまま動かし続けるのが正しい判断です。

## 移行先を先に決める

作業を始める前に、どこまで移行するかを人が決めます。

| 移行先 | 内容 | 向いている場合 |
|---|---|---|
| v2 上で v1 互換のまま動かす | `workflows.run(custom_dataset_function=...)` と v1 のパス型をそのまま使い、rdetoolkit だけを v2 にする | まず v2 に上げたい。処理の中身には手を入れたくない |
| v2 の書き方に置き換える | コールバックを `@flow` に変え、比較が通ることを確かめながら `@node` や組み込みノードに分けていく | 今後も処理を育てていく。v2 の診断やテストの機能を使いたい |

v1 互換のまま動かす形は v2 でも正式にサポートされていて、移行の途中で止めてよい地点です。どちらを選んだ場合も、互換用の API を消すことを移行の完了条件にはしません。

## 移行の手順

### 1. v1 の結果を記録する

最初に、変更する前の v1 の処理で結果を記録します。これがあとで v2 の結果と比べる基準(ベースライン)になります。

- ソースのリビジョン、インストールした rdetoolkit のバージョン、設定ファイル、データ登録モード、入力ファイルのチェックサムを記録する。
- 実データのコピーを使って、変更前の v1 の処理を実行する。`data/` 全体と終了コードを保存する(例: `v1/data`)。
- 対応しているモードごとに、わざと壊した入力のケースも用意する。複数のタイルを処理するモードでは、2 つ目以降のタイルで失敗するケースも用意する。

### 2. 書き換えが必要な箇所を調べる

`migrate check` は v2 への移行で手を入れる行を `パス:行: 内容` の形で一覧にします。ファイルは変更しません。次の出力は [migrate check で移行箇所を探す](/rdetoolkit/migration/migrate-command) の例の `legacy.py` を調べたときのものです。

```bash
rdetoolkit migrate check legacy.py
```

```text
legacy.py:4: possible old handler class TextHandler
legacy.py:16: custom_dataset_function keyword
```

### 3. check の一覧をもとに書き換える

エージェントは、`migrate check` が報告した行を起点に、v1 のコールバックとハンドラーを v2 の `@flow` に書き換えます。書き換えたコードは元のソースとは別のディレクトリ(例: `migrated/`)に作らせ、元のファイルは変更させません。書き方は [実装レシピ](/rdetoolkit/migration/recipes) と [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) にあります。

一覧は書き換えの出発点で、手を入れる場所のすべてではありません。たとえば非推奨のデコレータ `catch_exception_with_message` は報告されません。報告された行から呼ばれているコードも合わせて見直させてください。

### 4. 書き換えた処理を見直す

Skill は、次の場合に作業を止めて人に確認を求めるようエージェントに指示しています。書き換えの結果は、エージェントの説明と合わせて人が見直します。

- コールバックが別のモジュールから import されている、動的に選ばれている(`globals`、`getattr`、辞書による振り分け)、インスタンスのメソッドである、lambda やラップ・別名で渡されている。
- ハンドラが v1 のパスの束をまるごと受け取っている。
- v1 の属性に対応する v2 の行き先がない。`srcpaths.config` や `resource_paths.smarttable_row_data` は、名前の置き換えでは済まず、設計し直しが要ります。
- 入口の呼び出しに、ほかの処理が書かれている。

ユーザーが定義した `StructuredError` のエラーコードとメッセージ、データの形式、自明でない処理の中身は、比較で等価性を示せない限り書き換えさせないでください。

エラー時の方針にも違いがあります。v1 の入口は最初に失敗したタイルで止まります(`multidata_tile.ignore_errors` を設定した場合を除く)。flow の入口での既定の方針は設定をどこから読んだかで変わります。v1 形式の `data/tasksupport/rdeconfig.yaml` から読んだ場合は v1 と同じ `fail_fast` です。プロジェクト直下の v2 形式の `rdeconfig.yaml` から読んだ場合や設定ファイルがない場合は `continue` で、失敗したタイルのあとも残りのタイルを処理します。v1 と同じ動きにそろえるなら、`execution.on_iteration_error: fail_fast` を書いておきます([v1 と v2 の動作の違い](/rdetoolkit/migration/differences))。一部のタイルだけ失敗する新しい動き(partial)を選ぶかどうかは、人が決めます。

### 5. 同じ入力で v2 の処理を実行して比べる

手順 1 と同じ入力の新しいコピーで、書き換えた処理を実行します。`rdetoolkit run legacy:pipeline` のように CLI から実行するか、テストから `rdetoolkit.testing.run_flow(pipeline, data_root=...)` で実行します。`run_flow(fixture_dir=...)` は合成した送り状で動き、実行後に出力を消すので、比較の証拠には使えません。

成否は次の点で比べます。

- `RunReport.status` と終了コード(0 成功、1 失敗、2 partial)
- 各タイルの成否と、エラーのコード・名前・メッセージ
- `call_id`、時刻、run ID は実行ごとに変わるので比べない

続いて、保存した 2 つの `data/` を `compare_artifacts.py` で比べます。Skill を `--agent codex` で入れた場合は `.agents/skills/`、`--agent claude` で入れた場合は `.claude/skills/` の下にあります。

```bash
python .claude/skills/rdetoolkit-v1-migration/scripts/compare_artifacts.py v1/data v2/data
```

```json
{
  "parity": true,
  "differences": []
}
```

終了コードの意味は次のとおりです。

| 終了コード | 意味 | 出力 |
|---|---|---|
| 0 | すべての成果物が一致した | `"parity": true` |
| 1 | 違いがあった | `"parity": false` と、違うパスの一覧 |
| 2 | 比較の証拠として使えない | `"parity": false` と理由。`invoice/invoice.json` がない、シンボリックリンクがある、JSON が壊れている、など |

違いがあった場合は、次のように違うパスが表示されます。

```json
{
  "parity": false,
  "differences": [
    "structured/structured.txt"
  ]
}
```

比べ方は次のとおりです。`invoice/invoice.json` と `meta/metadata.json`(`divided/NNNN/` の下のものを含む)は JSON の値として比べます。改行や空白の違いは無視しますが、`1`・`1.0`・`true` は別の値として扱い、単位と繰り返し行の順序も比べます。それ以外のファイルは、構造化ファイル、画像、生データのコピー、`job.failed` を含めてバイト単位で比べ、空のディレクトリも数えます。比較から外すのは、Runner が書く `logs/` と `divided/NNNN/logs/` の中身だけです。

比較を通すために、除外するパスを増やしたり、v1 のベースラインを作り直したりしてはいけません。Skill もエージェントにそう指示しています。

### 6. 採用するか、v1 に戻すかを決める

次のどちらかを満たすときだけ、v2 の処理を採用します。

- すべての代表的な入力と、使っているすべてのエラー方針で、成果物と成否が一致した。
- 一致しなかった箇所のそれぞれについて、期待する出力を人が別に確認済みである。

それ以外の場合は、変更前の v1 のソース(または v1 互換のまま動かす形)で運用を続けます。v1 に戻すとは、ベースラインの方を使い続けると決めることで、ファイルを削除することではありません。失敗した候補は原因を調べるために残しておきます。

判断の記録として、バージョン、チェックサム、入出力のパス、指摘とその対処、実行したコマンドと結果、run report、違いごとの確認理由を手元に残します。

## 補助スクリプトが示すことと示さないこと

移行用の Skill には 3 つの補助スクリプトが入っています。どれも結果を JSON か pytest の出力で示し、外部のサービスには接続しません。

| スクリプト | 示すこと | 示さないこと |
|---|---|---|
| `compare_artifacts.py BASELINE CANDIDATE` | 2 つの `data/` の成果物が一致するか。違うパスの一覧 | 終了コードと run report の成否の一致(`job.failed` のファイルは比べる)。入力が代表的かどうか。比べた入力以外での一致 |
| `exercise_migration.py --work-dir DIR` | 同梱の見本のコールバックで、check → プレビュー → 書き出し → v1 と v2 の実行 → 比較の流れ全体が動くこと | 利用者のプログラムが正しく移行できること |
| `check_mode_parity.py` | rdetoolkit の開発で使う検査です。rdetoolkit のソースのチェックアウトの中でだけ動き、利用者のプロジェクトで実行しても何も検査せずに失敗します | 利用者のプログラム・入力・出力形式が正しく移行できること |

### 練習として流れ全体を動かす

`exercise_migration.py` は、Skill に同梱した見本の v1 コールバックを使って、移行の手順全体を 1 回で実行します。正常な入力と失敗する入力の 2 ケースについて、v1 の入口、変換後の flow、組み込みノードで書き直した flow の 3 つを実行し、成果物と成否を比べます。`--work-dir` にはまだ存在しないディレクトリを指定します。rdetoolkit を入れた Python で実行してください。

```bash
python .claude/skills/rdetoolkit-v1-migration/scripts/exercise_migration.py --work-dir migration-exercise
```

途中で、失敗するケースの v1 の traceback が標準エラー出力に表示されますが、これは意図した失敗です。最後に表示される JSON で結果を判断します。どこかが一致しなければ、`AssertionError` で止まり、終了コードは 0 以外になります。

```json
{
  "success": {
    "status": "success",
    "exit_code": 0,
    "error_code": null,
    "iterations": 1
  },
  "failure": {
    "status": "failed",
    "exit_code": 1,
    "error_code": 999,
    "iterations": 1
  },
  "source_unchanged": true,
  "parity": true,
  "output_path": ".../migration-exercise/migrated"
}
```

`"parity": true` は 3 つの実行の成果物と成否が一致したこと、`"source_unchanged": true` は変換の前後で元のソースが変わっていないことを示します。失敗ケースでも、v1 で指定したエラーコード `999` がそのまま保たれています。

## エージェントへの依頼の例

以下は依頼文の作例です。Skills の本文から引用したものではありません。

```text title="移行を始める"
rdetoolkit-v1-migration に従って、main.py の v1 の処理を v2 に移行してください。
まず入力のコピーで v1 の処理を実行し、結果を v1/data に保存してください。
次に migrate check の結果を見せ、報告された行ごとに書き換え方を説明してください。
書き換えは私が方針を確認してから migrated/ に作り、main.py と modules/ は変更しないでください。
```

```text title="比べて判断する"
migrated/ の pipeline を、v1/data と同じ入力の新しいコピーで実行し、結果を v2/data に保存してください。
compare_artifacts.py で v1/data と v2/data を比べ、違いがあればパスごとに理由を説明してください。
parity が true になるまで、移行が終わったとは報告しないでください。
StructuredError のコードとメッセージは変えないでください。エラー時の方針は fail_fast にしてください。
```

```text title="流れを練習する"
exercise_migration.py を --work-dir migration-exercise で実行して、
移行の各段階で何を確かめているかと、parity の判定の意味を説明してください。
```

## 人が判断するところ

エージェントに任せず、人が判断するのは次の点です。

- 移行先(v1 互換のまま動かすか、v2 の書き方に置き換えるか)
- エージェントが示した書き換えの方針を受け入れてよいか
- 代表的な入力として何を選ぶか。壊れた入力のケースは十分か
- エラー時の方針を `fail_fast` にするか、`continue` を受け入れるか
- `compare_artifacts.py` が示した違いのそれぞれが、意図した変更か不具合か
- 採用するか、v1 で運用を続けるか

v1 と v2 で意図的に結果が変わる箇所は [v1 と結果が変わるケース](/rdetoolkit/migration/differences) にまとめています。違いが出たときは、まずここを確認してください。

## 次に読むページ

- [v1 から v2 への移行](/rdetoolkit/migration): 移行の全体像
- [migrate check で移行箇所を探す](/rdetoolkit/migration/migrate-command): `migrate check` の詳細
- [実装レシピ](/rdetoolkit/migration/recipes): よくある処理を v2 の flow で書いた例
- [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping): v1 の API が v2 の何にあたるか
- [登録モードの考え方](/rdetoolkit/concepts/registration-modes): v2 の flow と v1 のコールバックの選び方
