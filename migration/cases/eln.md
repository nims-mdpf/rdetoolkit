---
title: "RDE_ELN: モード判定の前の前処理と、入力の消費"
slug: migration/cases/eln
sidebar:
  label: RDE_ELN
---

電子実験ノート(ELN)の Excel ブックを行ごとのタイルに分けて登録するテンプレートを、v2 に書き直した事例です。Runner がモードを判定する前に入力を作り替える処理の置き場所と、入力を「移動」して消す v1 の挙動の移し方を示します。v1 のテンプレートは [nims-mdpf/RDE_ELN](https://github.com/nims-mdpf/RDE_ELN) にあります。

:::caution[元のリポジトリを先に確認してください]
このページは、[nims-mdpf/RDE_ELN](https://github.com/nims-mdpf/RDE_ELN) のコミット [`78e1c38`](https://github.com/nims-mdpf/RDE_ELN/tree/78e1c3891e4f60d88998ee3a9ee2c2aa6d58079f)(2026-08-25)のテンプレートを書き直した例で、その時点の内容にとどめています。元のリポジトリが v2 に対応した後は、このページではなく元のリポジトリを使ってください。テンプレートを移すときは、いつも先に元のリポジトリで最新の状態を確認してください。
:::

:::note[記録したバージョンとその後の修正]
比較は v1 が rdetoolkit 1.7.1、v2 が 2.0.0rc1 系のプレリリース版で行いました。記録の後に `save_meta` の既定のインデントが 2 から 4 に変わりました([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。この事例はインデントの違いが比較の結果に出るので、該当する箇所に現在の挙動を書いています。比較は取り直していません。
:::

## このテンプレートについて

- 対象データ: 電子実験ノートとして書いた Excel ブック(`.xlsx`)です。装置のデータではなく 1 行が 1 件の実験記録になる表です。ブックは 2 枚のシートを持ちます。
  - 設定シート `RDEconfig`: データシート名、読む列数、読み飛ばす行数、invoice への写し先、繰り返し項目を書きます。
  - データシート: 実験記録の本体です。
- 対応モード: MultiDataTile。`rdeconfig.yaml` で `extended_mode: 'MultiDataTile'` を指定し、`save_nonshared_raw`、`magic_variable`、`save_thumbnail_image` を有効にしています。
- v1 の構成:
  - `main.py` は `run()` の前に `eln.divide_excel.ExcelDivider` でブックを行ごとの JSON に分けます。そのあと `workflows.run(custom_dataset_function=datasets_process.dataset)` を呼びます。
  - タイルごとの処理は `modules/datasets_process.py` と `eln/`(`inputfile_handler.py`、`meta_handler.py`、`interfaces.py`)にあります。
  - 規模は合計で約 590 行です。
- この事例で学べること:
  - Runner がモードを判定する前に入力を作り替える処理を、v2 ではどこに置くか。記録したバージョンには前処理のフックがありませんでした。
  - 入力ファイルを「移動」して消す v1 の挙動を、v2 でどう再現するか。
  - `build_meta` を使わずに metadata.json をそのまま書くのは、どういう場合か。

## v1 の処理の棚卸し

| 手順 | v1 のコード | 出力 | 条件・エラー |
|---|---|---|---|
| ブックを探す | `ExcelDivider.get_files`: `inputdata` 以下の `**/*.xlsx` から先頭の 1 件を取る(並べ替えはしない) | なし | 見つからなければ `StructuredError`(ErrorCode 1)。`run()` の前なので job.failed は書かれない |
| invoice の対応表を作る | `RDEconfig` シートのうち `category == "invoice"` の行を `to_csv(index=False)` で書く | `tasksupport/invoicemeta.csv` | 例外はすべて `StructuredError("failed to analyze. ...")` に包む |
| データシートを読む | `RDEconfig` の `sheet_name` / `usecols` / `skiprows` を使って `pd.read_excel(..., usecols=range(usecols))` | DataFrame | 同上 |
| 日付を整える | `convert_dates`: 11 種類の書式を試し、日付に変わった列を `YYYY-MM-DD` の文字列にする | DataFrame | 変換できない値はそのまま残す |
| 行を JSON にする | `repeated-meta` の列(`item`、`item.1` …)を組にして `variable` にし、それ以外を `constant` にする。空のセルは `""` | `inputdata/rde_temp_<Excel行番号>_meta.json`(`indent=2`) | 途中の行で失敗しても、それより前に書いたファイルは残る |
| タイルの判定 | `datasets_process.eln_module`: `rawfiles[0]` の名前が `_meta.json` で終わるかを見る | なし | タイルの処理全体を `try/except Exception` で包み、`StructuredError`(ErrorCode 1)にする |
| 行タイルの metadata | `MetaParser.save_empty_meta`: 行の JSON を `meta/metadata.json` へ `shutil.move` で移し、`nonshared_raw/` のコピーを `os.remove` で消す | `meta/metadata.json`(行の JSON そのまま) | metadata-def.json の定義は使わない(単位は付かない) |
| 行タイルの invoice | `FileReader.overwrite_invoice`: 対応表に従って `invoice[section][field] = constant[列]["value"]` を設定し、`custom.eln_filename` にブック名を入れる | `invoice/invoice.json`(`indent=4`) | 対応表が繰り返し項目や存在しない列を指すと KeyError(ErrorCode 1) |
| ブックのタイル | `empty_metadata.json` をコピーし、`basic.dataName = "${filename}"` にする | `meta/metadata.json`(空)、`invoice/invoice.json` | `${filename}` は magic variable で置き換わる |
| 前提の確認 | `FileReader.check`: `tasksupport/metadata-def.json` があるかを見る | なし | 無ければ `StructuredError` |

サンプルのブック(データ 2 行)からは 3 タイルができます。ブック自身がルートのタイルになり、2 行が `divided/0001` と `divided/0002` になります。

## v2 での設計

フローの形:

```text
main.py
  prepare_inputs(Path("data"))          … run() の前。ブック → invoicemeta.csv + rde_temp_<n>_meta.json
  workflows.run(flow=pipeline, exit_on_failure=True)
    └ pipeline(paths, out)               … タイルごとに 1 回呼ばれる
        require_metadata_def → read_csv_with_header → invoice_mappings → read_json(invoice_org)
        ├ 行タイル:      read_json(row) → row_metadata → save_meta
        │                → consume_row_input → workbook_name → row_invoice → save_invoice
        └ ブックのタイル: save_meta(Metadata()) → workbook_invoice → save_invoice
```

組込ノード:

- `read_csv_with_header`: invoicemeta.csv を読みます。
- `read_json`: invoice_org と行の JSON を読みます。
- `save_meta`: metadata.json を書きます。
- `save_invoice`: invoice.json を書きます。インデントは 4 スペースで、非 ASCII の文字はそのまま書きます。

自前ノード:

- `require_metadata_def`: metadata-def.json があるかを確かめます。
- `invoice_mappings`: CSV の行を `InvoiceMapping(section, field, column)` に変えます。
- `is_row_tile`: 入力の名前が `_meta.json` で終わるかを判定します。
- `row_metadata`: 行の JSON を `Metadata(custom, variable)` に変えます。
- `consume_row_input`: 入力と、Runner が作った nonshared_raw のコピーを消します。
- `workbook_name`: ブックの名前を返します。
- `row_invoice`: 行タイルの invoice を組み立てます。
- `workbook_invoice`: `dataName = "${filename}"` を設定します。

前処理(`prepare.py`)は `@node` にせず、普通の関数として持ちます。Runner の外で、`run()` より前に呼ぶためです。

ProcessingTemplate は使いませんでした。理由は 2 つあります。

- 処理の中心がフローの外にある前処理であること。
- タイルの中は 2 本の分岐を持つ短い手続きなので、決まった枠に当てはめる利点が小さいこと。

エラーコードの扱い:

- v1 はデコレータを使わず、タイルの処理を `try/except Exception` で `StructuredError`(既定の ErrorCode 1)に包んでいました。v2 では `@flow(id=..., error_code=1)` に置き換えました。
- `error_message` は指定しません。指定しなければ、原因の文がそのまま job.failed に入ります。
- 前処理の失敗は `run()` より前に起きます。そのため v1 と同じく `StructuredError(msg, 1)` を送出し、終了コード 1 で止めます。job.failed は書きません。

## 置き換え対応表

| v1 | v2 | 補足 |
|---|---|---|
| `main.py` の冒頭の `ExcelDivider(...).divide()` | `main.py` で `prepare_inputs(Path("data"))` を呼んでから `workflows.run(...)` | 記録の時点では、モード判定の前に動く前処理フックが無かった([#573](https://github.com/nims-mdpf/rdetoolkit/issues/573))。現在は [`@flow(prepare=...)`](/rdetoolkit/concepts/node-and-flow#入力の前処理を宣言する) で宣言できる |
| `pd.read_excel(first_file, sheet_name=..., usecols=range(usecols), skiprows=...)` | `rdetoolkit.nodes.read_excel(workbook, sheet_name=..., usecols=list(range(usecols)), skiprows=...)` | `usecols` は `str` / `list[int]` / `list[str]` で渡す |
| `workflows.run(custom_dataset_function=dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | 終了コードは成功 0 / 失敗 1 / 一部失敗 2 |
| `srcpaths.tasksupport`、`resource_paths.rawfiles[0]` | `paths.tasksupport`、`paths.rawfiles[0]`(`InputPaths`) | |
| `resource_paths.invoice_org` を `json.load` で読む | `read_json(paths.invoice_org)` | MultiDataTile では `data/temp/invoice_org.json` になる |
| `pd.read_csv(srcpaths.tasksupport / "invoicemeta.csv")` | `read_csv_with_header(paths.tasksupport / INVOICE_MAP_NAME)` | |
| 行の JSON を `shutil.move` で `meta/metadata.json` へ移す | `save_meta(row_metadata(row), out)` と `consume_row_input(rawfile, out)` | 移動を「書き出し」と「削除」に分けた |
| `shutil.copy(empty_metadata.json, meta/metadata.json)` | `save_meta(Metadata(), out)` | 内容は同じ。インデントは「つまずきやすい点」を参照 |
| `json.dump(invoice_obj, f, indent=4, ensure_ascii=False)` | `save_invoice(content, out)` | 書式は同じ |
| `try/except Exception` → `StructuredError(msg)` | `@flow(error_code=1)` | |

抜粋の import(`nodes` は書き直しで作った自前ノードのモジュールです):

```python
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from rdetoolkit import flow, node, workflows
from rdetoolkit.nodes import read_csv_with_header, read_json, save_invoice, save_meta
from rdetoolkit.types import InputPaths, Metadata, OutputContext

from elnrow_v2 import nodes
```

前処理の位置(v1 → v2):

```python
# v1 main.py
divider = ExcelDivider(file_path=Path("data/inputdata"), output_dir=Path("data"))

divider.divide()
rdetoolkit.workflows.run(custom_dataset_function=datasets_process.dataset)
```

```python
# v2 main.py
if __name__ == "__main__":
    # Must run before the Runner resolves the tiles: the recorded v2 had no pre-discovery hook (#573).
    prepare_inputs(Path("data"))
    workflows.run(flow=pipeline, exit_on_failure=True)
```

行タイルの metadata(v1 → v2):

```python
# v1 eln/meta_handler.py
if str(rawfile).endswith("_meta.json"):
    shutil.move(
        str(resource_paths.rawfiles[0]), str(resource_paths.meta) + "/metadata.json",
    )
    os.remove(resource_paths.nonshared_raw / rawfile.name)
else:
    shutil.copy(empty_meta_path, str(resource_paths.meta) + "/metadata.json")
```

```python
# v2 elnrow_v2/nodes.py
@node(id="elnrow_v2.row_metadata")
def row_metadata(row: Mapping[str, Any]) -> Metadata:
    """metadata.json of a row tile = the split row as is (v1 moved the file; no metadata-def, no units)."""
    return Metadata(
        custom={key: cell["value"] for key, cell in row["constant"].items()},
        variable=[dict(cells) for cells in row["variable"]],
    )


@node(id="elnrow_v2.consume_row_input")
def consume_row_input(rawfile: Path, out: OutputContext) -> None:
    ...
    Path(rawfile).unlink()
    out.path_for("nonshared_raw", Path(rawfile).name).unlink()
```

タイルの処理(v2):

```python
@flow(id="elnrow_v2.pipeline", error_code=1)
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    nodes.require_metadata_def(paths.tasksupport)
    mappings = nodes.invoice_mappings(read_csv_with_header(paths.tasksupport / INVOICE_MAP_NAME))
    rawfile = paths.rawfiles[0]
    invoice_org = read_json(paths.invoice_org)
    if nodes.is_row_tile(rawfile):
        row = read_json(rawfile)
        save_meta(nodes.row_metadata(row), out)
        nodes.consume_row_input(rawfile, out)
        save_invoice(nodes.row_invoice(invoice_org, mappings, row, nodes.workbook_name(paths.inputdata)), out)
    else:
        save_meta(Metadata(), out)  # v1 copied empty_metadata.json ({"constant": {}, "variable": []})
        save_invoice(nodes.workbook_invoice(invoice_org), out)
```

v1 は読み込んだ invoice の辞書を直接書き換えていました。v2 では `copy.deepcopy` で複製してから書き換える純粋なノード(`row_invoice`、`workbook_invoice`)にしました。こうするとノードを単体で試験でき、元の invoice_org も書き換わりません。

## 書き直しの手順

1. 棚卸し: 棚卸しの表を作り、成果物を決める要素を洗い出しました。
   - 前処理が `inputdata/` にファイルを書き足す。
   - タイルの数は「ブック 1 + データ行の数」になる。
   - 行タイルでは入力が消費される。
   - v1 で一度実行し、`inputdata/` にブックしか残らず、`divided/*/nonshared_raw/` が空になることを確かめた。
2. パッケージ作成: v1 の `eln/` には手を付けず、新しいパッケージを作りました。
   - `prepare.py`: 前処理。
   - `nodes.py`: 自前ノード。
   - `pipeline.py`: フロー。
3. 前処理の移植: `ExcelDivider` のクラスをやめ、普通の関数(`find_workbook`、`convert_dates`、`row_documents`、`prepare_inputs`)にしました。Excel の読み込みだけを組込の `read_excel` に替えました。次の点は v1 と同じにしました。
   - 日付の書式の一覧。
   - 空のセルを `""` にする扱い。
   - `indent=2`。
   - 行番号の数え方(`skiprows + 2` から始める)。
4. ノード化: タイルの処理を判定・変換・保存のノードに分けました。invoice の対応表はデータクラス `InvoiceMapping` で表しました。
5. main.py: `prepare_inputs` を呼んでから `workflows.run(flow=pipeline, exit_on_failure=True)` を呼びます。
6. テスト: `rdetoolkit.testing.make_output_context` を使った単体の試験と、前処理から実際の MultiDataTile の Runner までを通す試験を作りました(計 13 件)。通しの試験では次を確かめました。
   - `inputdata/` にはブックだけが残る。
   - `divided/` は `0001` と `0002` の 2 つになる。
   - nonshared_raw は空になる。
   - ルートの invoice の `dataName` がブックの名前に置き換わる。
7. 比較: v1(1.7.1)の実行結果と比べました。対象はファイル集合、invoice、metadata、invoicemeta.csv、終了コード、job.failed です。
8. 差分の解消: 最初の比較では、行の JSON が `inputdata/` と `nonshared_raw/` に残り、ファイル集合が食い違いました。`consume_row_input` を加えて解消しました。

## つまずきやすい点

- モード判定の前に入力を作り替える処理:
  - 記録したバージョンの Runner には、モード判定の前に動くフックがありませんでした([#573](https://github.com/nims-mdpf/rdetoolkit/issues/573))。前処理を `@flow` の中に書くと、行の JSON がタイルとして数えられません。
  - そこで `main.py` で `run()` より前に呼びました。
  - この場合、前処理の失敗は Runner の外で起きるので job.failed は書かれず、終了コード 1 だけが残ります。これは v1 と同じ挙動です。
  - 記録の後に、flow デコレータの `prepare=` が追加されました(#573)。Runner が設定を読んだ後、モードを決める前に 1 回だけ呼ぶので、`rdetoolkit run` から実行しても準備後の入力でモードが決まります。prepare の失敗は job.failed に書かれる点が、上の書き方と異なります。`prepare=` に移しての比較は取り直していません。使い方は [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) を参照してください。
- 入力の「移動」:
  - v1 は行の JSON を `meta/` へ移し、Runner が作った `nonshared_raw/` のコピーも消していました。この挙動は成果物のファイル集合に表れます。
  - 記録したバージョンの `OutputContext` は書き出し用で、入力や Runner のコピーを消す公開 API はありませんでした。
  - `out.path_for("nonshared_raw", name)` で場所を得て、`Path.unlink()` で消しました。
  - 記録の後に、Runner のコピーを消す組込ノード `remove_raw_copy(out, config, filename)` が追加されました([#623](https://github.com/nims-mdpf/rdetoolkit/issues/623))。`save_raw` / `save_nonshared_raw` で有効な種類だけを消し、呼び出しはコールログに残ります。置き換えての比較は取り直していません。入力の `inputdata/` 側のファイルを消す API はありません。
- `build_meta` を使わない場面:
  - v1 は行の JSON をそのまま metadata.json にしていました。metadata-def.json による型の変換、並べ替え、単位の付与は行いません。
  - `build_meta` を使うと、定義に無い列が落ち、単位が付くので、結果が変わります。
  - 元の挙動を保つため、`Metadata(custom=..., variable=...)` を直接作って `save_meta` に渡しました。
- `read_excel` の `usecols`: v1 は `range(n)` を渡していました。組込の `read_excel` では `list(range(n))` にします。
- インデント:
  - ブックのタイルで v1 がコピーしていた `empty_metadata.json` は 4 スペース、行タイルで v1 が移していた行の JSON は 2 スペースです。
  - 記録したバージョンの `save_meta` は 2 スペース固定でした。そのため、行タイルはバイト単位で一致し、ルートの metadata.json は JSON としてだけ一致しました。
  - 現在の `save_meta` は既定で 4 スペースで書き、`indent=` を受け取ります([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590))。コードから見ると、上のフローのままではルートが一致し、行タイルがインデントだけ違うことになります。両方をバイト単位でそろえるには、行タイルを `save_meta(..., indent=2)` で書きます。この組み合わせでの比較は取り直していません。
- `@flow(error_code=...)` と、内側の `StructuredError`: 本体で送出した `StructuredError` は、`@flow(error_code=)` があっても自分のコードとメッセージを保ちます(記録の後に [#589](https://github.com/nims-mdpf/rdetoolkit/issues/589) で修正)。`error_code` が当てはまるのは、それ以外の例外です。このテンプレートは内側のコードがすべて 1 なので、どちらのバージョンでも結果は同じです。
- 元テンプレートの挙動を再現した点:
  - ブックは `glob` の順で先頭の 1 件を取り、並べ替えはしません。他の `.xlsx` はそれぞれ空の metadata を持つ独立したタイルになります。
  - 対応表が繰り返し項目や存在しない列を指すと KeyError になります(ErrorCode 1)。
  - `custom.eln_filename` にはタイルごとに入力ディレクトリを探し直して得たブックの名前を入れます。

## 検証

比較の環境: v1 は rdetoolkit 1.7.1、v2 は 2.0.0rc1 系のプレリリース版です。どちらも同じ Python 環境で、pandas 3.1.1 / openpyxl 3.1.5 を使いました。テンプレートは pandas 2.2.3 / numpy 1.26.4 を指定していますが、比較は両方の入口とも同じバージョンで行いました。

比較の基準:

- 出力のファイル集合(`inputdata/`、`nonshared_raw/`、`divided/` の配置を含む)
- invoice.json(ルートと各タイル)
- metadata.json の constant / variable
- `tasksupport/invoicemeta.csv`
- 終了コード
- job.failed の有無と ErrorCode

入力はすべてテンプレートのサンプルを使いました。正常系のサンプルは 1 組しか無いので、2 件目の正常系は試していません。

| ケース | 入力 | 結果 |
|---|---|---|
| 正常系(サンプル) | `ELNtest_variable_sample.xlsx`(データ 2 行、繰り返し項目 `item` / `val1` / `val2`)+ `invoice.json` + 付属の tasksupport | 一致。3 タイル(ルート + `divided/0001`、`0002`)。ファイル集合は同じ(`inputdata/` はブックだけ、`nonshared_raw/` は空)。各タイルの metadata.json と invoice.json、invoicemeta.csv、ルートの invoice.json はバイト単位で一致。ルートの metadata.json は JSON として一致 |
| 失敗系(壊れたブック) | `.xlsx` という名前のテキストファイル | 一致。前処理で `StructuredError`、終了コード 1、job.failed なし(v1 も同じ) |

許容した差分: ルートの metadata.json のインデント(v1 は 4、記録したバージョンの v2 は 2)。内容は `{"constant": {}, "variable": []}` で同じです。現在のバージョンで何が変わるかは「つまずきやすい点」のインデントの項を参照してください。

確かめていない範囲:

- タイルの処理の中で起きる失敗(対応表の KeyError など)は、実際の入力では試していません。v2 では `@flow(error_code=1)` により、ErrorCode 1 の job.failed が書かれる想定ですが、比較したケースはありません。
- ブックが複数ある入力は試していません。

## 他のテンプレートに応用するときのポイント

- 前処理は `run()` の前に置きます。Runner がモードを判定する前に入力を作る処理(分割・展開・生成)は、`main.py` で `run()` より前に呼びます。その処理で起きた失敗には job.failed が付きません。v1 も同じ挙動だったかを、先に確かめます。
- 入力ディレクトリの変化も比べます。v1 が入力を移動・削除していると、成果物のファイル集合が変わります。比較では出力だけでなく `inputdata/` と `nonshared_raw/` の中身も見ます。
- `build_meta` を使うかは v1 の書き方で決めます。v1 が metadata-def.json を通さずに metadata.json を書いていたなら、`build_meta` は使わず、`Metadata(...)` を直接作ります。そうすると単位・型・並び順が v1 のまま保たれます。
- 普通の関数と `@node` を分けます。前処理のように Runner の外で動く処理は普通の関数にし、タイルの中の処理は値を受け取って値を返す `@node` にします。どちらも単体で試験しやすくなります。
- 組込ノードの引数を v1 と突き合わせます。
  - `pandas` の呼び出しを組込ノードに替えるときは、引数の型を確かめます。たとえば `usecols` には `range` ではなくリストを渡します。
  - v1 が書いていた JSON のインデントは、ファイルごとに違うことがあります。`save_meta` の `indent=` をファイルに合わせて指定します。
- 内側のエラーコードを確かめます。`StructuredError` は `@flow(error_code=)` があっても自分のコードを保つので、v1 で同じ扱いだったかを失敗ケースで比べます。
