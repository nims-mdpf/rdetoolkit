# SmartTableInvoiceモードとは

## 目的

テーブルファイル（Excel/CSV/TSV）からメタデータを読み取り、自動的にinvoice.jsonファイルを生成するモードです。

## 特徴

- 多形式対応: Excel (.xlsx)、CSV、TSVファイルの読み込み
- 2行ヘッダー形式: 1行目に表示名、2行目にマッピングキーを配置
- 自動メタデータマッピング: `basic/`、`custom/`、`sample/`プレフィックスによる構造化データ生成
- zipファイル統合: データファイルを含むzipとテーブルファイルの自動関連付け

## 使用場面

- 複数のファイルを関連づけて複数データ登録したい場合

## 設定方法

設定ファイルの変更は不要です。ただし、入力データに、`smarttable_`という接頭辞がついたExcel/CSV/TSVファイルを配置する必要があります。

- `smarttable_tabledata.xlsx`
- `smarttable_imagedata.csv`
- `smarttable_20250101.tsv`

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

![smarttable_excel_sample](../../img/smarttable_excel_sample.png)

### 1行目：　表示名（ユーザー向けの説明）

ここはデータ登録には関係ないですが、このテーブルデータを管理するときにどのようなデータかをわかりやすくするために、表示名を記載します。

```csv
データ名,入力ファイル1,サイクル,厚さ,温度,試料名,試料ID,一般項目
```

### 2行目: マッピングキー

#### メタデータのマッピングと展開

この行を読み取って、invocie.jsonやメタデータ等に自動でマッピングされます。マッピングされるルールは以下のとおりです。

- `basic/<invoice.jsonのキー名>`: invoice.jsonのbasicセクションにマッピングされます。
- `custom/<invoice.jsonのキー名>`: invoice.jsonのcustomセクションにマッピングされます。
- `sample/<invoice.jsonのキー名>`: invoice.jsonのsampleセクションにマッピングされます。
- `sample/generalAttributes.<termId>`: `generalAttributes`配列内の該当する`termId`の`value`にマッピング
- `sample/specificAttributes.<classId>.<termId>`: `specificAttributes`配列内の該当する`classId`と`termId`の`value`にマッピング
- `meta/<metadata-defのキー>`: `metadata-def.json`の定義に従って`metadata.json`の`constant`セクションへ書き込み（`schema.type`で型変換し、`unit`があれば付与）。`variable`定義は現時点では対応しません。`meta/`列を1つでも指定する場合は`tasksupport/metadata-def.json`ファイルの配置が必須です。ファイル自体が存在しない場合や、指定したキーが定義に存在しない場合はエラー（`StructuredError`）となります。
- `inputdataX`: zipファイル内のファイルまたはフォルダのパスを指定（X=1,2,3...）

> 現在自動でテーブルデータの情報が展開される先は、invoice.json と metadata.json（`meta/`列）です。それ以外のデータは、構造化処理で使用できるように展開されます。

#### 入力ファイルの取り扱いについて

`inputdata[数値]`というキーには、1データタイルに含めたいファイルまたはフォルダのパスを、zipファイル内のパスで入力します。

- 例えば、`inputdata1`に`data1/file1.txt`と記載した場合、zipファイル内に`data1/file1.txt`が存在する必要があります。zipファイル全体を1つのフォルダが包んでいる場合（`wrap/data1/file1.txt`）も、同じ書き方で指定できます。
- `inputdata1`と`inputdata2`に`data1/file1.txt`を`data1/file2.txt`と記載した場合、構造化処理内で、2つのファイルを読み取ることができるようにグルーピングされます。
- どのファイルにも一致しない値は、フォルダとして扱います（v1.7.2以降）。`inputdata1`に`folder1`または`folder1/`と記載すると、zipファイル内の`folder1`にあるファイルを、サブフォルダ内のものも含めてすべて1つのデータタイルに登録します。ファイルはパスの順に並びます。
- ファイルの指定とフォルダの指定は、1つの表の中でも、1つの行の中でも混在できます。ExcelInvoiceのようなモードの切り替えはありません。
- 同じ名前のフォルダがzipファイル内の2か所以上にある場合は、どちらを指すか決められないためエラーになります。`a/folder1`のように親フォルダまで書いてください。
- ファイルを1つも含まないフォルダや、ファイルにもフォルダにも一致しない値は、エラーになります。

!!! note "同じ名前のファイルを含むフォルダ"
    フォルダを指定した結果、1つのデータタイルに同じ名前のファイルが複数含まれる場合（`001/data.bin`と`002/data.bin`など）も、登録できます。構造化処理には、すべてのファイルが渡されます。
    ただし、`raw`・`nonshared_raw`フォルダへはファイル名だけで保存するため、同じ名前のファイルはパスの順で最後のものだけが残ります。すべてのファイルを残す必要がある場合は、構造化処理の中で保存してください。

### 3行目以降

実際に登録するデータを記載します。1行1データタイルとして登録されます。

```csv
実験1,file1.txt,1,2mm,25,sample001,S001,value1
実験2,file2.txt,2,3mm,30,sample002,S002,value2
```

### 拡張子

テーブルデータファイルの拡張子は、`.csv`、`.xlsx`、`.tsv`のいずれかである必要があります。

## 入力ファイルについて

SmartTableInvoiceモードでは、特定の形式の入力ファイルが必要です。これらのファイルは、テーブルデータを含むExcel/CSV/TSVファイルと、関連するデータファイルを含むzipファイルです。

- `smarttable_imagedata.csv`
- `inputdata.zip`

## ディレクトリ構造

`inputdata`ディレクトリに、Excelファイルとzipファイルを配置します。

```bash
data/
├── inputdata/
│   ├── inputdata.zip
│   └── smarttable_imagedata.csv
├── invoice/
├── tasksupport/
```

```bash
data/
├── inputdata/
│   ├── smarttable_imagedata.csv
│   └── inputdata.zip
├── invoice/
├── tasksupport/
├── divided/
│   ├── 0001/
│   │   ├── invoice/
│   │   │   └── invoice.json  # smarttableの1行目から生成
│   │   ├── raw/
│   │   │   ├── file1.txt
│   │   │   └── file2.txt
│   │   └── (その他の標準フォルダ)
│   └── 0002/
│       ├── invoice/
│       │   └── invoice.json  # smarttableの2行目から生成
│       └── (その他の標準フォルダ)
└── temp/
    ├── fsmarttable_experiment_0001.csv
    └── fsmarttable_experiment_0002.csv
```

## テーブルデータの1行分のデータを構造化処理で取得する

`RdeOutputResourcePath.rawfiles`には、その行に紐づく**ユーザーのデータファイルのみ**（例: `file1.txt`、`file2.txt`）が含まれ、自動生成される行CSV（`fsmarttable_*.csv`）は含まれません。これにより、Invoiceモード向けに書かれた構造化処理プログラム（拡張子・件数・`rawfiles[0]`を前提に`rawfiles`を走査するもの）を、SmartTableInvoiceモードでも改修なしに流用できます。

生成された行CSV自体のパスを取得したい場合は、`RdeOutputResourcePath.smarttable_rawfile`（`Path | None`、SmartTableInvoiceモード以外では`None`）を使用します。上記のディレクトリ構造の例では、`temp/fsmarttable_experiment_0001.csv`等になります。

```python
def custom_module(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath) -> None:
    """Execute structured text processing, metadata extraction, and visualization.

    It handles structured text processing, metadata extraction, and graphing.
    Other processing required for structuring may be implemented as needed.

    Args:
        srcpaths (RdeInputDirPaths): Paths to input resources for processing.
        resource_paths (RdeOutputResourcePath): Paths to output resources for saving results.

    Returns:
        None

    Note:
        The actual function names and processing details may vary depending on the project.
    """
    # resource_paths.rawfiles contains only the user's data files
    # (e.g. file1.txt, file2.txt), never the generated row CSV.
    row_csv = resource_paths.smarttable_rawfile  # e.g. temp/fsmarttable_experiment_0001.csv
    ...
```

!!! note "v1.7.0での破壊的変更"
    v1.7.0より前は、自動生成される行CSVが`RdeOutputResourcePath.rawfiles`の
    先頭要素として含まれており、アクセサ名も`smarttable_rowfile`でした。
    v1.7.0以降、`rawfiles`に行CSVは含まれなくなり、アクセサ名は
    `smarttable_rawfile`に変更されました。旧名`smarttable_rowfile`は
    `DeprecationWarning`付きの非推奨エイリアスとして引き続き利用できますが、
    v2.0で削除される予定です。

## テーブルデータファイルをRDEに登録する場合

デフォルトでは、SmartTableInvoiceモードで使用したテーブルデータは、RDEに登録されません。設定ファイル`rdeconfig.yml`に、以下のように設定することで、テーブルデータをRDEに登録することができます。

```yaml
smarttable:
    save_table_file: true
```

!!! note "v1.7.0での破壊的変更"
    `save_table_file: true`を設定した場合、元のテーブルデータファイルの登録先が
    `data/`ルート（最後のタイル）から**`divided/0001`**（最初のタイル）に
    変更されました。それに伴い、データ行は`divided/0002`以降にずれ、
    最後のデータ行が`data/`ルートに登録されるようになります。
    データ行同士の順序自体は変わりません。

## 試料フィールドの自動クリアルール（新規試料登録）

SmartTableInvoiceモードの `invoice.json` 生成は、元の `invoice.json` をベースに各行の値を部分上書きする方式です。そのため、`sample` 系の列を何も指定しないと、元の `invoice.json` に入っている試料情報がそのまま残ります。

この挙動を踏まえ、SmartTableモードでは `sample/names` 列が指定され、かつ `sample/sampleId` 列に有効な値がない場合、その行は **新規試料として登録する意図** として扱われます。このとき、元の `invoice.json` から継承されたダミー試料の各フィールドが自動的にクリアされます。

### 判定ルール

| SmartTableの指定 | 解釈 | 動作 |
|------------------|------|------|
| `sample/names` のみ | 新規試料登録 | ダミーの `sampleId` などをクリア |
| `sample/names` + 空の `sample/sampleId` | 新規試料登録 | `sample/sampleId` 未指定と同様にクリア |
| `sample/names` + 値あり `sample/sampleId` | 既存試料参照 | クリアしない |
| `sample/names` なし | 試料登録意図なし | 元の `invoice.json` の試料情報を維持 |

> `sample/sampleId` が空文字だけでなく空白のみの場合も、値なしとして扱われます。

### クリアされるフィールド

| フィールド | クリア後の値 | 備考 |
|-----------|------------|------|
| `sample.sampleId` | `""` (空文字) | 新規試料を示す |
| `sample.description` | `null` | ダミー試料の説明をリセット |
| `sample.composition` | `null` | ダミー試料の組成をリセット |
| `sample.referenceUrl` | `null` | ダミー試料の参照URLをリセット |
| `sample.generalAttributes[*].value` | `null` | 構造(termId)は維持、値のみクリア |
| `sample.specificAttributes[*].value` | `null` | 構造(classId+termId)は維持、値のみクリア |
| `sample.ownerId` | `basic.dataOwnerId` を自動設定 | 既存ルール(Issue #389)が引き続き適用 |

### 空欄セルとの関係

SmartTable では固定ヘッダー運用のため、`sample/sampleId` や `sample/description`、`sample/generalAttributes.<termId>` などの列が常に存在し、セルだけが空欄になるケースがあります。

新規試料登録と判定された行では、これらの空欄列があっても次の正規化済みの構造を保持します。

- `sample.sampleId` はキーごと削除せず、`""` を保持
- `sample.description` / `sample.composition` / `sample.referenceUrl` はキーごと削除せず、`null` を保持
- `sample.generalAttributes[*]` / `sample.specificAttributes[*]` は配列要素を削除せず、`value: null` を保持

一方で、`sample/sampleId` に有効値が入っている既存試料参照の行では、従来どおり空欄セルはその項目のクリアとして扱われます。

### 動作の例

```csv
# sample/names のみ指定（sample/sampleId なし）→ 新規試料扱い
basic/dataName,sample/names
実験データ1,試料A
```

上記の場合、元の `invoice.json` に `sampleId` や `description` などが設定されていても、すべてクリアされた上で新規試料として登録されます。

```csv
# 固定ヘッダーで sample 列が存在していても、空欄なら新規試料用の空構造を保持
basic/dataName,sample/names,sample/sampleId,sample/description,sample/generalAttributes.3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e
実験データ1,試料A,,,
```

上記の場合、`sample.sampleId` は削除されず `""` が残り、`sample.description` は `null`、一般属性の該当要素も `{"termId": "...", "value": null}` の形で保持されます。

```csv
# sample/sampleId を明示指定 → 既存試料参照として扱い、クリアしない
basic/dataName,sample/names,sample/sampleId
実験データ2,試料B,12345678-abcd-ef01-2345-6789abcdef01
```

上記の場合は `sampleId` が保持され、既存試料の参照登録として扱われます。さらに、同じ行に `sample/description` などの空欄列がある場合は、その項目は通常どおりクリアされます。
