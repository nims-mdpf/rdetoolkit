---
title: Invoiceモードとは
slug: usage/mode/mode_invoice
sidebar:
  label: invoiceモード
---

## 目的

Invoice モードは、RDE の送り状 (Web 上の登録画面) からデータを 1 件ずつ登録する、最も基本的なモードです。Runner は実行全体を 1 つのタイルとして扱い、`@flow` 関数を 1 回だけ呼び出します。

![invoice_mode](/rdetoolkit/blume-assets/content/img/invoice_mode.svg)

### 特徴

- 1 つの実験結果を 1 つのデータとして登録します。
- 設定ファイルの変更は不要です。
- 初めて構造化処理を書く場合に向きます。

## 使用場面

- 単発の実験データを登録する場合

## 設定

Invoice モードは既定のモードです。`system.extended_mode` を書かなければ、`inputdata` に特殊なファイルがない限り Invoice モードになります。`inputdata` に `smarttable_*` のファイルや `*_excel_invoice.xlsx` があると、自動でそれぞれ SmartTable モード、ExcelInvoice モードが選ばれます。

v2 形式の設定に `system.extended_mode: invoice` と明示すると、自動の選択をせずに Invoice モードで登録する指定になります。このとき flow の入口では、`smarttable_*` や `*_excel_invoice.xlsx` が混ざっているとエラー 1005（`ModeInputConflict`）で止まります。規則の詳細は[データ登録モードの概要](/rdetoolkit/usage/mode/mode#モードの決まり方)を参照してください。

## flow の書き方

`inputdata` に置いたファイルはすべて同じタイルの `paths.rawfiles` に入ります。ファイルが 2 つあれば、`rawfiles` の要素も 2 つです。zip は展開せず、zip ファイルそのものが `rawfiles` に入ります。ファイルごとに別のデータとして登録したい場合は [MultiDataTile モード](/rdetoolkit/usage/mode/mode_multidatatile)を使ってください。

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    for src in paths.rawfiles:
        if src.suffix == ".csv":
            df = read_csv_with_header(src)
            save_csv(df, out, src.name)


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

`out.struct` などの出力先は `data/structured/` のように `data/` 直下のディレクトリを指します。Invoice モードでは `divided/` は作られません。

## ディレクトリ構造

構造化処理を実行する前のディレクトリ構造は次のとおりです。

```bash
data
├── inputdata
│   └── 20250101_myexp.csv
├── invoice
│   └── invoice.json
└── tasksupport
    ├── invoice.schema.json
    └── metadata-def.json
```

実行後のディレクトリは次のようになります。

> ファイルは出力例です。構造化処理の内容と `system.*` の設定によって変わります。

```bash
data
├── attachment
├── inputdata
│   └── 20250101_myexp.csv
├── invoice
│   └── invoice.json
├── invoice_patch
├── logs
│   ├── events_<run_id>.jsonl
│   ├── iterations
│   │   └── iteration_0.json
│   └── run_report_<run_id>.json
├── main_image
├── meta
├── nonshared_raw
│   └── 20250101_myexp.csv
├── other_image
├── raw
├── structured
│   └── 20250101_myexp.csv
├── tasksupport
│   ├── invoice.schema.json
│   └── metadata-def.json
├── temp
└── thumbnail
```

入力ファイルのコピー先は設定で変わります。既定では `system.save_nonshared_raw` が `true`、`system.save_raw` が `false` のため、`nonshared_raw/` にコピーされます。

`logs/` の 3 種類のファイルはどちらの入口でも実行ごとに書き出されます。`events_<run_id>.jsonl` はイベントログ、`run_report_<run_id>.json` は実行結果の RunReport、`iterations/` はタイルごとの結果です。v1 の入口 (`run(custom_dataset_function=...)`) で実行した場合は、これに加えて `rdesys_<タイムスタンプ>.log` も作られます。詳しくは[ログ出力](/rdetoolkit/usage/logging)を参照してください。

## v1 の入口で変わらないこと

v1 形式のコールバックでも、タイル数 (1)、出力ディレクトリは同じです。コールバックは `resource_paths.rawfiles` で入力ファイルを受け取ります。モードの判定だけは v1 の優先順位に従い、特殊なファイルがあれば設定の `extended_mode` より優先されます（`extended_mode` を明示していた場合は警告 W1001 が出ます）。

## 次のステップ

- [ExcelInvoice モード](/rdetoolkit/usage/mode/mode_excelinvoice)で複数件を一括登録する
- [ディレクトリパスのアクセス](/rdetoolkit/usage/structured_process/rdepath)で `InputPaths` と `OutputContext` の項目を確認する
- [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes)で保存用のノードを確認する
