---
title: SmartTableInvoiceモードとは
slug: usage/mode/mode_smarttableinvoice
sidebar:
  label: SmartTableInvoiceモード
---

## 目的

SmartTableInvoice モード（設定に書く正式名は `smarttable`。以下 SmartTable モード）は、テーブルファイル (Excel / CSV / TSV) の各行から送り状 (`invoice.json`) を自動で作り、複数のデータを一括登録するモードです。送り状の一部の項目だけがデータごとに変わるデータを、表で管理しながら登録したい人に向いています。Runner はテーブルの 1 行を 1 タイルとして扱い、行ごとに `@flow` 関数を呼び出します。

## 特徴

- Excel (`.xlsx`)、CSV、TSV のテーブルファイルを読み込めます。
- 1 行目に表示名、2 行目にマッピングキーを置く 2 行ヘッダー形式です。
- `basic/`、`custom/`、`sample/` で始まるキーの列は送り状に、`meta/` で始まるキーの列は `metadata.json` に書き込まれます。
- データファイルをまとめた zip と組み合わせ、行ごとに登録するファイルを指定できます。

## 使用場面

- 送り状の一部の項目だけがデータごとに変わる場合
- 1 つのデータタイルに複数のファイルを登録したい場合

## 設定方法

設定ファイルの変更は不要です。`inputdata` に、名前が `smarttable_` で始まる Excel / CSV / TSV ファイルを置くと SmartTableInvoice モードになります。

- `smarttable_tabledata.xlsx`
- `smarttable_imagedata.csv`
- `smarttable_20250101.tsv`

flow の入口では、`system.extended_mode` に別のモード（`invoice` など）を明示したままテーブルファイルを置くと、エラー 1005（`ModeInputConflict`）で止まります。`extended_mode` を書かないか、`smarttable` と書いてください。`smarttable` と書いたのにテーブルファイルがない場合は 1008、テーブルファイルが 2 つ以上ある場合は 1007 です。v1 のコールバック入口では従来どおりテーブルファイルが設定より優先され、`extended_mode` を明示していた場合は警告 W1001 が出ます。

## テーブルデータのフォーマット

### 全体像

```csv
# 1行目: 表示名（ユーザー向けの説明）
データ名,入力ファイル1,サイクル,厚さ,温度,試料名,試料ID,一般項目

# 2行目: マッピングキー（実際の処理で使用）
basic/dataName,inputdata1,custom/cycle,custom/thickness,custom/temperature,sample/names,sample/sampleId,sample/generalAttributes.3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e

# 3行目以降: データ
実験1,file1.txt,1,2mm,25,sample001,S001,value1
実験2,file2.txt,2,3mm,30,sample002,S002,value2
```

![smarttable_excel_sample](/rdetoolkit/blume-assets/content/img/smarttable_excel_sample.png)

### 1 行目: 表示名

1 行目は登録内容には使われません。テーブルを管理するときに列の意味がわかるよう、表示名を書きます。

```csv
データ名,入力ファイル1,サイクル,厚さ,温度,試料名,試料ID,一般項目
```

### 2 行目: マッピングキー

2 行目のキーに従って、各列の値が送り状やメタデータに書き込まれます。

- `basic/<invoice.json のキー名>`: 送り状の `basic` に書き込まれます。
- `custom/<invoice.json のキー名>`: 送り状の `custom` に書き込まれます。
- `sample/<invoice.json のキー名>`: 送り状の `sample` に書き込まれます。
- `sample/generalAttributes.<termId>`: `generalAttributes` 配列のうち、該当する `termId` の `value` に書き込まれます。
- `sample/specificAttributes.<classId>.<termId>`: `specificAttributes` 配列のうち、該当する `classId` と `termId` の `value` に書き込まれます。
- `meta/<metadata-def のキー>`: `metadata-def.json` の定義に従って `metadata.json` の `constant` に書き込まれます。値は `schema.type` で型変換され、`unit` があれば付与されます。`variable` の定義には対応していません。
- `inputdataX`: zip ファイル内のファイルパスを指定します (X = 1, 2, 3 …)。

:::warning[meta/ 列には metadata-def.json が必要です]
`meta/` 列を 1 つでも使う場合は、`tasksupport/metadata-def.json` が必須です。ファイルがない場合や、指定したキーが定義にない場合は失敗します。列が無視されることはありません。flow の入口ではどの行も処理する前にエラー 4005 で止まります（[表の事前検証](#flow-入口での表の事前検証)）。v1 のコールバック入口ではその行を処理するときにエラーコード 1（`Metadata definition not found for key: <キー>`）で失敗します。
:::

テーブルの値が自動で書き込まれる先は、送り状と `metadata.json` (`meta/` 列) だけです。それ以外の列は構造化処理で使えるように行ごとの CSV として展開されます (後述)。

#### 入力ファイルの扱い

`inputdata<数値>` 列にはそのデータタイルに含めたいファイルを zip 内のパスで書きます。

- `inputdata1` に `data1/file1.txt` と書いた場合、zip 内に `data1/file1.txt` が必要です。
- `inputdata1` に `data1/file1.txt`、`inputdata2` に `data1/file2.txt` と書くと、2 つのファイルが同じタイルの `rawfiles` に入ります。
- zip 内では、書いたパスと完全に一致するパスか、末尾（`/` の区切りで）が書いたパスと一致するパスを探します。一致するファイルがない場合や 2 つ以上ある場合、flow の入口ではどの行も処理する前にエラー 4006（`SmartTable row 4, column inputdata1: missing_file_reference` など）で止まります。v1 のコールバック入口ではエラーコード 1（`SmartTable row 4 references missing file in uploaded zip: ...`）です。迷わないように、zip 内の完全な相対パスを書いてください。

### 3 行目以降

登録するデータを書きます。1 行が 1 データタイルとして登録されます。

```csv
実験1,file1.txt,1,2mm,25,sample001,S001,value1
実験2,file2.txt,2,3mm,30,sample002,S002,value2
```

### 拡張子

テーブルファイルの拡張子は `.csv`、`.xlsx`、`.tsv` のいずれかにしてください。

## flow 入口での表の事前検証

flow の入口では、Runner はどの行の flow も呼ぶ前に、表全体のマッピングキーとセルの値を `invoice.schema.json` と `metadata-def.json` に照らして検査します。問題が 1 つでもあれば、どの行も登録せずにエラー 4005（`SmartTableMappingInvalid`）で止まります。途中の行まで登録されてから失敗することはありません。同じ検査は `rdetoolkit run REF --validate-only` でも行われるので、登録の前に表を確かめられます。

検査する内容は次のとおりです。

- マッピングキーの形（`basic/`、`custom/`、`sample/`、`meta/`、`inputdataN` のどれか）と、同じキーの重複
- `custom/` 列が `invoice.schema.json` の `custom` に定義され、型（`string`、`number`、`integer`、`boolean`）を持つこと
- `basic/`、`sample/` 列が送り状の項目として知られていること
- `meta/` 列が `metadata-def.json` に定義された定数（`variable` でない）であること
- 空でないセルの値を、定義された型に変換できること

```text title="data/job.failed"
ErrorCode=4005
ErrorMessage=SmartTable mapping failed at row 2, column custom/undefined_col: unknown_custom_field Remediation: Correct the indicated mapping header or cell type using invoice.schema.json and metadata-def.json, then validate the complete table again.
```

`row` は表の物理的な行番号で、マッピングキーの行が 2、データは 3 行目からです。メッセージに出るのは見つかった最初の問題で、セルの値そのものは出しません。直したら、もう一度実行して残りの問題がないか確かめてください。

スキーマに定義されていない `custom/`、`basic/`、`sample/` 列でも、すべての行のセルが空なら、その列は無視します。v1 と同じく、値のある列だけが送り状に書き込まれるためです。1 つでも値の入ったセルがあれば 4005 になります。マッピングキーの形をしていない列（`/` を含まず、`inputdata` で始まらない列）は、従来どおり無視します。

v1 のコールバック入口ではこの事前検証を行いません。問題のある行を処理するときに、エラーコード 1（`Field 'custom.undefined_col' is not defined in invoice.schema.json.` など）で失敗します。それより前の行のタイルは処理済みになります。

## 入力ファイル

テーブルファイルと、データファイルをまとめた zip ファイルを `inputdata` に置きます。zip は省略できます。

- `smarttable_imagedata.csv`
- `inputdata.zip`

## flow の書き方

各タイルの `paths.rawfiles` には、その行の `inputdataN` 列で指定したユーザーのデータファイルだけが入ります。Runner が自動で作る行ごとの CSV (`fsmarttable_*.csv`) は `rawfiles` に入りません。そのため、Invoice モード向けに書いた flow を、変更せずに SmartTableInvoice モードで使えます。

行ごとの CSV そのものを読みたい場合は、`paths.smarttable_rawfile` を使います。SmartTableInvoice モード以外と、元のテーブルファイルを登録するタイル (`save_table_file`) では `None` です。

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    # この行の値 (2 行目のマッピングキーが列名になる)
    if paths.smarttable_rawfile is not None:
        row = read_csv_with_header(paths.smarttable_rawfile)
        print(row.loc[0, "basic/dataName"])

    # この行の inputdataN 列で指定したファイル
    for src in paths.rawfiles:
        out.write_bytes("struct", f"{src.stem}.txt", src.read_bytes())


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

## ディレクトリ構造

`inputdata` にテーブルファイルと zip ファイルを置きます。

```bash
data/
├── inputdata/
│   ├── inputdata.zip
│   └── smarttable_imagedata.csv
├── invoice/
└── tasksupport/
```

テーブルに 3 行のデータがある場合、実行後は次のようになります。最後の行がタイル 0 になって `data/` 直下に書き出され、それより前の行は表の順に `divided/0001/`、`divided/0002/` に書き出されます。flow が呼ばれる順も、タイル 0（最後の行）、タイル 1（1 行目）、タイル 2（2 行目）です。

```bash
data/
├── inputdata/
│   ├── inputdata.zip
│   └── smarttable_imagedata.csv
├── invoice/
│   └── invoice.json          # 3 行目 (最後の行) から生成
├── structured/
├── nonshared_raw/
├── divided/
│   ├── 0001/
│   │   ├── invoice/
│   │   │   └── invoice.json  # 1 行目から生成
│   │   ├── structured/
│   │   └── nonshared_raw/
│   └── 0002/
│       ├── invoice/
│       │   └── invoice.json  # 2 行目から生成
│       └── ...
├── logs/
│   └── invoice_org.json      # 元の送り状の退避先
├── tasksupport/
└── temp/
    ├── fsmarttable_imagedata_0000.csv   # 1 行目
    ├── fsmarttable_imagedata_0001.csv   # 2 行目
    └── fsmarttable_imagedata_0002.csv   # 3 行目
```

## 元の送り状はどこから読めるか

SmartTable モードでは、タイル 0 の `data/invoice/invoice.json` が最後の行の値で上書きされます。そのため Runner は実行の最初に元の送り状を `data/logs/invoice_org.json` に退避し、各タイルに `invoice_org` として渡します。flow では `paths.invoice_org`、v1 のコールバックでは `resource_paths.invoice_org` がこのファイルを指します。マジック変数の `${invoice:...}` もこの元の送り状から値を読みます。

退避先は zip を展開する `data/temp/` とは別の場所です。zip に `invoice_org.json` という名前のファイルが入っていても上書きされません。

:::note[v1 との違い]
v1.7.1 では、`invoice_org` は `data/invoice/invoice.json` を指し、退避は行いませんでした。そのため 2 番目以降のタイルでは元の送り状を読めず、`${invoice:...}` はタイル 0 の行の値で置き換わっていました。v2 ではどちらの入口でも `data/logs/invoice_org.json` を使います。
:::

## テーブルファイル自体を RDE に登録する場合

既定では、テーブルファイルは RDE に登録されません。設定で `smarttable.save_table_file: true` を指定すると登録されます。

```yaml title="data/tasksupport/rdeconfig.yaml"
smarttable:
  save_table_file: true
```

このとき、元のテーブルファイルは `divided/0001` に登録され、1 行目以降のデータは `divided/0002` から順にずれます。最後の行のデータは引き続き `data/` 直下です。テーブルファイルを登録するタイルでは `@flow` 関数は呼ばれません。

:::note[v1.7 からの挙動]
この節の `rawfiles`、`smarttable_rawfile`、`save_table_file` の挙動は v1.7.0 で入った変更で、v2 でもそのまま引き継がれています。v1.7.0 より前は行ごとの CSV が `rawfiles` の先頭に入り、アクセサ名も `smarttable_rowfile` でした。v1 の入口の `RdeOutputResourcePath` では、旧名 `smarttable_rowfile` が `DeprecationWarning` 付きの非推奨エイリアスとして残っています。
:::

## 試料フィールドの自動クリアルール (新規試料登録)

SmartTableInvoice モードの送り状は、元の `invoice.json` をもとに各行の値で部分的に上書きして作ります。そのため、`sample` 系の列を何も指定しないと、元の `invoice.json` の試料情報がそのまま残ります。

これを踏まえ、`sample/names` 列に値があり、`sample/sampleId` 列に有効な値がない行は、新規試料として登録する意図があるものとして扱います。このとき、元の `invoice.json` から引き継いだダミー試料の各フィールドを自動でクリアします。

### 判定ルール

| SmartTable の指定 | 解釈 | 動作 |
| --- | --- | --- |
| `sample/names` のみ | 新規試料登録 | ダミーの `sampleId` などをクリア |
| `sample/names` + 空の `sample/sampleId` | 新規試料登録 | `sample/sampleId` 未指定と同様にクリア |
| `sample/names` + 値ありの `sample/sampleId` | 既存試料参照 | クリアしない |
| `sample/names` なし | 試料登録の意図なし | 元の `invoice.json` の試料情報を維持 |

> `sample/sampleId` が空文字だけでなく空白のみの場合も、値なしとして扱います。

### クリアされるフィールド

| フィールド | クリア後の値 | 備考 |
| --- | --- | --- |
| `sample.sampleId` | `null` | 新規試料を示す |
| `sample.description` | `null` | ダミー試料の説明をリセット |
| `sample.composition` | `null` | ダミー試料の組成をリセット |
| `sample.referenceUrl` | `null` | ダミー試料の参照 URL をリセット |
| `sample.generalAttributes[*].value` | `null` | 構造 (`termId`) は維持し、値のみクリア |
| `sample.specificAttributes[*].value` | `null` | 構造 (`classId` + `termId`) は維持し、値のみクリア |
| `sample.ownerId` | `basic.dataOwnerId` を自動設定 | 既存のルールを適用 |

### 空欄セルとの関係

固定ヘッダーで運用すると、`sample/sampleId`、`sample/description`、`sample/generalAttributes.<termId>` などの列が常にあり、セルだけが空欄になることがあります。

新規試料登録と判定された行では、これらの空欄の列があっても次の構造を保ちます。

- `sample.sampleId`、`sample.description`、`sample.composition`、`sample.referenceUrl` はキーを削除せず、値を `null` にします。
- `sample.generalAttributes[*]` と `sample.specificAttributes[*]` は配列の要素を削除せず、`value: null` にします。

一方、`sample/sampleId` に有効な値がある既存試料参照の行では、空欄のセルはその項目をクリアする指定として扱います。

### 動作の例

```csv
# sample/names のみ指定（sample/sampleId なし）→ 新規試料扱い
basic/dataName,sample/names
実験データ1,試料A
```

元の `invoice.json` に `sampleId` や `description` が入っていても、すべてクリアされたうえで新規試料として登録されます。

```csv
# 固定ヘッダーで sample 列があっても、空欄なら新規試料用の構造を保つ
basic/dataName,sample/names,sample/sampleId,sample/description,sample/generalAttributes.3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e
実験データ1,試料A,,,
```

`sample.sampleId` と `sample.description` は削除されずに `null` になり、一般属性の該当要素も `{"termId": "...", "value": null}` の形で残ります。

```csv
# sample/sampleId を明示指定 → 既存試料参照として扱い、クリアしない
basic/dataName,sample/names,sample/sampleId
実験データ2,試料B,12345678-abcd-ef01-2345-6789abcdef01
```

`sampleId` が保持され、既存試料の参照として登録されます。同じ行に `sample/description` などの空欄の列があれば、その項目は通常どおりクリアされます。

## v1 の入口で変わらないこと

v1 形式のコールバックでも、テーブルの読み方、行とタイルの対応、送り状と `metadata.json` の作り方、出力ディレクトリは同じです。コールバックでは行ごとの CSV を `resource_paths.smarttable_rawfile` で、ユーザーのデータファイルを `resource_paths.rawfiles` で受け取ります。違うのは、モードの優先順位（テーブルファイルが設定より優先される）と、表の事前検証を行わないことです。

## 次のステップ

- [MultiDataTile モード](/rdetoolkit/usage/mode/mode_multidatatile)
- [スキーマファイル](/rdetoolkit/usage/metadata_definition_file)で `metadata-def.json` の書き方を確認する
- [ディレクトリパスのアクセス](/rdetoolkit/usage/structured_process/rdepath)
