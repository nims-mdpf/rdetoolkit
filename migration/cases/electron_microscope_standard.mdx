---
title: "RDE_ELECTRON_MICROSCOPE_STANDARD: 設定で分かれる 2 系統とライブラリの書き込み"
slug: migration/cases/electron_microscope_standard
sidebar:
  label: RDE_ELECTRON_MICROSCOPE_STANDARD
---

電子顕微鏡のデータを扱うテンプレートを v2 に書き直した事例です。設定値で 2 系統に分かれる処理を 1 つのフローにまとめ、HyperSpy のように自分でファイルを書くライブラリには `out.path_for` のパスを渡します。依存ライブラリのバージョンをそろえて比較する手順も示します。v1 のテンプレートは [nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD](https://github.com/nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD) にあります。

:::caution[元のリポジトリを先に確認してください]
このページは、[nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD](https://github.com/nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD) のコミット [`5800edd`](https://github.com/nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD/tree/5800eddd20bf8aebdcce5afe9e13918da35f2164)(2026-08-25)のテンプレートを書き直した例で、その時点の内容にとどめています。元のリポジトリが v2 に対応した後は、このページではなく元のリポジトリを使ってください。テンプレートを移すときは、いつも先に元のリポジトリで最新の状態を確認してください。
:::

:::note[記録したバージョンとその後の修正]
比較は v1 が rdetoolkit 1.7.1、v2 が 2.0.0rc1 系のプレリリース版で行いました。記録の後に、`@flow(error_code=)` が本体の `StructuredError` を上書きしなくなりました([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589))。記録では失敗系 1 件(`fail_baddm3`)の ErrorCode が v1 と食い違い、その原因を #589 としていました。修正後のコードでは一致するはずですが、このケースは取り直していません。v1 の入口で `srcpaths.config.custom` が失われる問題([#586](https://github.com/nims-mdpf/rdetoolkit/issues/586))と、invoice の値をキャストする公開 API の不足([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603))も、記録の後に解消されました。こちらも比較は取り直していません。SmartTable の `paths.invoice_org` が元の invoice を指すようになった変更([#525](https://github.com/nims-mdpf/rdetoolkit/issues/525))の後は、SmartTable のケースを取り直し、invoice の読み元を変えました(「つまずきやすい点」を参照)。
:::

## このテンプレートについて

- 対象データ: 電子顕微鏡のデータです。入力形式は DigitalMicrograph(`.dm3` / `.dm4`)、TIFF、一般的な画像形式(png、bmp、gif、jpeg など)です。読み込みには HyperSpy を使います。
- モード: tasksupport の `rdeconfig.yaml` の `custom.tem_dm3_mode` で 2 系統に分かれます。
  - TEM-DM3(`templates/template_TemDm3`、`tem_dm3_mode: true`):
    - 1 タイルに `.dm3` が 1 つ。
    - タグから測定手法(TEM / STEM / TED / EELS)を判定し、手法ごとの `metadata-def_<METHOD>.json` と `default_value_<METHOD>.csv` を使う。
    - invoice モードと SmartTable モードに対応する。
  - Em(`templates/template_Em`、`tem_dm3_mode: false`):
    - 拡張子で Image / Tiff / DigitalMicrograph を判定し、種別ごとの `metadata-def_<種別>.json` を使う。
    - invoice モードで動く。
- 出力:
  - `structured/<stem>_metadata.csv`(元メタデータの key / value 表)
  - `meta/metadata.json`
  - 画像。像データでは `structured/<stem>.tif`、`other_image/<stem>.png`、コントラストを調整した `main_image/<stem>_conv.png` を出します。スペクトルでは `main_image/<stem>.png` を出します。
  - TEM-DM3 では `invoice/invoice.json` も出します。
- v1 の構成: `main.py`(5 行)と `modules/`(1976 行。`datasets_process.py`、`modules_temdm3/`、`modules_em/`、共通の解析・構造化・メタ処理)です。
- v2 の構成: パッケージ `em_v2/`(494 行)と `main.py`(7 行)です。テストは 331 行です。
- この事例で学べること:
  - 設定値で 2 系統に分かれる処理を 1 つのフローにまとめる。
  - HyperSpy のように、ライブラリが自分でファイルを書く処理を `out.path_for` で扱う。
  - v1 が実行全体の invoice_org を書き換えてからコピーしていた処理を、当該タイルの invoice を読んで `save_invoice` で書く処理に移す。
  - 依存ライブラリのバージョンによって v1 自体が動かなくなる場合に、比較環境をそろえる。

## v1 の処理の棚卸し

| 手順 | v1 のコード | 出力 | 条件・エラー |
|---|---|---|---|
| モード判定 | `dataset()` の中の `srcpaths.config.custom.get("tem_dm3_mode", False)` | — | 真なら TEM-DM3、偽か未設定なら Em |
| 入力の確認(TEM-DM3) | `FileReader.check_for_consistency` | — | `.dm3` が 2 つ以上なら `Too many data files.`、0 なら `Missing data file. ...`(コード 1) |
| 手法の判定(TEM-DM3) | `assign_objects_by_method` | TEM / STEM / TED / EELS と、手法ごとの定義ファイル | EDS(`X-ray`)は `ERROR: unknown dm3 file type` |
| 種別の判定(Em) | `EmFactory.get_objects` | Image / Tiff / DigitalMicrograph と、種別ごとの定義ファイル | 未対応の拡張子は `Non-supported extensions` |
| 元メタデータ CSV | `parse()` → `structured_processor.save_csv` | `structured/<stem>_metadata.csv` | `to_csv(header=None)` と書いてあるが、ヘッダ行は出力される |
| metadata.json | 手法 / 種別ごとの `MetaParser.parse` → `Meta.assign_vals` | `meta/metadata.json` | TEM-DM3: 取得日時の分解、画素サイズ、`measurement_technique`。Em: 入力ファイルの `st_ctime` から `file_last_modified_date_time` を作る |
| 画像 | `spectral_analizer.visualize` | tif / png / `_conv.png`、またはスペクトル図 | Em の dm3 では、`is_spectral`(非公開の `hyperspy._signals` を使う)で像かスペクトルかを判定する |
| invoice | `InvoiceWriter.overwrite_invoice_*` | `invoice/invoice.json` | 既定値、`common_data_type`、日付を invoice.schema.json で型変換する。結果を実行全体の `invoice_org` に書き込み、それを各タイルの invoice.json にコピーする |
| エラー | 外側は `@catch_exception_with_message(error_message="ERROR: failed in data processing", error_code=50)`。内側の各メソッドはコード指定なしのデコレータ | `job.failed` | 内側の StructuredError はそのコード(主に 1)を保つ。素の例外は 50 になる |

棚卸しで見つかった v1 固有の挙動です。どれも元テンプレートの挙動として再現しました。

- `READABLE_EXTENSIONS = ('.dm3')` はタプルではなく文字列なので、拡張子の判定が部分文字列の判定になります。
- 測定日の上書き条件は invoice の最上位のキーを見ていますが、項目は `custom` の中にあります。そのため実際には書かれません。
- 画素サイズの x 方向の結果は metadata-def に無いキーに入るので落ちます。
- 元メタデータの空リストは文字列 `"[]"` として metadata.json に入ります。
- SmartTable では、各タイルの invoice.json が実行全体の invoice_org と同じ内容になります。v2 ではこの挙動だけは再現していません(「つまずきやすい点」を参照)。
- `file_last_modified_date_time` は `st_ctime`(コピーされた時刻)から作るので、実行のたびに値が変わります。

## v2 での設計

フローの形:

```text
main.py: workflows.run(flow=pipeline, exit_on_failure=True)
└ pipeline(paths, out, config)   @flow(error_code=50, error_message="ERROR: failed in data processing")
   ├ config.custom["tem_dm3_mode"] が真 → _temdm3
   │   temdm3_rawfile → load_signal → original_metadata_table → measurement_method
   │   ├ save_csv(<stem>_metadata.csv)
   │   ├ with_temdm3_defaults → values_by_original_name → operation_datetime → temdm3_values
   │   │   → metadef_values → build_meta → save_meta
   │   ├ EELS: save_spectrum_plot / それ以外: save_signal(.tif) + save_signal_plot + save_contrast_adjusted_plot
   │   └ read_json(out.invoice / "invoice.json") + default_values → updated_invoice → save_invoice
   └ それ以外 → _em
       em_file_type → load_signal → original_metadata_table → save_csv
       ├ Image: save_signal(png) / Tiff: 図 2 枚 / dm: is_spectral で スペクトル図 か 像 3 点
       └ values_by_original_name + file_ctime_value → metadef_values → build_meta → save_meta
```

組込ノード: `read_json`、`read_text`、`save_csv`、`build_meta` + `save_meta`、`save_invoice`、`save_figure`(画像ノードの中で使う)。

自前ノードは 19 個です。

- `signals.py`: 入力の確認(v1 の部分文字列の規則)、Em の種別、`hs.load`、元メタデータ表、測定手法、スペクトル判定(公開 API の `hs.signals.Signal1D`)、表を辞書にする処理。
- `meta.py`: TEM-DM3 の既定値、`originalName` での取り出し、取得日時、手法別の値、`st_ctime` の値、metadata-def キーへの対応付け。
- `images.py`: `signal.save` での保存、HyperSpy の図、コントラスト調整図、スペクトル図。
- `invoice.py`: 既定値 CSV の読み込み、invoice の更新(schema による型変換を含む)。

ProcessingTemplate は使っていません。2 系統で手順の数も出力も違い、共通の骨格に当てはめると空のスロットが増えます。そのため 1 つの `@flow` の中で分岐させました。

エラーコード: v1 の外側のデコレータは `@flow(error_code=50, error_message="ERROR: failed in data processing")` にしました。本体で投げた `StructuredError` は自分のコード(ここでは 1)を保ち、それ以外の例外が 50 になります。v1 の外側のデコレータと同じ扱いです。記録の時点では `StructuredError` のコードも 50 に上書きされていたため([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589))、内側でコード 1 を返す失敗が v1 と一致しませんでした(「検証」を参照)。書き直しではこの差を回避せず、そのまま残していました。

## 置き換え対応表

| v1 | v2 | 補足 |
|---|---|---|
| `workflows.run(custom_dataset_function=datasets_process.dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | — |
| `@catch_exception_with_message(error_message=..., error_code=50)` | `@flow(error_code=50, error_message=...)` | 内側の StructuredError は自分のコードを保つ(記録の時点では 50 になっていた。#589) |
| `srcpaths.config.custom.get("tem_dm3_mode", False)` | `(config.custom or {}).get("tem_dm3_mode", False)` | `config: RdeConfig` で受け取る |
| `resource_paths.struct.joinpath(f"{stem}_metadata.csv")` + `to_csv` | `save_csv(table, out, f"{stem}_metadata.csv")` | ヘッダ行あり(v1 の実際の出力と同じ) |
| `Meta(metadata_def)` + `assign_vals` | `build_meta(metadef_values(...), metadef_path)` + `save_meta(..., out)` | — |
| `isinstance(s, hs_signals.signal1d.Signal1D)` | `isinstance(signal, hs.signals.Signal1D)` | 公開 API に変えた |
| `signal.save(resource_paths.struct / ...)` | `signal.save(out.path_for(kind, filename))` | ライブラリが書くファイル |
| `plt.savefig(path)` | `save_figure(plt.gcf(), out, filename, kind=kind, dpi=100)` + `plt.close("all")` | — |
| invoice_org を書き換えて `invoice.json` にコピーする | `read_json(out.invoice / "invoice.json")` → `updated_invoice` → `save_invoice(invoice, out)` | 当該タイルの invoice を読む。invoice_org には書き戻さない |
| 同じファイルを最大 3 回 `hs.load` する | `load_signal` を 1 回呼び、結果を引数で渡す | 読み込みに副作用は無い |

抜粋の import(rdetoolkit の名前だけを示します。`updated_invoice`、`default_values` などは書き直しの `em_v2/` の名前です):

```python
from pathlib import Path

import hyperspy.api as hs
from hyperspy.signal import BaseSignal

from rdetoolkit import node
from rdetoolkit.nodes import read_json, read_text, save_invoice
from rdetoolkit.types import OutputContext
```

スペクトル判定(v1):

```python
import hyperspy._signals as hs_signals
import hyperspy.api as hs
...
        try:
            s = hs.load(input_path)
            if isinstance(s, hs_signals.signal1d.Signal1D):
                return True
        except Exception:
            err_msg = f"Invalid raw file: {input_path}"
            raise StructuredError(err_msg) from None
        return False
```

スペクトル判定(v2):

```python
@node(version="1.0.0")
def is_spectral(signal: BaseSignal) -> bool:
    """True for a 1-D spectrum (``Signal1D`` and subclasses, e.g. EELS), else an image."""
    return isinstance(signal, hs.signals.Signal1D)
```

invoice の更新(v1)では実行全体の invoice_org を書き換えて、タイルにコピーします。

```python
        invoice_obj = read_from_json_file(resource_paths.invoice_org)
        overwrite_invoicefile_for_dpfterm(
            invoice_obj,
            resource_paths.invoice_org,
            resource_paths.invoice_schema_json,
            new_values,
        )
        invoice_org_obj = InvoiceFile(resource_paths.invoice_org)
        invoice_org_obj.overwrite(resource_paths.invoice.joinpath("invoice.json"))
```

invoice の更新(v2)では、当該タイルの invoice(`out.invoice / "invoice.json"`)を読み、そのタイルの invoice だけを書きます。

```python
    source = read_json(out.invoice / "invoice.json")
    schema = read_json(paths.tasksupport / "invoice.schema.json")
    save_invoice(updated_invoice(source, schema, default_values(read_text(defaults_path)), method, when), out)
```

HyperSpy が自分で書くファイル(v2):

```python
@node(version="1.0.0")
def save_signal(signal: BaseSignal, out: OutputContext, kind: str, filename: str) -> Path:
    """``signal.save`` (format by extension: ``.tif`` structured copy, ``.png`` image copy) into ``out``."""
    path = out.path_for(kind, filename)
    signal.save(path)
    return path
```

## 書き直しの手順

1. 棚卸しをしました。`datasets_process.py` から 2 系統それぞれの呼び出しをたどり、棚卸しの表を作りました。手法 / 種別ごとの定義ファイル名、画像の出し分け、invoice を書き換える順序(既定値、`common_data_type`、日付)を書き出しました。
2. 比較環境をそろえました。v1 と v2 の両方の環境に、テンプレートが固定しているバージョンを入れました。バージョンは hyperspy 2.2.0、exspy 0.3.1、numpy 1.26.4、matplotlib 3.9.4、pandas 2.2.3 などです。「つまずきやすい点」のとおり、バージョンが違うと v1 自体が失敗します。
3. パッケージを作りました。v1 の `modules/` は参照用に残し、新しいパッケージ `em_v2/` を作りました。
4. ノードに分けました。
   - v1 では解析器オブジェクトごとにファイルを読み込んでいました。これを `load_signal` の 1 回にまとめ、読んだ結果を引数で渡すようにしました。
   - 手法ごとの MetaParser クラスは、`temdm3_values` の中の分岐にまとめました。
   - 元メタデータ CSV と `structured/<stem>.tif` が v1 の出力とバイト一致すること、TED の metadata.json が v1 の `divided/0001` と一致することを確かめました。
5. `main.py` を `workflows.run(flow=pipeline, exit_on_failure=True)` に書き換えました。
6. テストを書きました。テストは 25 件で、1 ノードに 1 件以上あります。通しのテストは `workflows.run(flow=pipeline)` で 3 件実行します。
   - Em の tif が成功する。
   - 壊れた tif は 50 で失敗する(v1 と同じ)。
   - 壊れた dm3 は記録したバージョンでは 50 で失敗した(v1 は 1。#589)。
7. v1 の出力と比べました。ケースごとに「検証」の項目を比べました。
8. 差分を切り分けました。
   - 残った差分は 2 種類でした。`file_last_modified_date_time` は v1 を 2 回動かしても変わる値でした。ErrorCode の差は #589 によるものでした。
   - どちらも書き直しの誤りではないことを確かめました。

## つまずきやすい点

- hyperspy と exspy のバージョン(比較環境):
  - v1 の `is_spectral` は非公開の `hyperspy._signals.signal1d` を参照します。この属性は exspy が入っていて読み込まれたときにだけ存在します。テンプレートは exspy を固定していますが、コードでは import していません。
  - そのため、hyperspy 2.5 系で exspy が無い環境では、v1 自体が Em モードのすべての `.dm3` で `Invalid raw file` になって失敗します。
  - 比較する前に、v1 と v2 の環境をテンプレートが固定している hyperspy 2.2.0 と exspy 0.3.1 にそろえます。そうしないと、v1 の出力を基準にできません。
  - 書き直しでは公開 API の `hs.signals.Signal1D` を使いました。
- v1 の入口での `config.custom`([#586](https://github.com/nims-mdpf/rdetoolkit/issues/586)):
  - 記録したバージョンの v1 の入口では、v1 のプログラムを変えずに動かすと `srcpaths.config.custom` が失われました。
  - その結果 `tem_dm3_mode` が読めずに Em 系統へ分岐し、SmartTable(TEM-DM3)のケースが `metadata-def_DigitalMicrograph.json` が見つからないというエラー(ErrorCode 1)で失敗しました。
  - 記録の後に #586 が修正され、v1 の入口は v1.7.1 と同じく `custom:` セクションを `srcpaths.config.custom` として渡します。v1 の入口でのこのケースは取り直していません。
  - v2 のフローは `RdeConfig.custom` を読むので、修正の前後どちらでもこの影響を受けません。
- 内側の `StructuredError` のコード:
  - v1 の外側のデコレータは内側の `StructuredError` のコード(ここでは 1)をそのまま保っていました。現在の `@flow(error_code=50)` も同じ扱いです。
  - 記録したバージョンの `@flow(error_code=50)` はそれも 50 に上書きしていました([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)、その後修正)。そのため、読み込めない `.dm3` の ErrorCode は v1 が 1、v2 が 50 でした。
  - 素の例外は v1 / v2 とも 50 で一致します。
- invoice_org の書き換え:
  - v1 は実行全体の invoice_org ファイルを書き換え、それを各タイルにコピーしていました。SmartTable では invoice_org が `invoice/invoice.json` そのものなので、タイル 0 が書いた値がタイル 1 に持ち越されます。
  - v2 では当該タイルの `out.invoice / "invoice.json"` を読み、そのタイルの invoice だけを `save_invoice` で書きます。Runner は flow を呼ぶ前に、各タイルの invoice を登録時の invoice とその行の値から作っています。
  - 記録の時点の書き直しは `paths.invoice_org` を読んでいました。当時の `paths.invoice_org` はタイル 0 が上書きした後の `invoice/invoice.json` だったので、v1 と同じ結果になりました。
  - 記録の後に、SmartTable の `paths.invoice_org` は行をマージする前の元の invoice を保存した `logs/invoice_org.json` を指すようになりました([#525](https://github.com/nims-mdpf/rdetoolkit/issues/525))。現在のコードで取り直すと、`paths.invoice_org` を読むままでは、両タイルで `basic.dataName`、`sample.ownerId`、`sample.names[0]` が元の invoice の値に戻りました。そこで読み元を当該タイルの invoice に変えました。
  - 読み元を変えた後は、タイル 0 の invoice が v1 と一致します。タイル 1 の `basic.dataName` はタイル 0 と異なる値になり、タイル 0 の値を持ち越す v1 とは一致しません。後のタイルへの持ち越しは v2 でサポートしない挙動で、実行全体の invoice への書き込みもサポートしない使い方として文書化されています([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603)、[v1 と結果が変わるケース](/rdetoolkit/migration/differences))。
  - 記録したバージョンには、invoice.schema.json による値の型変換の公開 API がありませんでした。そのため v1 と同じ規則を自前の関数で書きました。記録の後に組込ノード `set_custom_fields` が追加されましたが(#603)、置き換えての比較は取り直していません。
- ライブラリが自分で書くファイルと図:
  - HyperSpy の `signal.save` には `out.path_for(kind, filename)` のパスを渡します。
  - HyperSpy は図を複数開くことがあるので、`save_figure` の後に `plt.close("all")` します。
  - dpi は v1 に合わせて 100 を明示します。`save_figure` の既定値は 150 です。
  - 記録したバージョンの `save_figure` は `bbox_inches="tight"` 固定だったため、画素サイズは v1 と一致しませんでした。現在は `bbox_inches=None` で v1 の `plt.savefig(path)` と同じく図の全体を書けます([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。画素の比較は取り直していません。
- 再現性の無い値:
  - `file_last_modified_date_time` は入力の `st_ctime` から作るので、ファイルを置いた時刻で値が変わります。
  - 比較ではこの 1 項目だけの差を書き直しの誤りと区別します。
- v1 の暗黙の挙動:
  - `to_csv(header=None)` でもヘッダ行は出力されます。そこで、`save_csv` の既定のヘッダありに合わせました。
  - そのほか、拡張子が文字列で判定される挙動、測定日が書かれない挙動、画素サイズの x 方向が落ちる挙動、`"[]"` が入る挙動は、成果物を決めるので修正せずに写しました。

## 検証

比較の基準:

- ファイル集合(`divided/` を含む)
- invoice.json(内容)
- metadata.json(JSON の内容)
- 元メタデータ CSV と `.tif`(バイト)
- 画像名
- job.failed の ErrorCode と終了コード

使った入力はどれもテンプレートに同梱のサンプルです。invoice は `tryout/invoice_sample.json` を使いました。

| ケース | 内容 | 結果 |
|---|---|---|
| smarttable_temdm3 | TEM-DM3、SmartTable(zip に `.dm3` 2 つ + `smarttable_em.xlsx`)、2 タイルとも TED | 記録の時点では一致(2 タイル。タイルの順序と invoice の持ち越しも v1 と同じ)。#525 の後に取り直すと、読み元を当該タイルの invoice に変えたコードで、タイル 0 の invoice は一致し、タイル 1 は `basic.dataName` が異なる |
| em_dm3 | Em、上の zip の `.dm3` 1 つ | tif / CSV / invoice / 画像名は一致。metadata.json は `file_last_modified_date_time` だけ異なる |
| em_tif | Em、同梱の `.tif` | em_dm3 と同じ |
| fail_baddm3 | TEM-DM3 の invoice モード、壊れた `.dm3` | 記録したバージョンでは不一致。ErrorCode が v1 は 1、v2 は 50(#589)。終了コードはどちらも 1。修正後は取り直していない |

不一致の扱い:

- smarttable_temdm3 のタイル 1 の差は、v1 がタイル 0 の値を後のタイルに持ち越す挙動によるもので、v2 ではサポートしない挙動です。掲載当初のコード(`paths.invoice_org` を読む)は #525 の後、両タイルで 3 項目が元の invoice の値に戻るため、読み元を変えました。
- em_dm3 と em_tif の差は v1 を 2 回動かしても変わる値の 1 項目だけでした。比較の判定では不一致として記録しましたが、原因は元テンプレートの挙動にあります。
- fail_baddm3 は記録の時点では rdetoolkit 側の未解決事項(#589)として記録し、回避策は入れませんでした。#589 は修正済みで、現在のコードでは `StructuredError` のコード 1 がそのまま残るので、v1 と一致するはずです。取り直すまでは、未確認の扱いです。

検証できなかった範囲: EELS / TEM / STEM の `.dm3`、画像形式(png など)、`.dm4`。どれもサンプルがありませんでした。

参考: v1 のプログラムを変更せずに v1 の入口で動かした結果は次のとおりです。

- smarttable_temdm3 は #586 のため失敗しました(#586 は記録の後に修正されています。取り直してはいません)。
- em_dm3 と em_tif は `file_last_modified_date_time` だけが異なりました。
- fail_baddm3 は ErrorCode 1 で一致しました。

## 他のテンプレートに応用するときのポイント

- 依存ライブラリのバージョンを固定しているテンプレートでは、v1 と v2 の両方の環境をそのバージョンにそろえてから比べます。
- 非公開のモジュール(`_` で始まるもの)を使っている箇所は、書き直しのときに公開 API に置き換えます。
- v1 が実行全体の invoice_org を書き換えていた場合は、当該タイルの `out.invoice / "invoice.json"` を読み、`save_invoice` でそのタイルの invoice だけを書きます。SmartTable の `paths.invoice_org` は行を反映する前の元の invoice なので(#525)、行の値は入っていません。タイルごとに内容が違う入力で v1 と結果が変わらないかを確かめます。
- ライブラリが自分でファイルを書くときは、`out.path_for(kind, filename)` のパスを渡します。図は保存した後に必ず閉じます。
- v1 の外側のデコレータが内側の `StructuredError` のコードを保っていた場合、現在の `@flow(error_code=)` も同じく保ちます。古いバージョンで取った失敗ケースの比較は、取り直して差が消えたかを確かめます。
- `st_ctime` のように実行ごとに変わる値は、v1 を 2 回動かして確かめます。そうすれば書き直しの差と区別できます。
