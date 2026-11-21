---
title: Magic Variable機能とは
slug: usage/config/magic_variable
sidebar:
  label: マジック変数
---

## 目的

Magic Variable (マジック変数) は、送り状のデータ名などに書いた `${filename}` のような変数を、ファイル名や送り状・メタデータの値に自動で置き換える機能です。このページでは、使える変数、有効にする方法、v2 の Runner のどの段階で置換されるかを説明します。

## 課題と背景

構造化処理では、次のような手間がありました。

- メタデータやデータ名にファイル名を手で書く必要があった
- 複数のデータで同じファイル名を正確に書くのが難しかった
- 大量のファイルを登録すると作業時間が増えた

これを解決するために Magic Variable 機能が作られました。

## Magic Variable の使い方

RDE にデータを登録するとき、送り状のデータ名 (拡張モードではデータタイル名) に下の表の変数を書くと、構造化処理の中で規則に従って値が置き換わります。

ローカルでテストする場合は、`invoice/invoice.json` に変数を書いておいてください (後述)。

![magic_filename](../../img/magic_filename.svg)

## サポートされる変数

| 変数名 | 説明 | 例 |
| --- | --- | --- |
| `${filename}` | 拡張子を含んだ元のファイル名 | `${filename}` → `sample.csv` |
| `${invoice:basic:<field>}` | `invoice_org` の `basic` の値 | `${invoice:basic:experimentId}` → `EXP-42` |
| `${invoice:custom:<field>}` | `invoice_org` の `custom` の値 | `${invoice:custom:batch}` → `B-9` |
| `${invoice:sample:names}` | `sample.names` のうち空でない文字列を `_` で連結 | `["alpha", "", "beta"]` → `alpha_beta` |
| `${metadata:constant:<field>}` | タイルの `meta/metadata.json` の `constant.<field>.value` の値 | `${metadata:constant:project_code}` → `PRJ01` |

`metadata:variable:<field>` は実行時に値が変わるため、Magic Variable では使えません。

`${filename}` には、そのタイルの入力ファイルのうち名前順で最初のファイルの名前が入ります。タイルに複数のファイルがある場合 (Invoice モードで `inputdata` に複数のファイルを置いた場合など) は注意してください。

### 送り状の変数を指定する場合

送り状の値は、常に `invoice_org` (Runner が実行の最初に確保した元の送り状) から読みます。ユーザーが入力した値がそのまま使われます。

- `basic` では `experimentId` や `dateSubmitted` などを使えます。
- `custom` では `invoice.schema.json` で定義した任意のキーを使えます。
- `sample.names` は空でない要素だけを `_` で連結します。配列が空の場合はエラーになります。

### メタデータの定数を指定する場合

`${metadata:constant:<field>}` は、タイルの `meta/metadata.json` に保存された `constant` の値を参照します。置換は `@flow` 関数の実行後に行われるため、flow で `meta/metadata.json` を書き出しておけば、その値を参照できます。ファイルやキーがない場合はエラーになります。

## 設定方法

### 1. 設定ファイルで有効にする

`system.magic_variable` を `true` にします。既定値は `false` です。v1 形式の `data/tasksupport/rdeconfig.yaml` でも、v2 形式のプロジェクト直下の `rdeconfig.yaml` でも同じキーです。

```yaml title="rdeconfig.yaml"
system:
  magic_variable: true
```

### 2. 送り状に変数を書く

複数の変数を組み合わせられます。

```json title="invoice.json"
{
  "basic": {
    "experimentId": "EXP-42",
    "dataName": "${invoice:basic:experimentId}_${metadata:constant:project_code}_${invoice:sample:names}_${filename}"
  },
  "custom": {
    "batch": "B-9"
  },
  "sample": {
    "names": ["alpha", "", "beta"]
  }
}
```

### 3. 処理結果を確認する

`meta/metadata.json` に `{"constant": {"project_code": {"value": "PRJ01"}}}` があり、入力ファイルが `sample.csv` の場合、タイルの `invoice/invoice.json` は次のように置き換わります。

```json title="処理後の invoice.json"
{
  "basic": {
    "experimentId": "EXP-42",
    "dataName": "EXP-42_PRJ01_alpha_beta_sample.csv"
  },
  "custom": {
    "batch": "B-9"
  },
  "sample": {
    "names": ["alpha", "", "beta"]
  }
}
```

値が空文字のときは警告をログに記録して、その変数の置換を飛ばします。このとき `__` のような連続したアンダースコアは自動で抑制されます。

## Runner のどの段階で置換されるか

v2 では、Magic Variable の置換は Runner が `@flow` 関数の実行後に行う後処理の 1 つです。flow の中で `invoice/invoice.json` や `InvoiceData` を読むと、まだ置換前の値 (`${filename}` など) が入っています。置換後の値が必要な処理は flow に書かず、Runner に任せてください。

後処理の順番はモードごとに決まっていて、v1 と同じです。

| モード | 後処理の順番 |
| --- | --- |
| Invoice、SmartTableInvoice | サムネイル → 送り状の `structured/` への保存 → Magic Variable → 説明欄への転記 |
| ExcelInvoice、MultiDataTile | Magic Variable → サムネイル → 送り状の `structured/` への保存 → 説明欄への転記 |
| RDEFormat | サムネイル → 説明欄への転記 (Magic Variable は行わない) |

## 置換に失敗したとき

存在しないフィールドを参照するなど、変数を解決できない場合は `StructuredError` になり、そのタイルは失敗します。`job.failed` にはエラーコード 1 とメッセージが書かれます。

```text title="data/job.failed"
ErrorCode=1
ErrorMessage=Field 'custom.missing' is missing for magic variable 'invoice:custom:missing'
```

送り状ファイルが読めないなど、`StructuredError` 以外の理由で送り状の後処理 (`structured/` への保存、Magic Variable、説明欄への転記) が失敗した場合は、`ErrorCode=3006` (`InvoiceArtifactFailed`) になります。flow 自体は成功しています。対処法は[エラーカタログ](/reference/error-catalog)を参照してください。

## v1 入口で変わらないこと

v1 形式のコールバック (`run(custom_dataset_function=...)`) でも、使える変数、設定、置換の順番は同じです。置換はコールバックの実行後に行われます。

## 次のステップ

- [設定ファイル](/user-guide/config)で `system.*` の設定を確認する
- [データタイル説明欄の自動転記](/usage/structured_process/feature_description)
- [スキーマファイル](/usage/metadata_definition_file)でメタデータの定義を確認する
