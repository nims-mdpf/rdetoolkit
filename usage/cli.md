---
title: CLI の使い方
slug: usage/cli
sidebar:
  label: CLI の使い方
---

このページは `rdetoolkit` コマンドを「やりたいこと」の順に紹介します。プロジェクトを作る、構造化処理を実行する、結果を調べる、提出用にまとめる、といった作業ごとに、使うコマンドと短い例を示します。各コマンドのすべての引数・オプション・終了コードは [CLI リファレンス](/rdetoolkit/reference/cli) にまとめています。

コマンドは `rdetoolkit <名詞> <動詞>` の形です(例: `rdetoolkit new config`、`rdetoolkit report show`)。ふつうのプロジェクトでは次の順に使います。

```bash
rdetoolkit init                                   # プロジェクトのひな形を作る
rdetoolkit validate all --strict --require-files  # 送り状やスキーマを検証する
rdetoolkit run modules.flows:pipeline             # 構造化処理を実行する(container/ で実行)
rdetoolkit package -s container -o rde_submission.zip  # 提出用の zip を作る
```

`rdetoolkit` と `python -m rdetoolkit` は同じように動きます。Windows では `py -m rdetoolkit` とも書けます。どの形でも、カレントディレクトリのモジュール(`main.py` や `modules/`)を import できます。

## ヘルプと終了コードの読み方

`rdetoolkit --help` はコマンドを作業の段階ごとのパネル(Scaffold、Generate、Validate、Run、Inspect、Package、Migrate、Info)に分けて表示します。各コマンドの `--help`(例: `rdetoolkit run --help`)には、入力、出力と副作用、例、終了コード、関連コマンドが載っています。手元のバージョンの正確な仕様は `--help` で確かめてください。

終了コードは、どのコマンドも同じ意味で使います。

| 終了コード | 意味 |
| --- | --- |
| 0 | 成功 |
| 1 | コマンドまたは実行が失敗した |
| 2 | `run` では一部のタイルだけが失敗(`partial`)。ほかのコマンドではコマンドラインの誤り |
| 3 | v2 コマンドへの不正な入力(参照の形式が違う、ファイルを読めない、lint の違反など) |

使い方を誤ると、何が悪いかと、`Remediation:` で始まる直し方が標準エラー出力に出ます。`run` に未知のオプションを渡した場合も終了コードは 2 になるため、一部失敗と区別したいときは RunReport の `status` を確かめてください。

v1 の名前(設定ファイルや送り状を作るコマンド、CSV のグラフ化、提出用アーカイブの作成)は、v2.0.x では警告を出す非推奨の別名として残っています。別名と置き換え先は [CLI コマンド名の変更](/rdetoolkit/migration/cli-renames) を参照してください。

## プロジェクトを始める

### init でひな形を作る

`init` はカレントディレクトリに構造化処理のひな形を作ります。すでにあるファイルは上書きせず、`Skip: ... already exists.` と表示して残します。

```bash
rdetoolkit init
```

次のディレクトリとファイルができます。

```text
.
├── container
│   ├── Dockerfile
│   ├── main.py
│   ├── requirements.txt
│   ├── modules
│   └── data
│       ├── inputdata
│       ├── invoice
│       │   └── invoice.json
│       └── tasksupport
│           ├── invoice.schema.json
│           └── metadata-def.json
├── input
│   ├── inputdata
│   └── invoice
│       └── invoice.json
└── template
    └── tasksupport
        ├── invoice.schema.json
        └── metadata-def.json
```

`container/` が構造化処理の本体で、`rdetoolkit run` はこの中で実行します。測定データは `container/data/inputdata/` に、処理のコードは `container/modules/` に置きます。生成される `main.py` は v1 形式の入口(`rdetoolkit.workflows.run()` を呼ぶだけ)です。`@flow` で処理を書く手順は [クイックスタート](/rdetoolkit/quick-start) を参照してください。

`--template` や `--entry-point` などを付けると、手元のひな形からファイルをコピーして初期化できます。指定方法は [CLI リファレンスの init](/rdetoolkit/reference/cli#init) を参照してください。

### new で設定ファイルや送り状を作る

`new` はプロジェクトで使うファイルを生成します。

| コマンド | 作るもの |
| --- | --- |
| `rdetoolkit new config` | `rdeconfig.yaml`。`--preset` で `minimal`(既定)、`full`、`multitile`、`rdeformat`、`smarttable`、`interactive` を選ぶ |
| `rdetoolkit new invoice` | `invoice.schema.json` から `invoice.json` を作る |
| `rdetoolkit new excelinvoice` | `invoice.schema.json` から Excel 送り状(`*_excel_invoice.xlsx`)を作る |
| `rdetoolkit new processing` | 処理スケルトン(`ProcessingTemplate` のサブクラス)から、`processing.py`、`main.py`、サンプルテストを作る |

```bash
rdetoolkit new config --preset multitile -o data/tasksupport
rdetoolkit new invoice data/tasksupport/invoice.schema.json -o new_invoice.json
rdetoolkit new excelinvoice data/tasksupport/invoice.schema.json -o sample_excel_invoice.xlsx -m file
```

:::warning[new config が作るのは v1 形式の設定ファイルです]
`new config` が作る `rdeconfig.yaml` は、`system:` と `traceback:` を持つ v1 形式です。`data/tasksupport/` に置いてください。プロジェクト直下に置くと v2 形式として読まれ、`traceback:` があるために設定エラー 1002 で実行が止まります。設定ファイルの形式と置き場所は [設定ファイル](/rdetoolkit/user-guide/config) を参照してください。
:::

`new processing` で使える処理スケルトンは `rdetoolkit skeletons list` で確認できます。rdetoolkit 本体は処理スケルトンを同梱していないため、プロジェクトにもプラグインにもなければ何も表示されません。使い方は [処理スケルトンを使う・作る](/rdetoolkit/usage/processing-templates) を参照してください。各オプションは [CLI リファレンスの new](/rdetoolkit/reference/cli#new) にあります。

## 構造化処理を実行する

### run で flow を実行する

`run` は構造化処理を Runner で実行します。`container/` のように `data/` を含むディレクトリで実行してください。Runner は `data/inputdata`、`data/invoice`、`data/tasksupport` を読み、設定ファイルを探して、すべてのタイルを処理します。

実行する flow は `REF` という引数で、`パッケージ.モジュール:関数名` の形で指定します。`@flow` を付けた関数のほか、`ProcessingTemplate` のサブクラスも指定できます。

```bash
rdetoolkit run modules.flows:pipeline
```

実行すると、RunReport(実行全体の結果)の JSON を標準出力に書き、同じ内容を `data/logs/run_report_<run_id>.json` に保存します。失敗したときは `data/job.failed` も書きます。終了コードは全タイル成功で 0、失敗で 1、一部のタイルだけ失敗で 2、`REF` が不正で flow を読み込めないときは 3 です。

設定を一時的に変えたいときは、上書き用の YAML を `--config` で渡します。見つかった設定ファイルの上に、キーごとに重ねて適用されます。

```bash
rdetoolkit run modules.flows:pipeline --config overrides.yaml
```

結果の読み方は [実行結果を確認・再現する](/rdetoolkit/usage/run-reports)、失敗の扱いは [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling) を参照してください。

### 実行する前に確かめる

`--validate-only` を付けると、設定の読み込み、モードの判定、送り状の検証だけを行い、flow は呼びません。成功すると `Validation succeeded` と表示して終了コード 0 で終わります。成果物や `job.failed` は書きませんが、`data/logs/` に RunReport とイベントログは書きます。flow に `prepare=` がある場合は、その関数は実行されるので注意してください。

```bash
rdetoolkit run modules.flows:pipeline --validate-only
```

さらに `--explain` を付けると、検証の代わりに「今の入力でどう処理されるか」を説明します。選ばれたモードとその理由、タイルごとの入力ファイル、マジック変数とグラフ入力のプレビューが出ます。このときはユーザーのモジュールを import せず、`prepare=` も flow も呼ばず、ファイルも書きません。`--explain` には `--validate-only` が必要で、`--format json` には `--explain` が必要です。

```bash
rdetoolkit run modules.flows:pipeline --validate-only --explain
```

```text
Mode: invoice
Reasons: default_invoice
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 1 (filesystem)
  0: sample.csv
Magic preview: no_templates (no_eligible_templates)
...
Warning: User preparation and flow are not invoked; this plan describes only the current input snapshot.
```

実行前の点検をまとめて行う `doctor` については、[プロジェクトを点検する](#プロジェクトを点検する) を参照してください。

### v1 のコールバックを実行する

v1 の形の関数 `def dataset(srcpaths, resource_paths)` を実行するときは、`--legacy` を付けて `モジュールまたはファイル::関数名` で指定します。`workflows.run(custom_dataset_function=...)` に渡していた関数です。

```bash
rdetoolkit run --legacy main.py::dataset
```

v2.0.x では `--legacy` を省いても `::` の形なら v1 のコールバックとして実行されますが、v2.1 からは `--legacy` が必須になります。`--config` と `--validate-only` は v2 の flow だけで使えます。v1 と v2 の入口の違いは [登録モードの考え方](/rdetoolkit/concepts/registration-modes) と [v1 と結果が変わるケース](/rdetoolkit/migration/differences) を参照してください。

各オプションは [CLI リファレンスの run](/rdetoolkit/reference/cli#run) にあります。

## 実行結果を調べる

### report で実行レポートを読む

`report` は `run` が書いた `data/logs/run_report_<run_id>.json` を読みます。目的に応じて 4 つのサブコマンドを使い分けます。

| コマンド | 分かること |
| --- | --- |
| `rdetoolkit report show` | 状態、タイル数、失敗したノード呼び出し、エラーメッセージの要約 |
| `rdetoolkit report trace` | ノードが呼ばれた順番(Call Sequence)。`--format` で `json`、`mermaid`、`html` |
| `rdetoolkit report diagnose` | 失敗したタイル、ノード、エラーコード、対処法。`--json` で機械可読な形式 |
| `rdetoolkit report explain` | 失敗したフェーズ、例外の型、ソースのファイルと行、対処法 |

```bash
rdetoolkit report show data/logs/run_report_<run_id>.json
rdetoolkit report trace data/logs/run_report_<run_id>.json --format html > trace.html
rdetoolkit report explain data/logs/run_report_<run_id>.json
```

`report diagnose` と `report explain` は、実行が失敗していても、レポートを読めれば終了コード 0 です。CI で失敗を検出したいときは `report diagnose --fail-on-error` を使います。失敗の記録があれば 1 で終わります。出力例は [実行結果を確認・再現する](/rdetoolkit/usage/run-reports) と [診断コマンドで原因を調べる](/rdetoolkit/usage/diagnostics) にあります。

### 登録されたノードや flow を調べる

次のコマンドは Python のプロセスに登録されているものを一覧にしたり表示したりします。プロジェクトのモジュールは `--module <モジュール名>` で先に import します(複数回指定できます)。`--json` で JSON を出力します。

| コマンド | 表示するもの |
| --- | --- |
| `rdetoolkit nodes list` | 登録済みのノード id(組み込みノードを含む)。`--plugin` でプラグインのノードだけ |
| `rdetoolkit nodes show` | 1 つのノードの引数と戻り値の型、タグ、バージョン、定義場所 |
| `rdetoolkit nodes lint` | ノードと flow の宣言の誤り(id の重複、不安定な id、型注釈の欠落など) |
| `rdetoolkit flows list` / `rdetoolkit flows show` | 登録済みの flow の一覧と詳細 |
| `rdetoolkit skeletons list` / `rdetoolkit skeletons show` | 処理スケルトンの一覧と、その slot |
| `rdetoolkit formats list` | インストール済みプラグインが宣言したファイル形式 |

```bash
rdetoolkit nodes show modules.flows.count_rows --module modules.flows
```

```text
id: modules.flows.count_rows
name: count_rows
input_schema: {'path': {'type_name': 'pathlib.Path', 'has_default': False, 'default_repr': None}}
output_schema: ('int',)
tags: ()
version: 0.0.0
idempotent: False
source_location: modules.flows:count_rows
```

`nodes lint` は、問題がなければ `0 violations` と表示して終了コード 0、指摘があれば終了コード 3 で終わります。CI に入れておくと、宣言の誤りを実行前に見つけられます。組み込みノードの使い方は [組み込みノード](/rdetoolkit/usage/builtin-nodes) を参照してください。各オプションは [CLI リファレンスの nodes](/rdetoolkit/reference/cli#nodes) にあります。

## プロジェクトを点検する

### validate で送り状とスキーマを検証する

`validate` は送り状(invoice)、送り状のスキーマ、メタデータ定義、メタデータを検証します。サブコマンドは `invoice-schema`、`metadata-def`、`invoice`、`metadata`、`all` の 5 つです。`validate all` は、`init` で作ったプロジェクトのルート(`container/`、`template/`、`input/` を含むディレクトリ)で実行し、標準の場所にあるファイルをまとめて検証します。

```bash
rdetoolkit validate all --strict --require-files
rdetoolkit validate invoice data/invoice/invoice.json --schema data/tasksupport/invoice.schema.json
```

`validate all` は、検証するファイルが 1 つもなくても既定では終了コード 0 です。`--require-files` を付けると、これを失敗(終了コード 1)として扱うので、CI が何も検証せずに成功することを防げます。`--strict` は警告も失敗として扱います。CI では両方を付けてください。詳しくは [バリデーション](/rdetoolkit/usage/validation) を参照してください。

### doctor で実行できるかを点検する

`doctor` は実行する前に、入力ファイル、設定、モード、送り状とメタデータ定義をまとめて点検します。`container/` のような `data/` を含むディレクトリで実行します。flow も `prepare=` も呼ばず、プロジェクトには何も書きません。

```bash
rdetoolkit doctor
```

```text
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
```

`--ref modules.flows:pipeline` を付けると、flow を import して、Runner が引数をすべて注入できるかも確かめます。`--module` を付けると `nodes lint` の指摘も加わります。`--strict` は警告(`inputdata/` が空、など)も失敗として扱います。使い分けと出力の読み方は [診断コマンドで原因を調べる](/rdetoolkit/usage/diagnostics) を参照してください。

### test でテストを実行する

`rdetoolkit test` は、同じ Python で `python -m pytest` を実行する薄いラッパーです。引数はすべてそのまま pytest に渡り、終了コードも pytest のものです。CI では `pytest` を直接使って構いません。pytest は rdetoolkit と一緒にはインストールされないので、`pip install "rdetoolkit[testing]"` で入れてください。

```bash
rdetoolkit test tests/ -x
```

テストの書き方は [構造化処理をテストする](/rdetoolkit/usage/testing) を参照してください。

## 提出用にまとめる・実行を再現する

### package で提出用の zip を作る

`package` は `-s` で指定したディレクトリ(ふつうは `container/`)を zip にまとめ、同じ名前の `.md` に点検レポートを書きます。点検レポートには、`Dockerfile` と `requirements.txt` の有無、外部への通信を行うコード、セキュリティ上の注意が必要なコードが載ります。zip には、`.` で始まる名前のファイルとディレクトリ(`.git`、`.env`、`.venv` など)、`venv`、`site-packages` は入りません。ほかに含めたくないものは `-e` で指定します。値は正規表現で、ソースディレクトリからの相対パスのどこかに当たると除外します。

```bash
rdetoolkit package -s container -o rde_submission.zip
```

:::warning[`-e` を指定すると既定の除外は使われません]
`-e` を 1 つでも指定すると、既定の除外(`.` で始まる名前、`venv`、`site-packages`)は使われず、指定した値だけで除外します。たとえば `-e '^tests'` だけを指定すると、`.env` や `.git` も zip に入ります。隠しファイルも除外したいときは `-e '(^|[\\/])\.'` も指定してください。できた zip の中身は `unzip -l` などで確かめてください。
:::

`-o` を省くと、ソースディレクトリの隣に `<YYYYMMDD>_<id>_rde_artifact.zip` という名前で作ります。既存の zip は置き換えられます。各オプションは [CLI リファレンスの package](/rdetoolkit/reference/cli#package) にあります。

### repro で実行を書き出して再現する

`repro` は終わった実行を zip に書き出し、別の場所で同じ入力と設定のまま実行し直せるようにします。

| コマンド | 役割 |
| --- | --- |
| `rdetoolkit repro export` | RunReport、入力(`data/inputdata`、`data/invoice`、`data/tasksupport`)、実際に使われた設定を zip にまとめる。`--manifest-only` でデータを含まない zip |
| `rdetoolkit repro import` | zip を新しい(または空の)ディレクトリに展開する |
| `rdetoolkit repro inspect` | zip を展開せずに、中身の照合結果と記録された環境を表示する |
| `rdetoolkit repro to-pytest` | zip から、その実行を再現する pytest の回帰テストを作る |

```bash
rdetoolkit repro export data/logs/run_report_<run_id>.json -o repro.zip
rdetoolkit repro import repro.zip restored
```

完全な zip には測定データと送り状がそのまま入ります。共有する前に中身を確かめてください。手順と注意点は [実行結果を確認・再現する](/rdetoolkit/usage/run-reports#repro-で実行を再現する) を参照してください。

## CSV からグラフを描く

`plot` は CSV ファイルからグラフの画像を作ります。`--csv-format auto` を付けるとファイルの形式を自動で判定し、`--detect` を付けると判定結果だけを表示して終わります。

```bash
rdetoolkit plot data/inputdata/sample.csv -o plots --title 'sample'
rdetoolkit plot data/inputdata/sample.csv --csv-format auto --detect
```

オプションは [CSV をグラフにする](/rdetoolkit/usage/structured_process/csv2graph) と [CLI リファレンスの plot](/rdetoolkit/reference/cli#plot) を参照してください。

## v1 のコードを移行する

`migrate check` は v2 への移行で書き換えが必要な箇所を `パス:行: 内容` の形で 1 行ずつ表示します。ファイルは変更しません。Python のコードに加えて、シェルスクリプトや CI の定義、`Dockerfile` に残っている古いコマンド名も見つけます。

```bash
rdetoolkit migrate check container
```

```text
container/main_v1.py:8: custom_dataset_function keyword
```

報告された行は手で書き換えます。報告の読み方と、v1 の `templates/` を `template/` に改名する手順は [migrate check で移行箇所を探す](/rdetoolkit/migration/migrate-command) を参照してください。

## バージョンを確かめる・補完を設定する

```bash
rdetoolkit version
```

`rdetoolkit --install-completion` を実行すると、使っているシェル(Bash、Zsh、Fish、PowerShell)にコマンド名とオプションの補完を設定します。シェルを起動し直すと有効になります。詳しくは [CLI リファレンス](/rdetoolkit/reference/cli) を参照してください。

## 次のステップ

- [実行結果を確認・再現する](/rdetoolkit/usage/run-reports)
- [診断コマンドで原因を調べる](/rdetoolkit/usage/diagnostics)
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)
- [CLI リファレンス](/rdetoolkit/reference/cli)
