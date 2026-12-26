---
title: "RDE_SEM: 形式ごとの振り分けと Runner の raw コピー"
slug: migration/cases/sem
sidebar:
  label: RDE_SEM
---

走査電子顕微鏡(SEM)のテンプレートを v2 に書き直した事例です。v1 のファクトリによる形式の振り分けを、1 つの `@flow` の中の関数の辞書に置き換えます。v1 が Runner の raw コピーを加工していた挙動の扱いも示します。v1 のテンプレートは [nims-mdpf/RDE_SEM](https://github.com/nims-mdpf/RDE_SEM) にあります。

:::caution[元のリポジトリを先に確認してください]
このページは、[nims-mdpf/RDE_SEM](https://github.com/nims-mdpf/RDE_SEM) のコミット [`b954a45`](https://github.com/nims-mdpf/RDE_SEM/tree/b954a458e21607ce29b6fcdb4b950e912f5248a1)(2026-08-25)のテンプレートを書き直した例で、その時点の内容にとどめています。元のリポジトリが v2 に対応した後は、このページではなく元のリポジトリを使ってください。テンプレートを移すときは、いつも先に元のリポジトリで最新の状態を確認してください。
:::

:::warning[検証した範囲]
v1 の出力と比べたのは `tiff_exif`(ZEISS と Thermo Fisher の TIFF)だけです。入力には公開されていない別テンプレートのデータを使いました。`jeol_maiml`、`jeol_fe`、SmartTable は合成した入力で参考として確かめただけで、正式な比較ケースはありません。
:::

:::note[記録したバージョンとその後の修正]
比較は v1 が rdetoolkit 1.7.1、v2 が 2.0.0rc1 系のプレリリース版で行いました。記録の後に、`@flow(error_code=)` が本体の `StructuredError` を上書きしなくなり([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589))、`save_meta` の既定のインデントが 4 になりました([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。本文はこれに合わせて書き、比較の結果は記録したときのまま載せています。比較は取り直していません。
:::

## このテンプレートについて

- 対象は走査電子顕微鏡の画像です。`tasksupport/rdeconfig.yaml` の `sem.manufacturer` で次の 3 形式を切り替えます。
  - `tiff_exif`: ZEISS(TIFF タグ内の Fibics XML、または `AP_` / `SV_` / `DP_` 形式のテキスト)と Thermo Fisher Helios(INI 形式)の TIFF。tasksupport は `templates/zeiss`、`templates/thermo_fisher`。
  - `jeol_maiml`: JEOL の MaiML と画像の組。
  - `jeol_fe`: JEOL の txt と画像の組(zip にまとめてもよい)。
- モード: `tiff_exif` と `jeol_fe` は MultiDataTile(`extended_mode: "MultiDataTile"`)、`jeol_maiml` は invoice モードです。どの形式もマジック変数と SmartTable を使えます。
- v1 の構成: `main.py`(4 行)が `workflows.run(custom_dataset_function=datasets_process.dataset)` を呼びます。本体は `modules_sem/`(約 2300 行)で、factory・形式別リーダー・EXIF パーサ・メタデータ / 画像 / 構造化のハンドラから成ります。
- この事例で学べること:
  - 形式ごとの振り分けを、`@flow` の中で普通の Python の分岐として書く。
  - v1 デコレータの `error_code=50` を `@flow(error_code=...)` に移す。
  - 組込ノードで出せない出力形式(indent 4 の JSON、`main_image` への PNG 変換。[#599](https://github.com/nims-mdpf/rdetoolkit/issues/599))を自前ノードで書く。
  - v1 が Runner の raw コピーを加工していた挙動を、v2 でどう扱うか。

## v1 の処理の棚卸し

| 手順 | v1 のコード | 出力 | 条件・エラー |
|---|---|---|---|
| 設定の読み込み | `SemFactory.get_config` が `tasksupport/rdeconfig.yaml` を yaml で読む。`sem.manufacturer` を小文字化して振り分ける | — | キーが無い: `StructuredError("Invalid config: 'sem.manufacturer' is missing.")`。未対応の値: `Unsupported manufacturer`。factory は小文字化する前の値でもう一度判定するので、`TIFF_EXIF` は拒否される |
| TIFF の選択 | `raw/`、`nonshared_raw/` の順に glob した先頭のファイル | — | 無い: `.tif file not found.`。拡張子が違う: `Unsupported file format` |
| EXIF の解析 | Pillow の `tag_v2` を Fibics → Helios → 接頭辞付きテキストの順にパーサへ渡す | `structured/tif_info.json`(`indent=4, ensure_ascii=False`) | 画像として読めない: Pillow の例外(デコレータで 50) |
| メタデータ | `mapping.csv` の `path` 列で値を取る。metadata-def の `default` で欠けを補い、`Meta` で書く | `meta/metadata.json` | — |
| 代表画像 | Pillow で PNG に変換する | `main_image/<stem>.png` | — |
| 測定日 | `date`(ISO または `%m/%d/%Y`)を `YYYY-MM-DD` にする | `invoice/invoice.json` の `custom.measurement_measured_date` | invoice の値が null のときだけ書く |
| jeol_maiml | MaiML の `uri` と画像のファイル名が一致すれば PNG にする | main_image、metadata.json、測定日 | MaiML に dateTime が無いと失敗する(invoice に日付があっても) |
| jeol_fe | raw コピー内の zip を展開してメンバーに置き換える。txt と画像を 1 組取る | main_image(tif / jpg は PNG に変換、png はそのままコピー)、metadata.json、`dataName` = txt のステム、測定日 | 3 ファイル以上: `exactly one pair`。txt が無い、または名前が合わない: StructuredError |
| Runner | — | `nonshared_raw/`、`thumbnail/`、マジック変数、MultiDataTile の `divided/` | — |
| 全体 | `@catch_exception_with_message(error_message="ERROR: failed in data processing", error_code=50)` | `job.failed` | StructuredError は内側のコード(既定 1)を保ち、それ以外の例外は 50 になる |

## v2 での設計

フローの形:

```text
workflows.run(flow=pipeline, exit_on_failure=True)
└─ pipeline(paths, out, config, invoice)   @flow(error_code=50, error_message=...)   # タイルごとに 1 回
     sem_manufacturer(config.custom) で処理関数を選ぶ
     ├─ tiff_exif : select_tif → read_tif_exif → tif_metadata_values(read_mapping)
     │              → save_tif_info → build_meta / save_meta → save_main_png
     │              → tif_measured_date → set_measured_date → save_invoice
     ├─ jeol_maiml: select_maiml_inputs → read_maiml → maiml_metadata_values
     │              → (maiml_image_matches) save_main_png → save_meta → maiml_measured_date → save_invoice
     └─ jeol_fe   : expand_raw_copies → check_jeol_file_count → save_jeol_images
                    → check_txt_image_pair → jeol_txt_metadata_values → save_meta → jeol_fe_invoice → save_invoice
```

- パッケージは `sem_native/` に 3 ファイル置きます。
  - `parsers.py`: rdetoolkit に依存しない純粋関数(EXIF の 3 パーサ、mapping による値の抽出)。
  - `nodes.py`: `@node`。
  - `pipeline.py`: `@flow` と形式別の処理関数。
- 組込ノード: `build_meta`、`save_meta`、`read_json`、`save_invoice`、`save_main_image`。
- 自前ノードは 22 個です。主なもの:
  - `sem_manufacturer`: `config.custom["sem"]` を v1 のメッセージで検証する。
  - `with_metadef_defaults`: v1 と同じく metadata-def の `default` で欠けを補う。
  - `save_tif_info`: indent 4 の JSON を `out.write_bytes("struct", ...)` で書く。
  - `save_main_png`: Pillow で PNG にして `out.write_bytes("main_image", ...)` で書く。
  - `read_tif_exif`: TIFF タグを読み、パーサを順に試す。
  - `set_measured_date` / `jeol_fe_invoice`: invoice の写しを返す。保存は `save_invoice` で行う。
  - `expand_raw_copies`: Runner の raw コピー内の zip をメンバーに置き換える。
- ProcessingTemplate は使っていません。形式ごとに手順の並びが違い、共通の骨組みに当てはめる利点が無いためです。辞書による振り分けと形式別の関数で十分に読めます。
- エラーコード: v1 デコレータの `error_code=50` と `error_message` を、そのまま `@flow(error_code=50, error_message="ERROR: failed in data processing")` に移しました。

## 置き換え対応表

| v1 | v2 | 補足 |
|---|---|---|
| `rdetoolkit.workflows.run(custom_dataset_function=datasets_process.dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | 失敗時に終了コード 1 で終わる |
| `@catch_exception_with_message(error_code=50, ...)` | `@flow(error_code=50, error_message=...)` | 内側の StructuredError は自分のコードを保つ(「つまずきやすい点」を参照) |
| `SemFactory.get_config`(yaml を自分で読む) | `config: RdeConfig` の `config.custom["sem"]` | tasksupport の rdeconfig は Runner が読む |
| `resource_paths.raw` / `nonshared_raw` を glob して先頭を取る | `paths.rawfiles`(そのタイルの入力) | tiff_exif と jeol_maiml。jeol_fe は v1 と同じく raw コピーを使う |
| `read_from_json_file(resource_paths.invoice / "invoice.json")` | `invoice: InvoiceData` の `invoice.raw` | 書き換えは写しに対して行い、`save_invoice(..., out)` で保存する |
| `Meta(metadata-def)` + `MetaParser.save_meta` | `with_metadef_defaults` → `build_meta(values, metadef_path)` → `save_meta(meta, out)` | default の補完は v1 テンプレート独自の処理なので自前ノードにした |
| `json.dump(..., indent=4)` で `resource_paths.struct` に書く | 自前ノード `save_tif_info`(`out.write_bytes("struct", ...)`) | 記録したバージョンの `save_json` には indent の指定が無かった([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599))。現在は `indent=` / `ensure_ascii=` がある |
| `img.save(main_image/<stem>.png)` | 自前ノード `save_main_png` | 記録したバージョンの `to_png` は other_image にしか書けなかった([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599))。現在は `kind="main_image"` を指定できる |

抜粋の import(rdetoolkit の名前だけを示します。`PROCESSORS`、`sem_manufacturer`、`select_tif` などは書き直しの `sem_native/` の名前です):

```python
import json
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from rdetoolkit import flow, node
from rdetoolkit.nodes import build_meta, read_json, save_invoice, save_meta
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext, RdeConfig
```

エントリと振り分け(before / after):

```python
# v1 modules_sem/datasets_process.py
@catch_exception_with_message(
    error_message="ERROR: failed in data processing", error_code=50,
)
def dataset(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath) -> None:
    config = SemFactory.get_config(srcpaths.tasksupport)
    ...
    handler = dispatch_table[manufacturer]
    return handler(srcpaths, resource_paths, config)
```

```python
# v2 sem_native/pipeline.py
@flow(id="sem_native.pipeline", error_code=ERROR_CODE, error_message=ERROR_MESSAGE)
def pipeline(paths: InputPaths, out: OutputContext, config: RdeConfig, invoice: InvoiceData) -> None:
    """Dispatch the tile to the processing of the configured SEM format."""
    PROCESSORS[sem_manufacturer(config.custom)](paths, out, invoice)
```

TIFF の処理(before / after):

```python
# v1 modules_sem/datasets_process.py
def tiff_exif(srcpaths, resource_paths, config) -> None:
    module = SemFactory.get_objects(srcpaths.tasksupport, config)
    invoice_obj, exif_obj, meta, tif_file = module.file_reader.read(srcpaths, resource_paths)
    module.structured_processer.to_json(exif_obj, resource_paths.struct.joinpath("tif_info.json"))
    module.meta_parser.save_meta(
        resource_paths.meta.joinpath("metadata.json"),
        Meta(srcpaths.tasksupport.joinpath("metadata-def.json")),
        const_meta_info=meta,
        repeated_meta_info={},
    )
    module.graph_plotter.save_image(tif_file, resource_paths.main_image.joinpath(f"{Path(tif_file).stem}.png"))
    module.file_reader.overwrite_invoice_if_needed(invoice_obj, meta, resource_paths)
```

```python
# v2 sem_native/pipeline.py
def process_tiff_exif(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    tif_file = select_tif(paths.rawfiles)
    exif = read_tif_exif(tif_file)
    values = tif_metadata_values(read_mapping(paths.tasksupport / MAPPING), exif)
    save_tif_info(exif, out)
    _save_metadata(values, paths.tasksupport, out)
    save_main_png(tif_file, out, f"{tif_file.stem}.png")
    date_str = tif_measured_date(values)
    if date_str is not None and invoice.raw["custom"][MEASURED_DATE_KEY] is None:
        save_invoice(set_measured_date(invoice.raw, date_str), out)

def _save_metadata(values: dict, tasksupport: Path, out: OutputContext) -> None:
    metadef_path = tasksupport / METADEF
    save_meta(build_meta(with_metadef_defaults(values, read_json(metadef_path)), metadef_path), out)
```

組込ノードに無い出力形式は `out` の低水準ヘルパーで書きます。

```python
# v2 sem_native/nodes.py
@node(id="sem_native.save_tif_info")
def save_tif_info(exif: Mapping[str, Any], out: OutputContext, filename: str = "tif_info.json") -> Path:
    text = json.dumps(exif, indent=4, ensure_ascii=False)
    return out.write_bytes("struct", filename, text.encode("utf-8"))
```

## 書き直しの手順

1. 棚卸し: v1 のコードを読み、棚卸しの表を作りました。次に、v1 の入口(`main.py`)のまま v2 で実行し、4 ケースとも v1(rdetoolkit 1.7.1)の出力と一致することを確かめました。これを書き直しの出発点にしました。
2. パッケージ作成: `container/sem_native/` を作り、v1 の `modules_sem/` は import しません。解析ロジック(EXIF の 3 パーサ、mapping の抽出)は `parsers.py` に移しました。v1 の例外の出方(どこで何の例外になるか)も含めて移植しました。
3. ノード化: v1 の 1 手順を 1 つの `@node` にしました。ファイルはすべて `out`(組込ノード、または `out.write_bytes`)経由で書きます。invoice は写しを返すノードと `save_invoice` に分けました。
4. main.py: `workflows.run(flow=pipeline, exit_on_failure=True)` だけにしました(8 行)。
5. テスト: ノード単体テストは `rdetoolkit.testing.make_output_context` で作った出力先に対して行います。end-to-end テストは一時ディレクトリに data ルートを作り、`workflows.run(flow=pipeline)` で Runner を通します。tiff_exif の MultiDataTile、jeol_fe の zip 2 組、壊れた TIFF の ErrorCode 50 の 3 本で、計 27 件が通ります。`rdetoolkit nodes lint --module sem_native.nodes --module sem_native.pipeline` で違反 0 件を確認しました。
6. 比較: 4 ケースを v1 の出力と比べました(「検証」を参照)。
7. 差分の解消:
   - `tif_info.json` の indent と `ensure_ascii` を自前ノードで合わせました。
   - metadata-def の default を補う処理を移しました。
   - 測定日の 2 形式を移しました。
   - v1 の設定値の判定(小文字化の前後で 2 回判定する)を再現しました。

## つまずきやすい点

- `save_json` の indent: 記録したバージョンの `save_json` には `indent=` / `ensure_ascii=` の指定がありませんでした([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599))。v1 とバイト単位で一致させる JSON は、`json.dumps` と `out.write_bytes(kind, name, bytes)` で書きました。記録の後に `indent=` / `ensure_ascii=` が追加されましたが、置き換えての比較は取り直していません。
- TIFF から `main_image` への PNG: 記録したバージョンの `to_png` は `other_image` にしか書けませんでした(#599)。Pillow で変換して `out.write_bytes("main_image", ...)` で書きました。記録の後に、`to_png(path, out, name, kind="main_image")` で代表画像に書けるようになりました。PNG ファイルをそのまま置くだけなら `save_main_image` を使えます(jeol_fe の png)。
- metadata.json のインデント: 記録したバージョンの `save_meta` は 2 スペースで書き、v1 の `Meta.writefile` は 4 スペースで書くので、JSON として比較しました。現在の `save_meta` は既定で 4 スペースで書き、v1 の `Meta.writefile` とバイト単位でそろう仕様です([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。値は `build_meta` が v1 と同じく空文字を除外するので一致します。
- v1 独自の default 補完: v1 テンプレートの `MetaParser.save_meta` は metadata-def の `default` を値として補っていました。これは rdetoolkit の機能ではありません。見落とすと値が欠けるので、自前ノードに移します。
- `@flow(error_code=)` と `StructuredError`: v1 デコレータは、テンプレートが投げた `StructuredError` のコード(既定 1)とメッセージをそのまま保っていました。現在の `@flow(error_code=50, error_message=...)` も同じで、`StructuredError` は自分のコードとメッセージを保ち、それ以外の例外だけが 50 と固定メッセージになります。
  - 記録の時点では、`StructuredError` も 50 と固定メッセージに置き換わっていました([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)、その後修正)。そのため、jeol_fe の検証エラー(txt に対応する画像が無い、など)は v1 が ErrorCode 1、v2 が 50 でした。
  - 現在のコードでは、このエラーも v1 と同じ 1 になるはずです。比較ケースが無いので確かめていません。
- job.failed のメッセージ: v1 は `Error: ` を前に付けていましたが、`@flow(error_message=)` では付きません。
- テンプレート独自の設定セクション: `sem:` は `config.custom["sem"]` で読めます。記録したバージョンでは実行のたびに `UserWarning`(`Legacy configuration key 'sem' is preserved under custom.`)が出ていましたが、現在は警告を出しません([#624](https://github.com/nims-mdpf/rdetoolkit/issues/624))。どちらのバージョンでも動作には影響しません。
- 入力の取り方: v1 は入力を `inputdata/` からではなく Runner がコピーした `raw/` / `nonshared_raw/` から glob で取っていました。
  - tiff_exif と jeol_maiml は `paths.rawfiles`(そのタイルの入力)に変えました。検証したケースでは結果は同じです。
  - jeol_fe だけは、v1 が raw コピー内の zip をメンバーに置き換えて登録データの形を変えていました。この挙動を保つため、raw コピーを直接扱います。
- raw コピーの加工: 記録したバージョンには、Runner が作った raw コピーを置き換える API がありませんでした。自前ノードで `out.nonshared_raw` / `out.raw` に展開し、zip を削除しました。
  - 記録の後に、組込ノード `replace_raw_copy(out, config, filename, members)` が追加されました([#623](https://github.com/nims-mdpf/rdetoolkit/issues/623))。メンバーをファイル名で(サブディレクトリを保たずに)コピーしてから元のコピーを消します。置き換えての比較は取り直していません。
  - `unzip_inputs` は使いませんでした。`unzip_inputs` は Shift-JIS のファイル名を常に修復しますが([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599))、v1 は修復しない `zipfile.extractall` を使っていたためです。
- 元テンプレートの挙動の再現(どれも v1 と同じ結果になるように再現しました):
  - jeol_fe は SmartTable 以外で `basic.dataName` を txt のステムで上書きします。
  - jeol_maiml は、invoice に日付があっても MaiML の日時を先に解析します。
  - `TIFF_EXIF` のような大文字の指定は通りません。
- Runner がテンプレートの設定に従うこと: tasksupport の rdeconfig に書いた MultiDataTile、`nonshared_raw`、サムネイルの設定に、Runner が従うことを確認しました([#565](https://github.com/nims-mdpf/rdetoolkit/issues/565) で修正済み)。

## 検証

比較の基準は v1(rdetoolkit 1.7.1)で同じ入力を処理した出力です。比べた項目は次のとおりです。

- ファイル集合と `divided/` の構成
- `invoice.json`
- `metadata.json`(unit、variable を含む)
- `structured/tif_info.json`
- 画像のファイル名
- `job.failed` の ErrorCode

使った入力:

- RDE_SEM のリポジトリは測定データを公開していません(tryout の説明に「入力する測定データ(RAWデータ)は提供していません」とあります)。テンプレートのテストが期待する `inputdata/` もコミットされていません。
- TIFF には公開されていない別テンプレートのデータを使いました。ファイル名はテンプレートのテストが期待する名前(`CrossBeam550_自動_1.tif`、`CrossBeam550_手動_1.tif`、`CrossBeam1540EsB_1.tif`、`Helios 5_1.tif`、`HeliosG4.tif`)にしました。
- invoice は `tryout/invoice_sample.json`、tasksupport は `templates/<形式>/tasksupport` を使いました。

| ケース | 入力 | 結果 |
|---|---|---|
| zeiss_mdt | ZEISS、MultiDataTile 2 タイル(Fibics XML の TIFF + AP_ / SV_ テキストの TIFF) | 一致 |
| zeiss_manual | ZEISS、1 タイル(AP_ / SV_ / DP_ テキストの TIFF) | 一致 |
| thermo_mdt | Thermo Fisher、MultiDataTile 2 タイル(Helios INI) | 一致。日付 `%m/%d/%Y` から測定日を書く経路を含む |
| fail_garbage_tif | 中身がテキストの `CrossBeam1540EsB_1.tif` | 一致(ErrorCode 50。Pillow の例外がフローで 50 になる) |

- 一致の内訳:
  - `tif_info.json` と `invoice.json` はバイト単位で一致しました。
  - `metadata.json` は JSON として一致しました(記録したバージョンではインデントだけが違いました)。
  - 画像名とファイル集合も一致しました。
  - v1 の入口のまま v2 で実行した場合も、4 ケースとも一致しました。
- 許容した差分: ありません。
- 検証できなかった範囲:
  - `jeol_maiml` と `jeol_fe`: MaiML と JEOL txt のサンプルがどこにもありません。合成した入力で v1 と出力が同じになることを参考として確かめましたが、正式な比較ケースではありません。
  - SmartTable: `smarttable_SEM.xlsx` がコミットされていません。
  - jeol_fe の検証エラーの ErrorCode: 記録の時点では v1 が 1、v2 が 50 でした(#589)。修正後の挙動は「つまずきやすい点」に書いたとおりで、比較ケースには含まれません。

## 他のテンプレートに応用するときのポイント

- 形式やメーカーによる振り分けは、`@flow` の中の辞書と普通の関数呼び出しで書けます。v1 の factory クラスは不要になります。
- v1 テンプレートが自前で行っていた後処理(metadata-def の default 補完、indent 4 の JSON など)は rdetoolkit の機能ではありません。棚卸しの表に書き出して、自前ノードとして残します。
- 組込ノードに出力先やオプションが無いときは、`out.write_bytes(kind, filename, bytes)` で書きます。出力はすべて `out` 経由にそろえます。
- v1 で `error_code` 付きのデコレータを使っていて、内側で `StructuredError` を投げるテンプレートは、失敗ケースの ErrorCode を必ず比較します。現在の `@flow(error_code=)` は v1 と同じく内側のコードを保ちますが、記録したバージョンでは上書きしていたので、古いバージョンで取った比較結果は取り直します。
- v1 が Runner の raw コピーを読んだり加工したりしていないか確認します。入力は `paths.rawfiles` から取るのが基本です。登録データの形を変えていた場合だけ、その挙動を明示的に再現します。
