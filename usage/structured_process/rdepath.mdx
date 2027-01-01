---
title: 構造化処理中のディレクトリパスのアクセス
slug: usage/structured_process/rdepath
sidebar:
  label: ディレクトリパスのアクセス
---

このページでは、flow の中で入力ファイルの場所と出力先のパスを得る方法を説明します。v2 では入力側のパスを `InputPaths`、出力側のパスを `OutputContext` で受け取ります。どちらも flow の引数に型注釈を書くだけで、Runner がデータタイルごとに渡します。

## 基本形

```python title="modules/process.py"
from rdetoolkit import flow
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    for source in paths.rawfiles:
        df = read_csv_with_header(source)
        save_csv(df, out, f"{source.stem}.csv")
```

引数名は自由ですが、`paths` と `out` を推奨しています。Runner は型注釈で引数を判定します。仕組みは[予約型と依存性注入](/rdetoolkit/concepts/reserved-types)を参照してください。

## InputPaths: 入力側のパス

`InputPaths` は現在のデータタイルの入力側のパスをまとめた読み取り専用のオブジェクトです(`rdetoolkit.types.InputPaths`)。

| フィールド | 型 | 内容 |
|---|---|---|
| `inputdata` | `Path` | 入力データのディレクトリ(`data/inputdata`) |
| `invoice` | `Path` | 入力側の送り状のディレクトリ(`data/invoice`) |
| `tasksupport` | `Path` | `metadata-def.json` などの補助ファイルのディレクトリ(`data/tasksupport`) |
| `rawfiles` | `tuple[Path, ...]` | 現在のデータタイルで処理する入力ファイル |
| `smarttable_rawfile` | `Path \| None` | SmartTable モードで、現在の行から作られた CSV。それ以外のモードでは `None` |
| `invoice_org` | `Path \| None` | 実行を始めたときの元の送り状。場所はモードで違う(下記)。読み取り専用の入力で、処理中に書き込むことはサポートしません |
| `raw` | `Path \| None` | モードによって設定される補助的なフィールド。入力ファイルには `rawfiles` を使ってください |

処理する入力ファイルは `inputdata` を検索するのではなく `rawfiles` から取り出してください。`rawfiles` には、データ登録モードに従ってタイルごとに振り分けられたファイルだけが入っています。たとえばマルチデータタイルモードでは、1 つのタイルの `rawfiles` には 1 つのファイルだけが入ります。

SmartTable モードでは、行から作られた CSV は `rawfiles` に含まれません。行の CSV が必要なときは `smarttable_rawfile` を使います。

### 元の送り状(invoice_org)の場所

複数のタイルを作るモードでは、各タイルの `invoice.json` は元の送り状に行ごとの値を加えて作られます。`invoice_org` はその元になる、実行を始めたときの送り状を指します。

| モード | `invoice_org` |
|---|---|
| invoice | `data/invoice/invoice.json` |
| ExcelInvoice、MultiDataTile、RDEFormat | `data/temp/invoice_org.json`(実行の始めに Runner が写しを作る) |
| SmartTable | `data/logs/invoice_org.json`(実行の始めに Runner が写しを作る) |

SmartTable モードでは、タイル 0 が `data/invoice/invoice.json` を行の値を加えた送り状で上書きします。写しを `data/logs/` に置くので、後のタイルからも元の送り状を読めます。`data/temp/` にはアップロードされた ZIP を SmartTable が展開するため、写しを置きません。v1 の SmartTable は `data/invoice/invoice.json` を渡し、写しを作りませんでした。この違いは意図したものです。

`InputPaths` のパスはカレントディレクトリからの相対パスです。v1 と同じ表記なので、入力パスを含むエラーメッセージも v1 と同じになります。

### 補助ファイルを読む

`tasksupport` には、テンプレートと一緒に登録したファイルが入っています。

```python
from rdetoolkit import flow
from rdetoolkit.nodes import build_meta, save_meta
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadef = paths.tasksupport / "metadata-def.json"
    meta = build_meta({"sample_name": "alpha"}, metadef)
    save_meta(meta, out)
```

送り状の内容を読むだけなら、パスから読み込むより `InvoiceData` を引数で受け取るほうが簡単です。`invoice.get_custom_fields()` で `custom` の値を辞書で得られます。

## OutputContext: 出力側のパス

`OutputContext` は現在のデータタイルの出力先ディレクトリをまとめた読み取り専用のオブジェクトです(`rdetoolkit.types.OutputContext`)。複数のタイルを作るモードの 2 つ目以降のタイルでは、各フィールドが `data/divided/NNNN/` の下を指します。

| フィールド | ディレクトリ | 用途 |
|---|---|---|
| `struct` | `structured/` | 構造化データ |
| `meta` | `meta/` | `metadata.json` |
| `main_image` | `main_image/` | 代表画像 |
| `other_image` | `other_image/` | その他の画像 |
| `thumbnail` | `thumbnail/` | サムネイル画像 |
| `attachment` | `attachment/` | 添付ファイル |
| `nonshared_raw` | `nonshared_raw/` | 共有しない生データ |
| `raw` | `raw/` | 共有する生データ |
| `invoice` | `invoice/` | そのタイルの `invoice.json` |
| `logs` | `logs/` | ログ |

Runner は flow を呼ぶ前に、これらのディレクトリを作っておきます。

### 組込ノードで保存する

CSV、JSON、送り状、メタデータ、画像、グラフ、ログファイルの保存には、`rdetoolkit.nodes` の組込ノードを使います。組込ノードは `out` と、ディレクトリを含まないファイル名を受け取り、決まったディレクトリに書きます。組込ノードで保存すると、保存の呼び出しが実行記録に残ります。

```python
from rdetoolkit.nodes import save_csv, save_json

save_csv(df, out, "measurement.csv")      # structured/measurement.csv
save_json({"count": 3}, out, "summary.json")  # structured/summary.json
```

組込ノードの一覧は[組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes)を参照してください。

### path_for でパスを得る

`out.path_for(kind, filename)` は `kind` で指定したディレクトリの下のファイルパスを返します。`kind` には上の表のフィールド名(`"struct"`、`"main_image"` など)を文字列で指定します。ファイルは作らず、パスを返すだけです。

外部のライブラリが自分でファイルを書く場合は、`path_for` で得たパスをそのライブラリに渡します。

```python
import pandas as pd

from rdetoolkit import node
from rdetoolkit.types import OutputContext


@node
def save_excel(df: pd.DataFrame, out: OutputContext, filename: str) -> None:
    df.to_excel(out.path_for("struct", filename), index=False)
```

`@node` を付けた関数は Runner から引数を受け取りません。`out` は flow から引数として明示的に渡します。

### write_bytes でバイト列を書く

組込ノードが対応していない形式は、`out.write_bytes(kind, filename, content)` でバイト列のまま書けます。戻り値は書き込んだファイルのパスです。

```python
import json
from pathlib import Path

from rdetoolkit import node
from rdetoolkit.types import OutputContext


@node
def save_json_indent4(content: dict, out: OutputContext, filename: str) -> Path:
    data = json.dumps(content, ensure_ascii=False, indent=4).encode("utf-8")
    return out.write_bytes("struct", filename, data)
```

### ファイル名の規則

`path_for` と `write_bytes`、および組込ノードに渡す `filename` は、ディレクトリを含まないファイル名にしてください。`../result.csv` や `sub/result.csv` のようにディレクトリを含むファイル名を渡すと、`ValueError` になります。

```text
ValueError: filename must be a simple basename without path components: '../a.csv'
```

`kind` に上の表にない名前を渡した場合も `ValueError` になります。

### 一時ファイル

`OutputContext` には v1 の `resource_paths.temp` に当たるフィールドがありません。作業用のファイルには Python 標準の `tempfile` を使ってください。

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    work = Path(tmp) / "work.dat"
    ...
```

`with` ブロックを抜けると、一時ディレクトリは削除されます。

## v1 のパスとの対応

v1 のコールバックが受け取った `RdeInputDirPaths`(`srcpaths`)と `RdeOutputResourcePath`(`resource_paths`)のフィールドは、v2 では次のように対応します。

| v1 | v2 | 補足 |
|---|---|---|
| `srcpaths.inputdata` | `paths.inputdata` | |
| `srcpaths.invoice` | `paths.invoice` | |
| `srcpaths.tasksupport` | `paths.tasksupport` | |
| `srcpaths.config` | `config: RdeConfig` を引数で受け取る | [設定ファイル](/rdetoolkit/user-guide/config)を参照 |
| `resource_paths.rawfiles` | `paths.rawfiles` | 入力側の `InputPaths` に移った |
| `resource_paths.smarttable_rawfile` | `paths.smarttable_rawfile` | |
| `resource_paths.invoice_org` | `paths.invoice_org` | |
| `resource_paths.struct` | `out.struct` | |
| `resource_paths.meta` | `out.meta` | |
| `resource_paths.main_image` | `out.main_image` | |
| `resource_paths.other_image` | `out.other_image` | |
| `resource_paths.thumbnail` | `out.thumbnail` | |
| `resource_paths.attachment` | `out.attachment` | |
| `resource_paths.raw` | `out.raw` | |
| `resource_paths.nonshared_raw` | `out.nonshared_raw` | |
| `resource_paths.invoice` | `out.invoice` | |
| `resource_paths.logs` | `out.logs` | |
| `resource_paths.invoice_schema_json` | `paths.tasksupport / "invoice.schema.json"` | |
| `resource_paths.temp` | なし | `tempfile` を使う |
| `resource_paths.invoice_patch` | なし | ディレクトリは作られるが、フィールドはない |

v1 の `RdeDatasetPaths` を受け取るコールバックは、v1 の入口(`run(custom_dataset_function=...)`)でそのまま動きます。API 全体の対応表は[v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping)を参照してください。

## 次のステップ

- [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes)
- [対応ディレクトリ](/rdetoolkit/usage/structured_process/directory)
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)
