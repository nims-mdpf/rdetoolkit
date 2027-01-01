---
title: マジック変数で送り状の値を自動で埋める
slug: usage/config/magic_variable
sidebar:
  label: マジック変数
---

マジック変数は、送り状（invoice）のデータ名や説明に書いた `${filename}` のような式を、構造化処理の実行時に入力ファイル名や送り状・メタデータの値へ置き換える機能です。このページはデータ名を手で書かずに自動で揃えたい人に向けて、v2 の flow の入口（`rdetoolkit run REF`、`run(flow=...)`）での使い方と、v1 のコールバック入口との違いを説明します。

大量のデータを登録すると、データ名にファイル名や実験 ID を毎回手で書くのは手間がかかり、書き間違いも起きます。送り状に式を 1 つ書いておけば、Runner がタイル（flow を 1 回呼ぶ単位）ごとに値を埋めます。

## 最短の使い方

flow の入口では、送り状の `basic.dataName` に `${...}` を書くだけで置換が有効になります。ただし、設定ファイルに `system.magic_variable: false` と書いてあると置換されません（[後述](#置換を有効にする無効にする)）。

```json title="data/invoice/invoice.json（抜粋）"
{
  "basic": {
    "dataName": "${invoice:custom:toy_data1}_${filename}"
  },
  "custom": {
    "toy_data1": "2023-01-01"
  }
}
```

`data/inputdata/` に `sample.csv` を 1 つ置いて、flow を実行します。`modules.processing:pipeline` の部分は自分の flow の `モジュール:関数` に置き換えてください。

```bash
rdetoolkit run modules.processing:pipeline
```

実行後の `data/invoice/invoice.json` は次のようになります。

```json title="実行後の data/invoice/invoice.json（抜粋）"
{
  "basic": {
    "dataName": "2023-01-01_sample.csv"
  }
}
```

![magic_filename](/rdetoolkit/blume-assets/content/img/magic_filename.svg)

ローカルで試すときは、RDE の登録画面で入力する代わりに `data/invoice/invoice.json` に式を書いてください。

## 置換されるフィールド

flow の入口で置換されるのは、値が文字列の `basic.dataName` と `basic.description` の 2 つだけです。どちらも `${` を含むときだけ式として読み、含まない文字列はそのまま残します。それ以外のフィールド、オブジェクト、配列は変更しません。送り状全体を再帰的に置換する機能ではありません。

`basic.description` は、置換の後で[説明欄への自動転記](/rdetoolkit/usage/structured_process/feature_description)が追記することがあります。

## 使える式

| 式 | 入る値 |
| --- | --- |
| `${filename}` | そのタイルの入力ファイルの名前（拡張子を含む）。タイルの入力ファイルがちょうど 1 つのときだけ使えます |
| `${invoice:basic:<キー>}` | 元の送り状の `basic.<キー>` |
| `${invoice:custom:<キー>}` | 元の送り状の `custom.<キー>` |
| `${invoice:sample:names}` | 元の送り状の `sample.names` のうち空でない文字列を、順序を保って `_` で連結した値 |
| `${invoice-original:basic:<キー>}` | `invoice:` と同じく元の送り状を参照します。参照元を明示したいときに使います。`custom` と `sample:names` も同じ形で書けます |
| `${invoice-current:basic:<キー>}` | 置換の直前の、そのタイルの送り状を参照します。`custom` と `sample:names` も同じ形で書けます |
| `${metadata:constant:<キー>}` | そのタイルの `meta/metadata.json` にある `constant.<キー>.value` |

元の送り状は、Runner がタイルを作る前に読み取った送り状です。SmartTable モードのように行ごとに送り状を作るモードでは、`invoice:` は元の送り状を、`invoice-current:` はその行の値を反映した送り状を指します。

`metadata:variable:<キー>` のように、表にない参照元やセクションは使えません。

### `${filename}` が使えるのは入力ファイルが 1 つのときだけ

`${filename}` は、タイルの入力ファイル（`paths.rawfiles`）がちょうど 1 つのときに、そのファイル名になります。0 個や 2 個以上のときに `${filename}` を書くと、エラー 4010 になります。Invoice モードで `inputdata/` に複数のファイルを置いた場合は、1 タイルに複数のファイルが入るので注意してください。`${filename}` を書いていなければ、入力ファイルの数は問題になりません。

SmartTable モードで Runner が行ごとに作る CSV は入力ファイルに数えません。

### メタデータの定数は flow の出力から読む

置換は flow の実行後に行います。そのため `${metadata:constant:<キー>}` には、flow が書き出した `meta/metadata.json` の値が入ります。flow が `metadata.json` を書かなかった場合や、キーがない場合はエラー 4010 になります。

## 式の書き方の規則

- 式の前後の空白は無視します（`${ filename }` は `${filename}` と同じ）。式の内側の空白、余分な区切り、空のキー、入れ子の式はエラーになります。
- キーに使えるのは、Unicode の文字と数字、`_`、`-` です。ドット、スラッシュ、角括弧によるたどり（`custom:a.b` など）はできません。
- `$${filename}` と書くと、置換せずに `${filename}` という文字列を残します。式の外にある普通の波括弧（`{x}` など）はそのまま残ります。
- 閉じていない `${` はエラーです。

長さには次の上限があります。

| 対象 | 上限 |
| --- | --- |
| 1 つのフィールドに書けるテンプレート | 16,384 文字、式 128 個まで |
| 置換後の 1 つのフィールド | 16,384 文字まで |
| 置換後の `basic.dataName` | 1〜4,096 文字。制御文字は使えません |

`invoice.schema.json` でさらに厳しい制約を付けることもできます。

## 値が見つからないときの扱い

既定では、値が見つからない式はエラー 4010 になり、そのタイルは失敗します。参照元がない、キーがない、値が `null`、空文字、空のリストのどれも、理由を区別したうえでエラーにします。

値がないことを許したい場合は、`custom.interpolation.missing` に `omit` を指定します。値のない式は空になり、両側が `_` のときは `_` が 1 つにまとまります。

```yaml title="rdeconfig.yaml"
custom:
  interpolation:
    missing: omit
```

このとき `A_${invoice:custom:lot}_B` は、`custom.lot` がなければ `A_B` になります。参照した値そのものに含まれる `_` は削りません。置換の結果 `dataName` が空になった場合は、`omit` でもエラー（4007）です。

値の文字列への変換は次のとおりです。

- 数値と真偽値は、そのまま文字列にします（`0` は `0`、`false` は `False`）。
- `sample.names` は空でない文字列だけを `_` で連結します。文字列以外の要素があるとエラーです。
- オブジェクトとリストは置換できず、エラーになります。
- 値の Unicode 文字は正規化せずにそのまま使います。パスのように見える値も文字列として扱い、ファイルとして開くことはありません。

## 置換を有効にする・無効にする

flow の入口では、`system.magic_variable` の書き方で動作が変わります。

| `system.magic_variable` | 動作 |
| --- | --- |
| 書かない（既定） | 自動。`${` を含むフィールドだけを置換します |
| `true` | 有効 |
| `false` | 無効。式を含めて文字列をそのまま残します |

無効のときに対象フィールドに式が残っていると、Runner はイベントログに警告（コード 1102、`Field basic.dataName interpolation disabled at tile 0.` など）を記録します。

`custom.interpolation` を使うと、方針と欠損値の扱いを明示できます。

```yaml title="rdeconfig.yaml"
custom:
  interpolation:
    policy: auto     # auto | enabled | disabled
    missing: error   # error | omit
```

`custom.interpolation` に書けるのは `policy` と `missing` だけです。ほかのキーを書いた場合や、`system.magic_variable` と `policy` が食い違う場合（`magic_variable: true` と `policy: disabled` など）は、flow を呼ぶ前にエラー 4009 で失敗します。

:::warning[`magic_variable: false` と書いた設定では置換されません]
`rdetoolkit new config` が作る `rdeconfig.yaml` や、v1 から使ってきた設定には、`magic_variable: false` が明示されていることがよくあります。flow の入口ではこれが「無効」の指定になり、`${...}` はそのまま残ります。自動の置換を使うなら、この行を削除してください。
:::

## 置換が行われる時点

置換は、Runner が flow の実行後に行う後処理の 1 つです。flow の中で `invoice/invoice.json` や `InvoiceData` を読むと、まだ `${filename}` などの式が入っています。置換後の値が必要な処理は flow に書かず、Runner に任せてください。

後処理の順番はモードで決まっていて、v1 と同じです。

| モード | 後処理の順番 |
| --- | --- |
| Invoice、SmartTable | サムネイル → 送り状の `structured/` への保存 → マジック変数 → 説明欄への転記 |
| ExcelInvoice、MultiDataTile | マジック変数 → サムネイル → 送り状の `structured/` への保存 → 説明欄への転記 |
| RDEFormat | サムネイル → 説明欄への転記（マジック変数は行わない） |

SmartTable モードでは行ごとのタイルで置換します。`smarttable.save_table_file: true` で元のテーブルを登録するタイルでは、flow も置換も行いません。

## 置換に失敗したとき

置換に関するエラーコードは 3 つです。

| コード | 名前 | 起きる条件 |
| --- | --- | --- |
| 4009 | `InvalidMagicExpression` | 式の書き方が誤っている。`custom.interpolation` の指定が不正 |
| 4010 | `MissingMagicSource` | 参照した値が見つからない。`${filename}` でタイルの入力ファイルが 1 つでない |
| 4007 | `InvalidMagicOutput` | 置換後の値が `invoice.schema.json` や長さの上限、`dataName` の規則を満たさない |

たとえば `${invoice:custom:nokey}` のように存在しないキーを書くと、`data/job.failed` は次のようになります。

```text title="data/job.failed"
ErrorCode=4010
ErrorMessage=basic.dataName at tile 0: missing_key from invoice.custom.nokey Remediation: Provide the requested invoice/metadata field or exactly one raw file for filename; use custom.interpolation.missing=omit only for intentionally absent values.
```

置換後の送り状は `invoice.schema.json` で検証してから一度に置き換えます。式、検証、書き込みのどれかが失敗すると、そのタイルの `invoice.json` は変更されず、式が残ったままになります。

ただし、守られるのは `invoice.json` だけです。flow が書いたファイル（`meta/metadata.json`、`structured/` の下など）と、置換より前の後処理の成果物は残ります。Invoice と SmartTable では、置換より前に送り状を `structured/` に保存するため、そこには式のままの値が入ります。`job.failed` が書かれるのは実行全体が `failed` のときだけで、`execution.on_iteration_error: continue` で一部のタイルだけ失敗した `partial` の実行では書かれません。どのタイルが失敗したかは、実行レポートか `rdetoolkit report explain data/logs/run_report_<run_id>.json` で確認できます。

原因を直したら、何も消さずに同じ data ディレクトリで再実行してください。再実行は新しい run ID で記録され、実行したタイルの送り状と成果物を書き直します。前の実行の `job.failed` は成功しても消えないので、結果は最新の実行レポートで確かめてください。

## 実行する前に確かめる

`rdetoolkit run REF --validate-only` は、元の送り状にある式の書き方を検査します。書き方が誤っていれば終了コード 1 で失敗します。値の解決はタイルごとに実行時に行うので、この段階では確かめません。

```text
Validation failed: Field basic.dataName: Expression key must be a direct name without whitespace or traversal syntax at offset 2. Remediation: Use filename, invoice:basic/custom:field, invoice:sample:names, or metadata:constant:key inside ${...}; use $${...} for a literal. Check the reported character offset and parser limits.
```

`--explain` を付けると、ファイルを書かず、flow も呼ばずに、計画したタイルごとの置換の見込み（`magic_preview`）を表示します。たとえば入力ファイルが 2 つあるのに `${filename}` を書いた場合は次のようになります。

```bash
rdetoolkit run modules.processing:pipeline --validate-only --explain
```

```text
Magic preview: previewed (pre_flow_snapshot)
  previewed (pre_flow_snapshot): 1 tile(s)
  tile 0 basic.dataName: unavailable [4010] filename_not_unique. Remedy: Provide the requested invoice/metadata field or exactly one raw file for filename; use custom.interpolation.missing=omit only for intentionally absent values.
  Checked: syntax, source_resolution, normalization, output_limits
  Not checked: invoice_schema, invoice_standard_checks, flow_side_effects
```

`--explain` は問題を見つけても終了コード 0 で終わります。表示を読んで判断してください。全体の状態は `previewed`、`disabled`（設定で無効）、`deferred`、`no_templates`、`not_applicable`（RDEFormat）のどれかです。メタデータの式は flow が `metadata.json` を作るまで値がないため、常に `deferred` になります。SmartTable と ExcelInvoice では送り状を表の行から作るため、タイルも全体も `deferred` になります。`--format json` を付けると、同じ内容を JSON で受け取れます。

プレビューは送り状のスキーマ検証や flow による変更を見ません（`Not checked` に出る項目）。プレビューで問題がなくても、登録が成功するとは限りません。

ファイルを一切書かずに Python から確かめたい場合は、`rdetoolkit.domain.magic` を使います。

```python title="preview.py"
from pathlib import Path

from rdetoolkit.domain.magic import ResolutionContext, preview_invoice, resolve_invoice

context = ResolutionContext.from_sources(
    original_invoice={"custom": {"batch": "B-1"}},
    current_invoice={"basic": {"dataName": "${invoice:custom:batch}_${filename}"}},
    rawfiles=(Path("sample.csv"),),
)
print(resolve_invoice(context)["basic"]["dataName"])  # B-1_sample.csv
for diagnostic in preview_invoice(context).diagnostics:
    print(diagnostic.expression, diagnostic.status)    # invoice:custom:batch resolved など
```

`preview_invoice` は値を含まない診断だけを返します。`resolve_invoice` は置換後の送り状を返し、失敗すると 4009 / 4010 / 4007 の `RdeValidationError` を送出します。

## v1 のコールバック入口での挙動

`run(custom_dataset_function=...)` と `rdetoolkit run --legacy` では、v1 と同じ置換を行います。このページの v2 の補間仕様は適用されません。

- `system.magic_variable: true` を書いたときだけ置換します。既定は `false` です。
- 置換されるのは `basic.dataName` だけで、`basic.description` は置換しません。
- 使える式は `${filename}`、`${invoice:basic:<キー>}`、`${invoice:custom:<キー>}`、`${invoice:sample:names}`、`${metadata:constant:<キー>}` です。`invoice-original:`、`invoice-current:`、`$${...}` のエスケープは使えません。
- `${filename}` には、タイルの入力ファイルのうち名前順で最初のファイルの名前が入ります。ファイルが複数あってもエラーになりません。
- `invoice:` の値は `invoice_org`（Runner が実行の最初に確保した元の送り状）から読みます。
- 値が `null` や空文字のときは、警告をログに記録して、その式を飛ばします。そのとき `__` のような連続したアンダースコアは 1 つにまとめます。
- 存在しないキーや未対応の式は失敗になり、`job.failed` にはエラーコード 1 が書かれます。

```text title="data/job.failed"
ErrorCode=1
ErrorMessage=Field 'custom.nokey' is missing for magic variable 'invoice:custom:nokey'
```

置換の順番（後処理の表）はどちらの入口でも同じです。

## 次のステップ

- [設定ファイル](/rdetoolkit/user-guide/config)で `system.*` と `custom` の書き方を確認する
- [データタイル説明欄の自動転記](/rdetoolkit/usage/structured_process/feature_description)
- [スキーマファイル](/rdetoolkit/usage/metadata_definition_file)でメタデータの定義を確認する
- [エラーカタログ](/rdetoolkit/reference/error-catalog)で 4007、4009、4010 の対処を調べる
