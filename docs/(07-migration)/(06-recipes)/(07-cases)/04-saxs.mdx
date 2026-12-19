---
title: "RDE_SAXS: 重い計算と書き出しを分ける"
slug: migration/cases/saxs
sidebar:
  label: RDE_SAXS
---

X 線小角散乱(SAXS)のテンプレートを v2 に書き直した事例です。差分進化法による重いフィットをファイルの入出力から切り離し、plotly HTML を v1 と同じ内容で出し、グローバルな matplotlib 設定を使わずに図を描きます。v1 のテンプレートは [nims-mdpf/RDE_SAXS](https://github.com/nims-mdpf/RDE_SAXS) にあります。

:::caution[元のリポジトリを先に確認してください]
このページは、[nims-mdpf/RDE_SAXS](https://github.com/nims-mdpf/RDE_SAXS) のコミット [`1552352`](https://github.com/nims-mdpf/RDE_SAXS/tree/155235216a76076bdbfde1a2c3538d314d64edbf)(2026-07-23)のテンプレートを書き直した例で、その時点の内容にとどめています。元のリポジトリが v2 に対応した後は、このページではなく元のリポジトリを使ってください。テンプレートを移すときは、いつも先に元のリポジトリで最新の状態を確認してください。
:::

:::note[記録したバージョンとその後の修正]
比較は v1 が rdetoolkit 1.7.1、v2 が 2.0.0rc1 系のプレリリース版で行いました。記録の後に、`save_meta` の既定のインデントと `save_figure` の余白の指定が変わり([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))、`@flow(error_code=)` が本体の `StructuredError` を上書きしなくなりました([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589))。また、invoice の custom の値を schema でキャストする `set_custom_fields` が追加されました([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603))。本文はこれに合わせて書き、比較の結果は記録したときのまま載せています。比較は取り直していません。
:::

## このテンプレートについて

- 対象は X 線小角散乱の測定データです。
  - 入力: Rigaku の `.ras` / `.rasx`、または利用者定義の CSV。
  - 参照(ブランク)ファイルを 1 つ添えると、差し引いた強度(`Corrected:`)も出します。
- モード: invoice モードだけです。`rdeconfig.yaml` の `saxs:`(`manufacturer`、`mode`、`main_image_setting`)で 3 種類を切り替えます。
  - `saxs`: ras / rasx を構造化する。
  - `saxs_fitting`: ras / rasx を構造化し、粒径分布をフィットする。
  - `saxs_fitting_csv`: CSV を入力にしてフィットする。
- v1 の構成: 約 4600 行です。
  - `main.py` が `workflows.run(custom_dataset_function=datasets_process.dataset)` を呼びます。
  - `modules_saxs/`: factory、リーダー、メタデータ、invoice、図のハンドラ。
  - `modules_tool/`: 差分進化法によるフィット `saxs_fit_de.py` と、図の描画 `csv2graph.py`。
- この事例で学べること:
  - 重い数値計算(差分進化法、joblib による並列実行)をノードに入れ、ファイルの入出力から切り離す。
  - plotly HTML を v1 と同じ内容で出す。
  - グローバルな matplotlib 設定を使わずに図を描く。
  - エラーデコレータの無い v1 を移す。

## v1 の処理の棚卸し

| 手順 | v1 のコード | 出力 | 条件・エラー |
|---|---|---|---|
| 設定と入力の確認 | `SaxsFactory.get_config` / `get_objects`: `saxs:` を検証する。入力は 2 ファイルまで。拡張子を確認し、`metadata-def_<maker>_<ext>.json` を選ぶ | — | どれも StructuredError(コード 1) |
| 測定と参照の判別 | 各リーダー: ファイル名のステムが短い方を測定、長い方を参照とする | — | — |
| 読み込みと換算 | ras / rasx / csv のリーダー: q = 4π/λ·sinθ。列は `data:` / `ref:` / `Corrected:` | — | 書式が不正: `Cannot read the file because it is formatted incorrectly`(コード 1) |
| フィット(saxs_fitting) | `saxs_fit_de`: 10 個の seed を joblib で並列に試し、最小コストのものを採る。各ワーカーがログを追記する | `structured/<stem>_fitting.log`、`other_image/gaussian_distribution_<region>.png` | 収束しない: StructuredError |
| CSV | `structured_handler.save_csv` | `structured/<base>[_fitting][_N].csv`、`saxs_fitting_results.csv`(`%.5f`) | — |
| rasx のメンバー | `save_structured_contents` | `structured/<member>` | rasx のときだけ |
| 図(saxs) | `graph_handler.plot_main` | `main_image/<base>.png`、`other_image/<base>_raw_ref.png`(参照があるとき)、`structured/<base>.html` | — |
| 図(fitting) | 同上 | `main_image/<base>_fitting.png`、`other_image/<base>.png`、`structured/<base>_fitting.html`、`structured/<base>_raw.html` | 2 領域なら `main_image/<rawfiles[0] のステム>.png` に重ね描きする |
| 測定日 | `invoice_handler.overwrite_invoice_measured_date`: 装置ヘッダーの日時を schema に従って `YYYY-MM-DD` にキャストし、invoice_org に書いてからタイルの invoice にコピーする | `invoice/invoice.json` | 空のときだけ |
| メタデータ | `Meta(metadata_def)`: ヘッダーの値を variable 行に、`main_image_setting` とフィット結果を定数にする | `meta/metadata.json` | — |
| 全体 | エラーデコレータ無し | `job.failed` | テンプレートの StructuredError はコード 1 |

## v2 での設計

フローの形:

```text
workflows.run(flow=pipeline, exit_on_failure=True)
└─ pipeline(paths, out, config)   @flow
     load_settings(config) → select_inputs(paths.rawfiles) → read_json(metadef) → read_measurement
     [saxs_fitting: fit_measurement(ログを save_text) → save_size_distributions]
     → collect_meta
     領域ごとに: save_region_csv → plot_saxs_region または plot_fitting_region
     → [save_fit_results] → [rasx: save_rasx_members]
     → build_invoice → save_invoice(変更があれば)
     → meta_constants → build_meta(..., repeated=...) → save_meta
     → [2 領域: plot_two_regions]
```

- パッケージは `saxs/` です。純粋関数のモジュールとノードに分けました。
  - 純粋関数: `settings`、`ras`、`rasx`(と v1 から移した `rasx_models`)、`csv_input`、`fitting`(数値計算は v1 のまま)、`meta_rules`、`invoice_rules`、`plotting`。
  - ノード: `nodes.py`。
- 組込ノード: `read_text`、`read_json`、`save_csv`(`float_format="%.5f"` を含む)、`save_text`(HTML、ログ、rasx のメンバー)、`save_figure`(kind、dpi)、`save_invoice`、`build_meta` + `save_meta`。
- 自前ノードは 14 個です。主なもの:
  - `load_settings`: v1 のメッセージで検証する。
  - `select_inputs`: 入力数と拡張子の確認、測定と参照の判別、出力名を決める。
  - `read_measurement`。
  - `fit_measurement`: フィットし、ログを失敗時も含めて `save_text` で書く。
  - `save_size_distributions`、`save_region_csv`、`save_fit_results`、`save_rasx_members`。
  - `plot_saxs_region` / `plot_fitting_region` / `plot_two_regions`。
  - `collect_meta`、`meta_constants`。
  - `build_invoice`: 測定日を補い、schema でキャストする。
- ProcessingTemplate は使っていません。モードによって手順が変わる箇所(フィットの有無、図の種類)は、`if` で分けるだけで済みます。共通の骨組みを共有する兄弟テンプレートもありません。
- エラーコード: v1 にデコレータが無いので、`@flow` に `error_code` を付けません。テンプレートが検出するエラーは、`StructuredError(msg, 1)` とコードを明示して投げます。

## 置き換え対応表

| v1 | v2 | 補足 |
|---|---|---|
| `workflows.run(custom_dataset_function=datasets_process.dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | — |
| `SaxsFactory.get_config`(yaml を読む) | `config: RdeConfig` の `config.custom["saxs"]` | — |
| `resource_paths.rawfiles` | `paths.rawfiles` | — |
| `to_csv(struct/...)` | `save_csv(frame, out, name)`、`save_csv(table, out, "saxs_fitting_results.csv", float_format="%.5f")` | — |
| 各ワーカーがログファイルに追記する | `fit_regions` がログを文字列で返し、`save_text(log.text, out, log_name)` で書く | 失敗時も書く |
| `plt` の状態を使った描画 + `fig.savefig(path)` | `rc_context` の中で作る私有の `Figure` + `save_figure(fig, out, name, kind=..., dpi=...)` | dpi は v1 の既定 100、フィット図は 300 |
| `plotly.offline.plot(fig, filename=...)` | `plotly.tools.return_figure_from_figure_or_data` + `plotly.io.to_html(...)` → `save_text` | 「つまずきやすい点」を参照 |
| ガウス分布の図(v1 は `rdetoolkit.graph.api.csv2graph` を使用) | 自前の Figure + `save_figure` | `csv2graph` は `rdetoolkit.graph` から公開されているが、組込ノードではない |
| `overwrite_invoicefile_for_dpfterm` + `InvoiceFile.overwrite` | `build_invoice`(自前のキャスト)→ `save_invoice` | タイルの invoice だけに書く |
| `Meta(metadata_def)` + `assign_vals` + `writefile` | `build_meta(map_original_names(const, metadef), metadef_path, repeated=...)` + `save_meta` | — |

抜粋の import(rdetoolkit の名前だけを示します。`fit_regions`、`FitFailedError`、`RegionFit` などは書き直しの `saxs/` パッケージの名前です):

```python
from rdetoolkit import node
from rdetoolkit.exceptions import StructuredError
from rdetoolkit.nodes import save_text
from rdetoolkit.types import OutputContext
```

モード別の処理(before / after):

```python
# v1 modules_saxs/datasets_process.py(saxs_fitting の分岐)
if mode == "saxs_fitting":
    for data, meta, fitting_data, fitting_result in module.file_reader.read(resource_paths):
        region_num = module.file_reader.get_region_number()
        const_meta, repeat_meta = module.meta_parser.parse(meta)
        module.structured_processor.save_csv(resource_paths, fitting_data, fitting_result, region_num=region_num)
        if resource_paths.rawfiles[0].suffix == ".rasx":
            compressd_files = module.file_reader.get_files_from_rasx(resource_paths.rawfiles[0])
            module.structured_processor.save_structured_contents(resource_paths, compressd_files)
        module.graph_plotter.plot_main(data, resource_paths, region_num, repeat_meta, fitting_data)
        module.invoice_writer.overwrite_invoice_measured_date(
            resource_paths.rawfiles[0].suffix, resource_paths, const_meta, repeat_meta,
        )
    module.meta_parser.set_const_meta(config, fitting_result)
```

```python
# v2 saxs/pipeline.py
fits = None
if settings.mode == "saxs_fitting":
    fits = fit_measurement(measurement, selection, settings, out)
    save_size_distributions(fits, out)
collected = collect_meta(measurement, selection, metadef)

count = len(measurement.regions)
for index, region in enumerate(measurement.regions, start=1):
    if fits is None:
        save_region_csv(region.data, selection, settings, index, count, out)
        plot_saxs_region(region.data, selection, settings, target_name(collected), index, count, out)
    else:
        save_region_csv(fits[index - 1].fitted, selection, settings, index, count, out)
        plot_fitting_region(region.data, fits[index - 1], selection, settings, index, count, out)
```

フィットのログ(計算と書き出しの分離):

```python
# v2 saxs/nodes.py
@node(version="1.0.0")
def fit_measurement(measurement: Measurement, selection: InputSelection, settings: SaxsSettings,
                    out: OutputContext) -> list[RegionFit]:
    sample_id = selection.data.stem
    log_name = f"{sample_id}_fitting.log"
    regions = {region.key: region.fit_input for region in measurement.regions}
    try:
        fits, log = fit_regions(regions, sample_id, str(selection.data), settings.bounds)
    except FitFailedError as err:
        save_text(err.log.text, out, log_name)
        raise StructuredError(err.message, 1) from None
    save_text(log.text, out, log_name)
    return fits
```

## 書き直しの手順

1. 棚卸し: v1 のコードを読み、棚卸しの表を作りました。v1 の入口のまま v2 で実行して v1(1.7.1)の出力と比べました。HTML とフィットのログを除いて一致しました。
2. パッケージ作成: `saxs/` を作り、v1 の `modules_saxs/` と `modules_tool/` は import しません。
   - 入力の判別と設定の検証は `settings.py` に移しました。
   - リーダーは `ras.py` / `rasx.py` / `csv_input.py` に移しました。
   - フィットは `fitting.py` に移しました。seed、範囲、SciPy の呼び出しは変えていません。
3. ノード化: ファイルを書かない計算(フィット、メタデータの収集、invoice の更新値の計算)を純粋関数にしました。書き出しはノードの中で組込ノードを通して行います。v1 の「描画の失敗はすべて `Error: Could not draw graph`(コード 1)」という規則は、図のノードで同じように変換しました。
4. main.py: `rdetoolkit.workflows.run(flow=pipeline, exit_on_failure=True)` だけにしました。
5. テスト: 30 件が通ります。
   - ノードごとの単体テスト(`rdetoolkit.testing.make_output_context` を使用)。合成した 2 領域の RAS も含みます。
   - saxs_rasx のケースを `workflows.run(flow=pipeline)` で実行し、v1 の出力とバイト / JSON で照合する end-to-end テスト。
   - `rdetoolkit nodes lint` で違反 0 件を確認しました。
6. 比較: 5 ケースを v1 の出力と比べました(「検証」を参照)。フィットは 16 コアで 1 ケースあたり約 100 秒かかります。
7. 差分の解消:
   - plotly HTML の内容(レイアウトのキーの順序)を合わせました。
   - 図の dpi(100 / 300)を合わせました。
   - rasx のメタデータのキーの対応付け(`$Key` 形式の単位を含む)を合わせました。
   - 2 領域のときの命名規則を合わせました。

## つまずきやすい点

- plotly HTML の再現:
  - v1 は `plotly.offline.plot(fig, filename=..., auto_open=False)` でファイルを書いていました。
  - 同じ内容を文字列で得るには、`plotly.tools.return_figure_from_figure_or_data(fig, True)` を通してから `plotly.io.to_html(figure, config={"responsive": True}, include_plotlyjs=True, ...)` を呼ぶ必要がありました。これを通さないと、レイアウトのキーの順序が v1 と合いません。
  - 書き出しは `save_text` です。記録したバージョンには HTML の組込ノードがありませんでした。
  - 記録の後に、plotly の Figure を書き出す組込ノード `save_html_figure` が追加されました([#625](https://github.com/nims-mdpf/rdetoolkit/issues/625))。ただし `config=` を渡す引数はなく、div の id もファイル名から決まる固定の値になります。v1 と同じ内容になるかは確かめていません。
- matplotlib のグローバル設定: v1 は rcParams を書き換えてから描いていました。v2 では各図を `mpl.rc_context(...)` の中で私有の `Figure` として作り、他の図に設定が漏れないようにしました。
- dpi: v1 の `fig.savefig(path)` は dpi を指定していません(rcParams の既定値 100)。`save_figure` の既定は 150 なので、`dpi=` を明示します。
- 余白: 記録したバージョンの `save_figure` は `bbox_inches="tight"` 固定で、画素の大きさが v1 と一致しないことがありました。比較は画像名で行いました。現在は `bbox_inches` / `pad_inches` を指定でき、`bbox_inches=None` で v1 の `fig.savefig(path)` と同じく図の全体を書きます([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。画素の比較は取り直していません。
- v1 が使っていた rdetoolkit の描画関数: ガウス分布の図は `rdetoolkit.graph.api.csv2graph` で描かれていました。`csv2graph` は `rdetoolkit.graph` から公開されていますが、組込ノードではありません。この書き直しでは自前の Figure で描いて `save_figure` で保存しました。記録したバージョンの `plot_lines` には `xlim` / `ylim` の指定がありませんでした。記録の後に追加されましたが([#626](https://github.com/nims-mdpf/rdetoolkit/issues/626))、置き換えての比較は取り直していません。
- フィットのログ: v1 は各ワーカープロセスが同じログファイルに追記していました。v2 では `fit_regions` がログを文字列で返し、ノードが `save_text` で書きます。失敗時もそれまでのログを書いてから `StructuredError(msg, 1)` を投げます。ログに実行時刻が入るので、内容は毎回変わります(「検証」を参照)。
- invoice のキャスト: 記録したバージョンには、invoice の custom の値を schema でキャストする公開 API がありませんでした。v1 の `castval` と同じく dateutil で `date` / `date-time` / `time` に整形する関数を作りました。記録の後に組込ノード `set_custom_fields` が追加されましたが([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603))、置き換えての比較は取り直していません。
- エラーコード:
  - v1 にデコレータが無いので、`@flow` にも `error_code` を付けません。
  - オプションの無い `@flow` は本体の `StructuredError` のコードとメッセージをそのまま保ちます。素の例外は 3001 になります。
  - `error_code` を付けると、`StructuredError` 以外の例外のコードが v1 と変わります。`StructuredError` は `error_code` を付けても自分のコードを保ちます(記録の時点では上書きされていましたが、[#589](https://github.com/nims-mdpf/rdetoolkit/issues/589) で修正されました)。v1 にデコレータが無かったテンプレートでは、付けないのが安全です。
- 元テンプレートの挙動の再現(どれも v1 と同じ出力になるよう再現しました):
  - 参照ファイル付きの 2 領域フィットでは、生データの図の番号が常に `_1` になり、2 領域目が 1 領域目を上書きします。
  - フィットの生データの図は、x 軸が q なのにラベルが `2theta (deg)` になっています。
  - フィットは λ = 0.154 nm と q [1/nm] を固定で使います。一方 saxs の CSV はヘッダーの波長と q [1/Å] を使います。
  - rasx の測定日はタイムゾーンの無い日付を実行環境のローカルタイムゾーンから Asia/Tokyo に変換します。このため、日本より東のタイムゾーンでは 1 日前になります。
  - `tasksupport/metadata-def.json` は使われていません。

## 検証

比較の基準は v1(rdetoolkit 1.7.1)で同じ入力を処理した出力です。比べた項目は次のとおりです。

- ファイル集合
- `invoice.json`(測定日、フィット結果の説明)
- `metadata.json`(unit、variable を含む)
- `structured/` の CSV と rasx のメンバー
- 画像名
- `job.failed` の ErrorCode

使った入力:

- RDE_SAXS のリポジトリは測定データを公開していません(tryout の説明に記載)。テストが参照する `inputdata/` もコミットされていません。
- 入力には公開リポジトリ [RDE_XRD](https://github.com/nims-mdpf/RDE_XRD) のテストデータ(Rigaku の `test.ras`、`test_material.ras`、`test.rasx`)を使いました。
- invoice は `tryout/` のもの、tasksupport は `templates/<種類>/tasksupport` を使いました。

| ケース | 入力 | 結果 |
|---|---|---|
| saxs_ras_ref | saxs、test.ras(測定)+ test_material.ras(参照) | 一致(HTML を除く)。測定日は 2017-11-21 |
| saxs_rasx | saxs、test.rasx | 一致(HTML を除く)。rasx のメンバーと測定日も一致 |
| fit_ras | saxs_fitting、test.ras | 一致(HTML とログを除く)。フィットの CSV はバイト単位で一致 |
| fit_csv | saxs_fitting_csv、saxs_ras_ref で v1 が出した `structured/test.csv`(マニュアルに書かれた CSV 入力の形式) | 一致(HTML とログを除く) |
| fail_garbage | ヘッダーもデータも無い .ras | 一致(ErrorCode 1。メッセージも同じ) |

- 一致の内訳:
  - CSV はバイト単位で一致しました。
  - invoice.json はバイト単位で一致しました。
  - metadata.json は JSON として一致しました。記録したバージョンの `save_meta` は 2 スペース、v1 は 4 スペースで書いたためです。現在の `save_meta` は既定で 4 スペースで書きますが、取り直していません。
  - 画像名は一致しました。
- 許容した差分(テンプレートの性質):
  - `structured/*.html`: plotly が実行のたびにランダムな div id(UUID)を振るので、v1 を 2 回実行しても互いに異なります。UUID を正規化すると v1 と一致しました。
  - `structured/<stem>_fitting.log`: 実行時刻が入り、v1 では並列ワーカーの書き込み順で行の順序も変わります。時刻と順序を正規化すると一致しました。
- v1 の入口のまま v2 で実行した場合も、同じ結果になりました。
- 検証できなかった範囲:
  - 2 領域の RAS / rasx: サンプルがありません。合成ファイルによる単体テストだけ行いました。
  - rasx のフィット、rasx の参照ペア。

## 他のテンプレートに応用するときのポイント

- 重い計算はファイルを書かない純粋関数にし、ノードは結果を `out` に書くだけにします。並列実行の各プロセスがファイルに書く形は避けます。この事例では数値計算のコードを変えずに移し、フィットの CSV がバイト単位で一致しました。
- matplotlib の rcParams を書き換える v1 コードは、`rc_context` と私有の `Figure` に置き換え、`save_figure` に `dpi` を明示します。
- v1 が rdetoolkit の描画関数などで直接ファイルを書いていないか、棚卸しで確認します。書いていれば、`out` を通して保存する形に置き換える計画を立てます。
- v1 にエラーデコレータが無いテンプレートは、`@flow` に `error_code` を付けません。テンプレートが検出するエラーは、`StructuredError(msg, code)` でコードを明示します。
- plotly やログのように実行のたびに変わる出力は、正規化した比較で確認します。v1 同士でも差が出ることを示せば、テンプレートの性質として扱えます。
