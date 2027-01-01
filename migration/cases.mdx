---
title: 公開テンプレートの書き直し
slug: migration/cases
sidebar:
  label: 事例の一覧
---

公開されている v1 の構造化処理テンプレート 8 本を、v2 の `@flow` / `@node` で書き直した記録です。[実装レシピ](/rdetoolkit/migration/recipes)のうち、1 つのテンプレートの移行を最初から最後まで通して示すページです。各ページでは v1 の処理の棚卸しから、v2 での設計、置き換えの対応、v1 の出力との比較までを示します。自分のテンプレートを移すときに、似た構成の事例から読んでください。

:::caution[元のリポジトリを先に確認してください]
どのページも、元のリポジトリの決まったコミットのテンプレートを書き直した例で、その時点の内容にとどめています。もとにしたコミットは「[書き直しのもとにしたコミット](#source-commits)」の表にあります。元のリポジトリが v2 に対応した後は、これらのページではなく元のリポジトリを使ってください。テンプレートを移すときは、いつも先に元のリポジトリで最新の状態を確認してください。
:::

## 事例の一覧

「検証範囲」は v1 の出力と比べて一致を確かめた入力の範囲です。範囲の外の形式やモードは、各ページの「検証」に書いています。

| テンプレート | 検証範囲 | 主な学び |
|---|---|---|
| [RDE_SIMPLE_REGISTRATION](/rdetoolkit/migration/cases/simple_registration) | invoice / MultiDataTile / ExcelInvoice の全モード。テンプレートに同梱のサンプルで一致 | 解析の無いテンプレートの暗黙の規則(代表画像、invoice の控え、画像の変換) |
| [RDE_ELN](/rdetoolkit/migration/cases/eln) | 同梱の ELN ワークブックで一致 | 入力の前処理を `run()` の前に置く(#573)、入力を消費する挙動 |
| [RDE_XRD](/rdetoolkit/migration/cases/xrd) | 同梱のテストデータで一致(plotly HTML の乱数 id を除く) | 状態の受け渡し、`Meta` の暗黙の対応付け、invoice のキャスト |
| [RDE_SAXS](/rdetoolkit/migration/cases/saxs) | 公開リポジトリ RDE_XRD のテストデータで一致(HTML の id とログの時刻を除く) | 重い計算の分離、plotly HTML の再現、`rc_context` |
| [RDE_SEM](/rdetoolkit/migration/cases/sem) | ZEISS / Thermo Fisher の TIFF だけ。JEOL の 2 形式と SmartTable は比較していない | 形式の振り分け、Runner の raw コピーの扱い |
| [RDE_VSM](/rdetoolkit/migration/cases/vsm) | MPMS 形式だけ。LakeShore / TAMAKAWA は比較していない | ファクトリから分岐への置き換え、invoice を「書かない」条件の移植 |
| [RDE_XPS](/rdetoolkit/migration/cases/xps) | VAMAS 形式だけ。ULVAC-PHI 形式は移植も比較もしていない | 行単位のパーサの書き直し、検証できない経路を明示的に止める |
| [RDE_ELECTRON_MICROSCOPE_STANDARD](/rdetoolkit/migration/cases/electron_microscope_standard) | SmartTable(TED)は記録の時点で一致し、#525 の後はタイル 1 の `basic.dataName` が v1 と異なる(v1 の持ち越し)。Em 系は `st_ctime` 由来の 1 項目以外が一致 | 依存ライブラリのバージョン合わせ、`out.path_for` とライブラリ自身の書き込み、v1 の入口での `config.custom`(#586、記録の後に修正) |

v1 のテンプレートはどれも [nims-mdpf](https://github.com/nims-mdpf) の公開リポジトリにあります。RDE_SEM と RDE_VSM は測定データを公開していないため、公開されていない別テンプレートのデータを入力に使いました。RDE_SAXS は公開リポジトリ RDE_XRD のテストデータを使いました。

## 書き直しのもとにしたコミット [#source-commits]

書き直したのは、各リポジトリの次のコミットのテンプレートです。どれも記録した時点(2026-11-10)の `main` ブランチの最新のコミットです。この後に元のリポジトリが更新されても、各ページの内容は表のコミットのままです。

| テンプレート | コミット | コミットの日付 |
|---|---|---|
| [nims-mdpf/RDE_SIMPLE_REGISTRATION](https://github.com/nims-mdpf/RDE_SIMPLE_REGISTRATION) | [`f161d4a`](https://github.com/nims-mdpf/RDE_SIMPLE_REGISTRATION/tree/f161d4a24551c3450a2a7a6d7258c4fb7bb5d03d) | 2026-08-25 |
| [nims-mdpf/RDE_ELN](https://github.com/nims-mdpf/RDE_ELN) | [`78e1c38`](https://github.com/nims-mdpf/RDE_ELN/tree/78e1c3891e4f60d88998ee3a9ee2c2aa6d58079f) | 2026-08-25 |
| [nims-mdpf/RDE_XRD](https://github.com/nims-mdpf/RDE_XRD) | [`e691a42`](https://github.com/nims-mdpf/RDE_XRD/tree/e691a42dbc8f65387772561ecdddc852f1e1dff6) | 2026-08-25 |
| [nims-mdpf/RDE_SAXS](https://github.com/nims-mdpf/RDE_SAXS) | [`1552352`](https://github.com/nims-mdpf/RDE_SAXS/tree/155235216a76076bdbfde1a2c3538d314d64edbf) | 2026-07-23 |
| [nims-mdpf/RDE_SEM](https://github.com/nims-mdpf/RDE_SEM) | [`b954a45`](https://github.com/nims-mdpf/RDE_SEM/tree/b954a458e21607ce29b6fcdb4b950e912f5248a1) | 2026-08-25 |
| [nims-mdpf/RDE_VSM](https://github.com/nims-mdpf/RDE_VSM) | [`78637d0`](https://github.com/nims-mdpf/RDE_VSM/tree/78637d05f3fc4bfc75429529a698b45bfde32a52) | 2026-08-25 |
| [nims-mdpf/RDE_XPS](https://github.com/nims-mdpf/RDE_XPS) | [`70e0849`](https://github.com/nims-mdpf/RDE_XPS/tree/70e0849c1c6810a700f51901e880978e4f79343f) | 2026-08-25 |
| [nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD](https://github.com/nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD) | [`5800edd`](https://github.com/nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD/tree/5800eddd20bf8aebdcce5afe9e13918da35f2164) | 2026-08-25 |

## 各ページの構成

どのページも次の 8 つの節で書いています。

1. このテンプレートについて。対象データ、対応モード、v1 の構成、この事例で学べること。
2. v1 の処理の棚卸し。v1 のコードがどの条件で何を出力するかの表。
3. v2 での設計。フローの形と、組込ノード・自前ノードの分担。
4. 置き換え対応表。v1 のコードと v2 のコードの対応と、before / after の抜粋。
5. 書き直しの手順。実際に進めた順序。
6. つまずきやすい点。v1 との差が出やすい箇所と、その扱い。
7. 検証。比較の基準、使った入力、ケースごとの結果、許容した差分、検証できなかった範囲。
8. 他のテンプレートに応用するときのポイント。

コードは書き直しの抜粋です。`nodes.` で始まる呼び出しは、書き直しで作った自前ノードのモジュールを指し、`rdetoolkit.nodes` の組込ノードとは別物です。各ページの「抜粋の import」に、どちらから取り込んだ名前かを示しています。

## 記録したバージョンとその後の修正

比較は、v1 が rdetoolkit 1.7.1、v2 が 2.0.0rc1 系のプレリリース版で行いました。記録の後に、事例が「この版の制約」として挙げていた次の 4 件が修正されています。各ページの本文は修正後の挙動に合わせて書き直しましたが、修正で結果が変わりうる比較は取り直していません。該当する箇所にはそのつど注記しています。

- [#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)。記録の時点では、`@flow(error_code=..., error_message=...)` が本体で送出した `StructuredError` のコードとメッセージまで上書きしていました。現在は、`StructuredError` は自分のコードとメッセージを保ち、`error_code` / `error_message` が当てはまるのはそれ以外の例外だけです。v1 の `catch_exception_with_message` と同じ扱いです。
- [#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)。組込ノードのオプションが足りず、v1 とバイト単位でそろえられない箇所がありました。現在は次のように変わっています。
  - `save_meta` は既定で 4 スペースのインデントで書き(v1 の `Meta.writefile` と同じ)、`indent=` で変えられます。
  - `save_figure` と `plot_lines` は `bbox_inches` / `pad_inches` を受け取ります。`bbox_inches=None` で、v1 の `fig.savefig(path)` と同じく図の全体を書きます。
  - `@flow(error_message=)` に `{error}`(例外の文)と `{error_type}`(例外のクラス名)を埋め込めます。
  - `build_meta` の `originalName` による対応付けと、その優先順位が文書化されました。`match=` で対応付けの規則を選べます([#598](https://github.com/nims-mdpf/rdetoolkit/issues/598))。
- [#586](https://github.com/nims-mdpf/rdetoolkit/issues/586)。記録したバージョンでは、v1 の入口で `srcpaths.config.custom` が失われていました。現在は v1.7.1 と同じく、設定ファイルの `custom:` セクションが `srcpaths.config.custom` として渡されます。flow の `config.custom` は変わりません。
- [#603](https://github.com/nims-mdpf/rdetoolkit/issues/603)。記録の時点では、invoice の custom の値を schema でキャストする公開 API がありませんでした。現在は組込ノード `set_custom_fields` と関数 `resolve_custom_key` があります([組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes))。実行全体の invoice(`invoice_org`)に書き込む手段は追加されず、サポートしない使い方として [v1 と結果が変わるケース](/rdetoolkit/migration/differences) に書かれました。事例の自前のキャスト関数は記録したときのまま載せています。

さらに記録の後に、事例が自前のノードで補っていた処理の多くに、組込の API が追加されました。事例のコードは記録したときのまま載せ、置き換えての比較は取り直していません。該当する箇所にはそのつど注記しています。

| 事例で補っていた処理 | 追加された API | Issue |
|---|---|---|
| モード判定の前に入力を作り替える | flow デコレータの `prepare=` | [#573](https://github.com/nims-mdpf/rdetoolkit/issues/573) |
| 任意の出力先へのバイト単位の複製、`to_png` の出力先、`save_json` の `indent`、`save_csv` の quoting と改行コード | `copy_file`、`to_png(..., kind=...)`、`save_json(..., indent=...)`、`save_csv(..., quoting=..., lineterminator=...)` | [#599](https://github.com/nims-mdpf/rdetoolkit/issues/599) |
| Runner の raw コピーを消す・差し替える | `remove_raw_copy`、`replace_raw_copy` | [#623](https://github.com/nims-mdpf/rdetoolkit/issues/623) |
| tasksupport の独自のセクションを読むたびに出ていた警告 | 警告を出さずに `config.custom` へ入れる | [#624](https://github.com/nims-mdpf/rdetoolkit/issues/624) |
| plotly の HTML を書く | `save_html_figure`(div の id も固定) | [#625](https://github.com/nims-mdpf/rdetoolkit/issues/625) |
| `plot_lines` の軸の範囲、複数のデータフレームの重ね描き | `plot_lines(..., xlim=..., ylim=...)`、データフレームのリスト | [#626](https://github.com/nims-mdpf/rdetoolkit/issues/626) |
| PDF / SVG から PNG を作る | `render_png` | [#627](https://github.com/nims-mdpf/rdetoolkit/issues/627) |
| `default_value.csv` を辞書として読む | `read_key_values` | [#629](https://github.com/nims-mdpf/rdetoolkit/issues/629) |
| 外部の変換プログラム(wine を含む)を呼ぶ | `run_program`、`to_wine_path` | [#630](https://github.com/nims-mdpf/rdetoolkit/issues/630) |

使い方は [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) にあります。これらの API を組み合わせて今の書き方にした例は [実装レシピ](/rdetoolkit/migration/recipes) にあります。新しく書くコードは事例のコードではなくレシピを手本にしてください。

## 事例を読むときの注意

- 「一致」は各ページの「検証」に書いた基準での一致です。画像は名前を比べ、画素は比べていません。metadata.json は JSON として比べたものと、バイト単位で比べたものがあります。
- v1 の暗黙の挙動(不具合に見えるものを含む)は、成果物の形を決めるので、修正せずに v2 でも再現しています。各ページでは「元テンプレートの挙動の再現」としてまとめています。
- 失敗時の ErrorCode は、v1 にエラーデコレータがあったかどうかで扱いが変わります。デコレータの無い本体で出た素の例外は、v1 の 999 ではなく 3001 になります。これは移行ガイドが意図的な差分として扱っているものです([v1 と結果が変わるケース](/rdetoolkit/migration/differences))。

移行の全体の流れは [v1 から v2 への移行](/rdetoolkit/migration)、名前の対応は [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) を参照してください。
