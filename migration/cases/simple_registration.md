---
title: "RDE_SIMPLE_REGISTRATION: 解析の無いテンプレートを移す"
slug: migration/cases/simple_registration
sidebar:
  label: RDE_SIMPLE_REGISTRATION
---

入力を解析せずに登録するテンプレートを、素の `@flow` と小さな自前ノードに書き直した事例です。解析が無くても v1 には暗黙の規則があり、それを棚卸しして移す手順を示します。v1 のテンプレートは [nims-mdpf/RDE_SIMPLE_REGISTRATION](https://github.com/nims-mdpf/RDE_SIMPLE_REGISTRATION) にあります。

:::caution[元のリポジトリを先に確認してください]
このページは、[nims-mdpf/RDE_SIMPLE_REGISTRATION](https://github.com/nims-mdpf/RDE_SIMPLE_REGISTRATION) のコミット [`f161d4a`](https://github.com/nims-mdpf/RDE_SIMPLE_REGISTRATION/tree/f161d4a24551c3450a2a7a6d7258c4fb7bb5d03d)(2026-08-25)のテンプレートを書き直した例で、その時点の内容にとどめています。元のリポジトリが v2 に対応した後は、このページではなく元のリポジトリを使ってください。テンプレートを移すときは、いつも先に元のリポジトリで最新の状態を確認してください。
:::

:::note[記録したバージョン]
比較は v1 が rdetoolkit 1.7.1、v2 が 2.0.0rc1 系のプレリリース版で行いました。記録の後の修正(#589、#590)については [公開テンプレートの書き直し](/rdetoolkit/migration/cases) を参照してください。この事例は metadata.json を JSON として比べているので、`save_meta` のインデントの変更は比較の結果に影響しません。
:::

## このテンプレートについて

- 対象: 特定の装置に依存しない「単純登録」テンプレートです。入力ファイルを解析せず、そのまま登録します。入力のうち画像として扱えるもの(JPEG / PNG / GIF / BMP / TIFF / SVG / PDF など)を、代表画像(main_image)とその他画像(other_image)として公開します。メタデータ定義は空(`metadata-def.json` が `{}`)です。データセットテンプレート dt0001〜dt0004 の違いは `invoice.schema.json` だけです。
- 対応モード: invoice、ExcelInvoice(ファイル zip / フォルダ zip)、MultiDataTile(サンプルの `rdeconfig.yaml` で `extended_mode: MultiDataTile` と `magic_variable: true` を指定)。サムネイルは `save_thumbnail_image: true` に従って Runner が作ります。
- v1 の構成: `main.py`(`workflows.run(custom_dataset_function=datasets_process.dataset)`)と `modules/`(`datasets_process.py`、`inputfile_handler.py`、`graph_handler.py`、`meta_handler.py`、`interfaces.py`)。合わせて約 440 行です。エラーデコレータはコメントアウトされています。
- この事例で学べること:
  - 解析処理を持たないテンプレートにも、v1 には暗黙の規則があります(代表画像の選び方、invoice をコピーする時点、画像の変換規則)。その規則を棚卸しして自前ノードに移す手順を示します。
  - 組込ノードで足りない箇所(出力先の種類、PDF / SVG の変換、バイト単位のコピー)の補い方も示します。

## v1 の処理の棚卸し

| 手順 | v1 のコード | 出力 | 条件・エラー |
|---|---|---|---|
| 画像の抽出 | `FileReader._extract_image_files`(libmagic の判定が `image/*`、または拡張子から推定した MIME が `image/*` か `application/pdf`) | 画像のリスト(パスを小文字化して並べた順) | 判定中に例外が出たら、そのファイルは画像なしとして扱う |
| 代表画像の決定 | `FileReader.divide` | 代表画像 1 件とその他画像 | invoice の `custom.main_image` が `nonshared_raw/`(無ければ `raw/`)のコピーに実在すればそれを使い、無ければ先頭の画像を使う。`save_nonshared_raw` と `save_raw` がどちらも偽なら代表画像は無く、画像は 1 枚も出ない |
| メタデータ | `MetaParser.save_meta` → `rde2util.Meta(...).writefile` | `meta/metadata.json` = `{"constant": {}, "variable": []}` | 定義が空なので値は割り当てない |
| invoice の控え | `shutil.copy(resource_paths.invoice / "invoice.json", struct / "invoice_org.json")` | `structured/invoice_org.json` | タイルの invoice.json をそのまま複製する(magic variable の置換前の内容) |
| 代表画像の生成 | `GraphPlotter._create_main_image` | `main_image/` | JPEG / PNG / GIF はそのまま複製する。PDF は 1 ページ目を 350 dpi で PNG にする。SVG は cairosvg で PNG にする。それ以外は Pillow で PNG にする。失敗したら例外 |
| その他画像の生成 | `GraphPlotter._create_other_image` | `other_image/` | 変換規則は代表画像と同じ |
| サムネイル | (Runner) | `thumbnail/` | `save_thumbnail_image: true` |
| エラー | デコレータなし | `job.failed` | すべての失敗が既定のコード(v1 では 999) |

## v2 での設計

フローの形(1 タイルに 1 回呼ばれます):

```text
workflows.run(flow=pipeline, exit_on_failure=True)
  └ pipeline(paths, out, config, invoice)
      ├ select_images(paths.rawfiles) → choose_main_image(...)
      ├ build_meta({}, metadata-def.json) → save_meta → meta/metadata.json
      ├ snapshot_invoice(out.invoice/invoice.json) → structured/invoice_org.json
      └ 画像ごとに _publish: detect_mime → save_main_image / to_png / render_png + write_image
```

組込ノード:

- `build_meta`: 空の定義から `Metadata` を作ります。
- `save_meta`: metadata.json を書きます。
- `save_main_image`: JPEG / PNG / GIF を main_image に複製します。
- `to_png`: Pillow で読める画像を other_image に PNG で書きます。

自前ノード:

- `select_images`: libmagic と拡張子で画像を選びます。
- `choose_main_image`: 代表画像とその他画像に分けます。
- `detect_mime`: libmagic で MIME を調べます。
- `render_png`: PDF の 1 ページ目、SVG、Pillow での変換を PNG のバイト列にします。
- `write_image`: バイト列を main_image / other_image に書きます。
- `snapshot_invoice`: タイルの invoice をバイト単位で structured に複製します。

ProcessingTemplate は使いません。処理の中心は「画像の種類と出力先による分岐」で、決まった段の並び(読込 → 解析 → 保存)に当てはまりません。素の `@flow` に普通の `if` 文で書く方が、v1 との対応を追いやすくなります。

エラーコード: v1 にはデコレータが無い(コメントアウトされている)ので、`@flow` に `error_code` を付けません。デコレータの無い本体で出た例外は、v1 の 999 ではなく 3001 になります。移行ガイドはこれを意図的な差分として扱っています([v1 と結果が変わるケース](/rdetoolkit/migration/differences))。

## 置き換え対応表

| v1 | v2 | 補足 |
|---|---|---|
| `workflows.run(custom_dataset_function=dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | 失敗時の終了コードは、Runner の後処理が終わってから返る |
| `srcpaths` / `resource_paths` | `paths: InputPaths`、`out: OutputContext`、`config: RdeConfig`、`invoice: InvoiceData` | 型注釈に従って注入される |
| `resource_paths.rawfiles` | `paths.rawfiles` | |
| `read_from_json_file(resource_paths.invoice / "invoice.json")["custom"]` | `invoice.raw["custom"]` | |
| `srcpaths.config.system.save_nonshared_raw` | `config.system.save_nonshared_raw` | |
| `MetaParser.save_meta(..., Meta(metadata-def.json))` | `save_meta(build_meta({}, paths.tasksupport / "metadata-def.json"), out)` | 空の定義から `{"constant": {}, "variable": []}` ができる |
| `shutil.copy(invoice.json, struct/invoice_org.json)` | 自前の `snapshot_invoice`(`out.write_bytes("struct", ...)`) | `save_json` は内容を書き直すので、バイト単位では一致しない |
| `shutil.copy(src, main_image)` | `save_main_image(source, out, source.name)` | |
| `shutil.copy(src, other_image/...)` | 自前の `write_image(source.read_bytes(), out, "other_image", name)` | 記録の時点では、other_image にそのまま複製する組込ノードが無かった([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599))。現在は `copy_file(source, out, name, kind="other_image")` がある |
| `Image.open(...).save(other_image/...png)` | `to_png(source, out, png_name)` | 記録の時点では、`to_png` の出力先は other_image に固定だった([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599))。現在は `kind=` で選べる |
| PDF / SVG の変換、main_image への Pillow 変換 | 自前の `render_png` + `write_image` | 記録の後に、同じ名前の組込ノード `render_png`(既定は 1 ページ目、350 dpi)が追加された([#627](https://github.com/nims-mdpf/rdetoolkit/issues/627))。PDF の描画には pypdfium2 を使うので、画素は v1 と一致しないことがある |

抜粋の import(`nodes` は書き直しで作った自前ノードのモジュールです):

```python
from pathlib import Path

from rdetoolkit import node
from rdetoolkit.nodes import build_meta, save_main_image, save_meta, to_png
from rdetoolkit.types import OutputContext

from simplereg_v2 import nodes
```

メタデータの before / after:

```python
# v1 (datasets_process.py)
module.meta_parser.save_meta(
    resource_paths.meta.joinpath("metadata.json"),
    Meta(srcpaths.tasksupport.joinpath("metadata-def.json")))
```

```python
# v2 (pipeline.py)
save_meta(build_meta({}, paths.tasksupport / "metadata-def.json"), out)
```

invoice の控え:

```python
# v1
shutil.copy(resource_paths.invoice.joinpath("invoice.json"),
            os.path.join(resource_paths.struct, "invoice_org.json"))
```

```python
# v2 (nodes.py)
@node(id="simplereg_v2.snapshot_invoice")
def snapshot_invoice(tile_invoice: Path, out: OutputContext) -> Path:
    """Copy the tile's invoice.json, byte for byte, to ``structured/invoice_org.json``."""
    return out.write_bytes("struct", "invoice_org.json", Path(tile_invoice).read_bytes())
```

出力先による画像の分岐です。組込ノードで足りる箇所だけ組込を使います。

```python
def _publish(source: Path, out: OutputContext, kind: str) -> None:
    mime = nodes.detect_mime(source)
    png_name = f"{source.stem}.png"
    if mime in nodes.COPY_MIMES:
        if kind == "main_image":
            save_main_image(source, out, source.name)
        else:  # no builtin copies bytes unchanged into other_image
            nodes.write_image(source.read_bytes(), out, kind, source.name)
    elif kind == "other_image" and mime not in {nodes.PDF_MIME, nodes.SVG_MIME}:
        to_png(source, out, png_name)  # Pillow conversion; to_png can only write other_image
    else:
        data = nodes.render_png(source, mime)
        if data is not None:
            nodes.write_image(data, out, kind, png_name)
```

## 書き直しの手順

1. 棚卸し: v1 の `modules/` を読み、棚卸しの表を作りました。特に次の 3 点を確かめました。
   - 代表画像の規則は画像のリストではなく保存済みの raw のコピーを見ている。
   - invoice の控えを取る時点。
   - 画像の変換規則。
2. パッケージ作成: v1 の `modules/` は残したまま、新しいパッケージ `simplereg_v2/`(`pipeline.py` と `nodes.py`)を作りました。依存するもの(python-magic、pdf2image、cairosvg と、システムの libmagic、poppler、cairo)は v1 と同じです。
3. ノード化: v1 のクラス(`FileReader`、`GraphPlotter`、`MetaParser`)を、引数と戻り値が明示された関数ノードに分けました。インスタンスに状態を持たせません。`choose_main_image` は引数 `raw_saved` を受け取り、「raw のコピーが無ければ画像を出さない」という v1 の挙動を保ちました。
4. main.py: `workflows.run(flow=pipeline, exit_on_failure=True)` の 1 行にしました。
5. テスト: `rdetoolkit.testing.make_output_context` を使ってノードごとのテストを書きました。さらに、テンプレートのサンプルで実際の Runner を通す end-to-end のテストを 1 本加えました(計 10 件)。
6. 比較: 同じ入力を v1(1.7.1)と v2 の書き直しで実行し、ファイル集合、invoice.json と metadata.json、`structured/invoice_org.json`、画像名、job.failed を比べました。
7. 差分の解消: invoice_org.json を `save_json` で書くとインデントが変わり、バイト単位で一致しませんでした。そこで、バイト列をそのまま複製するノードに替えました。

end-to-end のテストの要点:

```python
    report = workflows.run(flow=pipeline)

    assert report.status == "success", report.error
    assert sorted(p.name for p in (data / "main_image").iterdir()) == ["report.png"]
    assert sorted(p.name for p in (data / "other_image").iterdir()) == ["a.png", "f27.png", "image.png",
                                                                        "materials.png"]
    assert (data / "other_image" / "a.png").read_bytes() == (data / "inputdata" / "a.png").read_bytes()
    assert sorted(p.name for p in (data / "thumbnail").iterdir()) == ["report.png"]
    assert json.loads((data / "meta" / "metadata.json").read_text(encoding="utf-8")) == {"constant": {},
                                                                                         "variable": []}
    assert (data / "structured" / "invoice_org.json").read_bytes() == staged
```

## つまずきやすい点

- 代表画像の規則: v1 は `custom.main_image` の名前を、画像のリストではなく `nonshared_raw/`(または `raw/`)のコピーの中から探します。そのため次の挙動になり、v2 でもそのまま再現しました。
  - `save_nonshared_raw` と `save_raw` がどちらも偽なら、画像は 1 枚も出ません。
  - `custom.main_image` に画像以外の入力ファイルの名前を書くと、そのファイルが代表画像として扱われ、Pillow での変換で失敗します。
  - MultiDataTile で、指定した名前がそのタイルに無ければ、先頭の画像を使います。
- invoice の控えを取る時点: `structured/invoice_org.json` は magic variable の置換前の invoice になります(MultiDataTile では `dataName` が `${filename}` のまま)。v2 でも、フローが呼ばれる時点の `out.invoice / "invoice.json"` は置換前の内容で、v1 とバイト単位で一致しました。
- 組込ノードでできる範囲(記録したバージョン):
  - `to_png` は other_image にしか書けず([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599))、Pillow で読める形式だけを扱います。
  - `save_main_image` は main_image にしか書けません。
  - other_image にそのまま複製するノード(#599)と、PDF / SVG を画像にするノードはありません。
  - 足りない箇所は `out.write_bytes(kind, filename, data)` を使う小さな自前ノードで補います。
  - 記録の後に、`to_png(..., kind=...)`、任意の出力先へ複製する `copy_file`(#599)、PDF / SVG を PNG にする `render_png`(#627)が追加されました。これらに置き換えての比較は取り直していません。
- JSON を「そのまま」残す場合: `save_json` は内容を書き直すので、元のファイルとバイト単位では一致しません。複製が目的なら、バイト列をそのまま書きます。
- エラーコード: v1 にデコレータが無いテンプレートに `@flow(error_code=...)` を付けると、挙動が変わります。v1 と同じに保つなら素の `@flow` にし、999 → 3001 の変化だけを受け入れます。
- 失敗時のメッセージ: v2 はフローに渡される入力のパス(`paths.rawfiles`、`data/inputdata/` 側)を読みます。そのため、例外メッセージに含まれるパスが v1(`data/nonshared_raw/` 側)と違います。コードは同じです。
- `os.environ["LC_CTYPE"]` の設定は SVG の中の日本語のために v1 から引き継ぎました。プロセス全体に効く点は v1 と同じです。

## 検証

比較の基準:

- ファイル集合と分割タイルの数
- invoice.json
- metadata.json(内容が一致するか)
- `structured/invoice_org.json`(バイト単位で一致するか)
- main_image / other_image / thumbnail の画像名
- 終了コードと job.failed の ErrorCode

入力はすべてテンプレートに同梱のサンプル(dt0001)を使いました。失敗系だけはテキストファイルを `broken.tif` という名前で置いた入力を作りました。

| ケース | 入力 | 結果 |
|---|---|---|
| invoice(画像あり) | bmp / tif / svg / pdf、`main_image = report.pdf` | 一致 |
| invoice(画像なし) | `.spe` だけ | 一致(出力は metadata.json と invoice_org.json だけ) |
| MultiDataTile | 4 ファイルで 4 タイル(divided は 3) | 一致。invoice_org.json は置換前の内容で、バイト単位で一致 |
| ExcelInvoice(フォルダ zip) | 3 行で 3 タイル(divided は 2) | 一致 |
| 失敗: 壊れた画像 | テキストを `.tif` として置いたもの | 一致(終了コード 1、ErrorCode は 999 → 3001) |

- ExcelInvoice のファイル zip は、フォルダ zip と処理が同じで画像も無いので、ケースから外しました。
- 元の v1 の `main.py` を v2 の互換入口(`custom_dataset_function=`)でそのまま動かした場合も、5 ケースすべてで一致しました。
- 許容した差分は次の 2 点です。
  - デコレータの無い本体で出た例外の ErrorCode が、999 から 3001 に変わる点(移行ガイドの意図的な差分)。
  - 失敗時のメッセージに含まれるパスの違い。
- metadata.json は JSON として比べ、一致しました。バイト単位の一致は比較の基準にしていません。
- 画像は名前の集合を比べました。end-to-end のテストでは、そのまま複製した画像がバイト単位で一致することも確かめています。変換した PNG の画素は比べていません。

## 他のテンプレートに応用するときのポイント

- 解析の無いテンプレートほど、v1 の暗黙の規則が仕様になっています。たとえば、どのディレクトリを見て判定しているか、どの時点のファイルを複製しているか。先に棚卸しの表を作り、それを基準に比べます。
- 組込ノードは、出力先の種類と形式が合う箇所にだけ使います。合わない箇所は `out.write_bytes` を使う小さな `@node` で補い、フローでは分岐を普通の `if` 文で書きます。
- 設定で変わる分岐(`save_raw` / `save_nonshared_raw` など)は、ノードの中で設定を読みません。フローで `config` から取り出し、引数で渡します。こうするとノード単体のテストが書きやすくなります。
- v1 にエラーデコレータが無ければ、v2 でも `error_code` を付けません。v1 と違うコードを出したいときは、移行とは別の変更として扱います。
- バイト単位で残したいファイルは JSON を書き直すノードを通さず、そのまま複製します。
- ノード単体のテストに加えて、テンプレートのサンプルで実際の Runner を通すテストを 1 本置きます。こうするとモードごとの配置(タイルの分割、サムネイル)まで確かめられます。
