---
title: CLI リファレンス
slug: reference/cli
search:
  keywords: ["コマンド", "rdetoolkit run", "終了コード"]
---

`rdetoolkit` コマンドの全コマンドについて、引数、オプション、既定値、終了コードを引けるページです。内容は `src/rdetoolkit/cli/` のソースと各コマンドの `--help` から作っています。作業の流れに沿った使い方は [CLI の使い方](/rdetoolkit/usage/cli) を参照してください。

コマンドは `rdetoolkit <名詞> <動詞>` の形です(例: `rdetoolkit new config`、`rdetoolkit report show`)。ふつうのプロジェクトでは `init`、`new config`、`validate all`、`run`、`package` の順に使います。`rdetoolkit` と `python -m rdetoolkit` は同じように動きます。どちらで実行しても、カレントディレクトリのモジュール(`main.py` や `modules/`)を import できます。

各コマンドの `--help` には、入力、出力と副作用、例、終了コードが載っています。手元のバージョンの正確な仕様は `--help` で確かめてください。

## コマンドの全体像

`rdetoolkit --help` はコマンドを作業の段階ごとのパネルに分けて表示します。

| パネル | コマンド | 用途 |
| --- | --- | --- |
| Scaffold | [`init`](#init) | プロジェクトのひな形を作る |
| Generate | [`new`](#new)(`config`、`invoice`、`excelinvoice`、`processing`)、[`plot`](#plot) | 設定、送り状、処理コード、グラフを作る |
| Validate | [`validate`](#validate)、[`doctor`](#doctor) | スキーマとデータファイルを検証し、プロジェクトを実行できるか点検する |
| Run | [`run`](#run)、[`test`](#test) | 構造化処理を実行する。プロジェクトの pytest を実行する |
| Inspect | [`report`](#report)、[`nodes`](#nodes)、[`flows`](#flows)、[`skeletons`](#skeletons)、[`formats`](#formats) | 実行レポートを読む。登録済みのノード、flow、処理スケルトン、ファイル形式を調べる |
| Package | [`package`](#package)、[`repro`](#repro) | 提出用の zip を作る。実行を書き出して再現する |
| Migrate | [`migrate`](#migrate) | v1 のコードと CLI 呼び出しを v2 向けに検出・変換する |
| Info | [`version`](#version) | バージョンを表示する |
| Deprecated | [非推奨の別名](#非推奨の別名v21-で削除) | v1 のコマンド名。警告を出してから新しいコマンドと同じ処理をする |

## 終了コード

どのコマンドも終了コードを次の意味で使います。コマンドごとの詳細は各節にあります。

| コード | 意味 |
| --- | --- |
| 0 | 成功 |
| 1 | コマンドまたは実行が失敗した |
| 2 | `run` では一部失敗(`partial`。一部のタイルだけが失敗)。ほかのコマンドではコマンドラインの誤り(未知のオプション、必須引数の不足など)。`validate` では使い方の誤り |
| 3 | v2 コマンドへの不正な入力(参照の形式が違う、ファイルを読めない、lint の違反など) |

`run` の終了コードと、`data/job.failed` に書かれるエラーコードは別のものです。たとえば flow の中で `ValueError` が送出されると、終了コードは 1 で、`job.failed` には `ErrorCode=3001` が書かれます。エラーコードの意味は [エラーカタログ](/rdetoolkit/reference/error-catalog) を参照してください。

:::warning[`run` の 2 はコマンドラインの誤りでも出る]
`run` に未知のオプションを渡したときなど、引数の解析の段階で見つかる誤りも、Click の規定で終了コード 2 になります。一部失敗と同じ値なので、終了コードだけでは区別できません。`run` の結果を判定するときは、標準出力の RunReport JSON の `status` も確かめてください。
:::

使い方の誤りがあると、どのコマンドも何が悪いかと `Remediation:` で始まる直し方を標準エラー出力に出します。

## シェル補完

サブコマンドの前に置くルートのオプションが 2 つあります。どちらも typer が提供するもので、Bash、Zsh、Fish、PowerShell に対応します。

| オプション | 説明 |
| --- | --- |
| `--install-completion` | 使っているシェルに `rdetoolkit` の補完を設定します。シェルを起動し直すと有効になります |
| `--show-completion` | 補完スクリプトを表示します。自分でシェルの設定ファイルに追記するときに使います |

たとえば `rdetoolkit --install-completion` を実行すると、以後 `rdetoolkit new <Tab>` で `config`、`invoice`、`excelinvoice`、`processing` が候補に出ます。補完をやめるときは、シェルの設定ファイルから追記された行を削除します。

## init

カレントディレクトリに構造化処理プロジェクトのひな形を作ります。

```bash
rdetoolkit init
rdetoolkit init --template pyproject.toml
rdetoolkit init --entry-point my_main.py --modules my_modules/
```

作られるのは次のものです。すでにあるファイルは上書きせず、`Skip: ... already exists.` と表示して残します。

- `container/`: `main.py`、`requirements.txt`、`Dockerfile`、`modules/`、`data/inputdata/`、`data/invoice/invoice.json`、`data/tasksupport/invoice.schema.json`、`data/tasksupport/metadata-def.json`
- `input/`: `inputdata/`、`invoice/invoice.json`
- `template/tasksupport/`: `invoice.schema.json`、`metadata-def.json`

`init` が書く `container/main.py` は v1 形式(`rdetoolkit.workflows.run()` を呼ぶもの)です。`@flow` で書く場合は、このファイルを書き換えるか、[`new processing`](#new-processing) で処理コードを生成します。

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `--template PATH` | なし | `[tool.rdetoolkit.init]` を持つ `pyproject.toml`、`init:` を持つ `rdeconfig.yaml` / `rdeconfig.yml`、またはそれを含むディレクトリ。そこに書かれたテンプレートファイルをコピーします |
| `--entry-point FILE` | なし | `container/main.py` としてコピーするファイル |
| `--modules PATH` | なし | `container/modules/` の下にコピーするファイルまたはディレクトリ |
| `--tasksupport PATH` | なし | `container/data/tasksupport/` と `template/tasksupport/` の両方にコピーするファイルまたはディレクトリ |
| `--inputdata DIRECTORY` | なし | `container/data/inputdata/` と `input/inputdata/` にコピーするディレクトリ |
| `--other PATH` | なし | `container/` の下に追加でコピーするファイルまたはディレクトリ。複数回指定できます |

テンプレート設定の相対パスは設定ファイルのあるディレクトリから解決されます。`--entry-point` から `--other` までのオプションはテンプレート設定より優先します。

:::note[パスのオプションは pyproject.toml に保存される]
`--entry-point`、`--modules`、`--tasksupport`、`--inputdata`、`--other` の指定は、カレントディレクトリの `pyproject.toml`(なければ既存の `rdeconfig.yaml` / `rdeconfig.yml`、どれもなければ新しい `pyproject.toml`)の `[tool.rdetoolkit.init]` に保存されます。flow の入口はプロジェクト直下の `pyproject.toml` の `[tool.rdetoolkit]` を v2 形式の設定として読み、未知のキー `init` を 1002 `ConfigLoadFailed` として拒否します。そのディレクトリで `rdetoolkit run` を実行する場合は、`[tool.rdetoolkit.init]` を削除してください。
:::

終了コード: 0 成功、1 ファイルを作れない、またはテンプレート設定が不正、2 コマンドラインの誤り。

## new

プロジェクトのファイルを 1 種類ずつ生成します。サブコマンドは `config`、`invoice`、`excelinvoice`、`processing` の 4 つです。

終了コード: 0 成功、1 失敗または中断(理由を表示)、2 コマンドラインの誤り、3 不正な入力(`new processing` のみ)。

### new config

プリセットから `rdeconfig.yaml` を生成します。

```bash
rdetoolkit new config
rdetoolkit new config --preset multitile -o container/data/tasksupport
rdetoolkit new config --preset interactive --lang ja --force
```

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `-o`, `--output DIRECTORY` | カレントディレクトリ | `rdeconfig.yaml` を書くディレクトリ。なければ作ります |
| `--preset TEXT` | `minimal` | `minimal`、`full`、`multitile`、`rdeformat`、`smarttable`、`interactive` のいずれか。`interactive` は質問に答えて内容を決めます |
| `--force` | 無効 | 既存の `rdeconfig.yaml` を確認なしで置き換えます。指定しないと、既存のファイルがあるときに確認を求めます |
| `--lang TEXT` | `en` | 質問の言語(`en` か `ja`)。`--preset interactive` のときに使います |

書き出されるのは v1 形式の設定(`system:`、`traceback:` などの節)です。`container/data/tasksupport/` に置いて使ってください。プロジェクト直下の `rdeconfig.yaml` は v2 形式として読まれるので、`traceback:` などの v1 だけのキーがあると 1002 になります。形式の違いは [設定ファイル仕様](/rdetoolkit/reference/config) を参照してください。

終了コード: 0 成功、1 書き込みに失敗した、または上書きを断った、2 コマンドラインの誤り。

### new invoice

`invoice.schema.json` から送り状(invoice)のファイル `invoice.json` を生成します。

```bash
rdetoolkit new invoice data/tasksupport/invoice.schema.json
rdetoolkit new invoice invoice.schema.json -o data/invoice/invoice.json
rdetoolkit new invoice invoice.schema.json --required-only --format compact
```

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `SCHEMA` | 必須 | `invoice.schema.json` のパス。正しい JSON である必要があります |
| `-o`, `--output FILE` | `./invoice.json` | 出力先。親ディレクトリは作り、既存のファイルは上書きします |
| `--fill-defaults` / `--no-fill-defaults` | `--fill-defaults` | 既定値を埋めるかどうか |
| `--required-only` | 無効 | 必須項目だけを出力します |
| `--format TEXT` | `pretty` | `pretty`(4 文字の字下げ)か `compact`(1 行) |

埋める既定値はスキーマの `default`、`examples` の先頭、型ごとの値(文字列は `""`、数値は `0.0`、整数は `0`、真偽値は `false`)の順に決まります。

終了コード: 0 成功、1 スキーマを読めない、または invoice を書けない、2 コマンドラインの誤り。

### new excelinvoice

`invoice.schema.json` から ExcelInvoice のブック(`*_excel_invoice.xlsx`)を生成します。

```bash
rdetoolkit new excelinvoice data/tasksupport/invoice.schema.json
rdetoolkit new excelinvoice schema.json -o b_excel_invoice.xlsx -m folder
```

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `SCHEMA` | 必須 | `invoice.schema.json` のパス |
| `-o`, `--output FILE` | `./template_excel_invoice.xlsx` | 出力先。名前は `_excel_invoice.xlsx` で終わる必要があります。既存のファイルは上書きします |
| `-m`, `--mode TEXT` | `file` | 登録の単位。`file` は 1 ファイルを 1 行、`folder` は 1 フォルダを 1 行にします |

終了コード: 0 成功、1 スキーマが不正、ファイル名が違う、または書き込みに失敗した、2 コマンドラインの誤り。

### new processing

登録済みの処理スケルトン(`ProcessingTemplate` のサブクラス)から、`processing.py`、`main.py`、サンプルテスト `tests/test_processing.py` を生成します。処理スケルトンの考え方は [処理スケルトンと段階的な書き方](/rdetoolkit/concepts/templates) を参照してください。

```bash
rdetoolkit new processing XrdTemplate --module modules.skeletons
rdetoolkit new processing XrdTemplate -o container --force
```

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `SKELETON` | 必須 | [`skeletons list`](#skeletons-list) が表示するスケルトン ID、または一意に決まるクラス名 |
| `--module TEXT` | なし | 探す前に import する、スケルトンを宣言したモジュール。複数回指定できます。指定しないと、カレントディレクトリの `*.py`、その `modules/` パッケージ、インストール済みプラグインから探します |
| `-o`, `--output DIRECTORY` | カレントディレクトリ | 生成したファイルを書くディレクトリ |
| `--force` | 無効 | 生成するファイルが既にあっても上書きします。指定しないと、1 つでもあれば終了コード 3 で止まります |

rdetoolkit 本体には登録済みのスケルトンがありません。スケルトンを提供するパッケージをインストールするか、自分で宣言したモジュールを `--module` で指定します。

終了コード: 0 成功、2 コマンドラインの誤り、3 スケルトンが見つからない、モジュールを import できない、または出力先のファイルが既にある。

## plot

CSV ファイルからグラフ(PNG、必要なら操作できる HTML)を描きます。v1 の `csv2graph` の後継で、オプションは Python の `csv2graph()` と同じです。描画の土台になる Python API は [Graph Engine でグラフを描く](/rdetoolkit/usage/structured_process/graph_engine)、オプションの使い方は [CSV をグラフにする](/rdetoolkit/usage/structured_process/csv2graph) を参照してください。

```bash
rdetoolkit plot data/structured/sample.csv
rdetoolkit plot sample.csv -o data/other_image --title 'XRD pattern'
rdetoolkit plot sample.csv --x-col 0 --y-cols 1 --y-cols 2 --logy --html
```

既定では、系列を重ねた PNG を 1 枚と、系列ごとの PNG を `-o` のディレクトリ(既定は CSV と同じディレクトリ)に書きます。同じ名前のファイルは上書きします。

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `CSV_PATH` | 必須 | CSV ファイルのパス |
| `-o`, `--output-dir PATH` | CSV と同じディレクトリ | グラフの出力先 |
| `--main-image-dir PATH` | なし | 系列を重ねたグラフだけを別のディレクトリに書きます |
| `--html-output-dir PATH` | CSV と同じディレクトリ | HTML の出力先 |
| `--csv-format TEXT` | `standard` | CSV の形式。`standard`(見出し行あり)、`transpose`(系列が行方向)、`noheader`、`meta_block`(先頭に `#` のメタデータ行)、インストール済みの reader の ID、または `auto`(内容から判定) |
| `--detect` | 無効 | `--csv-format auto` がどう読むか(選ぶ reader、根拠、列名、行数)を表示し、描画せずに終了コード 0 で終わります |
| `--logy`, `--logx` | 無効 | Y 軸、X 軸を対数にします |
| `--html` | 無効 | 操作できる HTML も出力します |
| `--mode TEXT` | `overlay` | `overlay`(重ね描き)か `individual`(系列ごとの PNG だけ)。dual-axis には対応しません |
| `--x-col TEXT` | 先頭の列 | X 軸の列(0 始まりの番号か見出し名)。複数回指定できます |
| `--y-cols TEXT` | なし | Y 軸の列(番号か見出し名)。複数回指定できます |
| `--direction-cols TEXT` | なし | 方向を表す列。複数回指定できます |
| `--direction-filter TEXT` | なし | 描く方向の値。複数回指定できます |
| `--direction-colors TEXT` | なし | 方向ごとの色(`方向=色`)。複数回指定できます |
| `--title TEXT` | なし | グラフのタイトル |
| `--legend-info TEXT` | なし | 凡例に加える情報 |
| `--legend-loc TEXT` | なし | 凡例の位置 |
| `--xlim FLOAT FLOAT`, `--ylim FLOAT FLOAT` | なし | 軸の範囲(最小 最大) |
| `--xmin`, `--xmax`, `--ymin`, `--ymax` | なし | 軸の範囲の片側だけを指定します。もう一方は自動のままです |
| `--grid` | 無効 | グリッドを表示します |
| `--invert-x`, `--invert-y` | 無効 | 軸を反転します |
| `--no-individual` / `--individual` | 自動 | 系列ごとの PNG を作るかどうか。指定しないと、系列が 1 つの overlay では作りません |
| `--max-legend-items INTEGER` | なし | 凡例に載せる項目の上限 |
| `--legend-policy TEXT` | `legacy` | 凡例の配置方針。`legacy`、`auto`、`inside`、`outside_right`、`outside_bottom`、`hide` |
| `--legend-outside-threshold INTEGER` | `8` | `auto` で凡例をグラフの外に出す項目数 |
| `--legend-bottom-threshold INTEGER` | `21` | `auto` で凡例をグラフの下に置く項目数。0 以下で無効 |
| `--legend-ncol INTEGER` | なし | `outside_bottom` の凡例の列数 |
| `--x-tick-format TEXT`, `--y-tick-format TEXT` | `auto` | 目盛りラベルの書式。`auto`、`plain`、`sci`、`eng` |

`--csv-format auto` は、ファイルの先頭(最大 64 KiB・50 行)だけを読んで形式、文字コード、区切り文字を判定します。判定できないファイルは推測せず、候補とその根拠を示すエラーになります。

受け付けられない依頼はファイルを書く前に失敗します。たとえば不正な `--mode`、`--mode individual` と `--no-individual` の併用、同じ軸での `--xlim` と `--xmin` の併用、有限でない値や上下限が等しい範囲、対数軸での 0 以下の範囲です。

終了コード: 0 成功、1 CSV を読めない、または描画できない、2 コマンドラインの誤り(不正な軸範囲を含む)。

## validate

RDE のスキーマとデータファイルを検証します。サブコマンドは `invoice-schema`、`metadata-def`、`invoice`、`metadata`、`all` の 5 つです。プロジェクトのルートで `validate all` を実行すると、標準の場所にあるファイルをまとめて検証できます。

```bash
rdetoolkit validate all
rdetoolkit validate all --format json --strict
rdetoolkit validate invoice-schema data/tasksupport/invoice.schema.json
```

どのサブコマンドも次のオプションを持ちます。どれもファイルは書きません。

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `-f`, `--format [text\|json]` | `text` | 出力形式。`json` は機械で読める形式です |
| `--strict` / `--no-strict` | `--no-strict` | 警告も失敗として扱います |
| `-q`, `--quiet` | 無効 | エラーだけを表示します(`text` のときのみ) |

終了コード: 0 成功、1 検証の失敗(ファイルがスキーマに違反している。`--strict` では警告も)、2 使い方の誤り(ファイルがない、引数が不正、検証を実行できない)。

検証の内容と CI での使い方は [バリデーション](/rdetoolkit/usage/validation) を参照してください。

### validate invoice-schema

`invoice.schema.json` の構造と項目定義を検証します。

```bash
rdetoolkit validate invoice-schema invoice.schema.json --format json
```

| 引数 | 説明 |
| --- | --- |
| `SCHEMA_PATH` | `invoice.schema.json` のパス(必須) |

### validate metadata-def

メタデータ定義ファイル `metadata-def.json` の構造を検証します。

```bash
rdetoolkit validate metadata-def data/tasksupport/metadata-def.json
```

| 引数 | 説明 |
| --- | --- |
| `METADATA_DEF_PATH` | `metadata-def.json` のパス(必須) |

### validate invoice

`invoice.json` を `invoice.schema.json` に照らして検証します。

```bash
rdetoolkit validate invoice invoice.json -s invoice.schema.json -f json
```

| 引数・オプション | 説明 |
| --- | --- |
| `INVOICE_PATH` | `invoice.json` のパス(必須) |
| `-s`, `--schema FILE` | 照らし合わせる `invoice.schema.json`(必須) |

### validate metadata

`metadata.json` をメタデータ定義に照らして検証します。

```bash
rdetoolkit validate metadata metadata.json -s metadata-def.json -f json
```

| 引数・オプション | 説明 |
| --- | --- |
| `METADATA_PATH` | `metadata.json` のパス(必須) |
| `-s`, `--schema FILE` | 照らし合わせる `metadata-def.json`(必須) |

### validate all

[`init`](#init) が作る標準の構成から次のファイルを探し、見つかったものをすべて検証します。

```bash
rdetoolkit validate all path/to/project --format json
rdetoolkit validate all --strict --require-files
```

- `container/data/tasksupport/invoice.schema.json`、`container/data/tasksupport/metadata-def.json`
- `template/tasksupport/invoice.schema.json`、`template/tasksupport/metadata-def.json`
- `input/invoice/invoice.json`(スキーマに照らして)
- `input/metadata/metadata.json`(あれば、定義に照らして)

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `PROJECT_DIR` | カレントディレクトリ | `init` で作ったプロジェクトのルート |
| `--require-files` | 無効 | 検証するファイルが 1 つも見つからないとき、探したディレクトリを示して失敗します(終了コード 1、エラー種別 `no_target_files`) |

`--require-files` を付けないと、ファイルが 1 つも見つからなくても終了コード 0 です。何も検証せずに CI が通ってしまわないよう、CI では `--strict --require-files` を指定してください。

`template/tasksupport/` がない v1 のプロジェクトでは、旧来の `templates/tasksupport/` を読み、警告を出します。この警告で失敗になるのは `--strict` のときだけです。

## doctor

プロジェクトを実行できるかを、flow を動かさずに点検します。入力ファイル、設定、登録モード、invoice とメタデータの定義を調べ、Runner と同じ方法で `--validate-only` 相当の事前検証を入力の一時コピーに対して行います。

```bash
rdetoolkit doctor
rdetoolkit doctor --format json --ref modules.processing:pipeline
rdetoolkit doctor --strict --module modules.processing
```

doctor は flow も `prepare=` の関数も呼ばず、プロジェクトに何も書かず、ネットワークにも接続しません。flow を実行しないので、doctor が通っても処理が成功するとは限りません。テキスト出力の 2 行目にその旨を表示し、JSON には `"flow_executed": false` が入ります。

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `PROJECT_DIR` | カレントディレクトリ | プロジェクトのルート、またはその `data/` ディレクトリ。`data/` の位置は `rdetoolkit run` と同じ規則で決めます |
| `--ref REF` | なし | flow `pkg.mod:callable` も点検します。import できるか、Runner がすべての引数を注入できるかを調べます。呼び出しはしません |
| `--module NAME` | なし | プロジェクトのモジュールを import し、[`nodes lint`](#nodes-lint) の指摘を加えます。複数回指定できます |
| `--strict` | 無効 | 警告も失敗にします(終了コード 1)。たとえば `inputdata/` にファイルがない警告 `NoInputFiles` |
| `--format TEXT` | `text` | `text` か `json`。`json` は [診断の共通形式](/rdetoolkit/reference/diagnostics) で 1 つのオブジェクトを出します |

`--ref` と `--module` で指定したモジュールは import されるので、そのモジュールの最上位のコードは実行されます。必須の入力(`inputdata/`、`invoice/invoice.json`、`tasksupport/invoice.schema.json`)がないときは、`--strict` がなくても失敗します。出力するパスは `PROJECT_DIR` からの相対パスで、入力の値、設定の値、例外の文は出力しません。

終了コード: 0 すべての点検に合格(`--strict` がなければ警告があってもよい)、1 失敗した点検がある、または `--strict` で警告がある、2 コマンドラインの誤り、3 `PROJECT_DIR` がディレクトリでない、または `--format` が `text` / `json` 以外。

## run

構造化処理を実行します。プロジェクトのルートで実行すると、Runner が `data/inputdata`、`data/invoice`、`data/tasksupport` を読み、`rdeconfig.yaml` を探して、すべてのタイルを処理します。

```bash
rdetoolkit run modules.processing:pipeline
rdetoolkit run modules.processing:pipeline --config overrides.yaml
rdetoolkit run modules.processing:pipeline --validate-only
rdetoolkit run modules.processing:pipeline --validate-only --explain --format json
rdetoolkit run --legacy main.py::dataset
```

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `REF` | 必須 | v2 の flow を `pkg.mod:callable` の形で指定します。対象は `@flow` 関数か `ProcessingTemplate` のサブクラスです。`--legacy` と一緒なら、v1 のデータセット関数を `module_or_file::attr` の形で指定します |
| `--legacy` | 無効 | v1 のデータセット関数(`def f(srcpaths, resource_paths)`。`workflows.run(custom_dataset_function=...)` に渡していた関数)を実行します |
| `--config PATH` | なし | 見つかった `rdeconfig.yaml` に再帰的にマージする、上書き用の YAML。トップレベルはマッピングにします。v2 の flow だけで使えます |
| `--validate-only` | 無効 | flow を呼ばずに、設定、モード、invoice だけを検証します。v2 の flow だけで使えます。flow に `prepare=` があれば、それは実行されます |
| `--explain` | 無効 | `--validate-only` と一緒に使います。今の入力でどう登録されるかを、何も実行せずに説明します |
| `--format TEXT` | `text` | `--explain` の出力形式。`text` か `json`。`--explain` と一緒に使います |

v2 の flow を実行すると、RunReport を JSON で標準出力に出し、`data/logs/run_report_<run_id>.json` にも保存します。RDE の出力(`structured/`、`meta/`、`raw/`、画像、`logs/`)は `data/` の下に書き、失敗したときは `data/job.failed` も書きます。`--legacy` の形は v1 の入口を通り、v1 形式のステータス JSON を出します。v1 の Python API は一部失敗でも正常に戻りますが、CLI はその JSON に失敗したタイルがあれば終了コード 2 を返します。

`--validate-only` は、成功すると `Validation succeeded` を出して 0 を返し、失敗すると `Validation failed: <理由>` を標準エラー出力に出して 1 を返します。RDE の出力と `data/job.failed` は書きませんが、`data/logs/` に RunReport とイベントログを書きます。

`--validate-only --explain` は選ばれるモードとその理由、タイルの割り当てと入力ファイル、成果物の段階、設定の読み込み元、マジック変数のプレビュー(`magic_preview`)、グラフ入力のプレビュー(`graph_preview`)、警告を表示します。flow のモジュールは import せず、`prepare=` も flow も呼ばず、何も書きません。`--format json` の出力はキーを並べ替えるので、同じ入力なら毎回同じバイト列になります。形式は [診断のスキーマ](/rdetoolkit/reference/diagnostics#登録の説明の形式) を参照してください。失敗したときは `{"status": "failed", "error": ...}` を 1 つ出し、終了コード 1 で終わります。

:::note[`::` の形と --legacy]
v2.0.x では、`--legacy` を付けない `module_or_file::attr` も v1 のデータセット関数として実行されます(出力を変えないため、警告も出ません)。v2.1 からは `--legacy` が必要になるので、今のうちに付けてください。
:::

終了コード: 0 すべてのタイルが成功(または `--validate-only` の検証が成功)、1 実行が失敗(または検証が失敗)、2 一部のタイルが失敗、3 `REF` がない・形式が違う、flow や legacy の対象を読み込めない、`--config` を読めない、`--legacy` に使えないオプション(`--validate-only`、`--config`、`--explain`)を指定した、`--explain` を `--validate-only` なしで指定した、または `--format` を `--explain` なしで指定した。

## test

プロジェクトの pytest のテストを実行します。`rdetoolkit test ARGS` は同じインタプリタとカレントディレクトリで `python -m pytest ARGS` を実行し、pytest の終了コードを返します。

```bash
rdetoolkit test
rdetoolkit test tests/ -k xrd -x
rdetoolkit test -- --help
```

| 引数 | 説明 |
| --- | --- |
| `PATH` | テストのファイルかディレクトリ。省略すると、pytest がカレントディレクトリから探します |
| `PYTEST_ARGS` | pytest のオプション(`-k EXPR`、`-m MARK`、`-x`、`-v`、`--rde-update-snapshots` など)。そのまま pytest に渡します。rdetoolkit 自身が読むオプションを渡すときは、先頭に `--` を置きます |

`rde_runner` か `rde_run` のフィクスチャを使ったテストが失敗すると、pytest の出力に `rdetoolkit: retained runs` の節が付きます。残された実行ごとに、データルート、RunReport、失敗診断ファイル、`job.failed` の場所を示します。テストの書き方は [構造化処理のテスト](/rdetoolkit/usage/testing) を参照してください。

このコマンドは初めての人向けの薄いラッパーで、`pytest` を直接実行するのと同じです。CI では `pytest` をそのまま使うことを勧めます。pytest は rdetoolkit と一緒にはインストールされないので、`pip install "rdetoolkit[testing]"` で入れてください。

終了コード(pytest のもの): 0 すべて成功、1 失敗したテストがある、2 pytest がインストールされていない(入れ方を表示)または実行が中断された、3 pytest の内部エラー、4 pytest がコマンドラインを拒否した、5 テストが 1 件も集まらなかった。

## report

`rdetoolkit run` が `data/logs/` に書いた RunReport(`run_report_<run_id>.json`)を読みます。どのサブコマンドもファイルを書きません。

```bash
rdetoolkit report show data/logs/run_report_<id>.json
rdetoolkit report diagnose data/logs/run_report_<id>.json --json
```

| 引数 | 説明 |
| --- | --- |
| `RUN_REPORT` | `run_report_<run_id>.json` のパス(必須)。`diagnose` と `explain` は、隣にある `diagnostics_<run_id>.json`、`iterations/`、`events_<run_id>.jsonl` も読むので、まとめて同じ場所に置いてください |

失敗した実行の調べ方は [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging) と [診断コマンド](/rdetoolkit/usage/diagnostics) を参照してください。

終了コード: 0 成功、1 `diagnose --fail-on-error` で失敗の記録がある、2 コマンドラインの誤り、3 レポートがない、または RunReport ではない。

### report show

実行の `run_id`、`status`、タイル数、失敗したノード呼び出しごとの `failed` の行と `call_id`、設定されていればエラーメッセージを表示します。

```bash
rdetoolkit report show container/data/logs/run_report_<id>.json
```

レポートの `schema_version` がこの rdetoolkit の書くバージョンと違うときは、標準エラー出力に警告を出します。

### report trace

RunReport に記録されたノード呼び出しを、実行した順に描きます。出力は呼び出しの記録(Call Sequence。call ID、親の flow、状態、引数のプレビュー)で、データの依存関係は描きません。

```bash
rdetoolkit report trace data/logs/run_report_<id>.json
rdetoolkit report trace run_report_<id>.json --format html > trace.html
```

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `--format TEXT` | `json` | `json`、`mermaid`(Mermaid の `flowchart TB`。`--help` には sequence diagram とありますが、出力は flowchart です)、`html`(単独で開ける HTML ページ)のいずれか |

結果は標準出力に出るので、保存するときはリダイレクトします。`json` 形式は `title`(`"Call Sequence"`)、`run_id`、`iterations` を持ち、各呼び出しについて `call_id`、`node_id`、`seq`、`status`、`duration_ms` を出力します。`--format` が上の 3 つ以外なら終了コード 3 です。

### report diagnose

記録された失敗を、タイルの番号、ノード ID、call ID、カタログのコード、対処法の形で示します。

```bash
rdetoolkit report diagnose run_report_<id>.json --json --fail-on-error
```

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `--json` | 無効 | [診断の共通形式](/rdetoolkit/reference/diagnostics) の JSON を 1 つ出します |
| `--fail-on-error` | 無効 | 実行に失敗の記録があれば、終了コード 1 で終わります |

失敗はレポートの記録だけから取ります。隣にある `iterations/` とイベントログは、run ID が一致したときだけ根拠として使い、一致しないときや見つからないときはその旨を示します。例外のメッセージ、トレースバック、引数のプレビューは表示しません。レポートを診断できれば、実行が失敗していても終了コードは 0 です。CI で失敗を検出したいときは `--fail-on-error` を付けます。

### report explain

1 回の実行が失敗した理由を、段階(phase)、タイル、ノード、例外、ソースの位置、対処法の形で示します。

```bash
rdetoolkit report explain data/logs/run_report_<id>.json
rdetoolkit report explain run_report_<id>.json --iteration 2 --full-traceback
```

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `--format TEXT` | `text` | `text` か `json`。`json` は [診断の共通形式](/rdetoolkit/reference/diagnostics) で出し、実行時の文字列はコピーしません |
| `--iteration INTEGER` | なし | 指定した番号(0 以上)のタイルだけを説明します |
| `--full-traceback` | 無効 | 記録された例外ごとに、すべてのフレーム(ファイル、行、関数)を加えます |

結果は RunReport で決まり、run ID が一致する [失敗診断ファイル](/rdetoolkit/reference/diagnostics#失敗診断ファイル) `diagnostics_<run_id>.json` があれば、段階、例外の連鎖、ソースの位置を加えます。このファイルがない場合(古い実行やレポートだけを移した場合)は、レポートだけで説明し、診断ファイルがないことを明示します。成功した実行には原因を付けません。テキスト出力には記録された例外メッセージが入ります。

実行が失敗していても、説明できれば終了コードは 0 です。未知の `--format` や、レポートにない `--iteration` は終了コード 3 です。

## nodes

`@node` で登録したノードを調べます。ノードは定義したモジュールを import したときに登録されます。プロジェクトのノードを対象にするには、`--module` でモジュールを指定します。組込ノード(`rdetoolkit.nodes`)は `--module` がなくてもいつも登録されています。

```bash
rdetoolkit nodes list --module modules.processing
rdetoolkit nodes show rdetoolkit.nodes.io.read_json
```

終了コード: 0 成功、2 コマンドラインの誤り、3 ノード ID が見つからない、モジュールを import できない、または `nodes lint` で違反がある。

### nodes list

登録済みのノード ID を 1 行に 1 つずつ表示します。

```bash
rdetoolkit nodes list --module modules.processing --json
```

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `--json` | 無効 | ノードの仕様を JSON の配列で出します |
| `--plugin` | 無効 | 検出したプラグインが登録したノードだけを表示します(`plugin` の項目が付きます) |
| `--module TEXT` | なし | 一覧の前に import するモジュール。複数回指定できます |

### nodes show

1 つのノードの ID、バージョン、タグ、入出力のスキーマを表示します。

```bash
rdetoolkit nodes show rdetoolkit.nodes.io.read_json --json
```

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `ID` | 必須 | `nodes list` が表示するノード ID |
| `--json` | 無効 | JSON のオブジェクトを 1 つ出します |
| `--module TEXT` | なし | 表示の前に import するモジュール。複数回指定できます |

### nodes lint

登録済みのノードと flow を静的に検査し、実行や再現性を損なう問題を報告します。違反がなければ `0 violations` を表示して 0 を返し、違反があれば 1 行に 1 件ずつ表示して 3 を返します(警告も含みます)。

```bash
rdetoolkit nodes lint --module modules.processing
rdetoolkit nodes lint --module modules.processing --json
```

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `--module TEXT` | なし | 検査の前に import するモジュール。複数回指定できます |
| `--json` | 無効 | [診断の共通形式](/rdetoolkit/reference/diagnostics) で出します。import の失敗は `ModuleImportFailed` の指摘になり、import 中の出力は標準エラー出力に回します |

検査する項目は次のとおりです。

- ノード ID の重複(2001)
- ローカル関数から作った不安定なノード ID(2005)
- 型注釈のないノード引数(`MissingTypeAnnotation`)
- flow の引数で、同じ予約型を 2 回以上注釈していること(2006)
- 処理スケルトンの宣言の誤り(2101〜2105)
- 処理スケルトンのスロットが `self` の状態を読んでいること(W1101)

モジュールの import はそのモジュールの最上位のコードを実行します。lint はサンドボックスではありません。flow の引数の注釈漏れ(2003)は lint では検出せず、[`doctor --ref`](#doctor) か実行時に検出します。

## flows

`@flow` で登録した flow を調べます。

```bash
rdetoolkit flows list --module modules.processing
rdetoolkit flows show pkg.flows.pipeline --module pkg.flows
```

終了コード: 0 成功、2 コマンドラインの誤り、3 flow ID が見つからない、またはモジュールを import できない。

### flows list

登録済みの flow ID を 1 行に 1 つずつ表示します。

```bash
rdetoolkit flows list --module modules.processing --json
```

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `--json` | 無効 | flow の仕様を JSON の配列で出します |
| `--module TEXT` | なし | 一覧の前に import するモジュール。複数回指定できます |

### flows show

1 つの flow の ID、バージョン、シグネチャを表示します。

```bash
rdetoolkit flows show pkg.flows.pipeline --module pkg.flows --json
```

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `NAME` | 必須 | `flows list` が表示する flow ID |
| `--json` | 無効 | JSON のオブジェクトを 1 つ出します |
| `--module TEXT` | なし | 表示の前に import するモジュール。複数回指定できます |

## skeletons

登録済みの処理スケルトン(`ProcessingTemplate` のサブクラス)を調べます。処理スケルトンは、構造化処理が実装するスロットを宣言したもので、[`new processing`](#new-processing) がそこからコードを生成します。

`--module` を指定しないと、カレントディレクトリの `*.py`、その `modules/` パッケージ、インストール済みプラグインから処理スケルトンを探します。rdetoolkit 本体には登録済みのものがないので、提供するパッケージも宣言したファイルもなければ何も表示しません。

```bash
rdetoolkit skeletons list
rdetoolkit skeletons show XrdTemplate --module modules.skeletons
```

終了コード: 0 成功、2 コマンドラインの誤り、3 処理スケルトンが見つからない、またはモジュールを import できない。

### skeletons list

登録済みの処理スケルトンの ID を 1 行に 1 つずつ表示します。

```bash
rdetoolkit skeletons list --module modules.skeletons --json
```

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `--json` | 無効 | 処理スケルトンの仕様を JSON の配列で出します |
| `--module TEXT` | なし | 一覧の前に import する、処理スケルトンを宣言したモジュール。複数回指定できます |

### skeletons show

1 つの処理スケルトンの ID、スロット、スロットのシグネチャを表示します。

```bash
rdetoolkit skeletons show modules.skeletons.XrdTemplate --json
```

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `NAME` | 必須 | `skeletons list` が表示する ID、または一意に決まるクラス名 |
| `--json` | 無効 | JSON のオブジェクトを 1 つ出します |
| `--module TEXT` | なし | 表示の前に import するモジュール。複数回指定できます |

## formats

インストール済みプラグインが宣言したファイル形式のハンドラーを調べます。

終了コード: 0 成功、2 コマンドラインの誤り。

### formats list

`rdetoolkit.plugins` のエントリポイントで宣言されたハンドラーを一覧します。テキスト出力は 1 行に `名前 (拡張子) -> 対象 [プラグイン名]` の形です。ハンドラーを宣言したプラグインがなければ何も表示しません。

```bash
rdetoolkit formats list --json
```

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `--json` | 無効 | JSON の配列で出します |

## package

RDE に提出する zip をソースディレクトリから作ります。あわせて、Dockerfile と requirements.txt の有無、外部への通信、コード上のセキュリティの注意点を調べたレポートを作ります。v1 の `artifact` の後継です。

```bash
rdetoolkit package -s container
rdetoolkit package -s container -o rde_submission.zip -e '^tests' -e '(^|[\\/])\.'
```

| オプション | 既定値 | 説明 |
| --- | --- | --- |
| `-s`, `--source-dir DIRECTORY` | 必須 | まとめるディレクトリ。ふつうは `container/` です |
| `-o`, `--output PATH` | ソースディレクトリの隣の `<YYYYMMDD>_<id>_rde_artifact.zip` | 出力する zip。名前は `.zip` で終わる必要があり、既存のファイルは置き換えます |
| `-e`, `--exclude TEXT` | `.` で始まる名前、`venv`、`site-packages` | 除外するパスの正規表現。ソースディレクトリからの相対パスのどこかに当たると除外します。複数回指定でき、1 つでも指定すると既定の除外は使いません |

zip の隣に、同じ名前で拡張子が `.md` のレポートを書きます。

:::warning[`-e` を指定すると既定の除外は使われません]
`-e` を 1 つでも指定すると、既定の除外(`.` で始まる名前、`venv`、`site-packages`)は使われず、指定した値だけで除外します。たとえば `-e '^tests'` だけを指定すると、`.env` や `.git` も zip に入ります。隠しファイルも除外したいときは `-e '(^|[\\/])\.'` も指定してください。できた zip の中身は `unzip -l` などで確かめてください。
:::

ソースディレクトリの外を指すリンクは、警告を出して zip に入れません。出力先がソースディレクトリの中でも、作った zip とレポートは zip に入りません。

終了コード: 0 成功、1 出力名が `.zip` でない、または zip かレポートの作成に失敗した、2 コマンドラインの誤り。

## repro

終わった実行の入力と実際に使った設定を zip に書き出し、別の場所に取り込んで再実行できるようにします。手順は [実行結果を確認・再現する](/rdetoolkit/usage/run-reports) を参照してください。

```bash
rdetoolkit repro export data/logs/run_report_<id>.json -o repro.zip
rdetoolkit repro inspect repro.zip
rdetoolkit repro import repro.zip ./replay
```

アーカイブには 2 種類あります。

- 完全なアーカイブ(既定): 入力ファイル、invoice、RunReport、設定をすべて含みます。未公開の研究データや認証情報が入っている場合があるので、中身を確認するまでは手元に置いてください。外部のエージェントや issue に確認なしで添付しないでください。
- メタデータだけのアーカイブ(`--manifest-only`): ファイルのサイズと SHA-256、`report diagnose` の結果だけを含みます。ファイル名と中身は含まず、`repro import` では取り込めません。同じファイルを持つ人にはダイジェストから特定されるので、匿名化にはなりません。

終了コード: 0 成功、2 コマンドラインの誤り、3 レポートやアーカイブを読めない、入力がないか安全でない、チェックサムが合わない、設定が `config_digest` を再現しない、など(各節を参照)。

### repro export

RunReport、実行の入力ディレクトリ、実際に使った `rdeconfig.yaml` を 1 つの zip にまとめます。

```bash
rdetoolkit repro export data/logs/run_report_<id>.json -o r.zip --config overrides.yaml
rdetoolkit repro export run_report_<id>.json -o m.zip --manifest-only
```

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `RUN_REPORT` | 必須 | `data/logs/run_report_<run_id>.json`。隣の `data/inputdata`、`data/invoice`、`data/tasksupport` が残っていて、シンボリックリンクや特殊なファイルを含まない必要があります |
| `-o`, `--output PATH` | 必須 | 出力する zip。親ディレクトリは作ります。既存のファイルは置き換えません |
| `--config PATH` | なし | 実行で使った上書き用の YAML(`run --config` と同じもの)。上書きして実行した場合は必須です。設定は、レポートの `config_digest` を再現できるときだけアーカイブされます |
| `--manifest-only` | 無効 | メタデータだけを書きます(`archive_kind` が `"manifest-only"`)。`--config` は不要です |

完全な zip には `data/{inputdata,invoice,tasksupport}`、`data/logs/<レポート>`、`rdeconfig.yaml`、`repro_manifest.json`(`schema_version` `"3"`。全メンバーのサイズと SHA-256 を列挙)が入ります。どちらの種類にも書き出したときの環境(provenance: rdetoolkit、Python、platform のバージョン、git のコミットと変更の有無、対応するロックファイルのダイジェスト)を記録します。ソースコードはアーカイブしません。完全な zip を書く前には、中身(ディレクトリごとのファイル数とバイト数)と機密性の警告を標準エラー出力に出します。

`config_digest` は YAML ファイルではなく実際に使われた設定をキー順に並べた JSON の SHA-256 です。

終了コード 3 になるのは、レポートを読めない、入力ディレクトリがない、入力にリンクや特殊なファイルがある、出力が既にある、入力がアーカイブの上限を超える、設定がダイジェストを再現しない場合です。

### repro import

完全なアーカイブを、新しいディレクトリか空のディレクトリに展開し、`rdetoolkit run` を実行できる状態にします。

```bash
rdetoolkit repro import downloads/repro.zip ../replays/run_0001
```

| 引数 | 説明 |
| --- | --- |
| `ARCHIVE` | `repro export` が書いた完全な zip(必須)。`--manifest-only` の zip は拒否します |
| `TARGET_DIR` | 展開先。存在しないか空のディレクトリで、シンボリックリンクでないもの(必須) |

展開する前に全メンバーを検査し、`repro export` の構成以外のもの、絶対パスや `..` を含むパス、バックスラッシュ、制御文字、リンクや特殊なファイル、大文字小文字の違いだけの重複した名前、サイズの上限を超えるアーカイブを拒否します。展開は展開先の隣の一時ディレクトリで行い、全メンバーが manifest の SHA-256 と一致し、格納された設定を読み直した `config_digest` が manifest とレポートの値に一致したときだけ、展開先の名前に変えます。失敗したときは展開先を元のままにします。

ダイジェストが一致しても、内容に矛盾がないことがわかるだけで、誰が作ったかはわかりません。flow を実行する前に、取り込んだデータと設定を確認してください。`schema_version` `"1"` の古いアーカイブも取り込めますが、provenance とファイルごとのチェックサムがない旨を表示します。

終了コード 3 になるのは、展開先が空でない、zip を読めない、manifest と違うメンバーがある、受け付けられないメンバー・manifest・設定のダイジェストがある場合です。

### repro inspect

アーカイブが再現のために何を記録していて、何を記録していないかを、展開せずに表示します。

```bash
rdetoolkit repro inspect repro.zip --format json
```

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `ARCHIVE` | 必須 | `repro export` が書いた zip。完全なものでもメタデータだけのものでもよく、manifest のバージョンも問いません |
| `--format TEXT` | `text` | `text` か `json`。`json` は [診断の共通形式](/rdetoolkit/reference/diagnostics) で出します |

`repro import` と同じメンバーの検査をしたうえで、完全なアーカイブの全メンバーを読み(ディスクには書きません)、`repro_manifest.json` の SHA-256 と照合します。表示は、照合した入力、記録された provenance、不明または記録できなかった項目の 3 つに分かれます。provenance は `repro export` を実行した環境のもので、flow を実行した環境とは違う場合があります。ダイジェストが一致しても、再実行で同じ結果になる証明にはなりません。

終了コード 3 になるのは、zip を読めないか安全でない、manifest に対応していない、manifest と違うメンバーがある、`--format` が未知の場合です。provenance が記録されていないだけなら 0 です。

### repro to-pytest

完全なアーカイブの実行を、編集できる pytest の回帰テスト(`rde_case` を使うテスト)として書き出します。直した失敗を、以後もテストで確かめ続けるためのものです。

```bash
rdetoolkit repro to-pytest repro.zip --ref modules.processing:main -o tests/test_regression.py --project ./replay
rdetoolkit repro to-pytest repro.zip --ref pkg.flows:main -o tests/test_case.py --stage-inputs tests/cases/case1
```

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `ARCHIVE` | 必須 | `repro export` が書いた完全な zip。`--manifest-only` の zip は拒否します |
| `--ref REF` | 必須 | テストで実行する flow `pkg.mod:callable`。作業ディレクトリから import します(最上位のコードは実行されます)が、flow は呼びません |
| `-o`, `--output PATH` | 必須 | 書き出すテストファイル。名前は `.py` で終わる必要があります |
| `--project PATH` | なし | アーカイブと入力が一致する既存のプロジェクト(`repro import` で作ったものなど)。入力と実際の設定がアーカイブのダイジェストと一致する必要があり、`schema_version` `"3"` のアーカイブが必要です |
| `--stage-inputs PATH` | なし | アーカイブを、新しいか空のこのディレクトリに展開して使います。研究データの生ファイルがここにコピーされるので、テストと一緒に置いてよいデータのときだけ使います |
| `--expect-status TEXT` | `success` | 期待する実行結果。`success`、`partial`、`failed` のいずれか |
| `--force` | 無効 | 既存の出力ファイルを置き換えます |

`--project` と `--stage-inputs` は、どちらか一方だけを指定します。生成したテストは直したあとの振る舞いである `success` を期待します。アーカイブの失敗を期待値にはしません。結果を確かめたうえで別の結果を期待するときだけ、`--expect-status` を指定します。生成したファイルはコミットする前に読んで確認してください。

終了コード: 0 成功、2 コマンドラインの誤り(`--project` と `--stage-inputs` を両方とも指定しない、または両方指定した場合を含む)、3 アーカイブが読めない・安全でない・メタデータだけ・変更されている、`--ref` が不正か import できない、プロジェクトがアーカイブと違う、`--stage-inputs` のディレクトリが空でない、出力が既にあるかファイルでない。

## migrate

v2 への移行で変更が必要な v1 のコードと CLI の呼び出しを見つけ、v1 のコールバックを v2 の flow に変換します。手順は [migrate check / apply で書き換える](/rdetoolkit/migration/migrate-command) を参照してください。

```bash
rdetoolkit migrate check container
rdetoolkit migrate apply container --no-dry-run -o container_v2
```

終了コード: 0 成功、2 `migrate apply` の入力パスがない(引数の解析で検出)、3 入力パスか出力パスが不正。

### migrate check

v2 への移行が必要な行を、1 行に 1 件ずつ `パス:行: 指摘` の形で表示します。ファイルは変更しません。移行するものがなければ何も表示しません。

```bash
rdetoolkit migrate check container/main.py
```

| 引数 | 既定値 | 説明 |
| --- | --- | --- |
| `PATH` | `.` | 1 つのファイル、またはその下を再帰的に調べるディレクトリ |

Python のファイルでは、`custom_dataset_function=` を使った入口の呼び出し、`RdeOutputResourcePath` の参照、v1 のハンドラーの形のクラス、v2.0 で名前が変わった CLI コマンドを検出します。シェル、CI、コンテナ関連のファイル(`*.sh`、`*.yml`、`*.yaml`、`*.toml`、`*.cfg`、`Makefile`、`Dockerfile`)では、名前が変わった CLI コマンドだけを検出します。v1 の `templates/tasksupport/` の構成が残っているディレクトリは 1 回だけ報告します。

終了コード 3 はパスが存在しない場合です。

### migrate apply

v1 の `custom_dataset_function` のコールバックを v2 の flow に変換し、別のディレクトリに書きます。入力ファイルは変更しません。

```bash
rdetoolkit migrate apply container/main.py
```

| 引数・オプション | 既定値 | 説明 |
| --- | --- | --- |
| `PATH` | `.` | 変換する Python ファイル、または `*.py` を変換するディレクトリ |
| `-o`, `--output PATH` | 入力の隣の `<PATH>_migrated` | 変換結果を書くディレクトリ。入力の外にある必要があります |
| `--dry-run` / `--no-dry-run` | `--dry-run` | 既定では変換結果を表示するだけです。`--no-dry-run` で書き出します |

安全に変換できない箇所には `# TODO(rdetoolkit-migrate)` のコメントが入ります。v1 の `templates/tasksupport/` の構成を持つディレクトリでは、出力側で `templates/` を `template/` に改名します。

終了コード 3 になるのは、変換するものがない、`templates/` と `template/` が両方ある、出力ディレクトリが既にあるか入力の内側にある場合です。

## version

インストールされている rdetoolkit のバージョンを表示します。

```bash
rdetoolkit version
python -m rdetoolkit version
```

終了コード: 0 成功。

## 非推奨の別名(v2.1 で削除)

v1 のコマンド名は、v2.0.x では非推奨の別名として残っています。実行すると、警告と `Remediation:` の行を標準エラー出力に出してから、新しいコマンドと同じ処理をします。v2.1 で削除されるので、新しい名前に書き換えてください。v2 のリリース候補版にだけあった名前(`run --flow` など)は別名なしで削除されています。すべての対応は [CLI コマンド名の変更](/rdetoolkit/migration/cli-renames) にあり、`rdetoolkit migrate check` がスクリプトや CI に残った旧名を報告します。

| 非推奨の別名 | 新しいコマンド | 引数とオプションの違い |
| --- | --- | --- |
| `rdetoolkit gen-config [OUTPUT_DIR] [--template X] [--overwrite]` | [`rdetoolkit new config [-o DIR] [--preset X] [--force]`](#new-config) | 出力先は位置引数ではなく `-o`、`--template` は `--preset`、`--overwrite` は `--force` |
| `rdetoolkit gen-invoice` | [`rdetoolkit new invoice`](#new-invoice) | 同じ |
| `rdetoolkit make-excelinvoice` | [`rdetoolkit new excelinvoice`](#new-excelinvoice) | 同じ |
| `rdetoolkit csv2graph` | [`rdetoolkit plot`](#plot) | 同じ |
| `rdetoolkit artifact --output-archive` | [`rdetoolkit package -o`](#package) | `--output-archive` は `-o` / `--output` |

各別名の引数とオプションは次のとおりです。意味と既定値は新しいコマンドの節を参照してください。

### gen-config

`new config` の別名です。引数とオプションは `OUTPUT_DIR`(既定はカレントディレクトリ)、`--template`(既定 `minimal`)、`--overwrite`、`--lang`(既定 `en`)です。

### gen-invoice

`new invoice` の別名です。引数とオプションは `SCHEMA`、`-o`、`--output`、`--fill-defaults`、`--no-fill-defaults`、`--required-only`、`--format` で、`new invoice` と同じです。

### make-excelinvoice

`new excelinvoice` の別名です。引数とオプションは `SCHEMA`、`-o`、`--output`、`-m`、`--mode` で、`new excelinvoice` と同じです。

### csv2graph

`plot` の別名です。引数とオプションは `plot` と同じで、`CSV_PATH`、`-o`、`--output-dir`、`--main-image-dir`、`--html-output-dir`、`--csv-format`、`--logy`、`--logx`、`--html`、`--mode`、`--x-col`、`--y-cols`、`--direction-cols`、`--direction-filter`、`--direction-colors`、`--title`、`--legend-info`、`--legend-loc`、`--xlim`、`--ylim`、`--grid`、`--invert-x`、`--invert-y`、`--no-individual`、`--individual`、`--max-legend-items`、`--legend-policy`、`--legend-outside-threshold`、`--legend-bottom-threshold`、`--legend-ncol`、`--x-tick-format`、`--y-tick-format`、`--xmin`、`--xmax`、`--ymin`、`--ymax`、`--detect` です。

### artifact

`package` の別名です。オプションは `-s`、`--source-dir`、`-o`、`--output-archive`、`-e`、`--exclude` です。`--output-archive` だけが `package` の `--output` と名前が違います。
