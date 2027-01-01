---
title: 外部の変換プログラムを呼ぶ
slug: migration/recipes/external-converter
sidebar:
  label: 外部の変換プログラム
---

## やりたいこと

装置メーカーの形式を Python で読めないとき、テンプレートに同梱した変換プログラムでテキストに変換してから登録します。変換プログラムが書いたテキストは構造化データにし、グラフの PDF からは代表画像の PNG を作ります。RDE_XPS の ULVAC-PHI 形式(wine で動かす Windows 用の変換プログラム)がこの形です。

## v1 での形

RDE_XPS の v1 は `convert_raw2txt_with_wine` で同梱の `MPExport.exe` を wine で動かし、変換したテキストを `structured/` に書いてから読んでいました。RDE_SIMPLE_REGISTRATION の v1 は pdf2image で PDF の 1 ページ目を 350 dpi の PNG にして代表画像にしていました。どちらも呼び出しと失敗の扱いをテンプレートが自分で書いています。

## v2 の flow

ここでは変換プログラムを `tasksupport/converter` としてテンプレートに同梱しているものとします。`converter <入力ファイル> <出力ディレクトリ>` で呼ぶと、出力ディレクトリに `<入力の stem>.csv` と `<入力の stem>.pdf` を書きます。

{/* test: external-converter-flow */}
```python title="main.py"
import tempfile
from pathlib import Path

from rdetoolkit import flow, workflows
from rdetoolkit.nodes import copy_file, render_png, run_program
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    source = paths.rawfiles[0]
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        run_program(
            [paths.tasksupport / "converter", source, work],
            timeout=600,
            error_code=60,
            error_message=f"The converter could not read {source.name}",
        )
        copy_file(work / f"{source.stem}.csv", out, f"{source.stem}.csv", kind="struct")
        render_png(work / f"{source.stem}.pdf", out, f"{source.stem}.png")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

変換に成功すると `structured/<stem>.csv` と `main_image/<stem>.png` が書かれます。変換プログラムが 0 以外の終了コードで終わると、`run_program` がコード 60 の `StructuredError` を送出し、`job.failed` は次のようになります。

```text
ErrorCode=60
ErrorMessage=The converter could not read XPS.spe
```

組み立て方の要点は次の 3 つです。

- 変換プログラムは `run_program` で呼びます。終わるまで待ち、失敗したときは `error_code` のコードで止まります。素の例外のように [E3001](/rdetoolkit/reference/error-catalog#e3001) にはなりません。
- 変換プログラムの作業用のファイルは `tempfile.TemporaryDirectory()` に置き、登録するものだけを `copy_file` で出力先に複製します。v1 の `resource_paths.temp` に当たるものは `OutputContext` にありません。
- PDF の 1 ページ目から代表画像を作るには `render_png` を使います。既定値(1 ページ目、350 dpi)は v1 の簡易登録テンプレートと同じで、出力先の既定は `main_image` です。

Windows 用の変換プログラムを wine で動かす場合は、`wine="auto"` を指定します。Windows 以外では `wine` を前に付け、`Path` の引数を `Z:\...` の形に変えます。オプションの文字列に埋め込むパスは `to_wine_path` で変えてください。

{/* no-test: wine と装置メーカーの Windows 用プログラムが必要 */}
```python
run_program(
    [paths.tasksupport / "MPExport.exe", source, f"-OutputFolder:{to_wine_path(work)}"],
    wine="auto",
    timeout=600,
    error_code=60,
)
```

## 注意点

- `args` は文字列のリストで渡します。1 つの文字列で渡すと `TypeError` になります。
- `error_message` を指定すると、`job.failed` のメッセージがその文に置き換わります。指定しないと、コマンドライン、終了コード、実行時間、標準エラー出力の末尾を 1 行にまとめたメッセージになります。どちらの場合も、コマンドラインと結果はログに出力されます。
- `render_png` で PDF を扱うには任意依存の `rdetoolkit[render]` が必要です。入っていないと、必要な extra の名前を示す `ImportError` になります。PDF の描画には v1 の pdf2image(poppler)ではなく pypdfium2 を使うので、画素は v1 と一致しないことがあります。
- 変換プログラムが `structured/` などに直接書く場合は、`out.struct` のようなディレクトリを引数で渡します。
- RDE_XPS の書き直しでは、wine と変換プログラムを動かせる環境がなく、ULVAC-PHI の経路を `run_program` で移して比べることはしていません。移すときは、テンプレートの Docker イメージの中で v1 の出力と比べてください。比べる前の経路は [変換できない入力で明示的に止める](/rdetoolkit/migration/recipes/stop-on-unsupported) の形で止めておきます。

## 関連するページ

- [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes#外部プログラムを実行する): `run_program` と `to_wine_path` の引数
- [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping#外部の変換プログラムを実行する-run_program)
- 公開テンプレートの書き直し: [RDE_XPS](/rdetoolkit/migration/cases/xps)、[RDE_SIMPLE_REGISTRATION](/rdetoolkit/migration/cases/simple_registration)
