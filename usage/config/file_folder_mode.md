---
title: ファイルモードとフォルダモードとは
slug: usage/config/file_folder_mode
sidebar:
  label: ファイル/フォルダモード
---

## 目的

ExcelInvoice モードには、Excel の 1 行に 1 ファイルを対応させるファイルモードと、1 行に 1 フォルダを対応させるフォルダモードがあります。このページでは、2 つのモードの違い、どちらで動くかの決まり方、zip の作り方を説明します。

## 2 つのモードの比較

| 項目 | ファイルモード | フォルダモード |
| --- | --- | --- |
| 1 行に対応するもの | zip 内の 1 ファイル | zip 内の 1 フォルダ |
| Excel の A 列に書くもの | ファイル名 (拡張子を含む) | フォルダ名 |
| A 列の 3 行目の見出し | `name` | `data_folder` |
| 各タイルの `rawfiles` | そのファイル 1 つ | そのフォルダ内のファイルすべて |
| 向いているデータ | 1 件が 1 ファイルで完結するデータ | データファイル、設定ファイル、画像などの組 |

## モードの決まり方

どちらのモードで動くかは、zip の中身ではなく ExcelInvoice ファイルの A 列の見出しで決まります。A 列の 2 行目が `data_file_names`、3 行目が `name` ならファイルモード、それ以外 (3 行目が `data_folder`) ならフォルダモードです。

この見出しは雛形を作るときの `rdetoolkit new excelinvoice` の `-m` で決まります。

```shell
# ファイルモードの雛形 (既定)
python3 -m rdetoolkit new excelinvoice template/tasksupport/invoice.schema.json -m file

# フォルダモードの雛形
python3 -m rdetoolkit new excelinvoice template/tasksupport/invoice.schema.json -o folder_excel_invoice.xlsx -m folder
```

```mermaid
flowchart TD
    A[ExcelInvoice の A 列の見出しを確認] --> B{2 行目 data_file_names、3 行目 name}
    B -->|はい| C[ファイルモード: 1 行 = 1 ファイル]
    B -->|いいえ| D[フォルダモード: 1 行 = 1 フォルダ]
```

## ファイルモード

### Excel の書き方

A 列の 3 行目は `name` です。5 行目以降の A 列に、zip に入れたファイルの名前を拡張子まで書きます。

![filemode_excelinvoice](/rdetoolkit/blume-assets/content/img/filemode_excelinvoice.png)

### zip の構成例

```text
experiment_data.zip
├── sample001.csv
├── sample002.csv
└── sample003.csv
```

ファイルはファイル名だけで照合し、zip 内のフォルダは見ません。A 列に書いた名前のファイルが zip にない場合や、同じ名前のファイルが zip 内に 2 つ以上ある場合は失敗します。flow の入口ではどの行も登録する前にエラー 4006（`Workbook row 2 requires one unique archive filename` など）、v1 のコールバック入口では `ERROR: raw file not found: <ファイル名>` になります。

### 処理結果

Excel に `sample001.csv`、`sample002.csv`、`sample003.csv` の順に書いた場合、次のように登録されます。

```text
data/
├── nonshared_raw/
│   └── sample001.csv      # 1 行目
├── structured/
└── divided/
    ├── 0001/              # 2 行目
    │   ├── nonshared_raw/
    │   │   └── sample002.csv
    │   └── structured/
    └── 0002/              # 3 行目
        ├── nonshared_raw/
        │   └── sample003.csv
        └── structured/
```

入力ファイルのコピー先 (`raw/` か `nonshared_raw/` か) は `system.save_raw` と `system.save_nonshared_raw` の設定で決まります。上の例は既定の設定の場合です。

## フォルダモード

### Excel の書き方

A 列の 3 行目は `data_folder` です。5 行目以降の A 列に、zip 内のフォルダ名を書きます。

![foldermode_excelinvoice](/rdetoolkit/blume-assets/content/img/foldermode_excelinvoice.png)

### zip の構成例

```text
experiment_data.zip
├── experiment_001/
│   ├── data.csv
│   ├── config.json
│   └── image.png
├── experiment_002/
│   ├── data.csv
│   ├── config.json
│   └── image.png
└── experiment_003/
    ├── data.csv
    ├── config.json
    └── image.png
```

ファイルを含むフォルダが 1 つのタイルになります。フォルダと行の対応は位置で決まり、A 列のフォルダ名はフォルダを並べ替えるためにだけ使います。上の例のようにフォルダを zip の直下に並べ、A 列にそれぞれのフォルダ名を書けば、各行に名前が一致したフォルダが割り当たります。入れ子のフォルダや、A 列の名前が一致しない場合の規則は、[ExcelInvoice モードの「行と zip 内のファイルの対応」](/rdetoolkit/usage/mode/mode_excelinvoice#行と-zip-内のファイルの対応)を参照してください。

フォルダの数が Excel の行数と合わないとエラーになります（flow の入口では 4006、v1 のコールバック入口では `Error! The input file and the description in the ExcelInvoice are not consistent.`）。ただし zip にファイルを含むフォルダが 1 つしかない場合は、そのフォルダのファイルがすべての行に入ります。

大文字と小文字だけが違うフォルダ名やファイル名（`folder1` と `Folder1` など）が zip にあると、flow の入口ではエラー 1007（`AmbiguousModeInput`）で登録の前に止まります。Windows で展開できない zip を防ぐためです。

### 処理結果

```text
data/
├── nonshared_raw/            # experiment_001 (1 行目)
│   ├── config.json
│   ├── data.csv
│   └── image.png
├── structured/
└── divided/
    ├── 0001/                 # experiment_002 (2 行目)
    │   ├── nonshared_raw/
    │   │   ├── config.json
    │   │   ├── data.csv
    │   │   └── image.png
    │   └── structured/
    └── ...
```

## flow での扱い

どちらのモードでも `@flow` 関数の書き方は変わりません。Runner がタイルごとに `@flow` 関数を呼び、そのタイルのファイルを `paths.rawfiles` に入れて渡します。v1 の構造化処理のように `data/divided` を自分で走査する必要はありません。

ファイルモードでは `rawfiles` の要素は 1 つです。フォルダモードでは、フォルダ内のファイルが名前順に入るため、拡張子などで目的のファイルを選びます。

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    csv_files = [src for src in paths.rawfiles if src.suffix == ".csv"]
    json_files = [src for src in paths.rawfiles if src.suffix == ".json"]
    df = read_csv_with_header(csv_files[0])
    if json_files:
        print(f"設定ファイル: {json_files[0].name}")
    save_csv(df, out, csv_files[0].name)


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

この例は、ファイルモードでは 1 つの CSV を、フォルダモードではフォルダ内の CSV と JSON を扱います。

v1 の入口 (`run(custom_dataset_function=...)`) でも、モードの決まり方とタイルへのファイルの割り当ては同じです。コールバックは `resource_paths.rawfiles` でタイルのファイルを受け取ります。

## トラブルシューティング

| 症状 | 確認すること |
| --- | --- |
| 期待したモードで動かない | ExcelInvoice の A 列 2 行目と 3 行目の見出し (`data_file_names` / `name` か、`data_folder` か) |
| 4006 の `requires one unique archive filename`、または `ERROR: raw file not found` | A 列のファイル名と zip 内のファイル名が拡張子まで一致しているか。同じ名前のファイルが zip に複数ないか |
| 4006 の `row count does not match archive groups`、または `Error! The input file and the description in the ExcelInvoice are not consistent.` | zip 内のフォルダの数と Excel のデータ行数 |
| 1007 の `Colliding archive directory names` などの名前の重複エラー | 大文字と小文字だけが違うフォルダ名やファイル名がないか |
| フォルダが思った行に割り当たらない | `rdetoolkit run REF --validate-only --explain` で各タイルの入力ファイルを確かめる |
| タイルの処理が失敗した | `data/job.failed` と `data/logs/run_report_<run_id>.json` |

zip 内の `.DS_Store`、`__MACOSX`、`Thumbs.db` などのシステムファイルは、展開後に取り除かれます。

## 次のステップ

- [ExcelInvoice モード](/rdetoolkit/usage/mode/mode_excelinvoice)で Excel ファイルの作り方を確認する
- [データ登録モードの概要](/rdetoolkit/usage/mode/mode)
- [対応ディレクトリ](/rdetoolkit/usage/structured_process/directory)で `divided` ディレクトリの仕様を確認する
