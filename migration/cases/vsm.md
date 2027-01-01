---
title: "RDE_VSM: ファクトリとクラス階層を分岐に置き換える"
slug: migration/cases/vsm
sidebar:
  label: RDE_VSM
---

磁化測定(VSM)のテンプレートを v2 に書き直した事例です。装置ごとのファクトリとクラス階層を、`@flow` の中の `if` 分岐と小さな `@node` に分けます。「v1 が invoice.json を書かなかった場合」を含めて、invoice の更新条件をそのまま移します。v1 のテンプレートは [nims-mdpf/RDE_VSM](https://github.com/nims-mdpf/RDE_VSM) にあります。

:::caution[元のリポジトリを先に確認してください]
このページは、[nims-mdpf/RDE_VSM](https://github.com/nims-mdpf/RDE_VSM) のコミット [`78637d0`](https://github.com/nims-mdpf/RDE_VSM/tree/78637d05f3fc4bfc75429529a698b45bfde32a52)(2026-08-25)のテンプレートを書き直した例で、その時点の内容にとどめています。元のリポジトリが v2 に対応した後は、このページではなく元のリポジトリを使ってください。テンプレートを移すときは、いつも先に元のリポジトリで最新の状態を確認してください。
:::

:::warning[検証した範囲]
v1 の出力と比べたのは MPMS 形式(`.dat`)だけです。入力には公開されていない別テンプレートのデータを使いました。LakeShore(`.txt`)と TAMAKAWA(`.vsm`)は合成した入力で参考として確かめただけで、記録した比較には含めていません。
:::

:::note[記録したバージョンとその後の修正]
比較は v1 が rdetoolkit 1.7.1、v2 が 2.0.0rc1 系のプレリリース版で行いました。記録の後に、`save_meta` の既定のインデント、`save_figure` の余白の指定、`build_meta` の対応付けの文書化、`error_message` の `{error}` が入り([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))、`@flow(error_code=)` が本体の `StructuredError` を上書きしなくなりました([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589))。本文はこれに合わせて書き、比較の結果は記録したときのまま載せています。比較は取り直していません。
:::

## このテンプレートについて

- 対象データ: 磁化測定の M-H(ヒステリシス)曲線です。装置ごとに入力形式が違い、`tasksupport/rdeconfig.yaml` の `vsm.manufacturer` で読み込み処理を切り替えます。
  - `mpms`: `.dat`。ファイル名規則は `<装置>_<試料名(作製日を含む)>_<種別>_<名前>.dat`。
  - `LakeShore`: `.txt`。`***DATA***` の行までがヘッダ。
  - `TAMAKAWA`: `.vsm`。文字コードを推定して読む。`filename_mapping_rule.txt` があれば、ファイル名から試料情報を取る。
- 対応モード: 3 種類の tasksupport(`templates/{mpms,LakeShore,TAMAKAWA}/tasksupport`)は、どれも MultiDataTile(1 タイルに 1 ファイル)です。`magic_variable` と `save_thumbnail_image` を使います。
- 出力:
  - `structured/` の CSV 3 種(`<stem>_param.csv`、`<stem>_raw.csv`、`<stem>.csv`)
  - `meta/metadata.json`
  - `invoice/invoice.json`(書く条件は装置ごとに違う)
  - 測定曲線と補正後曲線のグラフ
- v1 の構成: 合計約 1970 行です。
  - `main.py`(5 行)
  - `modules/datasets_process.py`(101 行、`dataset()` コールバック)
  - `modules_vsm/`(1864 行。ファクトリ、装置別の FileReader / MetaParser、構造化処理、グラフ)
- v2 の構成: パッケージ `vsm_v2/`(797 行)と `main.py`(7 行)です。テストは 470 行です。
- この事例で学べること:
  - ファクトリとクラス階層で装置を切り替える v1 コードを、`@flow` の中の `if` 分岐と小さな `@node` に分ける。
  - 記録の時点の組込ノードでは出せなかった CSV 書式(全項目引用符・CRLF。[#599](https://github.com/nims-mdpf/rdetoolkit/issues/599))をテキストとして組み立て、`save_text` で保存する。
  - 「v1 が invoice.json を書かなかった場合」も含めて、invoice の更新条件をそのまま移す。
  - 測定データがリポジトリに無いテンプレートで、検証できる範囲を見極める。

## v1 の処理の棚卸し

| 手順 | v1 のコード | 出力 | 条件・エラー |
|---|---|---|---|
| 設定読み込み | `VsmFactory.get_config`(`yaml.safe_load` で tasksupport の `rdeconfig.yaml` を自分で読む) | `vsm` 節(manufacturer、main_image_settings、plot_bs_curve / plot_ms_curve) | ファイルが無い、または読めないと StructuredError |
| 拡張子の確認 | `VsmFactory.get_objects` | — | mpms は `.dat`、LakeShore は `.txt`、TAMAKAWA は `.vsm` だけ。それ以外は `Format Error: Input data extension is incorrect` |
| 読み込み | 装置別の `FileReader.read` | ヘッダ辞書、データ表、ファイル名トークン | mpms: ファイル名が 4 トークンでない、または試料名に日付が無いと `Unknown filename pattern(...)` |
| 列の特定 | `identify_columns` | 磁場列、モーメント列、DC モーメント列 | モーメント列の最終行が NaN なら DC モーメント列を使う |
| invoice 読み込み | `read_invoice(resource_paths.invoice_org)` | invoice 辞書 | — |
| 構造化 CSV | `StructuredDataProcesser.to_csv_3types` | `<stem>_param.csv`、`<stem>_raw.csv`、`<stem>.csv` | `_param.csv` は `custom.feature_acquisition` が真のときだけ出す。Hampel フィルタ、高磁場側 20 % の線形回帰、Bs / Ms / Br / Hc |
| metadata.json | `MetaParser.parse` → `Meta.assign_vals`(定数・派生値の 2 回) | `meta/metadata.json` | 値は文字列。空文字は登録しない |
| invoice.json | `FileReader.overwrite_invoice` | `invoice/invoice.json` | mpms は常に書く。LakeShore は `Start Time` から日付を入れたときだけ書く。TAMAKAWA は規則ファイルか `date` があるときだけ書く |
| グラフ | `GraphPlotter.plot_corrected_original` | `other_image/<stem>_raw.png`、`<stem>_ms.png` / `<stem>_bs.png` | `main_image_settings` で選んだ側を main_image に置き、もう一方は other_image に置く |
| Runner の処理 | rdetoolkit | nonshared_raw へのコピー、サムネイル、`${filename}` の置換、特徴量の説明文への転記 | — |
| エラー | `@catch_exception_with_message()`(引数なし) | `job.failed` | 本体のどの例外も ErrorCode 1。メッセージは `Error: <例外文>` |

棚卸しで見つかった v1 固有の挙動です。どれも元テンプレートの挙動として再現しました。

- 背景の傾きを差し引く処理は、`background_removal` ではなく `spike_removal` が真のときに行われます。`background_removal` はグラフの y 範囲にしか効きません。
- 構造化側の `SAMPLE_SIZE` の解析には try/except がありません(メタ側にはあります)。そのため値が数値でないと全体が失敗します。

## v2 での設計

フローの形:

```text
main.py: workflows.run(flow=pipeline, exit_on_failure=True)
└ pipeline(paths, out, config)        @flow(error_code=1)   Runner がタイルごとに 1 回呼ぶ
   ├ check_extension
   ├ mpms     : read_text + mpms_filename_tokens   → parse_mpms_dat
   │ LakeShore: read_text                          → parse_lakeshore_txt
   │ TAMAKAWA : (tamakawa_filename_tokens) + read_text_chardet → parse_tamakawa_vsm
   ├ identify_columns, read_json(paths.invoice_org)
   ├ moment_column → fit_hysteresis → structured_sample_size → characteristic_values
   │   └ save_text(_param.csv) / save_csv(_raw.csv) / save_csv(<stem>.csv)
   ├ header_meta + derived_meta → metadef_values → build_meta → save_meta
   ├ updated_invoice → None でなければ save_invoice
   └ figure_original, curve_plan → figure_corrected → save_png(save_figure)
Runner: nonshared_raw、サムネイル、${filename}、特徴量の説明文(v1 と同じく Runner が行う)
```

組込ノード: `read_text`、`read_json`(invoice_org と metadata-def)、`save_text`(`_param.csv`)、`save_csv`(`_raw.csv`、`<stem>.csv`)、`build_meta` + `save_meta`、`save_invoice`、`save_figure`(`save_png` の中で使う)。

自前ノードは 26 個です。

- `formats.py`: 拡張子の確認、ファイル名トークン、装置別のパーサ 3 種、chardet での読み込み、列の特定。
- `analysis.py`:
  - モーメント列の選択
  - ヒステリシス解析(Hampel、回帰、Bs / Ms / Br / Hc)
  - ヘッダの平坦化、試料寸法、特性値
  - `_param.csv` のテキスト
  - CSV 用の表 3 種
- `records.py`: ヘッダ由来のメタ、試料寸法、派生メタ(装置別)、metadata-def キーへの明示的な対応付け、invoice の更新。
- `graphs.py`: 測定曲線、補正後曲線、どの曲線をどの種別に置くか、PNG 保存。

ProcessingTemplate は使っていません。処理の骨格は 1 本で、装置による違いは読み込みと invoice の更新条件にしかありません。そのため `@flow` の中の `if` で足ります。

エラーコード: v1 は引数なしの `@catch_exception_with_message()` だったので、全体が ErrorCode 1 になります。v2 では `@flow(error_code=1)` にしました。内側の `StructuredError` もコード 1 なので、`@flow` が内側のコードをどう扱うかは結果に現れません(記録の時点で上書きされていた問題 [#589](https://github.com/nims-mdpf/rdetoolkit/issues/589) は、その後修正されています)。

## 置き換え対応表

| v1 | v2 | 補足 |
|---|---|---|
| `workflows.run(custom_dataset_function=datasets_process.dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | 失敗時は exit 1 で終わる |
| `@catch_exception_with_message()` | `@flow(error_code=1)` | メッセージの `Error: ` 接頭辞は付かない |
| `dataset(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath)` | `pipeline(paths: InputPaths, out: OutputContext, config: RdeConfig)` | 引数は型注釈で注入される |
| `resource_paths.rawfiles[0]`、`srcpaths.tasksupport` | `paths.rawfiles[0]`、`paths.tasksupport` | MultiDataTile ではタイルごとの入力になる |
| `yaml.safe_load(rdeconfig.yaml)` の `vsm` | `config.custom["vsm"]` | 「つまずきやすい点」を参照 |
| `read_invoice(resource_paths.invoice_org)` | `read_json(paths.invoice_org)` | MultiDataTile では実行全体の元 invoice |
| `df.to_csv(resource_paths.struct.joinpath(...), index=False)` | `save_csv(table, out, name)` | バイト一致 |
| `csv.writer(..., quoting=csv.QUOTE_NONNUMERIC)` でファイルに書く | テキストを組み立てて `save_text(text, out, name)` | 記録の時点では `save_csv` に quoting / 改行コードの指定が無かった([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599))。現在は [`save_csv` の `quoting=` と `lineterminator=`](/rdetoolkit/usage/builtin-nodes#csv) で指定できる |
| `Meta(metadata-def)` + `assign_vals` | `build_meta(values, metadef_path)` + `save_meta(meta, out)` | キーの対応付けは自前で明示する |
| `overwrite_invoice(..., resource_paths.invoice.joinpath("invoice.json"))` | `updated_invoice(...)` + `save_invoice(invoice, out)` | v1 が書かない場合は `None` を返す |
| `fig.savefig(path)` + `plt.close(fig)` | `save_figure(fig, out, name, kind=kind, dpi=100)` + `plt.close(fig)` | v1 の dpi を明示する |

抜粋の import(rdetoolkit の名前だけを示します。`header_meta`、`updated_invoice`、`V1_DPI` などは書き直しの `vsm_v2/` の名前です):

```python
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt

from rdetoolkit import node
from rdetoolkit.nodes import build_meta, read_json, save_figure, save_invoice, save_meta, save_text
from rdetoolkit.types import OutputContext
```

metadata.json(v1):

```python
    const_meta_info, repeated_meta_info = module.meta_parser.parse(meta, characteristic_values, invoice_obj)
    module.meta_parser.save_meta(
        resource_paths.meta.joinpath("metadata.json"),
        Meta(srcpaths.tasksupport.joinpath("metadata-def.json")),
        const_meta_info=const_meta_info,
        repeated_meta_info=repeated_meta_info,
    )
```

metadata.json(v2):

```python
    const = header_meta(measurement.header, manufacturer)
    derived = derived_meta(values, custom, meta_sample_size(custom, const), manufacturer)
    metadef_path = paths.tasksupport / "metadata-def.json"
    save_meta(build_meta(metadef_values([const, derived], read_json(metadef_path)), metadef_path), out)
```

`metadef_values` は v1 の `assign_vals` と同じ規則で値を metadata-def のキーに対応付けます。規則は次のとおりです。

- 同じキーが無ければ `originalName` を使う。
- 値は `str` にする。
- 空文字は飛ばす。
- 後の辞書の値が優先される。

型変換、単位、キーの順序は `build_meta` に任せます。

```python
@node(version="1.0.0")
def metadef_values(sources: Sequence[Mapping[str, Any]], metadef: Mapping[str, Any]) -> dict[str, Any]:
    ...
    values: dict[str, Any] = {}
    for source in sources:
        for key, definition in metadef.items():
            src = key if key in source else definition.get("originalName", key)
            if src not in source:
                continue
            value = _as_v1_str(source[src])
            if isinstance(value, list) or value == "":
                continue
            values[key] = value
    return values
```

`_param.csv`(v1):

```python
        with open(csv_path_param, "w", newline="\n") as f:
            writer = csv.writer(f, quoting=csv.QUOTE_NONNUMERIC)
            writer.writerow(keys)
            writer.writerow(values)
```

`_param.csv`(v2)はテキストを作るノードと保存を分けます。

```python
    buf = io.StringIO()
    writer = csv.writer(buf, quoting=csv.QUOTE_NONNUMERIC)
    writer.writerow(keys)
    writer.writerow(row)
    return buf.getvalue()
...
    if custom["feature_acquisition"]:
        save_text(param_csv_text(values), out, f"{stem}_param.csv")
```

invoice.json(v2)の更新ノードは、v1 が invoice.json を書かなかった場合に `None` を返します。

```python
    invoice = updated_invoice(source, measurement.header, measurement.tokens, manufacturer, mapping_rule)
    if invoice is not None:
        save_invoice(invoice, out)
```

グラフ(v2):

```python
@node(version="1.0.0")
def save_png(fig: plt.Figure, out: OutputContext, filename: str, kind: str) -> Path:
    """``save_figure`` at the v1 dpi, then close the figure (``save_figure`` leaves it open)."""
    try:
        return save_figure(fig, out, filename, kind=kind, dpi=V1_DPI)
    finally:
        plt.close(fig)
```

## 書き直しの手順

1. 棚卸しをしました。`main.py` から `modules_vsm/` までを読み、棚卸しの表を作りました。さらに装置ごとに、invoice.json を書く条件と書かない条件、`_param.csv` を出す条件、グラフの出力先の規則を書き出しました。
2. パッケージを作りました。v1 のコード(`modules/`、`modules_vsm/`)は参照用に残し、import しません。新しいパッケージ `vsm_v2/` を作りました。
3. ノードに分けました。v1 のメソッドを、入力を引数で受けて値を返す `@node` に移しました。
   - ファイル名の規則、ヘッダの解析、回帰の手順、`%.2e` の書式は v1 から変えずに写しました。
   - ファイルへの書き込みは `out` と組込ノードだけで行います。
   - 各ノードを直接呼ぶ単体テストで、v1 の出力の該当部分(CSV のバイト、metadata の値)と一致することを確かめました。
4. `main.py` を書き換えました。中身は `workflows.run(flow=pipeline, exit_on_failure=True)` の 1 行だけにしました。
5. テストを書きました。`rdetoolkit.testing.make_output_context` でノード単位のテスト(1 ノードに 1 件以上)を作りました。さらに実際のデータルートで `workflows.run(flow=pipeline)` を呼ぶ通しのテストを 2 件作りました。
   - 1 件目は 2 タイルの正常系です。出力が v1 と一致すること、`divided/0001` も一致することを確かめます。
   - 2 件目は不正なファイル名です。`report.exit_code == 1` になり、`job.failed` が `ErrorCode=1` で始まることを確かめます。
6. v1 の出力と比べました。v1(rdetoolkit 1.7.1)の実行結果を基準にして、ケースごとに「検証」の項目を比べました。
7. 差分をなくしました。残った差分(metadata.json のインデント、画像の画素サイズ、エラーメッセージの接頭辞)は、どれも組込ノードの仕様によるものだと切り分けました。
8. 配備用のファイルも v2 に合わせます。v1 のままの `requirements.txt` は rdetoolkit 1.7.1 を固定し、`Dockerfile` は `modules/` と `modules_vsm/` をコピーしています。本番で使うときは、v2 の rdetoolkit と `vsm_v2/` に合わせて直します。

## つまずきやすい点

- tasksupport の独自の節 `vsm:`:
  - v1 は `rdeconfig.yaml` を自分で読んでいました。v2 では、最上位の `vsm:` 節が `config.custom["vsm"]` として渡ります。
  - 記録したバージョンでは実行のたびに `Legacy configuration key 'vsm' is preserved under custom.` という UserWarning が出ていました。現在は、マッピングの節はこの警告を出さずに `config.custom` へ入ります([#624](https://github.com/nims-mdpf/rdetoolkit/issues/624))。
- metadata-def のキーの対応付け:
  - 記録したバージョンの `build_meta` は `originalName` での対応付けも暗黙に行っていましたが、文書化されていませんでした。そこで v1 の `assign_vals` の規則(同じキー、無ければ `originalName`、`str` 化、空文字を飛ばす)を自前ノードで明示し、`build_meta` には metadata-def のキーで渡しました。
  - 現在の `build_meta` は既定(`match="both"`)で v1 の `Meta.assign_vals` と同じ優先順位を使うと文書化されています([#598](https://github.com/nims-mdpf/rdetoolkit/issues/598))。`metadef_values` を外して同じ結果になるかは確かめていません。
- invoice.json を「書かない」場合:
  - v1 では、装置と条件によって invoice.json が書かれない場合があります。LakeShore で日付が無い場合などがそうです。
  - 常に `save_invoice` するとファイル集合が変わります。そこで更新ノードは `None` を返し、フロー側で保存するかを決めます。
- CSV の書式:
  - `<stem>_param.csv` は全項目が引用符付きで、改行は CRLF になります。記録したバージョンの `save_csv` には quoting と改行コードの指定がありませんでした([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599))。
  - そこで `csv.writer` でテキストを作り、`save_text` で保存しました。記録の後に `save_csv` に `quoting=` と `lineterminator=` が追加されましたが、置き換えての比較は取り直していません。ほかの 2 つの CSV は `save_csv` でバイト一致しました。
- グラフ:
  - `save_figure` の dpi の既定値は 150 で、v1(matplotlib の既定)は 100 です。`dpi=100` を明示します。
  - `save_figure` は図を閉じないので(#599)、呼び出し側で `plt.close(fig)` します。
  - 記録したバージョンの `save_figure` は `bbox_inches="tight"` 固定で、画素サイズが v1 と一致しなかったため、画像名だけを比べました。現在は `bbox_inches=None` で v1 の `fig.savefig(path)` と同じく図の全体を書けます([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。画素の比較は取り直していません。
- エラーメッセージ:
  - `@flow(error_code=1)` でコードは v1 と一致します。
  - `error_message` を指定しないと、v1 の `Error: <例外文>` の接頭辞は付きません。記録したバージョンの `error_message` は固定の文字列で、例外文を埋め込めませんでした。
  - 現在は `error_message` に `{error}`(例外の文)を埋め込めます([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。`@flow(error_code=1, error_message="Error: {error}")` とすれば、`StructuredError` 以外の例外では v1 と同じ形のメッセージになるはずです。本体で送出した `StructuredError` は自分のメッセージを保つので、接頭辞は付きません。どちらも試していません。
- v1 の暗黙の挙動を再現しました。どれも成果物の形を決める挙動なので、修正せずに写しました。
  - 背景の傾きを差し引くかどうかは `spike_removal` で決まります。
  - LakeShore の `skiprows` は、数えない行がある規則になっています。
  - TAMAKAWA は派生値を `bs*` のキーで渡します。metadata-def には `ms*` があるので、Ms の値は metadata.json に入りません。
- pandas 3:
  - LakeShore の読み込みで v1 が使う `delim_whitespace=True` は、pandas 3 で削除されました。テンプレートが固定している pandas 2.2.3 なら動きます。
  - 書き直しでは `sep=r"\s+"` にしました。

## 検証

比較の基準:

- ファイル集合(`divided/` を含む)
- invoice.json(内容)
- metadata.json(JSON の内容。記録したバージョンの `save_meta` はインデント 2、v1 は 4)
- structured の CSV(バイト)
- 画像名
- job.failed の ErrorCode と終了コード

使った入力:

- RDE_VSM のリポジトリに測定データはありません(tryout に「入力する測定データは提供していません」とあります)。
- MPMS のケースには、tryout が名指しする `BGULVAC_T20221013-2_VSM_P20221016.dat` と、マニュアルに記載の `EIKO@643_O20230125-3_VSM_In20230126.dat` を使いました。どちらも公開されていない別テンプレートのデータから取りました。
- tasksupport は `templates/mpms/tasksupport`、invoice は `tryout/invoice_sample.json` を使いました。

| ケース | 内容 | 結果 |
|---|---|---|
| mpms_single | 1 ファイル、1 タイル(ヘッダの SAMPLE_SIZE が 2 値なので Brt を計算する経路) | 一致 |
| mpms_multi | 2 ファイル、2 タイル(`divided/0001`。片方は SAMPLE_SIZE が空) | 一致(両タイル) |
| fail_badname | ファイル名規則に合わない `.dat` | 一致(ErrorCode 1、exit 1) |

許容した差分:

- metadata.json のインデントの違い。内容は一致するので内容で比べました。
- 画像の画素サイズの違い。比べるのは画像名だけにしました。
- job.failed のメッセージ文の違い(`Error: ` の接頭辞)。比べるのは ErrorCode だけにしました。

検証できなかった範囲:

- LakeShore(`.txt`)と TAMAKAWA(`.vsm`)は、サンプルがどこにも無いので、記録した検証には含めていません。
- 単体テストではマニュアルの図にある形式で作った小さな合成テキストを使い、解析規則だけを確かめました。
- 補助として、同じ形式の合成入力で v1 と v2 の出力を突き合わせ、一致を確認しました。ただしこれは記録外で、実データでの確認は残っています。

参考: v1 のプログラムを変更せずに、v1 の入口(`custom_dataset_function=`)で動かした場合も、3 ケースとも一致しました。

## 他のテンプレートに応用するときのポイント

- ファクトリやクラスで切り替える v1 コードは、`@flow` の中の素直な分岐とノードに置き換えられます。
- 移すときは、分岐の条件(拡張子、設定値、ファイルの有無)を先に表にしておきます。
- v1 が「書かなかった」成果物も契約の一部になります。ノードが `None` を返し、フロー側で保存するかを決める形にすると、条件をそのまま移せます。
- metadata-def への対応付けは自前で明示し、`build_meta` には metadata-def のキーで渡します。そうすると `build_meta` の対応付けの規則に結果が左右されません。
- 組込ノードに書式の指定が無いときは、テキストやバイトを作るノードと保存ノードに分けます。書式は自前ノードで決めて、保存だけ組込ノードに任せます。
- `save_figure` の dpi は v1 に合わせて明示します。
- 測定データが無いテンプレートでは、tryout やマニュアルが名指しするファイルを探します。比べたケースと比べられなかった形式を分けて書きます。
