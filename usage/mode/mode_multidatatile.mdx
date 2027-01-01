---
title: MultiDataTileモードとは
slug: usage/mode/mode_multidatatile
sidebar:
  label: MultiDataTileモード
---

## 目的

MultiDataTile モードは、送り状 (Web 上の登録画面) 1 つで複数のファイルを一括登録するモードです。Invoice モードの拡張にあたり、Excel ファイルを使わずに登録できます。Runner は `inputdata` の 1 ファイルを 1 タイルとして扱い、ファイルごとに `@flow` 関数を呼び出します。

複数のデータを登録するモードには ExcelInvoice モードもありますが、MultiDataTile モードではすべてのタイルが同じ送り状の内容 (同じ試料情報など) で登録されます。

![multidatatile_mode](/rdetoolkit/blume-assets/content/img/multidatatile_mode.svg)

## 特徴

- 設定 1 つで、送り状から複数のデータを一括登録できます。
- 実験条件や試料情報が同じデータの登録に向きます。

## 使用場面

- 実験条件や試料情報が同じデータを一括で登録したい場合

## 設定方法

`system.extended_mode` で MultiDataTile モードを指定します。値は大文字と小文字を区別します。書ける綴りは設定ファイルの形式で異なります。

v1 形式の設定（`data/tasksupport/rdeconfig.yaml`）では `MultiDataTile` と書きます。v1 形式では小文字の `multidatatile` は書けず、設定エラーになります。

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: "MultiDataTile"
```

v2 形式の設定（プロジェクト直下の `rdeconfig.yaml`）では正式名の `multidatatile` と書きます。旧名の `MultiDataTile` も使えます。

```yaml title="rdeconfig.yaml (プロジェクト直下)"
system:
  extended_mode: multidatatile
```

flow の入口では、MultiDataTile を指定したまま `inputdata` に `smarttable_*` や `*_excel_invoice.xlsx` を置くと、エラー 1005（`ModeInputConflict`）で止まります。v1 のコールバック入口ではそのファイルのモードが優先され、警告 W1001 が出ます。設定ファイルの探索順と 2 つの形式の違いは[設定ファイル](/rdetoolkit/user-guide/config)を、モードの決まり方は[データ登録モードの概要](/rdetoolkit/usage/mode/mode#モードの決まり方)を参照してください。

## flow の書き方

各タイルの `paths.rawfiles` には、そのタイルのファイルが 1 つ入ります。`inputdata` が空のときは、`rawfiles` が空のタイルが 1 つ作られます。次の例では、そのタイルでは何も出力せずに終わります。

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.types import InputPaths, IterationInfo, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, info: IterationInfo) -> None:
    if not paths.rawfiles:
        return
    src = paths.rawfiles[0]
    print(f"{src.name}: {info.index + 1} / {info.total}")
    out.write_bytes("struct", f"{src.stem}.txt", src.read_bytes())


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    for iteration in report.iterations:
        print(iteration["index"], iteration["status"])
    raise SystemExit(report.exit_code)
```

## ディレクトリ構造

`inputdata` に登録したいファイルを置きます。

```bash
data/
├── inputdata/
│   ├── file1.rasx
│   └── file2.rasx
├── invoice/
└── tasksupport/
    └── rdeconfig.yaml
```

実行後は次のようになります。ファイル名順で 1 つ目のファイルのタイルは `data/` 直下に、2 つ目以降は `divided/0001/` … に書き出されます。

```bash
data/
├── inputdata/
│   ├── file1.rasx
│   └── file2.rasx
├── invoice/
│   └── invoice.json
├── structured/          # file1.rasx のタイル
├── meta/
├── nonshared_raw/
│   └── file1.rasx
├── divided/
│   └── 0001/            # file2.rasx のタイル
│       ├── invoice/
│       │   └── invoice.json
│       ├── structured/
│       ├── meta/
│       └── nonshared_raw/
│           └── file2.rasx
├── logs/
├── tasksupport/
└── temp/
```

## タイルの順序

既定では入力ファイルをパスの文字列順に並べてタイルに割り当てます。`inputdata` が空の場合は、入力ファイルのないタイルが 1 つ作られます。v1 の MultiDataTile と同じ順序です。数字は文字として比べるので、`10.txt` は `2.txt` より前になります。

v1 の構造化処理が `for f in inputdata.glob("*")` のように自分で `inputdata` を列挙してタイルを作っていた場合、その処理のタイルはディレクトリの列挙順でした。v2 に書き直すときに同じ順序が必要なら、`multidata_tile.order: filesystem` を設定します。

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: "MultiDataTile"
multidata_tile:
  order: filesystem   # 既定は name
```

- `name`(既定): パスの文字列順に割り当てます。
- `filesystem`: `inputdata` を `Path.glob("*")` で列挙した順のまま割り当てます。列挙順はファイルシステムに依存し、マシンが変わっても同じになるとは限りません。

`multidata_tile.order` は v1 形式と v2 形式のどちらの設定にも書け、v1 の入口と flow の入口のどちらでも使われます。

## 一部のファイルの処理が失敗したとき

MultiDataTile モードは複数のタイルを順に処理するため、途中のタイルで `@flow` 関数が失敗したときの扱いを決めておく必要があります。flow の入口では `execution.on_iteration_error` で指定します。

- `continue`: 失敗したタイルを記録して、残りのタイルの処理を続けます。
- `fail_fast`: 最初に失敗したタイルで実行を止めます。

### 設定ファイルの形式ごとの既定値

flow の入口 (`run(flow=...)`) での `on_iteration_error` の既定値は `continue` です。ただし、v1 形式の設定ファイル `data/tasksupport/rdeconfig.yaml` (`rdeconfig.yml`、`pyproject.toml` も同じ) を読み込んだ場合は、`fail_fast` から始まります。v1 形式の設定を v2 の設定に変換するとき、v1 と同じ即時停止を初期値にするためです。

| 読み込んだ設定 | flow の入口での既定 |
| --- | --- |
| 設定ファイルなし (`run(flow=..., config=...)` でモードを指定) | `continue` |
| プロジェクト直下の `rdeconfig.yaml` (v2 形式) | `continue` |
| `data/tasksupport/rdeconfig.yaml` (v1 形式)、`ignore_errors` の指定なし | `fail_fast` |
| `data/tasksupport/rdeconfig.yaml` (v1 形式)、`multidata_tile.ignore_errors: true` | `continue` |

実際の RDE 構造化処理は `data/tasksupport/rdeconfig.yaml` を持つことが多いため、多くの場合は `fail_fast` が実効値になります。どちらで動くかを確実にしたい場合は、値を明示してください。

v1 形式の設定では `multidata_tile.ignore_errors` で指定します。

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: "MultiDataTile"
multidata_tile:
  ignore_errors: true   # continue。false なら fail_fast
```

v2 形式の設定では `execution.on_iteration_error` で指定します。v2 形式の設定に `multidata_tile.ignore_errors` を書くと、未知のキーとして設定エラー (1002) になります。v2 形式の `multidata_tile` に書けるのは `order` だけです。

```yaml title="rdeconfig.yaml (プロジェクト直下)"
system:
  extended_mode: multidatatile
execution:
  on_iteration_error: fail_fast   # または continue
```

`execution` セクションは v2 形式でしか使えません。v1 形式の `data/tasksupport/rdeconfig.yaml` に `execution:` を書くと、テンプレート独自の設定とみなされて警告なしに `custom.execution` に入り、`on_iteration_error` には反映されません。`data/tasksupport/rdeconfig.yaml` を残したまま flow の入口だけで `continue` にしたい場合は、`run` の `config` にマッピングを渡します。マッピングは見つかった設定ファイルの上に重ねてマージされます。

```python title="main.py"
report = workflows.run(
    flow=pipeline,
    config={"execution": {"on_iteration_error": "continue"}},
)
```

### 実行結果の違い

3 つのファイルのうち 2 つ目だけが失敗した場合、flow の入口の結果は次のようになります。

| | `continue` | `fail_fast` |
| --- | --- | --- |
| 処理されるタイル | 1, 2, 3 | 1, 2 (3 つ目は処理しない) |
| `RunReport.status` | `partial` | `failed` |
| `python -m rdetoolkit run` の終了コード | 2 | 1 |
| `data/job.failed` | 書き出さない | 書き出す |

どちらの場合も、標準エラー出力に `1 iteration(s) failed` のように失敗したタイルの数が表示され、`RunReport.warnings` にも同じ件数が記録されます。すべてのタイルが失敗した場合は、`continue` でも `status` は `failed` になり、`job.failed` が書き出されます。

`run(flow=...)` は失敗しても一部失敗しても例外を出さずに RunReport を返します。`report.iterations` の各要素は辞書なので、`iteration["status"]` のように読みます。プロセスの終了コードに結果を反映させるには、上の例のように `report.exit_code`(成功で 0、失敗で 1、一部失敗で 2)を `SystemExit` に渡します。

:::note[exit_on_failure と RunReport.exit_code]
`run(flow=..., exit_on_failure=True)` を使うと、失敗で 1、一部失敗で 2 を終了コードにしてプロセスが終わります。`RunReport.exit_code` も同じ値を返します。
:::

## v1 の入口で変わらないこと

v1 形式のコールバック (`run(custom_dataset_function=...)`) では、v1 の規則がそのまま適用されます。

- 既定は即時停止です。`multidata_tile.ignore_errors: true` のときだけ、失敗したタイルを飛ばして続けます。
- `ignore_errors: true` で全タイルが失敗した場合も、v1 と同じく各タイルの status 一覧 (JSON) を返し、`job.failed` は書き出さず、終了コードは 0 です。flow の入口ではこの場合 `failed` になります。

ファイルの認識方法、タイルの分け方、出力ディレクトリはどちらの入口でも同じです。

## よくあるエラーや質問

### 1 つのタイルに複数のファイルを登録したい

MultiDataTile モードでは、1 つのタイルに 1 つのファイルが対応します。1 つのタイルに複数のファイルを登録したい場合は、SmartTableInvoice モードの `inputdataN` 列を使うか、タイルごとに登録したいファイルを zip にまとめ、flow の中で展開してください。

## 次のステップ

- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)で失敗時の扱いを確認する
- [設定ファイル](/rdetoolkit/user-guide/config)
- [RDEFormat モード](/rdetoolkit/usage/mode/mode_rdeformat)
