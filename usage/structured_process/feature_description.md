---
title: データタイル説明欄への自動転記とは
slug: usage/structured_process/feature_description
sidebar:
  label: データタイル説明欄の自動転記
---

このページでは、メタデータの値をデータタイルの説明欄(`invoice.json` の `basic.description`)へ自動で書き足す機能と、その設定方法を説明します。測定条件などを RDE のデータ一覧で見えるようにしたい人が対象です。転記する項目は `metadata-def.json` で選びます。説明欄を flow で自分で組み立てたい場合は、[flow で説明欄を書く](#flow-で説明欄を書く)を読んでください。

## 課題と背景

データセットの説明文を手で書くと、次のような手間や抜けが起きます。

- データセットごとに説明文を書く必要がある
- 重要なメタデータが説明欄に反映されない
- 同じ情報を複数の場所に記入することになる
- データセットの概要を一覧で把握しにくい

自動転記を使うと、`metadata-def.json` で印を付けた項目が、構造化処理の結果から説明欄へ書き込まれます。

## 主要コンセプト

### 自動転記の仕組み

```mermaid
flowchart LR
    A[metadata-def.json] --> B[_feature が true の項目]
    C[meta/metadata.json] --> D[実際の値]
    B --> E[説明欄の更新]
    D --> E
    E --> F[invoice/invoice.json の basic.description]
```

転記は Runner が行います。`@flow`（または v1 形式のコールバック）の処理が終わった後、タイルごとの成果物処理の最後の段で実行されます。成果物処理の順序はモードごとに決まっていて、どのモードでも説明欄の更新が最後です。

| モード | 成果物処理の順序 |
|--------|------------------|
| invoice / SmartTable | サムネイル → 構造化 invoice の保存 → マジック変数 → 説明欄 |
| MultiDataTile / ExcelInvoice | マジック変数 → サムネイル → 構造化 invoice の保存 → 説明欄 |
| RDEフォーマット | サムネイル → 説明欄 |

そのため、ユーザーの処理の中で `meta/metadata.json` を書き出しておけば、その値が説明欄に反映されます。

### 設定可能な項目

`metadata-def.json` の各項目で、次のキーを使います。

| 設定項目 | 説明 | 必須 |
|----------|------|------|
| `"_feature": true` | 説明欄に転記する項目の印 | ○ |
| `"name"` の `"ja"` | 説明欄に表示する名前 | ○ |
| `"unit"` | 名前の後ろに括弧書きで付ける単位 | - |

### 表示ルール

- `_feature: true` が設定された項目だけを転記します。
- `metadata.json` の `constant` にその項目があればその値を使います。なければ `variable` の各行から値を集め、1つならその値、複数なら `[A,B,C]` の形で書きます。
- `metadata.json` にない項目と、値が `null` の項目は書きません。空文字の値は `名前:` のように書かれます。
- `metadata-def.json` に書かれた順に並べます。
- 1項目1行で、`名前(単位):値` の形式です。単位がなければ `名前:値` です。
- 既存の説明文がある場合は、その後ろに改行して追記します。

### 有効・無効の切り替え

この機能は設定ファイルの `system.feature_description` で切り替えます。既定値は `true` です。

```yaml title="rdeconfig.yaml"
system:
  feature_description: false
```

転記の処理で起きたエラーは v1 と同じく無視されます。説明欄は付加情報であり、成果物ではないためです。ただし、実行の中断（エラーコード 3004）は無視されません。

## 設定方法

### 1. metadata-def.jsonでの設定

説明欄に表示したい項目に `"_feature": true` を追加します。

```json title="metadata-def.json"
{
    "length": {
        "name": {
            "ja": "長さ",
            "en": "length"
        },
        "schema": {
            "type": "number"
        },
        "unit": "nm",
        "_feature": true
    },
    "weight": {
        "name": {
            "ja": "重さ",
            "en": "weight"
        },
        "schema": {
            "type": "number"
        },
        "unit": "g",
        "_feature": true
    },
    "height": {
        "name": {
            "ja": "高さ",
            "en": "height"
        },
        "schema": {
            "type": "number"
        },
        "unit": "nm"
    }
}
```

### 2. 構造化処理での値の設定

`@flow` の中で、組み込みノード `save_meta` を使って `meta/metadata.json` を書き出します。`save_meta` は `Metadata` の `custom` の各値を、RDE の `metadata.json` 形式（`constant` / `variable`）で保存します。

```python title="main.py"
from rdetoolkit import flow
from rdetoolkit.nodes import save_meta
from rdetoolkit.types import InputPaths, Metadata, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadata = Metadata(custom={
        "length": 100,
        "weight": 250,
        "height": 50,  # _feature がないので説明欄には出ない
    })
    save_meta(metadata, out)
```

```bash
rdetoolkit run main:pipeline
```

:::note[build_meta で値の型を変換する]
`metadata-def.json` に従って値の型を変換してから `Metadata` を作るには、組み込みノード `build_meta` を使います。

```python
from rdetoolkit.nodes import build_meta

metadata = build_meta(values, paths.tasksupport / "metadata-def.json")
```

`build_meta` は既定で、値が `None` の項目と空文字の項目を `metadata.json` に含めません。そのため、これらの項目は説明欄にも出ません。
:::

### 3. 表示結果の確認

元の説明欄が空の場合、`invoice/invoice.json` の `basic.description` は次のようになります。

```text
長さ(nm):100
重さ(g):250
```

## 実践的な使用例

### 複数データ型の設定

```json title="metadata-def.json"
{
    "experiment_id": {
        "name": {
            "ja": "実験ID",
            "en": "Experiment ID"
        },
        "schema": {
            "type": "string"
        },
        "_feature": true
    },
    "temperature": {
        "name": {
            "ja": "温度",
            "en": "Temperature"
        },
        "schema": {
            "type": "number"
        },
        "unit": "°C",
        "_feature": true
    },
    "is_validated": {
        "name": {
            "ja": "検証済み",
            "en": "Validated"
        },
        "schema": {
            "type": "boolean"
        },
        "_feature": true
    }
}
```

### 条件付きメタデータ生成

`@flow` は通常の Python として実行されるので、`if` で値を出し分けられます。値を入れなかった項目は説明欄に出ません。

```python title="main.py"
import json

from rdetoolkit import flow
from rdetoolkit.nodes import save_meta
from rdetoolkit.types import InputPaths, Metadata, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    data = json.loads(paths.rawfiles[0].read_text(encoding="utf-8"))
    metadata = Metadata(custom={
        "experiment_id": data.get("id", "未設定"),
        "temperature": data.get("temp", 25),
    })
    if data.get("validated"):
        metadata.set("is_validated", True)
    save_meta(metadata, out)
```

## flow で説明欄を書く

説明欄の文章を flow の中で組み立てたい場合は、組込ノード `describe_features(invoice, metadata, metadef_path)` を使います。Runner が flow の後に行う転記と同じ書式で、`_feature` の項目を `basic.description` に書き足した新しい `InvoiceData` を返します。元の `invoice` は変更しません。`metadata` には `build_meta` が返した `Metadata` か、`metadata.json` の内容(`constant` と `variable` を持つ辞書)を渡します。

このノードで説明欄を書いて保存する場合は、設定ファイルで `system.feature_description: false` にしてください。`true` のままだと、Runner が保存された `invoice.json` に同じ行をもう一度書き足します。

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  feature_description: false
```

```python title="modules/process.py"
from rdetoolkit import flow
from rdetoolkit.nodes import build_meta, describe_features, save_invoice, save_meta
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    metadef = paths.tasksupport / "metadata-def.json"
    meta = build_meta({"temperature": "300"}, metadef)
    save_meta(meta, out)
    save_invoice(describe_features(invoice, meta, metadef), out)
```

`metadata-def.json` の `temperature` が `"unit": "K"` と `"_feature": true` を持ち、元の説明欄が `measured in lab A` なら、保存される `basic.description` は次のようになります。

```text
measured in lab A
温度(K):300
```

`describe_features` を呼んだ後で、さらに文章を書き足すこともできます。返された `InvoiceData` の `raw["basic"]["description"]` を書き換えてから `save_invoice` で保存してください。

## トラブルシューティング

### 説明欄に表示されない場合

次のスクリプトで、`_feature` を付けた項目に値があるかを確認できます。

```python title="check_feature.py"
import json
from pathlib import Path


def check_feature_settings(metadata_def_path: Path, metadata_path: Path) -> None:
    schema = json.loads(metadata_def_path.read_text(encoding="utf-8"))
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    constant = metadata.get("constant", {})
    variable = metadata.get("variable", [])

    for key, definition in schema.items():
        if not definition.get("_feature"):
            print(f"{key}: 転記対象外")
        elif key in constant or any(key in row for row in variable):
            print(f"{key}: 転記対象")
        else:
            print(f"{key}: metadata.json に値がありません")


check_feature_settings(
    Path("data/tasksupport/metadata-def.json"),
    Path("data/meta/metadata.json"),
)
```

### よくある問題と解決方法

| 問題 | 原因 | 解決方法 |
|------|------|----------|
| 項目が表示されない | `_feature: true` が未設定 | `metadata-def.json` に追加する |
| 項目が表示されない | `metadata.json` に値がない | 処理の中で `save_meta` で値を保存する |
| 何も転記されない | `system.feature_description` が `false` | 設定ファイルで `true` にするか、キーを削除する |
| 同じ行が 2 回書かれる | flow で `describe_features` を使い、`system.feature_description` が `true` のまま | 設定ファイルで `false` にする |
| ローカルで実行するたびに行が増える | invoice モードでは、タイル 0 の `invoice.json` が入力の `data/invoice/invoice.json` そのものなので、前回の結果に書き足される | 実行の前に `data/invoice/invoice.json` を元の内容に戻す |
| 単位が表示されない | `unit` が未設定 | `metadata-def.json` に `unit` を追加する |

## 次のステップ

- [メタデータ定義ファイル](/rdetoolkit/usage/metadata_definition_file)でスキーマ設計を学ぶ
- [設定ファイル](/rdetoolkit/user-guide/config)で `system` の設定項目を確認する
- [マジック変数](/rdetoolkit/usage/config/magic_variable)で invoice への値の埋め込みを確認する
