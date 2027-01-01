---
title: "RDE_XRD: 領域ごとの状態を値の受け渡しにする"
slug: migration/cases/xrd
sidebar:
  label: RDE_XRD
---

X 線回折(XRD)のテンプレートを v2 に書き直した事例です。v1 がインスタンス変数に持っていた領域ごとの状態を、ノードの引数と戻り値に置き換えます。`Meta` の暗黙の対応付けと invoice のキャストも明示的なノードに移します。v1 のテンプレートは [nims-mdpf/RDE_XRD](https://github.com/nims-mdpf/RDE_XRD) にあります。

:::caution[元のリポジトリを先に確認してください]
このページは、[nims-mdpf/RDE_XRD](https://github.com/nims-mdpf/RDE_XRD) のコミット [`e691a42`](https://github.com/nims-mdpf/RDE_XRD/tree/e691a42dbc8f65387772561ecdddc852f1e1dff6)(2026-08-25)のテンプレートを書き直した例で、その時点の内容にとどめています。元のリポジトリが v2 に対応した後は、このページではなく元のリポジトリを使ってください。テンプレートを移すときは、いつも先に元のリポジトリで最新の状態を確認してください。
:::

:::note[記録したバージョンとその後の修正]
比較は v1 が rdetoolkit 1.7.1、v2 が 2.0.0rc1 系のプレリリース版で行いました。記録の後に、`save_meta` の既定のインデント、`save_figure` / `plot_lines` の余白の指定、`build_meta` の対応付けの文書化が入りました([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。また、invoice の custom の値を schema でキャストする `set_custom_fields` が追加されました([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603))。本文はこれに合わせて書き、比較の結果は記録したときのまま載せています。比較は取り直していません。
:::

## このテンプレートについて

- 対象は X 線回折の測定データです。`tasksupport/rdeconfig.yaml` の `xrd.manufacturer` で切り替えます。
  - `rigaku`: `.ras`(最大 2 領域)、`.rasx`(zip 形式)、`.TXT`(タブ区切り / 空白区切り)。
  - `bruker`: `.uxd`。
- モード: invoice モード(`extended_mode` はコメントアウトされている)とマジック変数。SmartTable では、API トークンがあるときだけ RDE の試料を検索・登録します。
- v1 の構成: 約 2900 行です。
  - `main.py` が `workflows.run(custom_dataset_function=datasets_process.dataset)` を呼びます。
  - コンテナ直下に `datasets_process.py`、`dynamic_factory.py`、`sample_api_client.py` があります。
  - 形式別のリーダーとハンドラは `file_formats/` にあります。
- この事例で学べること:
  - v1 がインスタンス変数に持っていた領域ごとの状態(メタデータの蓄積、ファイル名の番号付け)を、値の受け渡しに置き換える。
  - `Meta` の `originalName` による対応付けと、invoice の値を schema でキャストする処理を移す。
  - 組込の `plot_lines` と、自前の図・plotly HTML を使い分ける。

## v1 の処理の棚卸し

| 手順 | v1 のコード | 出力 | 条件・エラー |
|---|---|---|---|
| 入力の選択と設定 | `DynamicFactory.get_config`: 拡張子の優先順(.rasx > .ras > .txt)で 1 ファイルを選ぶ。`rdeconfig.yaml` を yaml で読む。TXT なら区切り文字を判定する | — | rdeconfig が無い・壊れている: StructuredError |
| 形式の決定 | `DynamicFactory.get_objects`: メーカーと拡張子の組み合わせでリーダーを決め、`metadata-def_<maker>_<ext>[_tab\|_space].json` を選ぶ | — | 拡張子が不正: `Format Error: ...`。組み合わせが未対応: StructuredError |
| 読み込み | `file_reader.read` が領域ごとに `(data, meta)` を返す | — | rasx の root.xml に測定条件が無い: StructuredError |
| CSV | `save_csv`(`to_csv(index=False)`) | `structured/<stem>.csv`(2 領域なら `<stem>_1.csv`、`<stem>_2.csv`) | 3 領域以上: `illegal region number` |
| rasx のメンバー | `save_structured_contents` | `structured/<root.xml に載っているデータファイル名>` | 拡張子が小文字の `.rasx` のときだけ |
| 図 | `plot_main` | `main_image/<stem>.png`(線形)、`other_image/<stem>_log.png`、`structured/<stem>.html`(plotly、線形の図) | `main_image_setting: log` で線形と対数を入れ替える。2 領域なら各領域を other_image に出し、重ね描きを main_image にする |
| 測定日 | `overwrite_invoice_measured_date` が `overwrite_invoicefile_for_dpfterm` で invoice.schema に従ってキャストし、invoice_org に書いてからタイルの invoice にコピーする | `invoice/invoice.json` | invoice の値が空のときだけ |
| メタデータ | `MetaParser.parse` を領域ごとに蓄積し、`Meta(metadata_def)` で書く。`main_image_setting` を繰り返し値として加える | `meta/metadata.json`(variable 行) | — |
| SmartTable | `overwrite_invoice_if_needed` が RDE API で試料を検索・登録する | invoice の `sample` | `fsmarttable*.csv` があり、API トークンがあるときだけ |
| Runner | — | `nonshared_raw/`、`thumbnail/`、マジック変数 | — |
| 全体 | 引数無しの `@catch_exception_with_message()` | `job.failed` | 既定の ErrorCode 1 |

## v2 での設計

フローの形:

```text
workflows.run(flow=pipeline, exit_on_failure=True)
└─ pipeline(paths, out, config)   @flow(error_code=1)
     select_measurement_file(paths.rawfiles) → xrd_settings(config.custom) [→ with_txt_settings]
     → resolve_format → read_json(metadef) → read_regions
     領域ごとに:
       merge_meta(region_meta) → save_csv → [save_rasx_members] → plot_lines / save_plotly_html
       → measured_date_value → cast_invoice_custom → set_invoice_custom
     → save_invoice(変更があれば) → with_main_image_setting → map_metadef_keys
     → build_meta(..., repeated=...) → save_meta
     → [SmartTable: smarttable_sample → save_invoice]
     → [2 領域: save_overlay_plot → save_figure]
```

- パッケージは `xrd_native/` です。
  - `formats.py`: 形式ごとの解析。純粋関数です。
  - `rasx_schema.py`: v1 から移した XML スキーマ。
  - `sample_api.py`: 試料 API。
  - `nodes.py`、`pipeline.py`。
- 組込ノード: `read_text`、`read_json`、`save_csv`、`save_text`、`plot_lines`、`save_figure`、`build_meta`、`save_meta`、`save_invoice`。
- 自前ノードは 17 個です。主なもの:
  - `select_measurement_file`: 拡張子の優先順で入力を選ぶ。
  - `resolve_format`: リーダーの種類、metadata-def の名前、図のスケールを決める。
  - `merge_meta`: v1 の領域ごとの蓄積。定数は上書きし、繰り返し値は追加する。
  - `region_file_name`: v1 の `_1` / `_2` の番号付けと `illegal region number` を再現する。
  - `save_rasx_members`。
  - `save_plotly_html`。
  - `save_overlay_plot`: 2 領域の重ね描き。
  - `cast_invoice_custom`: invoice.schema によるキャスト。
  - `map_metadef_keys`: v1 の `Meta` によるキーの対応付けを明示する。
  - `smarttable_sample`: 試料 API を移植したもの。
- ProcessingTemplate は使っていません。1 本のフローの中で形式による分岐が数か所あるだけで、骨組みを共有する兄弟テンプレートもありません。普通の `@flow` で十分でした。
- エラーコード: v1 は引数無しのデコレータ(ErrorCode 1)なので、`@flow(error_code=1)` にしました。

## 置き換え対応表

| v1 | v2 | 補足 |
|---|---|---|
| `workflows.run(custom_dataset_function=datasets_process.dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | — |
| `@catch_exception_with_message()` | `@flow(error_code=1)` | — |
| `resource_paths.rawfiles` を優先順で並べ替える | `select_measurement_file(paths.rawfiles)` | — |
| `yaml.safe_load(rdeconfig.yaml)["xrd"]` | `config.custom["xrd"]` | — |
| 自前のエンコーディング判定 | `read_text(path)` | v1 と同じ判定規則を共有する |
| `dataframe.to_csv(struct/<stem>.csv, index=False)` | `save_csv(data, out, name)` | 既定は `index=False` |
| rasx のメンバーを `struct/` に書く | `save_text(..., out, name, kind="struct")` | — |
| `plt.subplots()` + `fig.savefig()` | `plot_lines(df, out, name, x=, y=, title=, yscale=, legend=False, figsize=(6.4, 4.8), dpi=100, kind=)` | v1 の matplotlib の既定値に合わせる |
| 2 領域の重ね描き | 自前の `Figure` + `save_figure(fig, out, name, kind="main_image")` | 記録したバージョンの `plot_lines` は DataFrame を 1 つしか受け取らなかった。現在はデータフレームのリストを渡せる([#626](https://github.com/nims-mdpf/rdetoolkit/issues/626)) |
| `px.line(...).to_html()` をファイルに書く | 自前ノード `save_plotly_html` + `save_text` | 記録したバージョンには対話的なグラフの組込ノードが無かった。現在は `save_html_figure` がある([#625](https://github.com/nims-mdpf/rdetoolkit/issues/625)) |
| `overwrite_invoicefile_for_dpfterm` + `InvoiceFile(invoice_org).overwrite(...)` | `cast_invoice_custom` → `set_invoice_custom` → `save_invoice(obj, out)` | タイルの invoice だけに書く(「つまずきやすい点」を参照) |
| `Meta(metadata_def)` + `assign_vals` + `writefile` | `build_meta(map_metadef_keys(const, metadef), metadef_path, repeated=...)` + `save_meta` | — |

抜粋の import(rdetoolkit の名前だけを示します。`measured_date_value`、`cast_invoice_custom`、`set_invoice_custom` は書き直しの `xrd_native/` にある自前ノードです):

```python
from pathlib import Path

import pandas as pd
import plotly.express as px

from rdetoolkit import node
from rdetoolkit.nodes import read_json, save_invoice, save_text
from rdetoolkit.types import OutputContext
```

測定日の書き込み(before / after):

```python
# v1 file_formats/file.py  BaseInvoiceWriter.overwrite_invoice_measured_date
invoice_obj = readf_json(resource_paths.invoice_org)
update_invoice_term_info = self._get_update_mesurement_date_dpf_metadata(
    suffix, invoice_obj, const_meta, repeat_meta,
)
if update_invoice_term_info:
    overwrite_invoicefile_for_dpfterm(
        invoice_obj,
        resource_paths.invoice_org,
        resource_paths.invoice_schema_json,
        update_invoice_term_info,
    )
    invoice_org_obj = InvoiceFile(resource_paths.invoice_org)
    invoice_org_obj.overwrite(resource_paths.invoice.joinpath("invoice.json"))
```

```python
# v2 xrd_native/pipeline.py(領域ループの中と後)
invoice_obj = read_json(paths.invoice_org)
invoice_schema = read_json(paths.tasksupport / INVOICE_SCHEMA)
...
    date_value = measured_date_value(spec.suffix, invoice_obj, values)
    if date_value is not None:
        casted = cast_invoice_custom(date_value, MEASURED_DATE_KEY, invoice_schema)
        invoice_obj = set_invoice_custom(invoice_obj, MEASURED_DATE_KEY, casted)
        invoice_changed = True
if invoice_changed:
    save_invoice(invoice_obj, out)
```

plotly HTML(before / after):

```python
# v1 file_formats/file.py  BaseGraphPlotter._to_html
fig = px.line(data, x=col_x, y=col_y)
with open(htmlpath, "w") as f:
    f.write(fig.to_html(include_plotlyjs="cdn"))
```

```python
# v2 xrd_native/nodes.py
@node(id="xrd_native.save_plotly_html")
def save_plotly_html(data: pd.DataFrame, out: OutputContext, filename: str) -> Path:
    col = data.columns
    html = px.line(data, x=col[0], y=col[1]).to_html(include_plotlyjs="cdn")
    return save_text(html, out, filename, kind="struct")
```

## 書き直しの手順

1. 棚卸し: v1 のコードを読み、棚卸しの表を作りました。v1 の入口のまま v2 で実行し、v1(1.7.1)の出力と比べました。HTML 以外は一致しました。HTML の差は「検証」で説明します。
2. パッケージ作成: `xrd_native/` を作り、v1 の `file_formats/` と直下のモジュールは import しません。
   - 形式ごとの解析(ras、rasx、TXT、uxd)は `formats.py` の純粋関数に移しました。
   - rasx の XML スキーマは v1 から移しました(194 行)。
3. ノード化:
   - v1 では状態をインスタンス変数に持っていました。領域をまたぐ `self` のメタデータの蓄積、領域数、ファイル名の番号付けです。
   - これを `merge_meta` が新しい値を返す形と、`region_file_name(stem, suffix, index, count)` に変えました。
4. main.py: `workflows.run(flow=pipeline, exit_on_failure=True)` だけにしました。
5. テスト: ノードごとの単体テスト(`rdetoolkit.testing.make_output_context`)と、Runner を通した 2 本で、計 25 件が通ります。2 本は uxd で測定日を書く経路と、壊れた rasx の ErrorCode 1 です。`rdetoolkit nodes lint` で違反 0 件を確認しました。
6. 比較: 5 ケースを v1 の出力と比べました(「検証」を参照)。
7. 差分の解消:
   - metadata のキー: `Meta` は metadata-def のキーが無いとき `originalName` で値を探します。この対応付けと `$Key` 形式の単位の元値を、`map_metadef_keys` で明示的に作りました。
   - 図の大きさ: v1 の `plt.subplots()` の既定値(6.4×4.8 インチ、100 dpi)を `plot_lines` に渡しました。
   - 測定日: invoice.schema の `format: date` に従ってキャストし、v1 と同じ値にしました。

## つまずきやすい点

- `Meta` の暗黙の対応付け: v1 の `rde2util.Meta` は metadata-def のキーに値が無いと `originalName` の名前で探します。
  - 記録したバージョンでは、`build_meta` の同様の対応付けが文書化されておらず、優先順位も v1 と違うことがありました。そのため、値の辞書を `map_metadef_keys` で metadata-def のキーに作り直してから `build_meta` に渡しました。
  - 現在の `build_meta` は既定(`match="both"`)で v1 の `Meta.assign_vals` と同じ規則を使うと文書化されています。定義のキーを先に見て、そのキーが入力に無いときだけ `originalName` を見ます。`match="key"` / `"original_name"` で規則を選べます([#598](https://github.com/nims-mdpf/rdetoolkit/issues/598))。`map_metadef_keys` を通さずに済むかは確かめていません。
- invoice の値のキャスト: v1 の `overwrite_invoicefile_for_dpfterm` は invoice.schema の型と format で値をキャストしていました。記録したバージョンには、invoice の custom の値を schema でキャストする公開 API がありませんでした。そこで自前ノード `cast_invoice_custom`(dateutil で `date` / `date-time` / `time` に整形)を作りました。
  - 記録の後に、組込ノード `set_custom_fields` が追加されました([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603))。文字列の日付は v1 の `castval` と同じ dateutil の変換で整形します。`cast_invoice_custom` を `set_custom_fields` に置き換えての比較は取り直していません。
- invoice_org への書き込み: v1 は測定日を実行全体で使う invoice_org に書いてから、タイルの invoice にコピーしていました。v2 の `paths.invoice_org` は読み取り専用として扱い、`save_invoice(obj, out)` でタイルの invoice だけに書きます。
  - invoice モードでは結果は同じです。
  - MultiDataTile や ExcelInvoice では、v1 は 1 タイル目の日付が後のタイルに引き継がれます。この書き直しはこれを再現しません(比較ケースはありません)。記録の後に、実行全体の invoice への書き込みは v2 でサポートしない使い方として文書化されました(#603。[v1 と結果が変わるケース](/rdetoolkit/migration/differences))。
- 2 領域の重ね描き: 記録したバージョンの `plot_lines` は DataFrame を 1 つしか受け取りませんでした。x の値が違う 2 領域を重ねるために、自前の `matplotlib.figure.Figure` を作って `save_figure` で保存しました。記録の後に、`plot_lines` はデータフレームのリストを受け取るようになりました(#626)。置き換えての比較は取り直していません。
- 図の見た目: `plot_lines` には、v1 で使っていた軸の書式(`ScalarFormatter(useMathText=True)`)やフォントの指定がありません。このため画素単位では v1 と一致せず、比較は画像名で行いました。
  - 記録したバージョンの `save_figure` / `plot_lines` は `bbox_inches="tight"` 固定でした。現在は `bbox_inches` / `pad_inches` を指定でき、`bbox_inches=None` で v1 の `fig.savefig(path)` と同じく図の全体を書きます([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。軸の書式の違いは残ります。
- エンコーディング: `read_text` は v1 と同じ判定規則を使います。テンプレートの `test.TXT` は日本語のヘッダーを含みますが、v1 も v2 も ISO-8859-15 と判定します。メタデータの文字化けも含めて v1 と同じ結果になります。
- エラーメッセージのパス: v2 がフローに渡すパスはカレントディレクトリからの相対パスなので、メッセージ中のパスは v1 と同じになります([#567](https://github.com/nims-mdpf/rdetoolkit/issues/567) で修正済み)。
- `@flow(error_code=1)`: 本体で送出した `StructuredError` は自分のコードを保ち、それ以外の例外が 1 になります。v1 の引数無しのデコレータと同じ扱いです(記録の時点では内側のコードも 1 に置き換わっていましたが、[#589](https://github.com/nims-mdpf/rdetoolkit/issues/589) で修正されました)。このテンプレートは内側のコードも 1 なので、どちらでも結果は同じです。
- 元テンプレートの挙動の再現(どれも v1 と同じになるよう再現しました):
  - rasx のメンバーは、拡張子がちょうど `.rasx` のときだけ保存します(`.RASX` では保存しない)。
  - uxd の日時はタイムゾーンの無い時刻をコンテナのローカルタイムゾーンから UTC に変換します。このため、実行環境によっては日付が 1 日ずれます。
  - `filename_mapping_rule: true` は v1 で呼ばれていないので、効果がありません。

## 検証

比較の基準は v1(rdetoolkit 1.7.1)で同じ入力を処理した出力です。比べた項目は次のとおりです。

- ファイル集合
- `invoice.json`
- `metadata.json`(unit、variable を含む)
- `structured/` の CSV と rasx のメンバー
- 画像名
- `job.failed` の ErrorCode

使った入力はテンプレートに同梱のテストデータです。

- `container/tests/inputdata/` の `test.ras`、`test.rasx`、`test.TXT`、`test.uxd`、`test_empty.rasx`
- invoice は `tryout/invoice_sample.json`
- tasksupport は `template/<maker>/tasksupport`

| ケース | 入力 | 結果 |
|---|---|---|
| ras | rigaku、test.ras(1 領域)、invoice はサンプルのまま | 一致(HTML を除く) |
| rasx_magic | rigaku、test.rasx、`dataName="${filename}"`、`sample.names=[""]` | 一致(HTML を除く)。rasx のメンバーはバイト単位で一致 |
| txt | rigaku、test.TXT(タブ区切り) | 一致(HTML を除く) |
| uxd_nodate | bruker、test.uxd、invoice の測定日を null にしたもの | 一致(HTML を除く)。測定日 2018-08-26 が書かれる |
| fail_empty_rasx | 同梱の不正な test_empty.rasx | 一致(ErrorCode 1。メッセージ中の相対パスも同じ) |

- 一致の内訳:
  - CSV と invoice.json はバイト単位で一致しました。
  - metadata.json は JSON として一致しました。記録したバージョンの `save_meta` は 2 スペース、v1 は 4 スペースで書いたためです。現在の `save_meta` は既定で 4 スペースで書くので、バイト単位でもそろう見込みですが、取り直していません。
  - 画像名は一致しました。
- HTML の差(テンプレートの性質):
  - `structured/<stem>.html` は、plotly が実行のたびにランダムな div id(UUID)を振るので、毎回内容が変わります。v1 を 2 回実行しても互いに異なります。
  - したがって v2 との違いではありません。UUID を正規化すると v1 と一致したので、一致と判断しました。
  - 毎回同じ HTML にしたい場合は、テンプレート側で plotly の `to_html(..., div_id=...)` に固定の id を渡します。この書き直しでは v1 と同じ出力を保つため、変更していません。
  - 記録の後に追加された組込ノード `save_html_figure`(#625)は、ファイル名から決まる固定の id を使うので、毎回同じ HTML になります。v1 の出力とは id が異なります。
- v1 の入口のまま v2 で実行した場合も、同じ結果になりました(HTML を除いて一致)。
- 許容した差分は plotly の div id だけです。
- 検証できなかった範囲(サンプルが無いもの):
  - 2 領域の .ras、`main_image_setting: log`、空白区切りの TXT。
  - MultiDataTile / ExcelInvoice。
  - SmartTable(`fsmarttable*.csv` と API トークンが必要)。
  - 2 領域と log は同梱データを加工した入力で v1 と同じ出力になることを参考として確かめました。正式な比較ケースではありません。

## 他のテンプレートに応用するときのポイント

- v1 のクラスがインスタンス変数に持っていた状態(領域をまたぐ蓄積、番号付け)は、ノードの引数と戻り値に直します。テストが書きやすくなり、ノード単位で比較できます。
- `rde2util.Meta` を使っていたテンプレートは、`originalName` や `$Key` の単位による暗黙の対応付けに頼っていないか確認します。頼っていれば、`build_meta` の `match=` の規則がそれと合うかを確かめ、合わなければ値の辞書を metadata-def のキーで作ってから渡します。
- invoice を書き換えるときは、`paths.invoice_org` を読み、写しを編集して `save_invoice(obj, out)` で書きます。v1 が invoice_org に書いていた場合は、MultiDataTile での引き継ぎの挙動が変わります。
- 組込の `plot_lines` で足りる図はそれで描き、重ね描きや特殊な軸は自前の Figure と `save_figure` で描きます。どちらも `out` 経由で保存します。
- 実行のたびに内容が変わる出力(plotly HTML など)は、比較の前に v1 同士でも差が出るか確かめます。差が出れば、テンプレートの性質として扱います。
