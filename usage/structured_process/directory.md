---
title: サポートするディレクトリ構造
slug: usage/structured_process/directory
sidebar:
  label: 対応ディレクトリ
---

このページでは、構造化処理が読み書きする `data/` 以下のディレクトリの役割と命名規則を説明します。ローカルで実行するために入力を用意するときや、出力がどこにできるかを確かめるときに読んでください。ディレクトリの構成は v1 と同じです。v2 では `data/logs/` に実行記録のファイルが加わります。

## 入力ディレクトリ

構造化処理の実行に必要な入力ディレクトリです。ローカルで実行するときは、事前に作っておきます。

| ディレクトリ名 | 種別 | 用途 |
|---|---|---|
| `inputdata` | 入力データ | 入力データファイルを置く |
| `invoice` | 送り状 | 送り状(`invoice.json`)を置く |
| `tasksupport` | 補助ファイル | テンプレート作成時に登録した `invoice.schema.json`、`metadata-def.json`、設定ファイルなどを置く |

### 実行前のディレクトリの例

ローカルで構造化処理を実行する場合、次のようにディレクトリを用意します。

```shell
.
├── modules
│   └── custom_modules.py
├── data
│   ├── inputdata
│   │   └── sample_data.ras
│   ├── invoice
│   │   └── invoice.json
│   └── tasksupport
│       ├── invoice.schema.json
│       └── metadata-def.json
├── main.py # 構造化処理の入口
└── requirements.txt
```

Runner は実行したディレクトリ(`main.py` を置いたディレクトリ)から、次の順に `data/` に当たるディレクトリを 1 回だけ決めます。

1. 実行したディレクトリの名前が `data` なら、そのディレクトリ
2. その下に `data/` があれば、その `data/`
3. `inputdata/`、`invoice/`、`tasksupport/` のどれかが直下にあれば、実行したディレクトリそのもの
4. どれでもなければ、その下の `data/`(なければ作る)

同じ `data/` に対して 2 つの実行を同時に始めると、後から始めた実行は何も書かずにエラー(3008 `RunRootBusy`)で終わります。先の実行がレポートを書き終えるまで、`data/` はその実行のものになります。

## 出力ディレクトリ

Runner はデータタイルごとに次のディレクトリを作ってから flow を呼びます。flow からは `OutputContext` の同名のフィールド(`structured` だけはフィールド名が `struct`)で参照します。

| ディレクトリ名 | `OutputContext` のフィールド | 用途 |
|---|---|---|
| `meta` | `out.meta` | 主要パラメータ情報ファイル(`metadata.json`)を置く |
| `main_image` | `out.main_image` | RDE のデータ詳細画面に表示する代表画像を置く |
| `other_image` | `out.other_image` | RDE のファイル一覧にだけ表示する画像を置く |
| `thumbnail` | `out.thumbnail` | RDE のデータ一覧に表示する画像を置く |
| `attachment` | `out.attachment` | 添付ファイルを置く |
| `nonshared_raw` | `out.nonshared_raw` | 共有しない生データを置く |
| `raw` | `out.raw` | 共有する生データを置く |
| `structured` | `out.struct` | 構造化処理で作ったファイルを置く |
| `invoice` | `out.invoice` | そのタイルの `invoice.json` を置く |
| `logs` | `out.logs` | 実行記録とログを置く。データセットには登録されません |
| `temp` | なし | 一時ファイルを置く。データセットには登録されません |
| `invoice_patch` | なし | 送り状の差分ファイル用。データセットには登録されません |

`temp/` と `invoice_patch/` は v1 と同じく作られますが、`OutputContext` には対応するフィールドがありません。flow の中で一時ファイルが必要なときは、Python 標準の `tempfile.TemporaryDirectory()` を使ってください。

:::warning
`attachment/` は作られますが、RDEToolKit がファイルを自動で置くことはありません。
:::

## 実行記録のファイル

v2 の Runner はどちらの入口(`run(flow=...)` と `run(custom_dataset_function=...)`)で実行しても、`data/logs/` に次のファイルを書きます。

| ファイル | いつ書くか | 内容 |
|---|---|---|
| `run_report_<run_id>.json` | 毎回 | 実行結果の RunReport。タイルごとの成否、ノードの呼び出し順と所要時間、エラー |
| `events_<run_id>.jsonl` | 毎回 | 実行中のイベントを 1 行 1 件で記録したログ。1 実行あたり 64 MiB が上限 |
| `iterations/iteration_<n>.json` | タイルを処理したとき | タイルごとの実行結果 |
| `diagnostics_<run_id>.json` | 失敗したときだけ | どの段階で、どの例外が、どのファイルの何行目で起きたか。変数の値は記録しない |
| `invoice_org.json` | SmartTable モードのとき | 実行を始めたときの送り状の写し。どのタイルからも元の送り状を読めるようにするため |

`iterations/` はタイルの繰り返しを始めるときに空にされます。`run_report_*`、`events_*`、`diagnostics_*` は実行をまたいで残ります。v1 の入口(`run(custom_dataset_function=...)`)では、これに加えて `rdesys_<タイムスタンプ>.log` も書かれます。`run(flow=...)` では `rdesys_*.log` は書かれません。

失敗した実行では、`data/job.failed` にエラーコードとメッセージが書かれます。`job.failed` は状態が `failed` のときだけ書かれ、後の実行が成功しても消えません。前回の `job.failed` が残っていないかは、ファイルの日時か最新の RunReport の状態で確かめてください。RunReport の読み方は[実行結果を確認・再現する](/rdetoolkit/usage/run-reports)を、書式の仕様は[RunReport / Events スキーマ](/rdetoolkit/reference/run-report)を参照してください。

### 実行後のディレクトリの例

`run(flow=...)` で invoice モードの処理を実行した後のディレクトリの例です(空のディレクトリは省略しています)。

```shell
.
├── modules
│   └── custom_modules.py
├── data
│   ├── inputdata
│   │   └── sample_data.ras
│   ├── invoice
│   │   └── invoice.json
│   ├── logs
│   │   ├── events_<run_id>.jsonl
│   │   ├── iterations
│   │   │   └── iteration_0.json
│   │   └── run_report_<run_id>.json
│   ├── main_image
│   │   └── image.png
│   ├── meta
│   │   └── metadata.json
│   ├── raw
│   │   └── sample_data.ras
│   ├── structured
│   │   └── sample.csv
│   ├── tasksupport
│   │   ├── invoice.schema.json
│   │   └── metadata-def.json
│   └── thumbnail
│       └── image.png
├── main.py
└── requirements.txt
```

## divided ディレクトリ

### 概要

ExcelInvoice、SmartTable、マルチデータタイル、RDEFormat のように、1 回の登録で複数のデータタイルを作るモードでは、2 つ目以降のタイルの出力を `data/divided/` の下に置きます。Runner がタイルごとにディレクトリを作るので、flow でディレクトリを作る必要はありません。flow に渡される `OutputContext` はそのタイルのディレクトリを指しています。

### 命名規則

- 1 つ目のタイル(タイル番号 0)は `data/` の直下に出力します。
- 2 つ目以降のタイルは `data/divided/NNNN/` の下に出力します。`NNNN` はタイル番号を 4 桁でゼロ埋めした数字です(例: `0001/`、`0029/`)。
- `data/divided/NNNN/` の下には出力ディレクトリと同じ 12 個のディレクトリを作ります。`invoice/` もその 1 つで、そのタイルの `invoice.json` が入ります。
- 入力用の `inputdata/` と `tasksupport/` は、`divided/` の下には作りません。

### 構造の例

```text
data/
├── divided/
│   ├── 0001/
│   │   ├── attachment/
│   │   ├── invoice/
│   │   ├── invoice_patch/
│   │   ├── logs/
│   │   ├── main_image/
│   │   ├── meta/
│   │   ├── nonshared_raw/
│   │   ├── other_image/
│   │   ├── raw/
│   │   ├── structured/
│   │   ├── temp/
│   │   └── thumbnail/
│   └── 0002/
│       └── ...
├── inputdata/
├── invoice/
├── tasksupport/
├── structured/
├── meta/
├── main_image/
├── other_image/
├── thumbnail/
├── nonshared_raw/
├── raw/
└── ...
```

flow から現在のタイル番号を知りたいときは、`IterationInfo` を引数で受け取ります。

```python
from rdetoolkit import flow
from rdetoolkit.types import IterationInfo, OutputContext


@flow
def pipeline(out: OutputContext, iteration: IterationInfo) -> None:
    print(iteration.index, iteration.total, out.struct)
```

## DirectoryOps でディレクトリを作る

flow の外で、たとえばテストデータの準備のために RDE 形式のディレクトリを作りたいときは、`rdetoolkit.core.DirectoryOps` を使えます。

```python title="DirectoryOps の使い方"
from rdetoolkit.core import DirectoryOps

# 1. data ディレクトリを基準にする
dir_ops = DirectoryOps("data")

# 2. structured ディレクトリを作る
p = dir_ops.structured.path
print(p)  # data/structured

# 3. タイル番号付きのディレクトリを作る
p = dir_ops.structured(2).path
print(p)  # data/divided/0002/structured

# 4. data 以下のディレクトリを一度に作り、パスを得る
p = dir_ops.all()
print(p)  # ['data/invoice', 'data/invoice_patch', 'data/attachment', ...]

# 5. タイル番号付きのディレクトリを一度に作り、パスを得る
p = dir_ops.all(1)
print(p)  # ['data/invoice', ..., 'data/divided/0001/structured', ...]

# 6. ディレクトリ内のファイル一覧を得る
p = dir_ops.structured.list()
print(p)  # ['data/structured/structured_item_1.csv', ...]

# 7. タイル番号付きのディレクトリ内のファイル一覧を得る
p = dir_ops.structured(2).list()
print(p)  # ['data/divided/0002/structured/structured_item_1.csv', ...]
```

## 次のステップ

- [ディレクトリパスのアクセス](/rdetoolkit/usage/structured_process/rdepath): flow から入力と出力のパスを得る
- [データ登録モード](/rdetoolkit/usage/mode/mode): `divided/` を使うモードを知る
- [構造化処理とは](/rdetoolkit/user-guide/structured-processing): ディレクトリが使われる処理の流れを知る
