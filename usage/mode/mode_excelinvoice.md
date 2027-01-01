---
title: ExcelInvoiceモードとは
slug: usage/mode/mode_excelinvoice
sidebar:
  label: ExcelInvoiceモード
---

ExcelInvoice モードは、Excel ファイルに書いた複数の送り状を使って、複数のデータを一括登録するモードです。試料情報や実験条件がデータごとに異なるデータを、まとめて登録したい人に向いています。Invoice モードの登録を Excel の行の数だけ束ねたものと考えてください。Runner は Excel の 1 行を 1 タイルとして扱い、行ごとに `@flow` 関数を呼び出します。

## 特徴

- 複数の送り状を 1 つの Excel ファイルに書いて、一括でデータを登録できます。
- 行ごとに試料情報や実験条件を変えられます。
- `invoice.schema.json` があれば、Excel の雛形をコマンドで作れます。

## 使用場面

- 同種の実験を大量に実施し、試料情報や条件がデータごとに異なる場合

## 設定方法

名前が `_excel_invoice` で終わる Excel ファイル（`*_excel_invoice.xlsx`）を `inputdata` に置くと、ExcelInvoice モードになります。設定ファイルの変更は不要です。

flow の入口では、`system.extended_mode` に別のモード（`invoice` など）を明示したまま ExcelInvoice の Excel を置くと、エラー 1005（`ModeInputConflict`）で止まります。`extended_mode` を書かないか、`excelinvoice` と書いてください。`excelinvoice` と書いたのに Excel がない場合はエラー 1008 です。v1 のコールバック入口では従来どおり Excel が設定より優先され、`extended_mode` を明示していた場合は警告 W1001 が出ます。規則の詳細は[データ登録モードの概要](/rdetoolkit/usage/mode/mode#モードの決まり方)を参照してください。

## Excel ファイルを作る

ExcelInvoice モードは `invoice.schema.json` があることを前提にしています。次のコマンドで ExcelInvoice の雛形ファイルを作れます。

```shell title="Unix/macOS"
python3 -m rdetoolkit new excelinvoice <invoice.schema.json のパス> -o <保存先> -m <file または folder>

# 例
python3 -m rdetoolkit new excelinvoice template/tasksupport/invoice.schema.json
```

```powershell title="Windows"
py -m rdetoolkit new excelinvoice <invoice.schema.json のパス> -o <保存先> -m <file または folder>

# 例
py -m rdetoolkit new excelinvoice template/tasksupport/invoice.schema.json
```

`-o` を省略すると、カレントディレクトリに `template_excel_invoice.xlsx` が作られます。`-o` に指定する名前は `_excel_invoice.xlsx` で終わる必要があり、そうでなければ終了コード 1 で止まります。同じ名前のファイルがあると上書きします。`-m` は `file`（既定）か `folder` で、1 行に 1 ファイルを対応させるか、1 行に 1 フォルダを対応させるかを決めます。違いは[ファイルモードとフォルダモード](/rdetoolkit/usage/config/file_folder_mode)を参照してください。

次のような Excel ファイルが作られます。データは 5 行目から書き、1 行が 1 タイルとして登録されます。各行に、そのタイルで登録したい送り状の内容を書いてください。

![excelinvoice_format](/rdetoolkit/blume-assets/content/img/excelinvoice_format.png)

送り状の必須項目を Excel の行で埋める場合、`data/invoice/invoice.json` の内容は flow を呼ぶ前には検証しません。行の値を反映した各タイルの送り状を、最後に `invoice.schema.json` で検証します。

:::warning
データ登録者の UUID（NIMS user UUID）や、既存の試料を参照する場合の試料 UUID が正しくないと、登録エラーになることがあります。
:::

### RDE 上でユーザー UUID を確認する方法

[https://rde.nims.go.jp/rde/datasets](https://rde.nims.go.jp/rde/datasets) にログインし、画面右上のユーザー名をクリックします。ユーザー情報が表示されたら、URL の `users/` より後ろの文字列が UUID です。

![UserUUID](/rdetoolkit/blume-assets/content/img/rde_user_uuid.png)

### RDE 上で試料 UUID を確認する方法

試料情報のページで UUID を確認できます。

![SampleUUID](/rdetoolkit/blume-assets/content/img/rde_sample_uuid.png)

## 入力ファイルの作成

Excel ファイルと一緒に、データファイルをまとめた zip ファイルを用意します。ファイルモードでは Excel の A 列に書いたファイル名と同じ名前のファイルを zip に入れます。

> ファイルは例です。

```bash
files.zip
├── sample1.data
├── sample2.data
└── sample3.data
```

`inputdata` に置けるのは、ExcelInvoice の Excel 1 つと zip 1 つだけです。zip を置かずに Excel ファイルだけで実行することもでき、その場合、各タイルの `rawfiles` は空になります。

## flow の書き方

各タイルの `paths.rawfiles` には、その行に対応するファイルだけが入ります。ファイルモードなら 1 行に 1 ファイル、フォルダモードなら 1 行にそのフォルダ内のファイルすべてです。`@flow` 関数は Invoice モードと同じ書き方で動きます。

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.types import InputPaths, IterationInfo, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, info: IterationInfo) -> None:
    # info.index は Excel のデータ行の順番 (0 始まり)
    for src in paths.rawfiles:
        out.write_bytes("struct", f"{src.stem}.txt", src.read_bytes())


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

Runner は行ごとの送り状を各タイルの `invoice/invoice.json` に書き出します。flow で送り状の値を読む必要はありません。

### ディレクトリ構造

`inputdata` に Excel ファイルと zip ファイルを置きます。

```bash
data/
├── inputdata/
│   ├── files.zip
│   └── experiment_excel_invoice.xlsx
├── invoice/
└── tasksupport/
```

実行後は次のようになります。Excel の 1 行目のデータは `data/` 直下に、2 行目以降は `divided/0001/`、`divided/0002/` … に書き出されます。

```bash
data/
├── inputdata/
│   ├── files.zip
│   └── experiment_excel_invoice.xlsx
├── invoice/
│   └── invoice.json      # 1 行目の送り状
├── structured/
├── meta/
├── nonshared_raw/
│   └── sample1.data
├── divided/
│   ├── 0001/
│   │   ├── invoice/
│   │   │   └── invoice.json  # 2 行目の送り状
│   │   ├── structured/
│   │   ├── meta/
│   │   └── nonshared_raw/
│   │       └── sample2.data
│   └── 0002/
│       └── ...           # 3 行目
├── logs/
├── tasksupport/
└── temp/                 # zip の展開先
```

## 行と zip 内のファイルの対応

ファイルモード（A 列の見出しが `name`）では、各行の A 列のファイル名と同じ名前のファイルを zip から探して、その行に割り当てます。照合するのはファイル名だけで、zip 内のフォルダは見ません。同じ名前のファイルが zip 内に 2 つ以上あると、どれを割り当てるか決められないためエラーになります。

フォルダモードでは行とフォルダを位置で対応させます。A 列のフォルダ名はフォルダを並べ替えるためにだけ使います。そのため、A 列に書いた名前のフォルダが、必ずその行に割り当たるとは限りません。

### フォルダを行に割り当てる手順

1. ファイルを含むフォルダごとに 1 つのグループを作り、パスの順に並べます。親フォルダは子フォルダより先に並びます。
2. 各グループの先頭のファイルについて、zip 内の相対パスの要素（フォルダ名とファイル名）を求めます。Excel の A 列を上の行から調べ、どれかの要素と完全に一致する（大文字と小文字を区別する）最初の行の番号をグループに付けます。一致する行がなければ、どの行よりも後ろの番号を付けます。
3. その番号でグループを並べ替えます。番号が同じグループは、手順 1 の順を保ちます。
4. 並べ替えたグループを、Excel の行に上から順に割り当てます。

### A 列の書き方と割り当ての結果

| A 列の状態 | 結果 |
| --- | --- |
| 各フォルダのパスに含まれる名前が 1 つだけで、フォルダごとに異なる | 各行に、名前が一致したフォルダが割り当たる。Excel の行の順を入れ替えても同じ |
| 名前はすべて異なるが、ある名前が別のフォルダのパス（祖先のフォルダ名やファイル名）にも含まれる | そのフォルダは、パスに含まれる名前のうち最も上の行の番号になる（下の例を参照） |
| どの行も一致しない | フォルダのパスの順に、上の行から割り当てる |
| 同じ名前が複数の行にある | その名前に一致するフォルダは同じ番号になり、パスの順に割り当てる |
| 親フォルダの名前を書く | 子フォルダのパスにも親の名前が含まれるため、親と子は同じ番号になる。子の名前を書いた行がそれより上にあれば、子はその行の番号になる |
| 一部の行だけ一致しない | 一致したフォルダが先、一致しないフォルダが後に並び、位置で割り当てる。たとえばフォルダ `a`、`b` に対して A 列が `missing`、`a` の順なら、1 行目に `a`、2 行目に `b` が割り当たる |

入れ子の zip の例です。

```text
files.zip
└── parent/
    ├── root.txt
    ├── a/
    │   └── a.txt
    └── b/
        └── b.txt
```

A 列が上から `parent`、`b`、`a` の場合、3 つのグループのどれのパスにも `parent` が含まれるため、すべて 1 行目の番号になり、パスの順（`parent/`、`parent/a/`、`parent/b/`）のまま割り当たります。1 行目に `root.txt`、2 行目（`b`）に `a/a.txt`、3 行目（`a`）に `b/b.txt` が入ります。親フォルダにあるファイル（`root.txt`）は、子フォルダのファイルとは別のグループとして、対応する行の送り状と組になります。

### 確実に対応させる書き方

各行のフォルダを zip の直下に入れ子にせずに並べ、A 列にそのフォルダ名を書いてください。フォルダ名は zip 内の他のフォルダ名やファイル名と重ならないようにします。この条件を満たせば、各行に名前が一致したフォルダが割り当たります。

対応は登録の前に `rdetoolkit run REF --validate-only --explain` で確かめられます。

```text
Mode: excelinvoice
Reasons: unique_file_evidence
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 2 (workbook_order)
  0: files.zip!/b/2.txt
  1: files.zip!/a/1.txt
```

`--format json` では、各タイルの `input_names`（割り当たったファイル）と `source_row`（Excel のデータ行の番号、1 始まり）が出力されます。プレビューと実際の実行は、同じ入力から同じ対応を作ります。

フォルダの数と行の数が合わない場合はエラーです。ただし zip にファイルを含むフォルダが 1 つしかない場合は、そのフォルダのファイルがすべての行に入ります。

この規則は v1 と同じです。違いは 1 点だけで、v1 は展開先の絶対パスの要素とも照合していたため、`data` や `temp` のように展開先と同じ名前を A 列に書くと、すべてのフォルダに一致していました。v2 は zip 内の相対パスだけと照合するので、このような名前は一致しない扱いになります。

## よくあるエラー

flow の入口では、Runner はタイルを処理する前に Excel と zip を確かめ、問題があればどの行も登録せずに止まります。v1 のコールバック入口では従来のメッセージ（エラーコード 1 など）になります。

| 状況 | flow の入口 | v1 のコールバック入口 |
| --- | --- | --- |
| データ行がない Excel | 4004（`EmptyExcelInvoice`） | 999 |
| A 列のファイルが zip にない、または同じ名前のファイルが複数ある | 4006（`InputPlanningFailed`、`Workbook row 2 requires one unique archive filename` など） | 1（`ERROR: raw file not found: <ファイル名>`） |
| フォルダの数と行の数が合わない | 4006（`... row count does not match archive groups`） | 1（`Error! The input file and the description in the ExcelInvoice are not consistent.`） |
| Excel と zip 以外のファイルが `inputdata` にある | 4006（`ExcelInvoice accepts only its workbook and optional archive`） | 1（`ERROR: input file should be EXCEL or ZIP file`） |

flow の入口では、このほかに、ExcelInvoice の Excel が 2 つ以上ある場合、zip が 2 つ以上ある場合、zip に大文字と小文字だけが違うフォルダ名やファイル名、`..` を含むような危険なパスがある場合も、エラー 1007（`AmbiguousModeInput`）で登録の前に止まります。

データ行がない Excel の例です。

```text title="data/job.failed"
ErrorCode=4004
ErrorMessage=The Excel invoice has no data rows. Remediation: Add at least one data row to the Excel invoice, then rerun.
```

### UUID が正しく指定されていない

データ登録者 UUID や試料 UUID が正しくないと、登録エラーになります。UUID は RDE 上で確認してください。

### 送り状の内容がスキーマに合わない

各行から作った送り状は `invoice.schema.json` で検証されます。必須項目の書き漏れなどで検証に失敗すると `ErrorCode=4001`（`InvoiceSchemaInvalid`）になり、`job.failed` に失敗した項目名が書かれます。

### Excel ファイルが ExcelInvoice として認識されない

ファイル名が次のようになっていると、ExcelInvoice ファイルとして認識されません。

- 名前の末尾が `_excel_invoice` ではない（拡張子を除いた部分で判定します）
- 末尾に余計な文字列がある（`_excel_invoice(1).xlsx`、`_excel_invoiceのコピー.xlsx` など）

### zip に不要なファイルが入っている

macOS の `.DS_Store` や `__MACOSX` などのシステムファイルは取り除いてから処理しますが、不要なファイルは zip に入れないでください。

## v1 の入口で変わらないこと

v1 形式のコールバックでも、ファイルの認識方法、行とファイル・フォルダの対応、出力ディレクトリは同じです。変わるのは、モードの優先順位（Excel が設定より優先される）と、上の表のエラーコードとメッセージです。

## 次のステップ

- [ファイルモードとフォルダモード](/rdetoolkit/usage/config/file_folder_mode)で zip の構成を確認する
- [SmartTable モード](/rdetoolkit/usage/mode/mode_smarttableinvoice)
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)
