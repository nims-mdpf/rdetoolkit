---
title: 実装レシピ
slug: migration/recipes
sidebar:
  label: レシピの一覧
---

v1 のテンプレートでよく見る処理の形を、今の v2 の API で書いた例です。どのレシピも、組込ノードをいくつか組み合わせて 1 つの作業を最後まで行う、そのまま動く flow を載せています。載せたコードはテストで実行しています。

1 つの API の引数や挙動は [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes) と [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) にあります。レシピではそれを繰り返さず、組み合わせ方と、v1 から移すときにつまずきやすい点だけを書きます。

## レシピと公開テンプレートの書き直し

実装レシピには 2 種類のページがあります。

- レシピ(下の一覧): よくある処理を今の v2 の API で書いた例です。新しく書くコードの手本にしてください。
- [公開テンプレートの書き直し](/rdetoolkit/migration/cases): 公開されている v1 のテンプレート 1 本を v2 に移した作業を、最初から最後まで通して示した記録です。元のリポジトリの決まったコミットを書き直し、v1 の出力と比べた結果を残すため、コードは記録したときのまま載せています。その後に追加された組込ノード(`prepare=`、`copy_file`、`render_png`、`run_program` など)で置き換えられる自前のノードも、そのまま残っています。

v1 のどの挙動が成果物の形を決めていたか、v1 の出力とどこまで一致したかを確かめるときは、公開テンプレートの書き直しを読みます。各レシピの末尾に、もとになったテンプレートの書き直しへのリンクがあります。

## レシピの一覧

| レシピ | やること | 主な API | もとになったテンプレート |
|---|---|---|---|
| [複数の装置形式を 1 つのテンプレートで扱う](/rdetoolkit/migration/recipes/format-dispatch) | 設定で選んだ形式の読み込み処理を使い、書き出しは共通にする | `read_lines`、`save_csv`、`build_meta`、`plot_lines` | RDE_SEM、RDE_VSM、RDE_XPS |
| [解析せずにファイルを登録する](/rdetoolkit/migration/recipes/register-files) | 代表画像とその他の画像を登録し、空のメタデータと送り状の控えを残す | `copy_file`、`to_png`、`render_png`、`build_meta` | RDE_SIMPLE_REGISTRATION |
| [モードの判定の前に入力を作り替える](/rdetoolkit/migration/recipes/prepare-inputs) | Excel のブックを行ごとのファイルに分け、行ごとのタイルにする | `prepare=`、`read_excel`、`build_meta`、`remove_raw_copy` | RDE_ELN |
| [測定データから CSV、メタデータ、グラフを作る](/rdetoolkit/migration/recipes/measurement-outputs) | 測定ファイルを読み、構造化 CSV、metadata.json、グラフ、送り状の測定日を書く | `read_lines`、`save_csv`、`build_meta`、`plot_lines`、`set_custom_fields` | RDE_XRD、RDE_SAXS |
| [外部の変換プログラムを呼ぶ](/rdetoolkit/migration/recipes/external-converter) | 装置メーカーの変換プログラムを実行し、その出力を登録して PDF から代表画像を作る | `run_program`、`to_wine_path`、`copy_file`、`render_png` | RDE_XPS |
| [変換できない入力で明示的に止める](/rdetoolkit/migration/recipes/stop-on-unsupported) | 対応していない形式を、対処の方法を添えたエラーで止める | `ProcessingError`、`read_lines`、`save_text` | RDE_XPS |

## レシピの読み方

各ページは次の順に書いています。

1. やりたいこと
2. v1 での形(数行の抜粋)
3. v2 の flow(そのまま動く全体)
4. 注意点
5. 関連するページ

flow は `main.py` に置き、`python main.py` で実行する形にしています。`rdetoolkit run main:pipeline` でも同じように動きます。入口の違いは [v1 から v2 への移行](/rdetoolkit/migration) を参照してください。
