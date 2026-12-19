---
title: "RDE_XPS: 行単位のパーサと、検証できない経路の止め方"
slug: migration/cases/xps
sidebar:
  label: RDE_XPS
---

X 線光電子分光(XPS)のテンプレートを v2 に書き直した事例です。行単位で状態を持って読むパーサを、テキストを受け取って値を返す純粋関数に書き直します。外部の変換ツールに依存する経路は移植せず、明示的に止めます。v1 のテンプレートは [nims-mdpf/RDE_XPS](https://github.com/nims-mdpf/RDE_XPS) にあります。

:::caution[元のリポジトリを先に確認してください]
このページは、[nims-mdpf/RDE_XPS](https://github.com/nims-mdpf/RDE_XPS) のコミット [`70e0849`](https://github.com/nims-mdpf/RDE_XPS/tree/70e0849c1c6810a700f51901e880978e4f79343f)(2026-08-25)のテンプレートを書き直した例で、その時点の内容にとどめています。元のリポジトリが v2 に対応した後は、このページではなく元のリポジトリを使ってください。テンプレートを移すときは、いつも先に元のリポジトリで最新の状態を確認してください。
:::

:::warning[検証した範囲]
v1 の出力と比べたのは VAMAS 形式(`.vms`)だけです。ULVAC-PHI 形式(`.spe` / `.pro` / `.ang`)は移植も比較もしていません。書き直したフローは ULVAC-PHI の入力を受け取るとエラーで止めます。ULVAC-PHI の利用者は、移植して検証が済むまで v1 の入口を使い続けてください。
:::

:::note[記録したバージョンとその後の修正]
比較は v1 が rdetoolkit 1.7.1、v2 が 2.0.0rc1 系のプレリリース版で行いました。記録の後に、`@flow(error_code=)` が本体の `StructuredError` を上書きしなくなり([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589))、`save_figure` の余白の指定と `error_message` の `{error}` が入りました([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。本文はこれに合わせて書き、比較の結果は記録したときのまま載せています。比較は取り直していません。
:::

## このテンプレートについて

- 対象: X 線光電子分光の測定ファイルです。装置のメーカーは `tasksupport/rdeconfig.yaml` の `xps.manufacturer` で選びます。
  - `scienta_omicron`: VAMAS 形式(ISO 14976)の `.vms`。純 Python で読みます。
  - `ulvac_phi`: `.spe` / `.pro` / `.ang`。同梱の Windows 用実行ファイル `MPExport.exe` を wine で動かしてテキストに変換し、そのテキストを読みます。
- 対応モード: invoice のみです。`extended_mode` は指定しません。`magic_variable` と `save_thumbnail_image` は有効です。
- v1 の構成:
  - `main.py` が `workflows.run(custom_dataset_function=datasets_process.dataset)` を呼びます。
  - `modules/datasets_process.py` の `dataset` は `@catch_exception_with_message()`(引数なし)で包まれています。
  - 処理の本体は `modules_xps/` にあります。中身はファクトリ、メーカー別・拡張子別の FileReader / MetaParser / GraphPlotter、構造化ファイルを出力する処理です。
  - 全体で約 3,600 行あり、そのうち `.vms` の経路に関わるのは約 1,700 行です。
- この事例で学べること:
  - 行単位で状態を持って読むパーサを、テキストを受け取って値を返す純粋関数に書き直す方法。
  - 定数のメタと、ブロックごとに繰り返すメタを、`build_meta(..., repeated=...)` にそのまま渡す方法。
  - テンプレート独自の設定セクション(`xps:`)を、v2 の `config.custom` で扱う方法。
  - 外部の変換ツールに依存する経路を、移植せずに明示的に止める判断。

## v1 の処理の棚卸し

| 手順 | v1 のコード | 出力 | 条件・エラー |
|---|---|---|---|
| 設定の読み込み | `XpsFactory.get_config`: `rdeconfig.yaml` を自前で `yaml.safe_load` で読み、invoice_org の `custom.no3dimage` で上書きする | なし | ファイルが無い、または読めないと StructuredError |
| 入力の選択 | `XpsFactory.get_objects`: メーカーごとに拡張子を確かめ、使うクラスを選ぶ。`default_value.csv` も読む | なし | 拡張子が違うと `Format Error: Input data extension is incorrect` |
| 変換(ULVAC-PHI のみ) | `convert_raw2txt_with_wine` | 変換した結果のテキストを `structured/` に置く | wine と `MPExport.exe` が必要 |
| 読み込み | vms の `FileReader.read`: 文字コードを判定し、ヘッダとブロックを行単位で読む | なし | 途中でファイルが終わると `end of file: <stem>` |
| メタデータ | vms の `MetaParser.parse` で値を集め、`Meta.assign_vals` を 3 回(既定値 → 定数 → 繰り返し)呼んでから `writefile` で書く | `meta/metadata.json`(constant と、ブロックごとの variable の行。単位付き) | 常に出す |
| 構造化ファイル | `StructuredDataProcessor.save_file` | `structured/<stem>.txt`(ヘッダとブロックを書き出したもの)、`structured/<stem>.csv` | ブロックが複数あれば、CSV の列名に `(dataN)` を付ける |
| グラフ | vms の `GraphPlotter.plot_main` | `main_image/<stem>.png`。系列ごとに `other_image/<stem>_<legend>.png` | other_image は、ブロックが 2 つ以上のときだけ出す |
| invoice の書き換え(ULVAC-PHI のみ) | `InvoiceWriter.overwrite_invoice_measured_date` | `invoice/invoice.json` の測定日 | ULVAC-PHI のときだけ |
| Runner | フレームワーク | `nonshared_raw/`、`thumbnail/`、`invoice/`(magic variable) | `rdeconfig.yaml` の設定に従う |
| エラー | `@catch_exception_with_message()`(引数なし) | `job.failed` | どの失敗も ErrorCode 1。メッセージは `Error: <内側のメッセージ>` |

## v2 での設計

フローの形:

```text
main.py: workflows.run(flow=pipeline, exit_on_failure=True)
  pipeline(paths, out, config)               @flow(error_code=1)
    load_settings(config.custom, read_json(paths.invoice_org))
    select_input(paths.rawfiles, settings)
    read_default_values(read_text(default_value.csv))
    read_vamas(read_text(rawfile)) → build_spectra_table
    collect_meta → build_meta → save_meta                 → meta/metadata.json
    render_vamas_text → save_text(kind="struct")          → structured/<stem>.txt
    name_csv_columns → save_csv                           → structured/<stem>.csv
    plot_options → plan_graphs → draw_graph → save_figure → main_image/ と other_image/
  Runner: nonshared_raw/、thumbnail/、invoice/(rdeconfig.yaml の設定どおり)
```

組込ノード:

- `read_json`: invoice_org を読みます。
- `read_text`: `.vms` と `default_value.csv` を読みます。文字コードの扱いは v1 と同じ規則です。
- `build_meta` / `save_meta`: metadata.json を組み立てて書きます。
- `save_text(kind="struct")`: `.txt` を書きます。
- `save_csv`: `.csv` を書きます。
- `save_figure(kind=main_image|other_image)`: 画像を書きます。

自前ノード(11 個):

- `load_settings`: `config.custom["xps"]` を読み、invoice の `custom.no3dimage` で上書きします(v1 の `get_config` に当たる)。
- `select_input`: メーカーと拡張子を確かめます。ULVAC-PHI の入力は `StructuredError` で止めます。
- `read_default_values`: `default_value.csv` を辞書に変換します。
- `read_vamas`: VAMAS のパーサです。本体は別のモジュール `vamas.py` に置きます。
- `build_spectra_table`: ブロックごとに (x, y) の列の組を作ります。
- `collect_meta`: 定数の値と、ブロックごとの繰り返しの列を集めます。
- `render_vamas_text`: `.txt` の本文を作ります。
- `name_csv_columns`: v1 と同じ CSV の列名を付けます。
- `plot_options`: グラフのタイトル、軸名、x 軸の反転、凡例を決めます。
- `plan_graphs`: 描く画像の一覧を作ります。
- `draw_graph`: v1 と同じ matplotlib の書式で、1 枚の図を作ります。

ProcessingTemplate は使いませんでした。手順の数と順序(読む → メタ → txt → csv → グラフ)は v1 で決まっていて、グラフの枚数はブロックの数で変わります。普通の `@flow` と `for` ループで書く方が、v1 との対応を追いやすくなります。

エラーコード:

- v1 のデコレータは引数なしで、どの失敗も ErrorCode 1 になります。v2 では `@flow(error_code=1)` にしました。
- 自前ノードの中で投げる `StructuredError` もすべてコード 1 にそろえました。
- 本体で送出した `StructuredError` は、`@flow(error_code=...)` があっても自分のコードとメッセージを保ちます(記録の時点では上書きされていましたが、[#589](https://github.com/nims-mdpf/rdetoolkit/issues/589) で修正されました)。このテンプレートは内側もすべてコード 1 なので、どちらのバージョンでも ErrorCode は変わりません。

v1 の `modules_xps/` はコンテナに残っています(Dockerfile がコピーする)。ただし、v2 のフローはこれを import しません。

## 置き換え対応表

| v1 | v2 | 補足 |
|---|---|---|
| `workflows.run(custom_dataset_function=dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | 失敗なら 1、一部失敗なら 2 で終了する |
| `@catch_exception_with_message()` | `@flow(error_code=1)` | `job.failed` のメッセージには `Error: ` の接頭辞が付かない(「つまずきやすい点」を参照) |
| `get_config` が `rdeconfig.yaml` を自前で `yaml.safe_load` で読む | `config: RdeConfig` の `config.custom["xps"]` | トップレベルの `xps:` は `custom` に移されて残る |
| `resource_paths.invoice_org` を `read_from_json_file` で読む | `read_json(paths.invoice_org)` | |
| `rde2util.get_default_values(...)` | 自前ノード `read_default_values(read_text(...))` | |
| `FileReader.read`(開いたファイルを状態として持つ) | `read_vamas(read_text(rawfile), rawfile.stem)` → `VamasFile` | 文字コードの判定は `read_text` が行う |
| `Meta(metadata_def)` に `assign_vals` を 3 回、そのあと `writefile` | `build_meta(values, metadef_path, repeated=...)` と `save_meta(..., out)` | 下に例を示す |
| `pretreated_data.to_csv(resource_paths.struct / ..., index=False)` | `save_csv(df, out, f"{stem}.csv")` | `index=False` は既定値 |
| `open(txt_file, "w")` に `print` で書く | `render_vamas_text` が文字列を返し、`save_text(..., kind="struct")` で書く | |
| `fig.savefig(png_file_path)` | `save_figure(fig, out, name, kind=..., dpi=100.0)` | 図を閉じるのは呼び出し側の責任 |

抜粋の import(rdetoolkit の名前だけを示します。`collect_meta`、`plan_graphs`、`XpsSettings` などは書き直しのパッケージの名前です):

```python
from typing import Any

import matplotlib.pyplot as plt

from rdetoolkit import node
from rdetoolkit.exceptions import StructuredError
from rdetoolkit.nodes import build_meta, save_figure, save_meta
```

メタデータ(v1):

```python
metaobj.assign_vals(self.default_value)
metaobj.assign_vals(const_meta_info)
metaobj.assign_vals(repeated_meta_info)

metaobj.writefile(str(save_path))
```

メタデータ(v2)では、`collect_meta` が既定値と定数を `values` にまとめ、ブロックごとの値を `repeated` にまとめます。

```python
collected = collect_meta(vamas, defaults)
save_meta(build_meta(collected.values, metadef_path, repeated=collected.repeated), out)
```

```python
    repeated = {k: [block.get(k) for block in blocks] for k in keys if k not in const and k not in columns}
    repeated.update(columns)
    return CollectedMeta(values={**defaults, **const}, repeated=repeated)
```

v1 は `abscissa_end` などのリストを定数の側の辞書に入れていました。v2 ではこれらを `repeated` の側に移しました。どちらも metadata-def で `variable` が指定されている項目なので、出力される metadata.json は同じになります。

設定(v1):

```python
with open(rdeconfig_file) as file:
    config: dict = yaml.safe_load(file)
...
invoice_obj = read_from_json_file(invoice_org_path)
config["xps"]["no3dimage"] = invoice_obj["custom"]["no3dimage"] \
    if invoice_obj.get("custom", "").get("no3dimage") is not None \
    else False
```

設定(v2):

```python
@node(version="1.0.0")
def load_settings(custom: dict[str, Any], invoice_org: dict[str, Any]) -> XpsSettings:
    xps = custom.get("xps")
    if not isinstance(xps, dict) or "manufacturer" not in xps:
        msg = "Invalid configuration file: rdeconfig.yaml has no 'xps.manufacturer'"
        raise StructuredError(msg, 1)
    no3dimage = invoice_org.get("custom", {}).get("no3dimage")
    ...
```

グラフ(v2)は枚数を決める処理(`plan_graphs`)、描く処理(`draw_graph`)、保存する処理(`save_figure`)を分けました。

```python
    for graph in plan_graphs(table, options):
        fig = draw_graph(graph, options)
        try:
            save_figure(fig, out, graph.filename, kind=graph.kind, dpi=FIGURE_DPI)
        finally:
            plt.close(fig)
```

## 書き直しの手順

1. 棚卸し: `dataset` から呼ばれる経路を、メーカーと拡張子の組ごとに追い、棚卸しの表を作りました。
   - 出力の条件(other_image はブロックが 2 つ以上のとき、CSV の列名の `(dataN)`)を書き出しました。
   - エラーコードが常に 1 であることを確かめました。
   - `.vms` の経路と ULVAC-PHI の経路の境目を確定しました。
2. パッケージの作成: v2 用のパッケージを新しく作りました。
   - `pipeline.py`: フロー
   - `nodes.py`: ノード
   - `vamas.py`: パーサ
   - `main.py` は、v2 の `workflows.run(flow=...)` を呼ぶだけの 3 行にしました。
3. パーサの移植:
   - v1 の FileReader はインスタンスの属性に状態を持ち、開いたファイルから 1 行ずつ読みます。v2 ではテキストを受け取って `VamasFile(stem, meta, blocks)` を返す関数 `parse_vamas` にしました。
   - 行の扱いは v1 と同じにしました。右側の空白を削る、NUL を除く、`1E37` を `""` にする、の 3 つです。
   - 両方のサンプルで、`.txt` が v1 の出力とバイト単位で一致することを確かめました。
4. ノード化: メタ、`.txt`、`.csv`、グラフの各処理を、値を返すノードに分けました。書き込みは組込ノードに任せました。ノードを直接呼ぶ単体テストで、`collect_meta` から `build_meta`、`save_meta` を通した metadata.json が、v1 と JSON として一致することを確かめました。
5. フローと main.py: 手順の順序を v1 に合わせて `pipeline` を書き、`@flow(error_code=1)` を付けました。
6. テスト:
   - ノード単位のテストを書きました。
   - `workflows.run(flow=pipeline)` を実際の入力のツリーで動かす通しのテストを、3 件書きました。成功する 2 件と、空のファイルで失敗する 1 件です。
   - 失敗のテストでは、`job.failed` が `ErrorCode=1` で始まることを確かめました。
7. 比較: v1(rdetoolkit 1.7.1)の出力と、v2 のフローの出力を、「検証」の基準で比べました。v1 の入口のまま v2 で動かした出力も、同じ基準で比べました。
8. 差分の解消:
   - 画像の解像度は v1 の既定に合わせて `dpi=100.0` と `figsize=(6.4, 4.8)` を明示しました。
   - 列名の付け方と、小数の丸めの規則は、v1 から写しました。
   - 残った差分は「検証」に書いた 2 点だけになりました。

## つまずきやすい点

- テンプレート独自の設定セクション:
  - v1 は `rdeconfig.yaml` のトップレベルにある `xps:` を自前で読んでいました。v2 の設定は厳格で、知らないキーを受け付けません。
  - トップレベルの `xps:` は `config.custom["xps"]` に移されて残ります。記録したバージョンでは、そのとき実行のたびに UserWarning(`Legacy configuration key 'xps' is preserved under custom.`)が出ていました。
  - この事例では tasksupport を変えずに済ませるため、この警告を受け入れました。現在は、マッピングの節はこの警告を出さずに `config.custom` へ入ります([#624](https://github.com/nims-mdpf/rdetoolkit/issues/624))。プロジェクト直下の v2 形式の `rdeconfig.yaml` に書く場合は、`custom:` の下に置きます。
- job.failed のメッセージ:
  - v1 は `Error: end of file: XPS_empty` と書き、v2 の `@flow(error_code=1)` は `end of file: XPS_empty` と書きます。
  - 記録したバージョンでは、`error_message=` を指定すると内側のメッセージが置き換わって消え、接頭辞を付ける書式の指定もありませんでした。
  - 現在は、本体で送出した `StructuredError` は `error_message=` があっても自分のメッセージを保ちます([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589))。`error_message` の `{error}` が使えるのは、それ以外の例外だけです([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。そのため、`StructuredError` で止める失敗に `Error: ` の接頭辞を付けるには、送出するメッセージ自体に接頭辞を書くことになります。この書き直しでは接頭辞の違いを許容しました。
- `default_value.csv`: 記録したバージョンの組込ノードには、`key,value` 形式の tasksupport ファイルを辞書として読むものがありませんでした。`read_csv_with_header` は DataFrame を返します。数行の自前ノード(`csv.DictReader`)で書きました。記録の後に、v1 の `get_default_values` と同じ結果を返す組込ノード `read_key_values` が追加されました([#629](https://github.com/nims-mdpf/rdetoolkit/issues/629))。置き換えての比較は取り直していません。
- 画像の保存: 記録したバージョンの `save_figure` は常に `bbox_inches="tight"` で保存したので、v1 の `fig.savefig` とは画像の大きさが変わりました(ファイル名は同じ)。現在は `bbox_inches=None` で v1 と同じく図の全体を書けます([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。画像の比較は取り直していません。
- 行単位のパーサの細かい規則: 移植でいちばん手間がかかったのは、v1 の行の扱いを 1 バイトも変えずに保つことでした。再現した細部はパーサのコメントに書き残しました。
  - ヘッダの 4 行はファイルの終わりを確かめずに読みます。そのため、ここに空行があると `ValueError` になります。
  - `1E37` は VAMAS で「値なし」を表す目印で、`""` に置き換えます。
  - 横軸の値は増分の小数桁数で丸めます。
- 元テンプレートの挙動の再現。次の点は v1 の挙動のまま再現しました。
  - `.txt` には、複数行の `comment` / `block_comment` を引用符で囲む処理があります。しかし出力の前に元の値で上書きされるので、引用符なしで出力されます。
  - VAMAS の実験ヘッダにある将来の拡張用の項目(experiment entries)を、block entries の件数で読みます。
  - `measurement.measured_date` は日付から計算しますが、metadata-def に無いので、出力には残りません。v1 は時刻の付かない日付に `.astimezone()` を使っていたため、計算結果は実行環境のタイムゾーンで変わります。
  - XRD テンプレートから残った XML のモデル(`models.py`)は、型の別名にしか使われていないので、v2 には移しませんでした。
- ULVAC-PHI の経路(移植していません):
  - v1 のこの経路は変換ツール `MPExport.exe` を wine で動かし、その結果のテキストを `structured/` に書いてから読みます。v1 では `.spe` / `.pro` の読み込み、メタ、グラフのコードだけで約 1,900 行あります。
  - 記録したバージョンには、外部の変換ツールを呼ぶ組込ノードがありませんでした。記録の後に、組込ノード `run_program` が追加されました([#630](https://github.com/nims-mdpf/rdetoolkit/issues/630))。`wine="auto"` で Windows 以外では `wine` を前に付け、パスの引数を Windows の形式に変えます。この経路を `run_program` で移植できるかは、試していません。
  - この経路は検証できません(「検証」を参照)。そのため v2 のフローでは、`select_input` がこの経路の入力を `StructuredError`(コード 1)で明示的に止めます。気づかないうちに違う出力を作ることはありません。

```python
    if settings.manufacturer != "scienta_omicron":
        # ULVAC-PHI needs MPExport.exe under wine (not ported: no oracle could be produced without wine)
        msg = f"ULVAC-PHI input ({suffix}) is not supported by this flow: the MPExport.exe conversion under wine is not ported"
        raise StructuredError(msg, 1)
```

## 検証

比較の基準:

- ファイル集合
- `invoice/invoice.json`
- `meta/metadata.json`(JSON として比べる。unit と variable の行を含む)
- `structured/` の `.txt` と `.csv`(バイト単位で比べる)
- 画像のファイル名
- `job.failed` の ErrorCode

画像は名前だけを比べました。比較した環境の matplotlib はテンプレートが固定しているバージョンと異なるうえ、記録したバージョンの `save_figure` は `bbox_inches="tight"` で保存したためです。`job.failed` のメッセージの本文も比較の対象から外しました。

入力にはすべてテンプレートに同梱のサンプルを使いました。

| ケース | 入力 | v2 のフローの結果 |
|---|---|---|
| 1 ブロック | `XPS.vms` と同梱の invoice | 一致。txt / csv / invoice はバイト単位で一致、metadata は JSON として一致、画像名(main_image 1 枚)も一致 |
| 5 ブロック | `Si_SR.vms` と tryout の invoice | 一致。main_image 1 枚と other_image 5 枚の名前、CSV の `(dataN)` の列名、txt のバイト列、variable の 5 行がすべて一致 |
| 空のファイル | `XPS_empty.vms`(0 バイト) | 一致。v1、v2 とも ErrorCode 1(`end of file: XPS_empty`) |

v1 のコードを変えずに v2 の互換入口で動かした場合も、同じ 3 ケースがすべて一致しました。

許容した差分:

1. `job.failed` のメッセージに `Error: ` の接頭辞が無いこと。ErrorCode は一致しています。
2. 画像の大きさの違い。記録したバージョンの `bbox_inches="tight"` によるもので、ファイル名は一致しています。

検証できなかった範囲(ULVAC-PHI):

- ULVAC-PHI(`.spe` / `.pro` / `.ang`)の経路は検証していません。
- テンプレートには `XPS.spe` と `XPS.pro` があります。しかし変換には wine(32 ビット)と同梱の Windows 用実行ファイルが要り、テンプレートの Docker イメージの外では動かせません。
- 変換したあとのテキストもテンプレートに含まれていないので、比べる基準(v1 の出力)を作れませんでした。
- このため、v2 のフローはこの経路を移植せず、その入力を受け取った時点でエラーにします。ULVAC-PHI の利用者は移植して検証が済むまで、v1 の入口を使い続ける必要があります。

規模の目安: v2 は約 600 行(`main.py`、フロー、ノード、パーサ)で、テストは約 240 行です。v1 の `.vms` の経路は約 1,700 行でした。

## 他のテンプレートに応用するときのポイント

- パーサは「テキスト → 値」の関数にします。開いたファイルを状態として持つ FileReader は、`read_text` で読んだ文字列を受け取り、dataclass を返す関数にします。行ごとの細かい規則(空白の削り方、無効値の目印、ファイルの終わりの判定)は、変えずに写し、コメントに残します。
- メタは `values` と `repeated` に分けて渡すだけにします。v1 の `assign_vals` の順序(既定値 → 定数 → 繰り返し)は、`{**defaults, **const}` と `repeated=` で表せます。そのまま渡せば、metadata-def による絞り込み、型の変換、単位の付与は、`build_meta` が v1 と同じように行います。
- テンプレート独自の設定は `config.custom` から読みます。トップレベルの独自セクションは `custom` に移されます。記録の時点では移すたびに警告が出ましたが、現在はマッピングの節なら警告は出ません([#624](https://github.com/nims-mdpf/rdetoolkit/issues/624))。`config.custom` を前提に書き、できれば tasksupport の側でも `custom:` の下へ移します。
- エラーコードは内側と外側でそろえます。v1 のデコレータが引数なしなら `@flow(error_code=1)` にし、内側の `StructuredError` も同じコードにします。そうすれば、`@flow` のバージョンによる扱いの違いに結果が左右されません。
- 検証できない経路は移植せず、明示的に止めます。外部ツールや、手元に無い入力に依存する経路は、検証できる範囲だけを移植します。残りは分かりやすいメッセージでエラーにし、その範囲を文書に書きます。
- グラフは「計画」「描画」「保存」に分けます。枚数と名前を決めるノード、1 枚を描くノード、組込の `save_figure` に分けます。そうすると、画像を作らなくても、枚数と名前を単体テストで確かめられます。
