---
title: 解析せずにファイルを登録する
slug: migration/recipes/register-files
sidebar:
  label: 解析なしの登録
---

## やりたいこと

アップロードされたファイルを解析せずに登録します。画像として扱えるファイルのうち 1 枚を代表画像にし、残りをその他の画像にします。JPEG、PNG、GIF 以外の形式(TIFF、BMP、PDF、SVG)は PNG にします。あわせて、空のメタデータと送り状の控えを残します。RDE_SIMPLE_REGISTRATION がこの形です。

## v1 での形

v1 のテンプレートは画像の選び出し、代表画像の決定、画像の変換をそれぞれクラスに分け、送り状の控えは `shutil.copy` で取っていました。

{/* no-test: v1 の形の抜粋 */}
```python
module.meta_parser.save_meta(
    resource_paths.meta.joinpath("metadata.json"),
    Meta(srcpaths.tasksupport.joinpath("metadata-def.json")))
shutil.copy(resource_paths.invoice.joinpath("invoice.json"),
            os.path.join(resource_paths.struct, "invoice_org.json"))
```

## v2 の flow

代表画像のファイル名は送り状の `custom.main_image` で受け取ります。`invoice.schema.json` にはこの項目を `string` で定義しています。`metadata-def.json` は `{}` です。サムネイルは `rdeconfig.yaml` の `save_thumbnail_image: true` に従って Runner が作ります。

{/* test: register-files-flow */}
```python title="main.py"
from pathlib import Path
from typing import Literal

from rdetoolkit import flow, workflows
from rdetoolkit.nodes import build_meta, copy_file, render_png, save_meta, to_png
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext

COPY_AS_IS = {".jpg", ".jpeg", ".png", ".gif"}
RENDER = {".pdf", ".svg", ".svgz"}
CONVERT = {".bmp", ".tif", ".tiff"}


def publish(source: Path, out: OutputContext, kind: Literal["main_image", "other_image"]) -> None:
    suffix = source.suffix.lower()
    if suffix in COPY_AS_IS:
        copy_file(source, out, source.name, kind=kind)
    elif suffix in RENDER:
        render_png(source, out, f"{source.stem}.png", kind=kind)
    else:
        to_png(source, out, f"{source.stem}.png", kind=kind)


@flow
def pipeline(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    save_meta(build_meta({}, paths.tasksupport / "metadata-def.json"), out)
    # The tile's invoice as the Runner staged it, byte for byte.
    copy_file(out.invoice / "invoice.json", out, "invoice_org.json", kind="struct")

    images = sorted(
        (path for path in paths.rawfiles if path.suffix.lower() in COPY_AS_IS | RENDER | CONVERT),
        key=lambda path: path.name.lower(),
    )
    if not images:
        return
    wanted = invoice.raw["custom"].get("main_image")
    main = next((path for path in images if path.name == wanted), images[0])
    for image in images:
        publish(image, out, "main_image" if image == main else "other_image")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

`a.png`、`b.tif`、`notes.txt` をアップロードし、送り状の `custom.main_image` に `b.tif` を入れると、次のファイルが書かれます。

- `main_image/b.png`(TIFF を PNG にしたもの)と、そこから Runner が作る `thumbnail/b.png`
- `other_image/a.png`(PNG はそのまま複製)
- `meta/metadata.json`(`{"constant": {}, "variable": []}`)
- `structured/invoice_org.json`

`notes.txt` は画像ではないので、Runner が `nonshared_raw/` にコピーするだけです。`main_image` が空のとき、または指定した名前がそのタイルの入力にないときは、名前の順で先頭の画像を代表画像にします。

組み立て方の要点は次の 3 つです。

- 画像の扱いは 3 つの組込ノードで分けます。そのまま見せられる形式は `copy_file`、PDF と SVG は `render_png`、それ以外は `to_png` です。どれも `kind=` で代表画像とその他の画像を選べるので、v1 のように出力先ごとの処理を書く必要はありません。
- 送り状の控えは `copy_file` でバイト単位で複製します。`save_json` や `save_invoice` は内容を書き直すので、もとのファイルとバイト単位では一致しません。
- 解析がなくても `metadata-def.json` が `{}` なら、`build_meta({}, ...)` で空のメタデータを書けます。

## 注意点

- flow が呼ばれる時点の `out.invoice / "invoice.json"` はマジック変数を置き換える前の送り状です。v1 の控えと同じ内容になります。MultiDataTile では `dataName` が `${filename}` のまま残ります。
- PDF と SVG には任意依存の `rdetoolkit[render]` が必要で、SVG にはさらに Cairo のシステムライブラリが必要です。PDF の描画は v1 の pdf2image(poppler)ではなく pypdfium2 で行うので、画素は v1 と一致しないことがあります。
- このレシピは拡張子で画像を選びます。v1 は libmagic でファイルの中身を見ていたので、拡張子と中身が合わないファイルの扱いが変わります。v1 と同じにする場合は、MIME の判定を自前の `@node` にします。
- v1 は代表画像の名前を、画像の一覧ではなく Runner が保存した raw のコピーから探していました。そのため `save_raw` と `save_nonshared_raw` がどちらも偽だと、v1 は画像を 1 枚も出しません。この挙動を残す場合は、flow で `config.system.save_raw` と `config.system.save_nonshared_raw` を見て分岐します。
- v1 のテンプレートにはエラーのデコレータがありません。そのため flow にも `error_code` を付けていません。変換できない画像のような素の例外は、v1 の 999 ではなく [E3001](/rdetoolkit/reference/error-catalog#e3001) になります([v1 と結果が変わるケース](/rdetoolkit/migration/differences))。

## 関連するページ

- [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes#画像を保存する): `copy_file`、`to_png`、`render_png` の引数
- [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping#画像と図)
- 公開テンプレートの書き直し: [RDE_SIMPLE_REGISTRATION](/rdetoolkit/migration/cases/simple_registration)
