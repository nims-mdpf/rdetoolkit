---
title: v1 → v2 API 対応表
slug: migration/api-mapping
---

このページは v1 の構造化処理で使っていた API ごとに、v2 の flow でどう書くかを引くための対応表です。v1 の入口 `run(custom_dataset_function=...)` を使い続ける場合は、この表の書き換えは要りません。

この表にない v1 の API(`rdetoolkit.img2thumb`、`rdetoolkit.storage.minio.MinIOStorage`、`rdetoolkit.rdelogger` など)は、v2 でも同じモジュールから import できます。flow の中からも v1 と同じように呼べます。使えなくなったものは[v1 から v2 への移行](/rdetoolkit/migration)の「削除されたもの」にまとめています。v1 での引数や戻り値は [v1 の API リファレンス](/rdetoolkit/v1/api) を参照してください。

## 入口とコールバック

| v1 | v2 | 補足 |
|---|---|---|
| `workflows.run(custom_dataset_function=dataset)` | `workflows.run(flow=pipeline)` | 戻り値は `RunReport`。失敗してもプロセスは 0 で終わる |
| (v1 は失敗時に `SystemExit(1)`) | `workflows.run(flow=pipeline, exit_on_failure=True)` | 後処理の完了後、失敗 1 / 一部失敗 2 で終了する |
| `def dataset(srcpaths, resource_paths)` | flow デコレータを付けた `def pipeline(paths: InputPaths, out: OutputContext)` | 引数は型注釈で注入される。引数名は自由 |
| `def dataset(paths: RdeDatasetPaths)` | 同上 | |
| `main.py` で `run()` の前に `data/inputdata/` を書き換える | `@flow(prepare=prepare_inputs)` | 下の「実行前に入力を準備する」を参照 |
| `@catch_exception_with_message(error_code=..., error_message=...)` | `@flow(error_code=..., error_message=...)`、または `ProcessingError` を送出 | `catch_exception_with_message` は非推奨。下の「エラーコードの指定」を参照 |
| ハンドラークラス(`process(self, srcpaths, resource_paths)`) | 移行の間は `as_node(instance, method="...")`、最終的には flow 関数かノード関数 | [移行の進め方](/rdetoolkit/migration) |
| `rdetoolkit.processing` の `Pipeline` / `Processor` / `ProcessingContext` | なし | パッケージごと削除。検証、反復、成果物の作成は Runner が行う |
| `workflows.invoice_mode_process` などのモード別の関数 | なし | 削除。モードは Runner が決める |
| 戻り値の JSON(`WorkflowExecutionStatus` の一覧) | `RunReport` の `status`、`iterations`、`error` | v1 と同じ形の JSON は `report.to_legacy_statuses()` で得られる |

`import` は次のとおりです。

{/* test: v2-imports */}
```python
from rdetoolkit import flow, node, workflows
from rdetoolkit.types import InputPaths, InvoiceData, IterationInfo, OutputContext, RdeConfig
```

flow に注入できる型は `InputPaths`、`OutputContext`、`RdeConfig`、`InvoiceData`、`IterationInfo` の 5 つです。注入は flow の引数だけに行われ、ノード関数には行われません。ノードには flow から明示的に渡してください。規則の詳細は [予約型と依存性注入](/rdetoolkit/concepts/reserved-types) にあります。

### 実行前に入力を準備する: `prepare=`

v1 の `main.py` には、`run()` を呼ぶ前に `data/inputdata/` を書き換えるものがあります。連結された装置ファイルを分ける、SmartTable の CSV や ZIP を作る、といった処理です。v2 ではこの処理を flow デコレータの `prepare=prepare_inputs` として宣言します(#573)。シグネチャは `def prepare_inputs(inputdata: Path, config: RdeConfig) -> None` です。

- Runner は設定を読み込んだ後、モードを決める前に 1 回だけ呼びます。そのため `workflows.run(flow=...)` でも `rdetoolkit run <pkg.mod:flow>` でも、準備後の入力でモードが決まります。宣言しない場合、`rdetoolkit run` は準備前のファイルでモードを判定します。
- `--validate-only` でも実行されます。事前チェックは本番と同じモードで検証しますが、`inputdata/` を変更することがあります。
- 再実行や `rdetoolkit repro` では準備済みの入力に対してもう一度呼ばれます。何度呼んでも結果が変わらないように書いてください。
- 渡される設定は複製なので、変更しても実行には影響しません。
- 実行は `prepare.started` / `prepare.completed` / `prepare.failed` のイベントとして記録されます。
- flow の `error_code` / `error_message` は本体と同じく prepare の失敗にも適用されます。指定がなければ、通常の例外はタイルの処理の前に 3001 で失敗します。`StructuredError` はそのコードとメッセージを保ちます。
- prepare が実行されるのは Runner が実行する flow だけです。入れ子の flow の `prepare` は実行されず、flow を直接呼び出したときも実行されません。

## 入力パス: `RdeInputDirPaths` と `rawfiles`

| v1 | v2 | 補足 |
|---|---|---|
| `srcpaths.inputdata` | `paths.inputdata` | |
| `srcpaths.invoice` | `paths.invoice` | |
| `srcpaths.tasksupport` | `paths.tasksupport` | |
| `srcpaths.config` | 引数 `config: RdeConfig` | 下の「設定」を参照 |
| `resource_paths.rawfiles` | `paths.rawfiles` | そのデータタイルの入力ファイル。`OutputContext` ではなく `InputPaths` にある |
| `resource_paths.smarttable_rawfile` | `paths.smarttable_rawfile` | SmartTable の行 CSV。他のモードでは `None` |
| `resource_paths.invoice_org` | `paths.invoice_org` | 実行全体の元の送り状(invoice)。MultiDataTile、ExcelInvoice、RDEFormat では `data/temp/invoice_org.json`、SmartTable では `data/logs/invoice_org.json`(#525)。読み取り専用で、書き込みはサポートしない(#603) |
| `resource_paths.invoice_schema_json` | `paths.tasksupport / "invoice.schema.json"` | 専用のフィールドはない |
| `resource_paths.smarttable_row_data` | なし | flow には渡されない |

`InputPaths` のパスは v1 と同じく作業ディレクトリからの相対パスです。

## 出力先: `RdeOutputResourcePath` → `OutputContext`

`OutputContext` は、v1 の出力ディレクトリのうち次の 10 個を同じ名前で持ちます。

`struct`、`meta`、`main_image`、`other_image`、`thumbnail`、`raw`、`nonshared_raw`、`logs`、`invoice`、`attachment`

v1 にあって `OutputContext` にないものは次のとおりです。

| v1 | v2 | 補足 |
|---|---|---|
| `resource_paths.temp` | `tempfile.TemporaryDirectory()` | 作業用ファイルは標準ライブラリの一時ディレクトリに置く。ブロックを抜けると削除される |
| `resource_paths.invoice_patch` | なし | |
| `resource_paths.rawfiles` など入力側のもの | `InputPaths` | 上の表を参照 |

出力ファイルはなるべく `rdetoolkit.nodes` の組込ノードで書きます。組込ノードで扱えない形式は、`out.path_for(kind, filename)` でパスを得て自分で書くか、`out.write_bytes(kind, filename, content)` でバイト列を書きます。`kind` には上の 10 個の名前を文字列で渡します。`filename` はディレクトリを含まないファイル名に限られます。

`OutputContext` は直接作れません。テストでは `rdetoolkit.testing.make_output_context(tmp_path)` かフィクスチャ `rde_out` を使います。

## ファイルの読み書き

### 読み込み

| v1 でよく書いていた処理 | v2 の組込ノード | 補足 |
|---|---|---|
| `pd.read_csv(path)` | `read_csv_with_header(path)` | 文字コードは v1 と同じ規則で判定する。`encoding=`、`skiprows=`、`header=` と pandas の引数を渡せる |
| `pd.read_excel(path, ...)` | `read_excel(path, sheet_name=, header=, skiprows=, nrows=, usecols=)` | |
| `pd.ExcelFile(path).sheet_names` | `list_excel_sheets(path)` | 「名前に X を含むシート」を探して `read_excel(path, sheet_name=...)` に渡せる |
| セルの塗りつぶし色で行を選ぶ | `read_excel_fills(path, column="A", ...)` | `read_excel` と同じシート・行の指定で、各行の塗りつぶし色(ARGB の 16 進文字列、`theme:<n>`、または `None`)を返す |
| テキストを読む | `read_text(path)` | 文字コードを判定して読む。`encoding=` を指定できる |
| `f.read().splitlines()` | `read_lines(path)` | `read_text` と同じ文字コードの判定。`keepends=True` で改行を残す |
| v1 の文字コード判定ヘルパーを直接呼ぶ | `rdetoolkit.nodes.detect_encoding(path)` | 組込の読み込みノードと同じ規則で判定する |
| JSON を読む | `read_json(path)` | 文字コードを判定して読む |
| `rde2util.get_default_values(path)` で `default_value.csv` を読む | `read_key_values(path)` | 下の「既定値のファイルを読む」を参照 |
| ZIP を展開する | `unzip_inputs(src_zip, dst_dir)` | 展開したファイルの一覧を返す。tar にも対応する |

`unzip_inputs` は、展開したファイルの絶対パスをアーカイブの順で返します。ディレクトリのエントリーと危険な展開先は含めず、同じ名前のメンバーが重なれば重なったパスを返します。`include_dirs=True` を指定すると、空のディレクトリを含むディレクトリのエントリーも返します。ZIP に加えて tar(`.tar`、`.tar.gz`、`.tar.bz2`、`.tar.xz`)も展開します。UTF-8 のフラグがない ZIP のメンバー名は CP932 として復元するので、`ZipFile.extractall` で cp437 のまま展開していた v1 のコードとはファイル名が変わる場合があります。

### 既定値のファイルを読む: `read_key_values`

v1 の `rde2util.get_default_values` で読んでいた `tasksupport/default_value.csv`(`key,value` の 2 列)は、`read_key_values(path)` で読みます(#629)。既定では v1 と同じく chardet で文字コードを判定し、値はすべて文字列のまま返します。そのため結果は `get_default_values` と一致します。測定値と合わせて `build_meta` に渡します。

{/* test: read-key-values */}
```python
from rdetoolkit.nodes import build_meta, read_key_values

defaults = read_key_values(paths.tasksupport / "default_value.csv", missing_ok=True)
metadata = build_meta({**defaults, **measured}, paths.tasksupport / "metadata-def.json")
```

列名は `key=` / `value=` で、文字コードは `encoding=` で指定できます。ほとんどが ASCII の短い Shift-JIS のファイルは、v1 と同じく chardet が別の文字コードと誤って判定することがあります。その場合は `encoding="cp932"` を指定してください。ファイルがない場合は `FileNotFoundError` になり、`missing_ok=True` では空の dict を返します。

### 書き出し

| v1 でよく書いていた処理 | v2 の組込ノード | 補足 |
|---|---|---|
| `df.to_csv(resource_paths.struct / name, index=False)` | `save_csv(df, out, name)` | 既定は `index=False`。`float_format=`、`header=`、`encoding=`、`quoting=`、`lineterminator=`、`preamble=` を指定できる |
| `json.dump(obj, ...)` で `struct/` に書く | `save_json(obj, out, name)` | `kind=`、`indent=`、`ensure_ascii=` を指定できる |
| テキストファイルを書く | `save_text(text, out, name)` | `kind=` で出力先を選べる |
| invoice.json を書き換えて保存する | `save_invoice(content, out)` | タイルの `invoice/invoice.json` に書く。`indent=`、`drop_none=` を指定できる |
| `castval` / `_assign_invoice_val` で `invoice.custom` を更新する | `set_custom_fields(invoice, updates)` | 下の「invoice の custom の値」を参照 |
| `_feature` 付きのメタデータを説明欄に自分で書く | `describe_features(invoice, metadata, metadef_path)` | 下の注意を参照 |
| `subprocess.run` で外部の変換プログラムを動かす | `run_program(args, ...)` | 下の「外部の変換プログラムを実行する」を参照 |
| `rdelogger.get_logger(name, file_path=...)` で処理ログをファイルに書く | `with artifact_logger(out, filename, name=...):` | 下の「処理ログをタイルの成果物にする」を参照 |
| Runner がコピーした `raw/` / `nonshared_raw/` のファイルを消す・差し替える | `remove_raw_copy` / `replace_raw_copy` | 下の「Runner の raw コピーを消す・差し替える」を参照 |

`save_csv` の `preamble=` には表の前に書く `#title` / `#legend` などのヘッダー行を渡します。ヘッダー行は行ごとにフィールドの数が違ってよく、表と同じ CSV の形式で書かれます。そのまま書く文字列も渡せます。`blank_line_after_preamble=True` で、ヘッダー行と表の間に空行を 1 行入れます。

:::note[`describe_features` と Runner の説明欄の追記]
`describe_features(invoice, metadata, metadef_path)` は、Runner の `feature_description` と同じ書式で `basic.description` に追記した送り状を返します。その結果を `save_invoice` で保存する場合は、同じ行が 2 回追記されないよう、`rdeconfig.yaml` の `system.feature_description` を `false` にしてください。
:::

### 画像と図

| v1 でよく書いていた処理 | v2 の組込ノード | 補足 |
|---|---|---|
| `shutil.copy(src, resource_paths.main_image)` | `save_main_image(src, out, name)` | |
| `shutil.copy(src, resource_paths.raw)` | `copy_raw(src, out, name)` | |
| `shutil.copy(src, <他の出力先>)` | `copy_file(src, out, name, kind=...)` | `struct`、`other_image`、`thumbnail`、`attachment` など任意の出力先へ、バイト単位でそのまま複製する |
| 画像を PNG / JPEG に変換する | `to_png(src, out, name)` / `to_jpeg(src, out, name)` | 既定の出力先は `other_image`。TIF を代表画像の PNG にするには `kind="main_image"` |
| PDF や SVG から代表画像を作る | `render_png(src, out, name, page=1, dpi=350)` | 下の注意を参照 |
| NumPy 配列や Pillow 画像を保存する(`cv2.imwrite` など) | `save_image(image, out, name)` | 形式はファイル名の拡張子で決まる。既定の出力先は `other_image`。OpenCV の配列は `channel_order="bgr"` |
| `fig.savefig(path)` | `save_figure(fig, out, name)` | 既定は `bbox_inches="tight"`。下の注意を参照 |
| 折れ線グラフを描いて保存する | `plot_lines(df, out, name, x=..., y=...)` | |
| `ax.set_xlim` / `ax.set_ylim`、`csv2graph(..., xlim=..., ylim=...)` | `plot_lines(..., xlim=..., ylim=..., xscale=...)` | 片側を `None` にするとその側は自動のまま。`ylim=(0, None)` で軸を 0 から始められる |
| 長さの違う複数の系列を 1 枚に重ねる | `plot_lines([df1, df2], ...)` | データフレームのリストで渡せる。`pd.concat(axis=1)` でまとめる必要はない |
| plotly の `fig.to_html()` をファイルに書く | `save_html_figure(fig, out, name)` | 下の注意を参照 |

`plot_lines` は、x/y の列または列のペアを指定できます。列のペアは `(x, y, label)` でも指定でき、`labels=` で全系列の凡例名を指定することもできます。データフレームのリストを渡すと、x/y の指定は各データフレームに適用され、`labels=` はデータフレームの順に並んだ全系列に名前を付けます。`grid=True` でグリッドを描きます。軸ラベルの文字サイズは `label_fontsize` を指定しない限り matplotlib の rcParams に従います。

:::warning[v1 と同じ画像を出したい場合]
`plot_lines` と `save_figure` は、既定で余白を詰めた(tight な)範囲で画像を保存します。v1 の `fig.savefig(path)` と同じ画像にするには `bbox_inches=None` を、`savefig(path, bbox_inches="tight", pad_inches=0)` と同じ画像にするには `pad_inches=0` を指定してください。
:::

`render_png` は、拡張子が `.pdf` ならそのページを `dpi` で描画し、`.svg` / `.svgz` なら SVG 自身の大きさで描画します。それ以外は `to_png` と同じく Pillow で PNG に変換します。既定の出力先は `main_image` で、既定値(1 ページ目、350 dpi)は v1 の simple-registration テンプレートと同じです。PDF と SVG には `pip install 'rdetoolkit[render]'` が必要で、SVG にはさらに Cairo のシステムライブラリが必要です。入っていない場合は、必要な extra とライブラリの名前を示す `ImportError` になります。PDF の描画には v1 の pdf2image(poppler)ではなく pypdfium2 を使うため、画素単位では v1 と一致しないことがあります。

`save_html_figure(fig, out, "chart.html")` は、plotly の Figure を `plotly.io.to_html` で書き出します。既定の出力先は `structured/` で、plotly.js は既定で CDN から読み込みます(`include_plotlyjs=`、`full_html=`、`kind=` で変更できます)。グラフの `<div>` の id は plotly のランダムな値ではなく、ファイル名の英数字の部分とファイル名の短いハッシュから決まります(例: `plotly-chart-3e67baf8`)。そのため毎回同じファイルになり、別のファイルの断片(`full_html=False`)を 1 ページに並べても id は重なりません。`div_id=` で指定することもできます。plotly はオプションの `rdetoolkit[plotly]` で入れ、ノードを実行したときにだけ import されます。

組込ノードの一覧と引数は [組込ノード](/rdetoolkit/usage/builtin-nodes) にあります。

### 外部の変換プログラムを実行する: `run_program`

v1 のテンプレートが `subprocess.run` で行っていた外部の変換プログラムの実行には、`run_program(args, ...)` を使います(#630)。

- 変換プログラムは `out.struct` や `out.logs` など、引数で渡したディレクトリに書き込みます。
- 標準出力と標準エラー出力は取り込まれ、`CompletedProgram`(`args`、`returncode`、`stdout`、`stderr`、秒単位の `duration`)として返ります。
- 0 以外の終了コード、起動できないプログラム、`timeout` の超過は、ErrorCode 3001 ではなく、`error_code`(既定 1)の `StructuredError` になります。既定のメッセージはコマンドライン、終了コード、実行時間、標準エラー出力の末尾の行を含み、`error_message` を指定するとそれに置き換わります。
- コマンドラインと結果はログにも出力されます。`env` は、引き継いだ環境変数に追加されます。
- Windows 用の変換プログラムでは、`wine="auto"` を指定すると、Windows 以外で `wine` を前に付け、`Path` の引数を Windows の形式に変換します(`/data/structured` は `Z:\data\structured`)。オプションの文字列に埋め込むパスは `to_wine_path` で変換してください(例: `f"-OutputFolder:{to_wine_path(out.struct)}"`)。文字列の引数はそのまま渡します。

{/* test: ga630-run-program */}
```python
import sys
import tempfile
from pathlib import Path

from rdetoolkit.nodes import run_program

with tempfile.TemporaryDirectory() as struct:
    export = Path(struct) / "export.txt"
    code = "import sys; open(sys.argv[1], 'w', encoding='utf-8').write('exported')"
    result = run_program([sys.executable, "-c", code, export], error_code=51, error_message="Converter failed")
    assert result.returncode == 0
    assert export.read_text(encoding="utf-8") == "exported"
```

### 処理ログをタイルの成果物にする: `artifact_logger`

v1 の `rdelogger.get_logger(name, file_path=Path(resource_paths.struct, "structured_log.txt"))` のように処理ログをタイルの成果物として書き出すには、`artifact_logger(out, filename, name=..., kind="struct")` を `with` で使います(#631)。ブロックの間だけ `name` のロガーにファイルハンドラーを追加し、終わると例外の有無にかかわらず取り除きます。ブロックの中で記録した行だけがファイルに入るので、モジュールで共有するロガーでも、次のタイルのファイルに行が重なりません。呼び出しはノードの呼び出しとして、コールログと RunReport の `node_calls` に記録されます。

{/* test: ga631-artifact-logger */}
```python
import logging
import tempfile
from pathlib import Path

from rdetoolkit import flow
from rdetoolkit.nodes import artifact_logger
from rdetoolkit.testing import make_output_context
from rdetoolkit.types import OutputContext

logger = logging.getLogger("eis")


def fit() -> None:
    logger.info("fitting started")
    logger.warning("baseline drift")


@flow
def pipeline(out: OutputContext) -> None:
    with artifact_logger(out, "structured_log.txt", name="eis"):
        try:
            fit()
        except Exception:
            logger.exception("fitting failed")
            raise


with tempfile.TemporaryDirectory() as tmp:
    out = make_output_context(Path(tmp))
    pipeline(out)
    lines = (out.struct / "structured_log.txt").read_text(encoding="utf-8").splitlines()
    assert [line.split(" - ", 1)[1] for line in lines] == ["[eis](INFO) - fitting started", "[eis](WARNING) - baseline drift"]
```

v1 と同じ点と、v2 で決めた点は次のとおりです。

- 行の書式は v1 と同じ `%(asctime)s - [%(name)s](%(levelname)s) - %(message)s` で、`fmt=` で変えられます。
- 既存のファイルには追記します(`mode="a"`、v1 と同じ)。`mode="w"` は最初の行を書くときに切り詰めます。
- 1 行も記録しなければ、ファイルは作られません(v1 と同じ)。
- `level=`(既定 `DEBUG`)より低い行は書きません。ロガー自身のレベルが高い場合は、ブロックの間だけ下げ、終わると戻します。
- 失敗したときの ERROR の行は、ブロックの中で `logger.exception(...)` を記録してから再送出すると残ります。
- ブロックに入ったコンテキスト(タイルのコードと、そこから呼ぶノード)で記録した行は、そのブロックのファイルにだけ書き込まれます。同じロガーを使う Runner を同じプロセスで並行して実行しても、行は混ざりません。
- どのブロックにも入っていないコンテキストの行(ブロックの中で起動したワーカースレッドなど)は、そのロガーで有効なすべてのブロックのファイルに書き込まれます。
- 別のプロセスの行は書き込まれません。ブロックの中で fork したワーカーがブロックの後も動き続ける場合も同じです。
- ブロックが重なっても、ロガーのレベルは最後のブロックが終わった時点で、最初のブロックの前の値に戻ります。
- `name` を省略すると、ファイル名から拡張子を除いた名前のロガーを使います。

### Runner の raw コピーを消す・差し替える: `remove_raw_copy` / `replace_raw_copy`

Runner は flow を実行する前に、タイルの入力ファイルを、`system.save_raw` が有効なら `raw/` に、`system.save_nonshared_raw` が有効なら `nonshared_raw/` にコピーします。v1 がデータセット関数の前にコピーしていたのと同じです。v1 のテンプレートがこのコピーを削除・置換していた処理には、`remove_raw_copy(out, config, filename)` と `replace_raw_copy(out, config, filename, members)` を使います(#623)。

- アップロードされた `*_meta.json` を `meta/` に保存し、raw データとしては残さない場合は `remove_raw_copy` を使います。
- ZIP の代わりに、展開したファイルを raw データとして保存する場合は `replace_raw_copy(out, config, archive.name, unzip_inputs(archive, tmp))` とします。
- どちらも有効な種類だけを操作し、無効な種類には触れません。呼び出しはコールログに記録されます。
- `replace_raw_copy` は、メンバーをファイル名で(アーカイブ内のサブディレクトリは保たずに)コピーしてから、元のコピーを削除します。
- コピーがない、同じ名前のメンバーが 2 つある、別の入力のコピーを上書きする、置き換える対象のコピー自体やその中のファイルをメンバーに渡す、といった場合は、何も変更せずに例外になります。

`out.path_for("nonshared_raw", name).unlink()` のように直接削除するコードは、これらに置き換えてください。

{/* test: ga623-raw-copy */}
```python
import tempfile
import zipfile
from pathlib import Path

from rdetoolkit.nodes import remove_raw_copy, replace_raw_copy, unzip_inputs
from rdetoolkit.testing import make_output_context
from rdetoolkit.types import RdeConfig

config = RdeConfig.model_validate({"system": {"save_raw": True, "save_nonshared_raw": True}})
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    archive = root / "upload.zip"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("image.tif", b"tif")
    out = make_output_context(root / "data")
    for directory in (out.raw, out.nonshared_raw):  # what the Runner copied before the flow
        (directory / "upload.zip").write_bytes(archive.read_bytes())
        (directory / "sample_meta.json").write_text("{}", encoding="utf-8")
    replace_raw_copy(out, config, "upload.zip", unzip_inputs(archive, root / "extracted"))
    remove_raw_copy(out, config, "sample_meta.json")
    stored = sorted(path.name for path in out.nonshared_raw.iterdir())
    assert stored == ["image.tif"]
```

## メタデータ: `rde2util.Meta` → `build_meta` / `save_meta`

| v1 | v2 |
|---|---|
| `Meta(metadef_path)` + `assign_vals(values)` + `writefile(path)` | `save_meta(build_meta(values, metadef_path), out)` |
| 繰り返しの値(variable)の `assign_vals` | `build_meta(values, metadef_path, repeated={key: [...]})` |
| `get_default_values` で読んだ既定値を足す | `build_meta({**read_key_values(...), **measured}, metadef_path)` |
| invoice の `custom` を metadata-def で検証する | `parse_invoice_meta(invoice, metadef_path)` |

`build_meta` は metadata-def.json に従って、キーの絞り込み、型の変換、定義の順への並べ替え、単位(`$Key` による参照を含む)の付与を行います。`save_meta` は v1 の `Meta.writefile` と同じ 4 スペースのインデントで `meta/metadata.json` を書きます(`indent=` で変えられます)。

値のキーには定義キーと `originalName` のどちらも使えます。v1 の `Meta.assign_vals` と同じく、両方がある場合は定義キーを優先し、`originalName` は定義キーがないときだけ参照します。定義キーが値 `None` で存在する場合は、`originalName` を参照せずにその項目を除外します。この規則は `match=` 引数で変えられます。

- `match="both"`(既定): 上の優先規則。
- `match="key"`: 定義キーだけを使い、別名を照合しない。
- `match="original_name"`: 宣言された `originalName` だけを使う。`originalName` が未指定または `null` の定義は、定義キーを使う。

第 2 引数にはファイルのパスの代わりに定義の辞書(Mapping)も渡せます。共有の定義をメモリ上で絞り込んで渡せるので、一時ファイルは要りません。

空文字列の扱いは v1 と異なります。`build_meta` は文字列の前後の空白を除いてから空かどうかを判定し、空の値を次のように扱います。

| スキーマの型 | 既定 | `keep_empty_strings=True` |
|---|---|---|
| `string` | 値を除外する | format が許す場合に `""` を保持する |
| `number`、`integer`、`boolean` | 型変換の前に除外する | `StructuredError`(`ecode=1`) |

繰り返しの値にも同じ規則を適用し、行の位置は保ちます。空でない不正な値はどちらの設定でも型変換のエラーになります。v1 の `Meta.assign_vals` と `parse_invoice_meta` の規則は変わらず、空白だけの数値・整数・真偽値は従来どおり型変換のエラーになります。

## invoice の custom の値: `castval` → `set_custom_fields`

v1 の `castval` / `_assign_invoice_val` のように `invoice.custom` を更新するには、`set_custom_fields(invoice, updates)` を使います(#603)。入力の invoice は変えずに新しい `InvoiceData` を返し、各値を `invoice.schema.json` の `type` と `format` で変換します。

| スキーマ | 受け付ける値 | 格納される値 |
|---|---|---|
| `integer` | 数字の文字列(単位付きの `"12 mm"` も可)、整数値の float(`3.0`) | `int` |
| `number` | 数値の文字列(単位付きも可) | 整数なら `int`、それ以外は `float` |
| `boolean` | 文字列 `"true"` / `"false"`(大文字小文字と前後の空白は区別しない)。文字列以外の値は Python の真偽値として評価する | `bool` |
| `string` + `date` / `date-time` / `time` | dateutil で解釈できる文字列、`date` / `datetime` オブジェクト | `2023-07-19` / ISO 8601 / `13:04:05` の形の文字列 |
| `string`(他の format、または format なし) | 任意 | そのまま |
| すべての型 | `None`、NaN、`NaT`、`pd.NA`(NumPy の NaN / NaT も含む) | `None` |
| すべての型 | `""` または空白だけの文字列 | 適用しない。キーは元の値のまま(#619) |

`dtype_backend="numpy_nullable"` で読んだ空のセル(`pd.NA`)も `None` になります。古い値を残したいときは、空の値を `updates` から除いてから渡してください。NumPy のスカラー(`np.int64` など)は対応する Python の値として変換するので、そのまま `save_invoice` で保存できます。`custom` の既存のキーは順序を保ち、新しいキーは末尾に追加されます。

空文字列や空白だけの文字列(`read_excel(..., dtype=str, keep_default_na=False)` で読んだ空のセルなど)は適用しません。キーは `custom` の現在の値のまま、または存在しないままです。`build_meta` が空文字列を省くのと同じ扱いです。`keep_empty_strings=True` を指定すると、他の値と同じく変換します。日付の format のない `string` の項目にはそのまま格納し、`integer` / `number` / `boolean` と日付の format では型の不一致になります。

format のない `string` の項目は、文字列以外の値も v1 の `castval` と同じくそのまま保持します。その値は処理後の invoice の検証で失敗する(`1.5 is not of type 'string'`、ErrorCode 4001)ので、意図して変換してください。入力どおりの桁(`1.50`)を残すには、セルを文字列として読みます(`read_excel(..., dtype=str)` / `read_csv(..., dtype=str)`)。`str(1.5)` は `1.5` になります。

スキーマを引く範囲とエラーは次のとおりです。

- flow に注入される invoice は、すべてのモードで `tasksupport/invoice.schema.json` を持ちます(#620)。そのため `schema=` は省略でき、別のスキーマで変換するときだけ辞書かパスを渡します。スキーマがない invoice では `ValueError` になります。
- スキーマにないキーはコード 4011(`InvoiceCustomKeyUndefined`)の `StructuredError` になります(#621)。
- 型に合わない値(`"true"` / `"false"` 以外の文字列を `boolean` に渡した場合も含む)は、v1 と同じメッセージの `StructuredError`(コード 1)になります。
- `cast=False` を指定すると、値を変換せずに格納し、スキーマも読みません(スキーマにないキーも受け付けます)。
- 結果は `save_invoice(invoice, out)` でタイルの `invoice.json` に保存します。

表計算の列から値を埋める場合は、`resolve_custom_key(schema, label)` が、`label.ja` または `label.en` が一致する項目のキーを返します。ラベルは前後の空白を除いて完全一致で比べます。`lang="ja"` / `"en"` で照合する言語を限定できます。どの項目にも一致しないラベルはコード 4012(`InvoiceCustomLabelUnknown`)、2 つ以上の項目に一致するラベルはコード 4013(`InvoiceCustomLabelAmbiguous`)の `StructuredError` になります。4011〜4013 はメッセージに対処の方法を含み、flow が `error_code=` を宣言していてもコードが置き換わりません。

{/* test: ga603-custom-fields */}
```python
from rdetoolkit.nodes import resolve_custom_key, set_custom_fields
from rdetoolkit.types import InvoiceData

schema = {"properties": {"custom": {"properties": {
    "measured_date": {"type": "string", "format": "date", "label": {"ja": "測定日", "en": "Measured date"}},
    "cycles": {"type": "integer", "label": {"ja": "サイクル数", "en": "Cycles"}},
}}}}
invoice = InvoiceData(raw={"custom": {"measured_date": None, "cycles": None}}, schema=schema)
row = {"測定日": "2023/07/19", "Cycles": "12"}
updates = {resolve_custom_key(schema, label): value for label, value in row.items()}
invoice = set_custom_fields(invoice, updates)
assert invoice.raw["custom"] == {"measured_date": "2023-07-19", "cycles": 12}
```

v1 の関数との細かな違い(format が `uri` などの項目、`None` の扱いなど)は [v1 と結果が変わるケース](/rdetoolkit/migration/differences) にあります。

## 設定: `Config` → `RdeConfig`

flow には v2 の設定モデル `rdetoolkit.types.RdeConfig` が渡されます。v1 の `rdetoolkit.models.config.Config` とは別のモデルで、未知のキーを受け付けません。

| v1(`Config`) | v2(`RdeConfig`) | 補足 |
|---|---|---|
| `srcpaths.config.system.<key>` | `config.system.<key>` | `extended_mode`、`save_raw`、`save_nonshared_raw`、`save_thumbnail_image`、`magic_variable`、`save_invoice_to_structured`、`feature_description` |
| `system.extended_mode` | `config.system.extended_mode` | 書ける値と、入力との食い違いの扱いが v1 と違う。下の注意を参照 |
| `multidata_tile.ignore_errors` | `execution.on_iteration_error`(`continue` / `fail_fast`) | 既定値の違いは [v1 と結果が変わるケース](/rdetoolkit/migration/differences) を参照 |
| `multidata_tile.order` | `multidata_tile.order`(`name` / `filesystem`) | タイルを割り当てる順序。既定は `name`(#597) |
| `smarttable.save_table_file` | `smarttable.save_table_file` | |
| `srcpaths.config.custom` や設定ファイルの独自のセクション | `config.custom` | 下の「テンプレート固有の設定」を参照 |
| `traceback` | なし | flow の入口ではトレースバックの設定を使わない |

`data/tasksupport/rdeconfig.yaml` は v1 形式のまま読み込まれ、Runner が `RdeConfig` に変換します。各フィールドの型と既定値は [設定ファイル仕様](/rdetoolkit/reference/config) にあります。

:::note[`system.extended_mode` の書き方]
v2 の正式なモード名は `invoice`、`multidatatile`、`smarttable`、`excelinvoice`、`rdeformat` です。v1 の `Invoice`、`MultiDataTile`、`SmartTableInvoice`、`ExcelInvoice`、`RDEFormat` も、綴りが完全に一致すれば使えます。それ以外の綴りや大文字小文字の違いは、有効な名前を示す設定エラー(1002)になります。省略と `null` は自動選択です。flow の入口では、明示したモードと入力が食い違うと、上書きせずにエラーにします。詳しくは [登録モードの選び方の変更](/rdetoolkit/migration/differences#mode-selection) を参照してください。

検証後の `config.system.extended_mode` は常に `str` です。型付きの Python コードでモードを未指定にするときは、`V2SystemSettings(extended_mode=None)` とせず、引数を省略してください。`None` を渡せるのはマッピング(`load_run_config(overrides=...)` や `RdeConfig.model_validate(...)`)と YAML の `null` だけで、型チェッカーは `extended_mode=None` を `arg-type` エラーにします。
:::

### テンプレート固有の設定

rdetoolkit ではなくテンプレート自身が使う設定は、v2 では `custom:` の下に置きます。v1 のテンプレートの多くは、これを `tasksupport/rdeconfig.yaml` の `system:` と並ぶトップレベルのセクションに置いています。v2 はこのセクションを警告なしで `config.custom["<セクション名>"]` として読むので、テンプレートは変更せずに動きます(#624)。次の例は v1 形式の `tasksupport/rdeconfig.yaml` です。

{/* test: template-settings-v1 */}
```yaml
system:
  extended_mode: null
sem:
  magnification_key: Mag
  thumbnail: true
```

flow からは `config.custom["sem"]["magnification_key"]` で参照します。

- 同じ名前がこのセクションと `custom:` の両方にある場合は、`custom:` が優先されます。
- マッピングでないトップレベルの値(例: `vendor: acme`)も `custom` に保持しますが、`custom:` の下へ移すよう求める警告を出します。
- `sytem:` のように v1 のセクション名に近い名前のセクションは、似ているセクション名を示す警告を出します。その設定は `custom` に保持され、適用されません。
- v1 の入口のコールバックには、v1 と同じく `custom:` セクションが `srcpaths.config.custom` として、独自のトップレベルのキーはそのまま `srcpaths.config` の属性として渡されます(#586)。

プロジェクト直下の `rdeconfig.yaml` と `pyproject.toml` の `[tool.rdetoolkit]` は v2 形式で、未知のトップレベルのセクションを設定エラー(1002)にします。そのため `sytem:` のような打ち間違いは、ここで失敗します。プロジェクト直下の `rdeconfig.yaml` では同じ設定を `custom:` の下に書きます。

{/* test: template-settings-v2 */}
```yaml
custom:
  sem:
    magnification_key: Mag
    thumbnail: true
```

### main.py で設定を読み込み、一部を変える

`main.py` で設定を読み込み、一部だけ変えて実行するには `rdetoolkit.runner.load_run_config` を使います。Runner と同じ順序で設定ファイルを探し、`overrides` を再帰的にマージした `RdeConfig` を返します。次の例は tasksupport の他の値を保ったまま、モードだけを変えます。

{/* test: load-run-config */}
```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.runner import load_run_config
from rdetoolkit.types import RdeConfig


@flow
def pipeline(config: RdeConfig) -> None:
    print(config.system.extended_mode)


config = load_run_config(overrides={"system": {"extended_mode": "MultiDataTile"}})
report = workflows.run(flow=pipeline, config=config)
if report.status != "success":
    raise SystemExit(1)
```

`load_run_config(root=None, *, overrides=None)` の `root` にはプロジェクトのルートか data ルートを渡します(省略時はカレントディレクトリ)。探す順は、プロジェクト直下の `rdeconfig.yaml`、`pyproject.toml`、data ルートの `tasksupport/` の `rdeconfig.yaml`、`rdeconfig.yml`、`pyproject.toml` です。`run(flow=..., config=...)` に `RdeConfig` オブジェクトを渡すと、そのオブジェクト全体が設定として使われ、設定ファイルは読まれません。辞書を渡した場合は、見つかった設定ファイルの上に重ねてマージされます。

## エラーコードの指定 [#error-codes]

v1 の `@catch_exception_with_message(error_code=..., error_message=...)` には、2 通りの移し方があります。

- `job.failed` の `ErrorCode` を v1 と同じ値に保つ必要がある場合は、`@flow(error_code=..., error_message=...)` に書き換えます。
- その必要がなければ、利用者に伝えたい失敗を `ProcessingError` で送出し、デコレータを外します。

### flow デコレータの `error_code` / `error_message`

{/* test: error-code-decorator */}
```python
@flow(error_code=50, error_message="入力 CSV を処理できません ({error_type}: {error})")
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    ...
```

- flow 本体(と prepare)で起きた例外は、指定したコードとメッセージで `job.failed` と `RunReport.error` に書かれます。v2 の 2 つの入口(`workflows.run(flow=...)` と `rdetoolkit run`)で同じです。
- `error_code` だけを指定すると、メッセージは元の例外のものが使われます。`error_message` だけを指定すると、コードは 3001 になります。
- `error_message` の `{error}` は例外のメッセージ、`{error_type}` は例外のクラス名に置き換わります。それ以外の波括弧はそのまま残ります。
- flow 本体で送出した `StructuredError` は、v1 の `catch_exception_with_message` と同じく、自身のコードとメッセージを保ちます。`ProcessingError` と、コード 4011〜4013 も置き換わりません。
- この置き換えは Runner から実行したときだけ行われます。テストなどで flow を直接呼んだ場合は、元の例外がそのまま送出されます。`KeyboardInterrupt` や `SystemExit` などのプロセスを制御する例外は変換されません。

v1 の `catch_exception_with_message` を書き換えるときは、`error_code=1` を明示してください(#596)。v1 のデコレータは素の例外を、コード 1 で、メッセージの先頭に `Error: ` を付けた `StructuredError` に変えます。`error_message` だけを移すとコードは 3001 になり、`job.failed` の `ErrorCode` が 1 から変わります。v1 と同じ `job.failed` にするには、次のように対応させます。

| v1 の `catch_exception_with_message` の引数 | flow デコレータの引数 |
|---|---|
| `error_message="m"` | `error_code=1, error_message="Error: m"` |
| なし | `error_code=1, error_message="Error: {error}"` |
| `error_code=c, error_message="m"` | `error_code=c, error_message="Error: m"` |
| `error_code=c` | `error_code=c, error_message="Error: {error}"` |

`Error: ` の接頭辞が要らなければ、`error_code=1, error_message="m"`、引数なしの場合は `error_code=1` だけで構いません。コードは同じで、メッセージがそれぞれ `m`、例外の文字列になります。

### `ProcessingError` で利用者に失敗を伝える

`catch_exception_with_message` は非推奨になりました。デコレータを付けた時点で `DeprecationWarning` が出ます。動作は変わらず、v2 では削除しません。

`ErrorCode` を v1 と同じ値に保つ必要がなければ、利用者に伝えたい失敗を `ProcessingError(message, remediation=...)` で送出します。エラーコードは指定しません。Runner が 3007(`ProcessingFailed`)として `RunReport`、反復のログ、`job.failed` に書き込み、メッセージの後ろに `Remediation: <対処法>` を付けます。`remediation` を省略すると、カタログの既定の文になります。`raise ... from exc` で元の例外を残せます。`ValueError` などの通常の例外はこれまでどおり 3001 です。次の例は、ファイルが見つからないときの `FileNotFoundError` を `ProcessingError` に置き換えます。

{/* test: processing-error */}
```python
from pathlib import Path

from rdetoolkit.exceptions import ProcessingError


def read_sample(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise ProcessingError(
            "Input file was not found.",
            remediation="Check that the file is in inputdata.",
        ) from exc


try:
    read_sample(Path("missing.csv"))
except ProcessingError as error:
    caught = error

assert caught.code == 3007
assert isinstance(caught.__cause__, FileNotFoundError)
```

`ProcessingError` は、flow の `error_code` / `error_message` でも `catch_exception_with_message` でも変換されず、3007 と対処法を保ちます。エラーコードの全体像は [エラーコードの考え方](/rdetoolkit/concepts/error-codes) にあります。

## 次のステップ

- [migrate check で移行箇所を探す](/rdetoolkit/migration/migrate-command): この表で書き換える箇所を、ソースから一覧にします。
- [v1 と結果が変わるケース](/rdetoolkit/migration/differences): 書き換えた後に、出力やエラーコードが v1 と変わるケースを確かめます。
- [実装レシピ](/rdetoolkit/migration/recipes): この表の API を組み合わせた、そのまま動く flow の例があります。
- [公開テンプレートの書き直し](/rdetoolkit/migration/cases): 公開テンプレートごとの対応表と、v1 の出力との比較結果があります。
- [v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow): flow、組込ノード、`build_meta` を使った処理を通して試せます。
