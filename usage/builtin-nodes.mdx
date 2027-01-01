---
title: 組込ノードで読み書きする
slug: usage/builtin-nodes
---

このページでは、`rdetoolkit.nodes` が提供する組込ノードで、入力ファイルを読み、構造化データ・送り状・メタデータ・画像・グラフを保存する方法を説明します。flow を書き始めた人が「この処理は自分で書く必要があるか」を調べるときに読んでください。

組込ノードは `@node` を付けた普通の関数です。flow から呼ぶと、呼び出しが実行記録(コールログ)に残ります。保存するノードは出力先を表す `OutputContext`(引数名は `out`)と、ディレクトリを含まないファイル名を受け取り、決まったディレクトリに書きます。どれも `from rdetoolkit.nodes import ...` で読み込めます。

## 作業別の一覧

| 作業 | ノード | 書き出す先 |
|---|---|---|
| [ファイルを読む](#入力ファイルを読む) | `read_text`、`read_lines`、`detect_encoding`、`read_csv_with_header`、`read_json`、`read_key_values`、`read_excel`、`list_excel_sheets`、`read_excel_fills`、`unzip_inputs` | なし(`unzip_inputs` は指定したディレクトリ) |
| [構造化データを保存する](#構造化データを保存する) | `save_csv`、`save_json`、`save_text` | `structured/`(`save_json` と `save_text` は `kind` で変えられる) |
| [送り状を書き換える](#送り状を書き換える) | `save_invoice`、`set_custom_fields`、`describe_features`(と関数 `resolve_custom_key`) | `invoice/invoice.json` |
| [メタデータを保存する](#メタデータを保存する) | `build_meta`、`parse_invoice_meta`、`save_meta` | `meta/metadata.json` |
| [画像を保存する](#画像を保存する) | `to_png`、`to_jpeg`、`render_png`、`make_thumbnail`、`save_main_image`、`save_image`、`copy_file`、`copy_raw` | `main_image/`、`other_image/`、`thumbnail/` など |
| [グラフを描く](#グラフを描く) | `plot_lines`、`plot_scatter`、`save_figure`、`save_html_figure` | `main_image/`(`kind` で変えられる。`save_html_figure` は `structured/`) |
| [raw のコピーを差し替える](#raw-のコピーを差し替える) | `remove_raw_copy`、`replace_raw_copy` | `raw/`、`nonshared_raw/` |
| [外部プログラムを実行する](#外部プログラムを実行する) | `run_program`(と結果の `CompletedProgram`、関数 `to_wine_path`) | プログラムが自分で書く |
| [ログファイルを残す](#ログファイルを残す) | `artifact_logger`(と `ArtifactLogger`) | `structured/`(`kind` で変えられる) |
| [v1 のクラスを使う](#v1-のクラスをノードにする) | `as_node` | なし |

`kind` に指定できる値は `OutputContext` のフィールド名(`"struct"`、`"meta"`、`"main_image"`、`"other_image"`、`"thumbnail"`、`"attachment"`、`"nonshared_raw"`、`"raw"`、`"invoice"`、`"logs"`)です。各ディレクトリの役割は[ディレクトリパスのアクセス](/rdetoolkit/usage/structured_process/rdepath)を参照してください。

## 入力ファイルを読む

入力ファイルは `inputdata/` を探すのではなく `paths.rawfiles` から取り出します。`rawfiles` には、現在のデータタイルで処理するファイルだけが入っています。

### テキストを読む

| ノード | 戻り値 |
|---|---|
| `read_text(path, *, encoding=None)` | ファイル全体の文字列 |
| `read_lines(path, *, encoding=None, keepends=False)` | 行のリスト。`\n`、`\r\n`、`\r` で区切り、既定では改行を取り除く |
| `detect_encoding(path)` | `encoding` を指定しなかったときに組込ノードが使う文字コードの名前(`utf-8`、`utf-8-sig`、`cp932`、`ascii` など) |

`encoding` を省略すると、v1 と同じ規則で文字コードを判定します。Shift_JIS は `cp932` として読み、UTF-8 の BOM は取り除きます。`encoding` を指定すると、その文字コードで厳密に読み、デコードできないバイトがあれば `UnicodeDecodeError` になります。別の文字コードで読み直すことはしません。短くてほとんど ASCII の Shift_JIS のファイルは UTF-8 と判定されることがあるので、そのようなファイルでは `encoding="cp932"` を指定してください。

```python
from rdetoolkit import flow
from rdetoolkit.nodes import detect_encoding, read_lines, read_text
from rdetoolkit.types import InputPaths


@flow
def pipeline(paths: InputPaths) -> None:
    source = paths.rawfiles[0]
    print(detect_encoding(source))
    header = read_lines(source)[:10]
    text = read_text(source, encoding="cp932")
```

### CSV を読む

`read_csv_with_header(path, *, encoding=None, skiprows=None, header="infer", **pandas_kwargs)` は CSV を pandas の `DataFrame` で返します。既定では 1 行目を列名にします。`skiprows` と `header` の意味は `pandas.read_csv` と同じで、`sep`、`dtype=str`、`names` などのほかの引数もそのまま渡せます。文字コードの扱いは `read_text` と同じです。

```python
from rdetoolkit.nodes import read_csv_with_header

df = read_csv_with_header(paths.rawfiles[0])
df = read_csv_with_header(paths.rawfiles[0], skiprows=3, sep="\t", encoding="cp932")
```

`iterator` や `chunksize` を指定すると、`DataFrame` が返らないため `ValueError` になります。

### JSON とキー・値の表を読む

`read_json(path)` は文字コードを判定して JSON を読み、デコードした値を返します。

`read_key_values(path, *, key="key", value="value", encoding=None, missing_ok=False)` は、`tasksupport/default_value.csv` のような 2 列の CSV を辞書で返します。既定の引数では v1 の `rde2util.get_default_values(path)` と同じ結果になります。値はすべて文字列のままです。`missing_ok=True` を指定すると、ファイルがないときに空の辞書を返します。測定値と合わせて `build_meta` に渡す使い方を想定しています。

```python
from rdetoolkit.nodes import build_meta, read_json, read_key_values

invoice = read_json(paths.invoice_org)
defaults = read_key_values(paths.tasksupport / "default_value.csv", missing_ok=True)
meta = build_meta({**defaults, **measured}, paths.tasksupport / "metadata-def.json")
```

### Excel を読む

| ノード | 内容 |
|---|---|
| `read_excel(path, *, sheet_name=0, header=0, skiprows=None, nrows=None, usecols=None, **pandas_kwargs)` | ワークシートを `DataFrame` で返す。引数の意味は `pandas.read_excel` と同じ |
| `list_excel_sheets(path)` | シート名のリストをブックの順に返す。非表示のシートも含む |
| `read_excel_fills(path, *, column, sheet_name=0, header=0, skiprows=0, nrows=None)` | 1 列分のセルの塗りつぶし色を、データ行ごとに返す |

`read_excel` の `sheet_name` には、シート名、0 から数えた位置、それらのリスト、`None`(すべてのシート)を指定できます。1 つのシートなら `DataFrame`、リストか `None` なら、シート名(リストの場合は指定した値)をキーにした辞書を返します。

`list_excel_sheets` の位置はそのまま `read_excel` の `sheet_name` に使えます。名前の一部でシートを探すときに便利です。

```python
from rdetoolkit.nodes import list_excel_sheets, read_excel

sheet = next(name for name in list_excel_sheets(path) if "raw" in name)
df = read_excel(path, sheet_name=sheet, header=1, usecols="A:D")
sheets = read_excel(path, sheet_name=None)  # {"raw": DataFrame, "summary": DataFrame, ...}
```

`read_excel_fills` はセルの色で行を選ぶ処理に使います。`read_excel` と同じ `sheet_name`、`header`、`skiprows`、`nrows` を指定すると、`DataFrame` の行と同じ数の値が返るので、そのまま列として追加できます。色は ARGB の 16 進文字列、テーマ色なら `"theme:<n>"`、塗りつぶしがなければ `None` です。`column` には列の文字(`"A"`)か、0 から数えた位置を指定します。

```python
from rdetoolkit.nodes import read_excel, read_excel_fills

df = read_excel(path, sheet_name="data")
df["fill"] = read_excel_fills(path, column="A", sheet_name="data")
selected = df[df["fill"] == "FFFFFF00"]
```

### ZIP と tar を展開する

`unzip_inputs(src_zip, dst_dir, *, include_dirs=False)` は、ZIP または tar(gzip、bzip2、xz の圧縮を含む)を `dst_dir` に展開し、展開したファイルの絶対パスをアーカイブの順に返します。形式は拡張子ではなくファイルの内容で判定します。

- ZIP で UTF-8 の印がないファイル名は CP932 として読み、日本語の名前に戻します。
- 展開先が `dst_dir` の外になるメンバーと、tar のリンク・デバイスファイルは、警告を出して展開しません。
- `include_dirs=True` を指定すると、空のディレクトリを含むディレクトリのエントリーも返します。

```python
import tempfile
from pathlib import Path

from rdetoolkit.nodes import unzip_inputs

with tempfile.TemporaryDirectory() as tmp:
    files = unzip_inputs(paths.rawfiles[0], Path(tmp))
```

展開した中身を `raw/` に登録し直したいときは、[raw のコピーを差し替える](#raw-のコピーを差し替える)を参照してください。

## 構造化データを保存する

### CSV

`save_csv(df, out, filename, *, float_format=None, header=True, index=False, preamble=None, blank_line_after_preamble=False, encoding="utf-8", quoting=csv.QUOTE_MINIMAL, lineterminator=None)` は、`DataFrame` を CSV として `structured/` に保存します。引数を省略した呼び出しは、オプションが加わる前と同じバイト列を書きます(UTF-8、必要なときだけ引用符、改行は OS の既定)。

| 引数 | 内容 |
|---|---|
| `float_format` | 小数の書式(例: `"%.3f"`) |
| `header` | 列名を書くか。列名のリストを渡すと、その名前で書く |
| `index` | `DataFrame` の index を書くか |
| `preamble` | 表の前に書く行。行ごとのフィールドのリスト、またはそのまま書く文字列 |
| `blank_line_after_preamble` | `preamble` と表の間に空行を 1 つ入れる |
| `encoding` | ファイル全体の文字コード。`"utf-8-sig"`(BOM 付き)、`"cp932"` など |
| `quoting` | `csv.QUOTE_MINIMAL`、`csv.QUOTE_ALL`、`csv.QUOTE_NONNUMERIC`、`csv.QUOTE_NONE` のどれか |
| `lineterminator` | 改行文字。`None` は OS の既定 |

`preamble` は `#title` や `#dimension` のような、グラフエンジンが読むメタデータの行をファイルの先頭に書くときに使います。

```python
import csv

from rdetoolkit.nodes import save_csv

save_csv(df, out, "measurement.csv")
save_csv(df, out, "measurement_3f.csv", float_format="%.3f", header=["angle", "intensity"])
save_csv(df, out, "signal.csv", preamble=[["#title", "Signal"], ["#dimension", "x", "y"]])
save_csv(df, out, "for_excel.csv", encoding="utf-8-sig", quoting=csv.QUOTE_ALL, lineterminator="\r\n")
```

3 つ目の呼び出しは次のファイルを書きます。

```csv
#title,Signal
#dimension,x,y
time,signal
0,1.0
1,1.5
2,1.2
```

列が複数段(MultiIndex)の `DataFrame` は、ヘッダーが複数行になるため `ValueError` になります。エラーになったときは、ファイルは書かれません。

### JSON とテキスト

| ノード | 内容 |
|---|---|
| `save_json(content, out, filename, *, kind="struct", indent=2, ensure_ascii=False)` | 値を UTF-8 の JSON で保存する。既定は 2 スペースのインデントで、日本語はエスケープしない。`indent=None` で 1 行に書く |
| `save_text(text, out, filename, *, kind="struct", encoding="utf-8")` | 文字列を保存する |

```python
from rdetoolkit.nodes import save_json, save_text

save_json({"peak": 28.4}, out, "summary.json")
save_json(result, out, "result.json", indent=4, ensure_ascii=True)
save_text("measured by A\n", out, "note.txt", kind="attachment")
```

## 送り状を書き換える

送り状(invoice)はデータの登録時に入力される情報(`invoice.json`)です。flow では `InvoiceData` を引数で受け取ると、現在のタイルの送り状が渡されます。

### 書き換えた送り状を保存する

`save_invoice(content, out, *, indent=4, drop_none=False)` は、`InvoiceData` または送り状の辞書を、そのタイルの `invoice/invoice.json` に保存します。既定では v1 と同じく 4 スペースのインデントで、日本語はエスケープしません。`drop_none=True` を指定すると、値が `None` の項目をどの深さでも取り除いて書きます(v1 の `InvoiceFile.overwrite` と同じ)。`0`、`False`、`""` は残ります。

```python
from rdetoolkit import flow
from rdetoolkit.nodes import read_json, save_invoice
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    invoice = read_json(paths.invoice_org)
    invoice["basic"]["description"] = "measured at 300 K"
    save_invoice(invoice, out)
```

`save_invoice` が書くのは現在のタイルの送り状だけです。実行全体の元の送り状(`paths.invoice_org`)は読み取り専用の入力として扱ってください。後続のタイルに値を引き継ぐために `invoice_org` へ書き込む使い方はサポートしていません。タイルごとの値はそのタイルの flow の中で求めます。

### custom の値をスキーマの型に合わせて入れる

`set_custom_fields(invoice, updates, *, schema=None, cast=True, keep_empty_strings=False)` は、送り状の `custom` の値を `invoice.schema.json` の `type` と `format` に合わせて変換し、新しい `InvoiceData` を返します。v1 の `castval` / `_assign_invoice_val` に当たるノードです。元の `invoice` は変更しません。

- `integer` は `"12 mm"` のような単位付きの文字列と、`3.0` のような整数値の float を整数にします。`number` は、整数として読める値は整数に、それ以外は float にします。
- `boolean` は文字列の `"true"` / `"false"`(大文字小文字と前後の空白は無視)を真偽値にします。
- format が `date` / `date-time` / `time` の `string` は、日付として解釈して `2023-07-19` / ISO 8601 / `13:04:05` の形にします。それ以外の `string` は値をそのまま入れます。
- `None`、NaN、`NaT`、`pd.NA` は、どの型でも `None` として入れます。
- 前後の空白を取ると空になる文字列は、既定では適用しません(その項目は元の値のまま)。`keep_empty_strings=True` で、ほかの値と同じように変換します。

`schema` を省略すると、Runner が渡した `InvoiceData` の `schema` を使います。Runner はどのモードでも `tasksupport/invoice.schema.json` を入れて渡すので、flow で受け取った `invoice` なら `schema` を渡す必要はありません。

スキーマにないキーは `StructuredError`(コード 4011 `InvoiceCustomKeyUndefined`)、型に合わない値は v1 と同じメッセージの `StructuredError`(コード 1)になります。`cast=False` を指定すると、値をそのまま入れ、スキーマも読みません。

`resolve_custom_key(schema, label, *, lang=None)` は、スキーマの `label.ja` または `label.en` が `label` と一致する項目のキーを返します。表計算の見出しから値を埋めるときに使います。ノードではない普通の関数なので、実行記録には残りません。一致する項目がなければ `StructuredError`(コード 4012 `InvoiceCustomLabelUnknown`)、2 つ以上あれば `StructuredError`(コード 4013 `InvoiceCustomLabelAmbiguous`)になります。

```python
from rdetoolkit import flow
from rdetoolkit.nodes import resolve_custom_key, save_invoice, set_custom_fields
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    schema = paths.tasksupport / "invoice.schema.json"
    header = {"測定日": "2023/07/19", "Cycles": "12 回"}
    updates = {resolve_custom_key(schema, label): value for label, value in header.items()}
    save_invoice(set_custom_fields(invoice, updates), out)
```

スキーマの `measured_date` が format `date`、`cycles` が `integer` なら、保存される `custom` は次のようになります。

```json
{
    "operator": "Mike",
    "measured_date": "2023-07-19",
    "cycles": 12
}
```

変換の規則の一覧と v1 との違いは[v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping)と[v1 と結果が変わるケース](/rdetoolkit/migration/differences)にあります。

### メタデータを説明欄に書き足す

`describe_features(invoice, metadata, metadef_path)` は、`metadata-def.json` で `_feature` を付けた項目の値を、送り状の `basic.description` に書き足した新しい `InvoiceData` を返します。Runner が flow の後に行う説明欄への転記と同じ書式です。flow で説明欄を自分で組み立てる場合に使います。詳しくは[データタイル説明欄への自動転記](/rdetoolkit/usage/structured_process/feature_description#flow-で説明欄を書く)を参照してください。

## メタデータを保存する

メタデータは計測ファイルから取り出して `meta/metadata.json` に保存する値です。どの値をどの型で保存するかは `metadata-def.json` で決めます。

### build_meta と save_meta

`build_meta(values, metadef_path, *, repeated=None, match="both", keep_empty_strings=False)` は、測定値の辞書に `metadata-def.json` の定義を当てはめて `Metadata` を返します。`save_meta(metadata, out, *, indent=4)` は、それを `meta/metadata.json` に書きます。

```python
from rdetoolkit import flow
from rdetoolkit.nodes import build_meta, save_meta
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    values = {"sample_name": "alpha", "temperature": "300"}
    meta = build_meta(values, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)
```

`build_meta` は次のように値を処理します。

- `metadata-def.json` に定義されたキーだけを、定義の順に取り出します。定義にないキーと、値のないキーは含めません。
- `schema.type` と `schema.format` に従って値を変換します。たとえば `"number"` の項目の `"300"` は数値になります。
- 定義の `unit` に書いた単位と、`$キー名` で別の値を参照する単位を付けます。
- `"variable": 1` の項目にスカラー値を渡すと、繰り返しメタデータの 1 行になります。
- 定義に合わない値は `StructuredError` になります。

`save_meta` は v1 の `Meta.writefile` と同じ 4 スペースのインデントで書きます。`Metadata.basic` は `metadata.json` に書きません。

### 値のキーと originalName

`values` のキーには定義キーと、定義の `originalName` のどちらも使えます。`match` で照合の規則を選べます。

| `match` | 規則 |
|---|---|
| `"both"`(既定) | 定義キーを優先し、定義キーが `values` にないときだけ `originalName` を使う。定義キーが値 `None` で存在する場合は、`originalName` を使わずに除外する |
| `"key"` | 定義キーだけを使う |
| `"original_name"` | `originalName` を使う。`originalName` がない定義では定義キーを使う |

`"both"` は v1 の `Meta.assign_vals` と同じ規則です。これ以外の値はエラー(コード 1004)になります。

### 繰り返しメタデータ

`"variable": 1` の項目の値は `repeated=` に列として渡します。列ごとに長さが違ってもかまいません。

```python
meta = build_meta(
    {"operator": "Mike"},
    metadef_path,
    repeated={"specimen": ["C", "H", "O"], "peak": [120, 58, 190]},
)
```

### 空文字の扱い

文字列は空かどうかを判定する前に前後の空白を取り除きます。空文字と空白だけの文字列は、次の規則で扱います。

| スキーマの型 | 既定 | `keep_empty_strings=True` |
|---|---|---|
| `string` | 値を除外する | format が許す場合に `""` を保持する |
| `number`、`integer`、`boolean` | 型変換の前に除外する | `StructuredError`(コード 1) |

### 定義を絞り込んで渡す

第 2 引数には `metadata-def.json` のパスの代わりに定義の辞書も渡せます。共有の定義から一部の項目だけを使いたいとき、一時ファイルを作らずに済みます。

```python
from rdetoolkit.nodes import build_meta, read_json

definitions = read_json(paths.tasksupport / "metadata-def.json")
selected = {key: value for key, value in definitions.items() if key.startswith("meas_")}
meta = build_meta(values, selected)
```

### Metadata を直接組み立てる

`Metadata`(`rdetoolkit.types.Metadata`)を自分で組み立てて `save_meta` に渡すこともできます。`custom` は定数の値、`units` は定数の単位、`variable` は繰り返しの行です。`set(key, value, unit=...)` で値と単位を一緒に設定できます。この場合、`metadata-def.json` による型変換は行われません。

### 送り状からメタデータを作る

`parse_invoice_meta(invoice, metadef_path)` は、送り状の `custom` の値に `metadata-def.json` の定義を当てはめ、送り状の `basic` を `Metadata.basic` に入れて返します。

```python
from rdetoolkit import flow
from rdetoolkit.nodes import parse_invoice_meta, save_meta
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    meta = parse_invoice_meta(invoice, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)
```

## 画像を保存する

RDE では、`main_image/` の画像がデータ詳細画面の代表画像、`other_image/` の画像がその他の画像、`thumbnail/` の画像が一覧のサムネイルになります。

| ノード | 既定の書き出し先 | 内容 |
|---|---|---|
| `to_png(source_path, out, filename, *, kind="other_image")` | `other_image/` | 画像ファイルを PNG に変換する |
| `to_jpeg(source_path, out, filename, *, kind="other_image")` | `other_image/` | 画像ファイルを RGB の JPEG に変換する |
| `render_png(source_path, out, filename, *, kind="main_image", page=1, dpi=350)` | `main_image/` | PDF の 1 ページ、SVG、画像ファイルを PNG にする |
| `make_thumbnail(source_path, out, filename=None)` | `thumbnail/` | 縦横比を保って 640×480 に収まる PNG のサムネイルを作る。`filename` を省略すると `<元のファイル名の stem>.png` |
| `save_main_image(source_path, out, filename)` | `main_image/` | 画像ファイルをそのままコピーする |
| `save_image(image, out, filename, *, kind="other_image", channel_order="rgb")` | `other_image/` | メモリ上の画像(Pillow の画像か NumPy の配列)を保存する |
| `copy_file(source_path, out, filename, *, kind)` | `kind` で指定 | ファイルをバイト単位でそのままコピーする |
| `copy_raw(source_path, out, filename)` | `raw/` | ファイルをそのままコピーする |

`to_png`、`to_jpeg`、`render_png` の `kind` には `"main_image"`、`"other_image"`、`"thumbnail"` のどれかを指定します。たとえば TIFF でアップロードされた画像を代表画像にするには、`to_png(tiff_path, out, "image.png", kind="main_image")` と書きます。

```python
from rdetoolkit.nodes import copy_file, make_thumbnail, save_main_image, to_png

save_main_image(image_path, out, "image.png")
make_thumbnail(image_path, out)
to_png(tiff_path, out, "main.png", kind="main_image")
copy_file(png_path, out, "photo.png", kind="other_image")
```

`render_png` はファイルの拡張子で処理を選びます。`.pdf` は `page` で指定したページを `dpi` の解像度で描き、`.svg` / `.svgz` はその大きさのまま描き、それ以外の画像は `to_png` と同じように変換します。PDF と SVG には任意依存の `rdetoolkit[render]` が必要で、SVG にはさらに Cairo のシステムライブラリが必要です。既定値(1 ページ目、350 dpi)は v1 の簡易登録テンプレートに合わせています。

```bash
pip install "rdetoolkit[render]"
```

`save_image` は解析で作った重ね描きの画像やマスクを保存するときに使います。配列の形は `(H, W)`(グレースケール)、`(H, W, 3)`、`(H, W, 4)` で、`bool` の配列は 1 ビットの画像になります。OpenCV(`cv2.imread` など)の配列は BGR の順なので、`channel_order="bgr"` を指定すると `cv2.imwrite` と同じ色で保存されます。形式はファイル名の拡張子(`.png`、`.jpg`、`.tif` など)で決まります。

```python
import numpy as np

from rdetoolkit.nodes import save_image

mask = np.zeros((480, 640), dtype=bool)
save_image(mask, out, "mask.png")
save_image(overlay_bgr, out, "overlay.png", channel_order="bgr")
```

設定ファイルで `save_thumbnail_image: true` を指定すると、flow の後に Runner が `main_image/` の画像からサムネイルを作ります。その場合は `make_thumbnail` を呼ぶ必要はありません。

## グラフを描く

### plot_lines

`plot_lines(df, out, filename, ...)` は、`DataFrame` の列を折れ線グラフにして保存します。既定の書き出し先は `main_image/` です。

```python
from rdetoolkit.nodes import plot_lines

plot_lines(
    df, out, "xrd.png",
    x="two_theta", y="intensity",
    title="XRD Pattern", xlabel="2Theta (degrees)", ylabel="Intensity",
    grid=True,
)
```

主なキーワード引数は次のとおりです。

| 引数 | 既定値 | 内容 |
|---|---|---|
| `x` | `None` | 横軸の列。省略すると index を使う |
| `y` | `None` | 縦軸の列、または列のリスト。省略すると `x` 以外のすべての列 |
| `pairs` | `None` | 系列ごとの `(x, y)` または `(x, y, ラベル)` の列の組。`x`、`y` とは同時に指定できない |
| `labels` | `None` | 系列ごとの凡例名。省略すると `y` の列名 |
| `title`、`xlabel`、`ylabel` | `None` | タイトルと軸ラベル |
| `xscale`、`yscale` | `"linear"` | 軸のスケール(`"log"` など) |
| `xlim`、`ylim` | `None` | 軸の範囲 `(下限, 上限)`。片側を `None` にすると、その側は自動になる |
| `legend` | `True` | 凡例を表示するか |
| `grid` | `False` | グリッド線を描くか |
| `label_fontsize` | `None` | 軸ラベルの文字サイズ。省略すると matplotlib の設定に従う |
| `figsize` | `None` | 図の大きさ(インチ) |
| `dpi` | `150` | 解像度 |
| `bbox_inches` | `"tight"` | `Figure.savefig` に渡す余白の指定 |
| `pad_inches` | `None` | `bbox_inches="tight"` のときの余白 |
| `kind` | `"main_image"` | 書き出し先 |

`xlim=(0, None)` は横軸を 0 から始め、上限は自動のままにします。逆順の範囲は軸を反転します。

列の組で、別々の x 列を持つ系列を重ねることもできます。

```python
plot_lines(
    df, out, "compare.png",
    pairs=[("x1", "y1", "before"), ("x2", "y2", "after")],
)
```

`df` には `DataFrame` のリストも渡せます。列の選び方(`x` と `y`、または `pairs`)を各 `DataFrame` に当てはめ、1 枚の図に重ねます。`DataFrame` ごとに x の値や長さが違ってもかまいません。系列は `DataFrame` の順、その中では列の指定の順に並びます。

```python
plot_lines([cycle1, cycle2], out, "cycles.png", x="time", y="voltage", labels=["cycle 1", "cycle 2"])
```

列名は完全に一致するものだけを選びます。存在しない列は `PlotRequestError`(`reason="unknown_column"`)、同じ名前の列が複数あると `PlotRequestError`(`reason="ambiguous_column"`)、不正な軸の範囲は `PlotRequestError`(`reason="invalid_axis_limits"`)になります。どれも図を作る前に起き、`ValueError` の一種なので `except ValueError` でも捕まえられます。

### plot_scatter

`plot_scatter(df, out, filename, x, y)` は、`x` と `y` の列の散布図を `main_image/` に保存します。列が見つからないときの扱いは `plot_lines` と同じです。

### save_figure

自分で matplotlib の図を作った場合は、`save_figure(fig, out, filename, *, kind="main_image", dpi=150, bbox_inches="tight", pad_inches=None)` で保存します。ファイル名の拡張子で形式が決まります。`save_figure` は図を閉じないので、保存した後に `plt.close(fig)` を呼んでください。

```python
import matplotlib.pyplot as plt

from rdetoolkit import flow
from rdetoolkit.nodes import read_csv_with_header, save_figure
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    df = read_csv_with_header(paths.rawfiles[0])
    fig, ax = plt.subplots()
    ax.plot(df["x"], df["y"])
    save_figure(fig, out, "graph.png")
    plt.close(fig)
```

### save_html_figure

`save_html_figure(fig, out, filename, *, kind="struct", include_plotlyjs="cdn", full_html=True, div_id=None)` は、plotly の図を操作できる HTML として保存します。plotly は図の `<div>` に毎回ランダムな ID を付けるため、同じ図でも実行のたびにファイルが変わります。このノードはファイル名から決まった ID を作るので、同じ図なら同じファイルになります。plotly は任意依存の `rdetoolkit[plotly]` で入れます。

```python
import plotly.graph_objects as go

from rdetoolkit.nodes import save_html_figure

fig = go.Figure(go.Scatter(x=df["x"], y=df["y"]))
save_html_figure(fig, out, "graph.html")
```

### v1 と同じ画像にする

`plot_lines` と `save_figure` は既定で余白を詰めて(`bbox_inches="tight"`)保存します。v1 で書いた画像とピクセル単位で合わせたい場合は、v1 の保存方法に合わせて次のように指定します。

| v1 の保存方法 | v2 の指定 |
|---|---|
| `fig.savefig(path)` | `bbox_inches=None` |
| `fig.savefig(path, bbox_inches="tight", pad_inches=0)` | `pad_inches=0` |

v1 で `dpi` を指定していた場合は、同じ値を `dpi=` に指定してください。既定値は 150 です。

CSV から重ね描きの図と系列ごとの図をまとめて作る場合は [csv2graph](/rdetoolkit/usage/structured_process/csv2graph) を、描く内容を細かく指定する場合は[グラフエンジン](/rdetoolkit/usage/structured_process/graph_engine)を使います。

## raw のコピーを差し替える

Runner は flow を呼ぶ前に、設定(`system.save_raw`、`system.save_nonshared_raw`)に従って、タイルの入力ファイルを `raw/` や `nonshared_raw/` にコピーします。入力の一部を別の成果物として登録する場合や、アップロードされた ZIP の中身を raw データとして登録したい場合は、このコピーを flow から取り除いたり差し替えたりします。

| ノード | 内容 |
|---|---|
| `remove_raw_copy(out, config, filename)` | 有効な raw ディレクトリから、`filename` という名前のコピーを取り除く |
| `replace_raw_copy(out, config, filename, members)` | 有効な raw ディレクトリで、`filename` のコピーを `members` のファイルに置き換える |

どちらも `config`(`RdeConfig`)を見て、設定で有効になっている種類のディレクトリだけを対象にします。両方とも無効なら何もせず、空のリストを返します。有効なディレクトリに `filename` のコピーがなければ `FileNotFoundError` になり、何も変更しません。呼び出しは実行記録に残ります。

```python
import tempfile
from pathlib import Path

from rdetoolkit import flow
from rdetoolkit.nodes import replace_raw_copy, unzip_inputs
from rdetoolkit.types import InputPaths, OutputContext, RdeConfig


@flow
def pipeline(paths: InputPaths, out: OutputContext, config: RdeConfig) -> None:
    archive = paths.rawfiles[0]
    with tempfile.TemporaryDirectory() as tmp:
        members = unzip_inputs(archive, Path(tmp))
        replace_raw_copy(out, config, archive.name, members)
```

`replace_raw_copy` は各メンバーをその名前で raw ディレクトリにコピーしてから、`filename` のコピーを取り除きます。アーカイブの中のサブディレクトリの構成は保ちません。名前の同じメンバーが 2 つあると `ValueError`、ほかのファイルを上書きすることになると `FileExistsError` になります。

## 外部プログラムを実行する

装置メーカーの変換プログラムのような外部プログラムは、`run_program(args, *, cwd=None, timeout=None, env=None, wine=False, error_code=None, error_message=None)` で実行します。プログラムが終わるまで待ち、結果を `CompletedProgram`(`args`、`returncode`、`stdout`、`stderr`、`duration`)で返します。

プログラムは出力を自分で書くので、書き出し先には `out.struct` や `out.logs` などのディレクトリを引数で渡します。

```python
from rdetoolkit import flow
from rdetoolkit.nodes import run_program
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    result = run_program(
        ["converter", paths.rawfiles[0], out.struct],
        timeout=600,
        error_code=60,
        error_message="変換プログラムが失敗しました",
    )
    print(result.stdout)
```

起動できない、`timeout` 秒を超えた、終了コードが 0 でない、のどれでも `StructuredError` になります。コードは `error_code`(既定は 1)で、`job.failed` にもこのコードが書かれます。素の例外のように 3001 にはなりません。`error_message` を省略すると、コマンド、終了コード、実行時間、標準エラー出力の末尾を 1 行にまとめたメッセージになります。

`args` は文字列のリストで渡します。1 つの文字列を渡すと `TypeError` です。

### Windows のプログラムを wine で動かす

`wine=True` はプログラムを `wine` で実行し、`Path` の引数を Windows 形式のパスに変換します。`wine="auto"` は Windows 以外のときだけそうします。`-OutputFolder:<path>` のように文字列の中にパスを埋め込むときは、`to_wine_path(path)` で変換してから組み立ててください。Windows 以外では、絶対パスは `Z:` ドライブ(ホストのルート)の下に置かれ、区切りが `\` になります。

```python
from rdetoolkit.nodes import run_program, to_wine_path

run_program(
    ["Converter.exe", paths.rawfiles[0], f"-OutputFolder:{to_wine_path(out.struct)}"],
    wine="auto",
    error_code=61,
)
```

## ログファイルを残す

タイルごとに処理のログをファイルとして登録したいときは、`artifact_logger(out, filename, *, name=None, kind="struct", fmt=..., level=logging.DEBUG, mode="a", encoding="utf-8")` を `with` 文で使います。v1 の `rdelogger.get_logger(name, file_path=...)` に当たるノードです。

```python
from rdetoolkit import flow
from rdetoolkit.nodes import artifact_logger
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    with artifact_logger(out, "process_log.txt", name="xrd") as logger:
        logger.info("processing %s", paths.rawfiles[0].name)
```

`with` ブロックの中で記録したログだけが、そのタイルの `structured/process_log.txt` に書かれます。詳しくは[ログ出力](/rdetoolkit/usage/logging#タイルごとのログファイルを登録する)を参照してください。

## v1 のクラスをノードにする

`as_node(instance, *, method, id=None)` は、v1 のハンドラークラスのメソッドを普通のノードに変える移行用の関数です。新しく書く処理では使いません。使い方は[v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping)を参照してください。

## 組込ノードを調べる

`rdetoolkit nodes list` は登録されているノードの ID を一覧表示します。`rdetoolkit nodes show <ID>` はノードの引数、戻り値、タグ、バージョンを表示します。

```bash
rdetoolkit nodes list
rdetoolkit nodes show rdetoolkit.nodes.meta.save_meta
```

```text
id: rdetoolkit.nodes.meta.save_meta
name: save_meta
input_schema: {'metadata': {'type_name': 'rdetoolkit.types.Metadata', 'has_default': False, 'default_repr': None}, 'out': {'type_name': 'rdetoolkit.types.OutputContext', 'has_default': False, 'default_repr': None}, 'indent': {'type_name': 'int | None', 'has_default': True, 'default_repr': '4'}}
output_schema: ('pathlib.Path',)
tags: ('builtin', 'meta')
version: 2.0.0
idempotent: True
source_location: rdetoolkit.nodes.meta:save_meta
```

`nodes list` に出るのは `@node` で登録したものだけです。`resolve_custom_key`、`to_wine_path`、`as_node` は普通の関数、`CompletedProgram` と `ArtifactLogger` はクラスなので、一覧には出ません。`--json` を付けると JSON で出力します。自分のモジュールで定義したノードも表示するには、`--module modules.xrd` のようにモジュールを指定します。

## 組込ノードで足りない場合

組込ノードにない形式や書き出し先は、`out.write_bytes(kind, filename, content)` または `out.path_for(kind, filename)` を使う小さな `@node` を書いて補います。書き方は[ディレクトリパスのアクセス](/rdetoolkit/usage/structured_process/rdepath)を参照してください。

## 次のステップ

- [ディレクトリパスのアクセス](/rdetoolkit/usage/structured_process/rdepath)
- [スキーマファイル](/rdetoolkit/usage/metadata_definition_file)
- [構造化処理とは](/rdetoolkit/user-guide/structured-processing)
- [API リファレンス](/rdetoolkit/api)
