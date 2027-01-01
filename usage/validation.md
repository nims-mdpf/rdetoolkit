---
title: バリデーション機能
slug: usage/validation
---

このページでは、送り状（invoice）やメタデータのファイルが正しい書式かどうかを確かめる方法を説明します。RDE に登録してから失敗するのを避けたい人、CI でテンプレートを検証したい人に向けたページです。

検証の方法は 4 つあります。

| 方法 | 使う場面 |
|---|---|
| 構造化処理の実行時に Runner が行う検証 | 何もしなくても毎回行われる |
| `rdetoolkit run REF --validate-only` | flow を呼ばずに、本番と同じ設定と送り状が通るかを確かめる |
| `rdetoolkit validate` | ファイル単体、またはプロジェクト全体を検証する。CI 向き |
| Python の API（`rdetoolkit.validation`） | 自分のスクリプトやテストから検証する |

## 検証の対象

| ファイル | 検証の内容 |
|---|---|
| `invoice.schema.json` | 送り状スキーマとして必要な項目があるか |
| `invoice.json` | `invoice.schema.json` と RDE の標準項目の規則を満たすか |
| `metadata-def.json` | メタデータ定義の書式を満たすか |
| `metadata.json` | メタデータの書式を満たすか |

各ファイルの書式は[スキーマファイル](/rdetoolkit/usage/metadata_definition_file)を参照してください。

## 構造化処理の実行時の検証

Runner は構造化処理の実行中に 2 回検証します。

1. flow を呼ぶ前に、`data/tasksupport/invoice.schema.json` と `data/invoice/invoice.json` が揃っているか、スキーマ自体が正しいかを検証します。flow の入口の Invoice、MultiDataTile、RDEFormat モードでは、このときに `invoice.json` の内容もスキーマで検証します。
2. 成功したタイルごとに、そのタイルの `invoice/invoice.json` を `invoice.schema.json` で、`meta/metadata.json` を `metadata.json` の書式で検証します。タイルが `metadata.json` を書かなかった場合、`metadata.json` は検証しません。

送り状の内容を 1 の時点で検証しない場合があります。ExcelInvoice と SmartTable モードでは、必須項目を表の行で埋めることがあるため、どちらの入口でも内容の検証を 2 に回します。v1 のコールバック入口（`run(custom_dataset_function=...)`、`rdetoolkit run --legacy`）では、コールバックが送り状を完成させることがあるため、どのモードでも 2 に回します。この場合もスキーマ自体の検証とファイルの有無の確認は 1 で行い、最終的な送り状は必ず検証します。

検証に失敗すると、`data/job.failed` に次のエラーコードが書かれます。

| エラーコード | 名前 | 起きる条件 |
|---|---|---|
| 4001 | `InvoiceSchemaInvalid` | `invoice.schema.json` が不正、または `invoice.json` がスキーマに違反している |
| 4002 | `MetadataDefinitionInvalid` | タイルの `metadata.json` が書式に違反している |
| 4003 | `RequiredArtifactMissing` | `invoice.json` や `invoice.schema.json` などの必要なファイルがない |

flow の入口の Invoice モードで `invoice.json` がスキーマに違反していると、flow は呼ばれず、エラーコード 4001 で失敗します。タイルの成果物は作られませんが、`job.failed`、ログ、実行レポートは残ります。v1 のコールバック入口では、コールバックを実行した後で最終的な送り状を検証し、違反していれば 4001 で失敗します。

:::note[送り状の式を含むフィールド]
flow の入口でマジック変数が有効なとき、`${...}` を含む `basic.dataName` / `basic.description` については、1 の時点で値の形（`pattern`、`maxLength` など）の検査を置換の後に回します。必須項目と型は 1 の時点で検査します。詳しくは[マジック変数](/rdetoolkit/usage/config/magic_variable)を参照してください。
:::

`metadata-def.json` は Runner の実行時の検証には含まれません（flow の入口の SmartTable モードで `meta/` 列を使う場合を除きます）。`metadata-def.json` を確かめるには、後述の `rdetoolkit validate metadata-def` を使ってください。

## flow を呼ばずに事前検証する

`rdetoolkit run REF --validate-only` は、設定ファイルの読み込み、データ登録モードの決定、送り状の検証だけを行い、flow は呼びません。入力ファイルを置いた状態で、本番と同じ設定と送り状が通るかを確かめられます。`REF` は `モジュール:関数` の形で flow を指定します。

```bash
cd container
rdetoolkit run modules.xrd:xrd_pipeline --validate-only
```

成功すると `Validation succeeded` と表示され、終了コードは 0 になります。失敗すると理由が標準エラー出力に表示され、終了コードは 1 になります。

```text
Validation failed: Error in validating invoice.json:
1. Field: custom
   Type: required
   Context: 'toy_data1' is a required property
 Remediation: Fix invoice.schema.json (or the generated invoice.json) so it validates; the reported reason names the failing keyword and path.
```

`--validate-only` は `data/logs/` に実行レポートとイベントログ（失敗時は診断ファイルも）を書きますが、構造化処理の出力ディレクトリと `data/job.failed` は作りません。`--config` で設定の上書きを指定することもできます。`--validate-only` は v2 の flow 専用で、`--legacy` とは組み合わせられません。

さらに `--explain` を付けると、モードの判定、タイルの分け方、マジック変数の見込みをファイルを書かずに表示します。詳しくは[データ登録モード](/rdetoolkit/usage/mode/mode#実行前にモードとタイルを確かめる)を参照してください。

## CLI のバリデーションコマンド

`rdetoolkit validate` には 5 つのサブコマンドがあります。

| サブコマンド | 内容 |
|---|---|
| `invoice-schema` | `invoice.schema.json` の構造を検証する |
| `metadata-def` | `metadata-def.json` の構造を検証する |
| `invoice` | `invoice.json` を `--schema` で指定したスキーマで検証する |
| `metadata` | `metadata.json` を検証する。`--schema` に `metadata-def.json` を指定する |
| `all` | プロジェクト内の標準の場所にあるファイルを探して、まとめて検証する |

`all` は `rdetoolkit init` が作るプロジェクトの構成を前提に、次のファイルを探して、見つかったものを検証します。

- `container/data/tasksupport/invoice.schema.json`
- `container/data/tasksupport/metadata-def.json`
- `template/tasksupport/invoice.schema.json`
- `template/tasksupport/metadata-def.json`
- `input/invoice/invoice.json`(スキーマで検証)
- `input/metadata/metadata.json`(ある場合)

各サブコマンドは共通のオプションを持ちます。

| オプション | 内容 |
|---|---|
| `--format`(`-f`) | 出力形式。`text` または `json`。既定は `text` |
| `--strict` | 警告も失敗として扱う |
| `--quiet`(`-q`) | エラーだけを表示する(`text` 形式のみ) |

`all` には、さらに `--require-files` があります。

| オプション | 内容 |
|---|---|
| `--require-files` | 検証するファイルが 1 つも見つからなかったときに失敗する(終了コード 1、エラーの種類は `no_target_files`) |

### ファイルが見つからないときは --require-files で失敗させる

`--require-files` を付けない `all` は、検証するファイルが 1 つも見つからなくても終了コード 0 で終わります。パスの指定を誤ったり、チェックアウトが不完全だったりすると、何も検証せずに CI が通ってしまいます。CI では `--require-files` を付けてください。

```bash
$ rdetoolkit validate all --require-files
✗ INVALID: /path/to/empty

Errors:
  1. Field: 
     Type: no_target_files
     Message: No standard RDE file was found to validate (--require-files). Searched under the project directory: container/data/tasksupport/, template/tasksupport/, input/invoice/, input/metadata/. Remediation: pass the project root created by 'rdetoolkit init' (the directory that contains container/, template/ and input/); for a Runner data/ directory use 'rdetoolkit doctor'.

$ echo $?
1
```

`--format json` では、この失敗も他の検証結果と同じ JSON 配列の 1 要素として出力されます。Runner の `data/` ディレクトリを確かめたいときは、`validate all` ではなく[`rdetoolkit doctor`](/rdetoolkit/usage/diagnostics)を使います。

### 旧来の templates/ ディレクトリ

`rdetoolkit init` が作るディレクトリは `template/tasksupport/`(単数形)です。v1 で作ったプロジェクトのように `template/tasksupport/` がなく `templates/tasksupport/` だけがある場合、`all` は `templates/tasksupport/` を読み、警告 `deprecated_layout` を出します。

```text
Warnings:
  1. Field: 
     Type: deprecated_layout
     Message: templates/tasksupport/ is deprecated and was read because template/tasksupport/ does not exist. Run 'rdetoolkit migrate apply' to rename templates/ to template/.
```

この警告は `--strict` を付けたときだけ失敗(終了コード 1)になります。`rdetoolkit migrate apply --no-dry-run -o <出力先>` は、プロジェクトのコピーを出力先に書くときに `templates/` を `template/` に改名します。手で `templates/` を `template/` に改名してもかまいません。`--require-files` を付けても、この警告だけでは「検証したファイル」に数えません。

### 終了コード

| 終了コード | 状態 | 説明 |
|---|---|---|
| 0 | 成功 | すべての検証に成功した |
| 1 | 検証の失敗 | データまたはスキーマに問題がある |
| 2 | 使い方の誤り | 引数が不正、またはファイルがない |

### 使用例

スキーマの検証に成功した場合(終了コード 0)

```bash
$ rdetoolkit validate invoice-schema container/data/tasksupport/invoice.schema.json
✓ VALID: container/data/tasksupport/invoice.schema.json

$ echo $?
0
```

送り状がスキーマに違反している場合(終了コード 1)

```bash
$ rdetoolkit validate invoice container/data/invoice/invoice.json --schema container/data/tasksupport/invoice.schema.json
✗ INVALID: container/data/invoice/invoice.json

Errors:
  1. Field: custom
     Type: required
     Message: 'toy_data1' is a required property

$ echo $?
1
```

ファイルがない場合(終了コード 2)

```bash
$ rdetoolkit validate invoice-schema /nonexistent/schema.json
Usage: rdetoolkit validate invoice-schema [OPTIONS] SCHEMA_PATH
Try 'rdetoolkit validate invoice-schema --help' for help.
╭─ Error ──────────────────────────────────────────────────────────────────────╮
│ Invalid value for 'SCHEMA_PATH': File '/nonexistent/schema.json' does not    │
│ exist.                                                                       │
╰──────────────────────────────────────────────────────────────────────────────╯

$ echo $?
2
```

メタデータの検証

```bash
rdetoolkit validate metadata-def container/data/tasksupport/metadata-def.json
rdetoolkit validate metadata container/data/meta/metadata.json --schema container/data/tasksupport/metadata-def.json
```

プロジェクト全体の検証

```bash
rdetoolkit validate all ./rde-project
```

表示されるパスは実際には絶対パスになります。

### CI での使用例

終了コードが 0 以外ならジョブが失敗するので、CI ではコマンドを実行するだけで検証できます。CI では `--strict --require-files` を付けると、警告と「何も検証しなかった」状態も失敗として扱えます。

```yaml title=".github/workflows/rde-validation.yml"
name: RDE Validation

on: [push, pull_request]

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install rdetoolkit
        run: pip install rdetoolkit

      - name: Validate the RDE project
        run: rdetoolkit validate all ./rde-project --strict --require-files
```

```yaml title=".gitlab-ci.yml"
validate:
  stage: test
  image: python:3.12
  script:
    - pip install rdetoolkit
    - rdetoolkit validate all ./rde-project --strict --require-files
```

## Python から検証する

検証の関数とクラスは `rdetoolkit.validation` にあります。検証に失敗すると、送り状では `InvoiceSchemaValidationError`、メタデータでは `MetadataValidationError` が送出されます。どちらも `rdetoolkit.exceptions` にあります。

| API | 内容 |
|---|---|
| `InvoiceValidator(schema_path)` | `invoice.schema.json` を読み込んで検証器を作る。`validate(path=...)` または `validate(obj=...)` で送り状を検証する |
| `invoice_validate(path, schema)` | `invoice.json` のファイルを検証する |
| `MetadataDefinitionValidator()` | `validate(path=...)` または `validate(json_obj=...)` で `metadata-def.json` を検証する |
| `metadata_validate(path)` | `metadata.json` のファイルを検証する |

### invoice.schema.json と invoice.json の検証

`InvoiceValidator` は作成時に `invoice.schema.json` 自体を検証し、`validate()` で送り状を検証します。スキーマ自体の検証は、ファイル名が `invoice.schema.json` のときに行われます。

```python title="validate_invoice.py"
import json
from pathlib import Path

from rdetoolkit.exceptions import InvoiceSchemaValidationError
from rdetoolkit.validation import InvoiceValidator

schema = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "https://rde.nims.go.jp/rde/dataset-templates/dataset_template_custom_sample/invoice.schema.json",
    "description": "RDEデータセットテンプレートサンプル固有情報invoice",
    "type": "object",
    "required": ["custom", "sample"],
    "properties": {
        "custom": {
            "type": "object",
            "label": {"ja": "固有情報", "en": "Custom Information"},
            "required": ["sample1"],
            "properties": {
                "sample1": {
                    "label": {"ja": "サンプル１", "en": "sample1"},
                    "type": "string",
                    "format": "date",
                    "options": {"unit": "A"},
                },
                "sample2": {
                    "label": {"ja": "サンプル２", "en": "sample2"},
                    "type": "number",
                    "options": {"unit": "b"},
                },
            },
        },
        "sample": {
            "type": "object",
            "label": {"ja": "試料情報", "en": "Sample Information"},
            "properties": {
                "generalAttributes": {
                    "type": "array",
                    "items": [
                        {
                            "type": "object",
                            "required": ["termId"],
                            "properties": {
                                "termId": {"const": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e"}
                            },
                        }
                    ],
                },
                "specificAttributes": {"type": "array", "items": []},
            },
        },
    },
}

data = {
    "datasetId": "1s1199df4-0d1v-41b0-1dea-23bf4dh09g12",
    "basic": {
        "dateSubmitted": "",
        "dataOwnerId": "0c233ef274f28e611de4074638b4dc43e737ab993132343532343430",
        "dataName": "test-dataset",
        "instrumentId": None,
        "experimentId": None,
        "description": None,
    },
    "custom": {"sample1": "2023-01-01", "sample2": 1.0},
    "sample": {
        "sampleId": "",
        "names": ["test"],
        "composition": None,
        "referenceUrl": None,
        "description": None,
        "generalAttributes": [
            {"termId": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e", "value": None}
        ],
        "specificAttributes": [],
        "ownerId": "de17c7b3f0ff5126831c2d519f481055ba466ddb6238666132316439",
    },
}

schema_path = Path("tasksupport/invoice.schema.json")
schema_path.parent.mkdir(parents=True, exist_ok=True)
schema_path.write_text(json.dumps(schema, ensure_ascii=False, indent=2), encoding="utf-8")

validator = InvoiceValidator(schema_path)
try:
    validator.validate(obj=data)
    print("バリデーション成功")
except InvoiceSchemaValidationError as error:
    print(error)
```

`custom.sample2` に数値でない値を入れると、次のエラーになります。

```text
Error in validating invoice.json:
1. Field: custom.sample2
   Type: type
   Context: 'abc' is not of type 'number'
```

### invoice.schema.json のエラーの読み方

`invoice.schema.json` 自体に問題があると、`InvoiceValidator` の作成時に `InvoiceSchemaValidationError` が送出されます。メッセージには、エラーの原因になったフィールド、エラーの種類、内容が表示されます。

```text
Validation Errors in invoice.schema.json. Please correct the following fields
1. Field: required.1
   Type: literal_error
   Context: Input should be 'custom' or 'sample'
```

この例は `required` に `custom` と `sample` 以外の値が書かれていることを示しています。

よくある誤りに、`properties` に `sample` を定義しているのに `required` に含めていないものがあります。この場合は次のエラーになります。

```text
Validation Errors in invoice.schema.json. Please correct the following fields
1. Field:
   Type: value_error
   Context: Value error, sample is required but is None
```

```json title="問題のあるスキーマ"
{
    "required": ["custom"],
    "properties": {
        "custom": { "...": "..." },
        "sample": { "...": "..." }
    }
}
```

```json title="修正後のスキーマ"
{
    "required": ["custom", "sample"],
    "properties": {
        "custom": { "...": "..." },
        "sample": { "...": "..." }
    }
}
```

### 試料情報の検証

ローカルで構造化処理を開発する場合、`invoice.json`(送り状)を事前に用意します。試料情報を書く場合、次の 2 つのどちらかになります。

#### 1. 試料情報を新規に追加する場合

`sample` の `sampleId`、`names`、`ownerId` が必須です。

```json title="新規試料情報"
"sample": {
    "sampleId": "de1132316439",
    "names": ["test"],
    "composition": null,
    "referenceUrl": null,
    "description": null,
    "generalAttributes": [
        {"termId": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e", "value": null}
    ],
    "specificAttributes": [],
    "ownerId": "de17c7b3f0ff5126831c2d519f481055ba466ddb6238666132316439"
}
```

#### 2. 既存の試料情報を参照する場合

`sample` の `sampleId` が必須です。

```json title="既存試料情報参照"
"sample": {
    "sampleId": "de1132316439",
    "names": [],
    "composition": null,
    "referenceUrl": null,
    "description": null,
    "generalAttributes": [
        {"termId": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e", "value": null}
    ],
    "specificAttributes": [],
    "ownerId": "de17c7b3f0ff5126831c2d519f481055ba466ddb6238666132316439"
}
```

どちらも満たさない場合は、次のようなエラーになります。

```text title="試料情報のエラーの例"
Error in validating system standard field.
Please correct the following fields in invoice.json
Field: sample
Type: anyOf
Context: {'sampleId': '', 'names': 'test', 'generalAttributes': [...], 'specificAttributes': [], 'ownerId': ''} is not valid under any of the given schemas
```

`basic` の項目に過不足や不正な値がある場合も、同じ形式のエラーになります。

```text title="基本情報のエラーの例"
Error in validating system standard field.
Please correct the following fields in invoice.json
Field: basic.dataOwnerId
Type: pattern
Context: String does not match expected pattern
```

### metadata-def.json と metadata.json の検証

```python title="validate_metadata.py"
from rdetoolkit.exceptions import MetadataValidationError
from rdetoolkit.validation import MetadataDefinitionValidator, metadata_validate

try:
    MetadataDefinitionValidator().validate(path="data/tasksupport/metadata-def.json")
    metadata_validate("data/meta/metadata.json")
    print("バリデーション成功")
except MetadataValidationError as error:
    print(error)
```

たとえば `schema` と英語名がない定義は、次のエラーになります。

```text
Validation Errors in metadata-def.json. Please correct the following fields
1. Field: x.name.en
   Type: missing
   Context: Field required
2. Field: x.schema
   Type: missing
   Context: Field required
```

## 開発時の進め方

- スキーマファイル(`invoice.schema.json`、`metadata-def.json`)を先に検証し、その後でデータファイル(`invoice.json`、`metadata.json`)を検証します。
- `rdetoolkit validate all --strict --require-files` を CI で実行して、ファイルを変更するたびに検証します。
- 構造化処理を実行する前に `rdetoolkit run REF --validate-only` で、設定と送り状が通ることを確かめます。
- 終了コード 1(データやスキーマの問題)と 2(引数やファイルの問題)を区別して対処します。

## 次のステップ

- [スキーマファイル](/rdetoolkit/usage/metadata_definition_file): スキーマの書式を調べる
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling): 実行時のエラーコードを扱う
- [エラーカタログ](/rdetoolkit/reference/error-catalog): 4001 から 4004 までのエラーの対処を調べる
- [API リファレンス](/rdetoolkit/api): `rdetoolkit.validation` の詳細
