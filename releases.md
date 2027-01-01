---
title: リリースノート
slug: releases
---

rdetoolkit v2 系のリリースの一覧です。各版の変更の全文は、リポジトリの [CHANGELOG_v2.md](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/CHANGELOG_v2.md)(英語)にあります。v1 系(1.7.1 まで)の変更履歴は [v1 のリリースノート](/rdetoolkit/v1/releases) を参照してください。

## バージョン一覧

| バージョン | 公開日 | 公開先 | 概要 |
|---|---|---|---|
| 2.0.1 | 2026-12-30 | PyPI | CLI の `<名詞> <動詞>` 体系、診断コマンド、`ProcessingError`、`@flow(prepare=)`、テストキットの拡張、グラフエンジン、Agent Skills パックなど。v1 との出力の一致を詰めた修正 |
| 2.0.0rc1 | 2026-10-19 | PyPI(プレリリース) | 最初のリリース候補。すべての入口が 1 つの Runner を通る。v1 の実行経路を削除 |
| 2.0.0a1 | 2026-07-14 | git タグ `v2.0.0a1` のみ | アルファ版。`@node` / `@flow`、Runner、RunReport の最初の版 |

正式版(GA)は `2.0.1` です。版番号 `2.0.0` は PyPI で使えないため欠番です。

## 2.0.1

v2 の最初の正式版です。このマニュアルはこのバージョンを前提に書いています。分野ごとの全体像は[v2 の新機能](/rdetoolkit/whats-new)にまとめています。2.0.0rc1 からの主な変更は次のとおりです。

- CLI を `rdetoolkit <名詞> <動詞>` の体系に揃えました。`run --flow` は `run <モジュール>:<関数>` に、`graph` は `report trace` に、`templates` は `skeletons` になりました。v1 由来の旧名は警告付きで残ります。対応は[CLI のコマンド名の変更](/rdetoolkit/migration/cli-renames)にあります。
- 診断のための `doctor`、`run --validate-only --explain`、`report diagnose`、`report explain` と、失敗診断ファイル `diagnostics_<run_id>.json` を追加しました。
- `ProcessingError`(3007)、`@flow(prepare=...)`、同じデータルートへの同時実行の拒否(3008)、flow id の重複の検出(2007)を追加しました。flow の入口では、明示した登録モードと入力の食い違いをエラーにします(1005、1007、1008)。
- テストキットに `rde_runner`、`rde_case`、スナップショット、チェックと `rdetoolkit test` を、再現に `repro inspect` と `repro to-pytest` を追加しました。
- グラフエンジン、補間(マジック変数)の v2 仕様、Agent Skills パックの別配布を追加しました。`agent-guide` コマンドと `get_agent_guide()` は削除しました。
- `rdetoolkit init` が生成するディレクトリを `templates/tasksupport/` から `template/tasksupport/` に変えました。既存の `templates/tasksupport/` は `validate all` で読めますが警告が出ます。`rdetoolkit migrate apply` で移行できます(#615)。
- イベントログに、ノードの実行開始と終了を記録する `node.invocation_started` / `node.invocation_finished` を追加しました。長いノードの途中でプロセスが止まっても、どのノードで止まったかが残ります。
- `repro export` は、アーカイブに機密データが含まれうることを警告してから書き出し、既存のファイルを上書きしなくなりました。ファイル名や値を含まない `--manifest-only` を追加しました(#671)。
- 組込ノードの追加: `build_meta`(metadata-def.json に従ったメタデータの組み立て)、`read_json`、`read_lines`、`read_key_values`、`list_excel_sheets`、`detect_encoding`、`describe_features`、`save_text`、`save_invoice`、`save_figure`、`save_html_figure`、`render_png`、`read_excel_fills`、`run_program`(外部の変換プログラムの実行)、`remove_raw_copy` / `replace_raw_copy`。 `build_meta`(metadata-def.json に従ったメタデータの組み立て)、`read_json`、`save_text`、`save_invoice`、`save_figure`、`read_excel_fills`。
- 既存の組込ノードの拡張: `read_excel` のシート・行・列の指定、`save_csv` の数値書式・ヘッダー・index の指定、`save_json` / `save_text` の出力先の指定、`plot_lines` の `x` / `y` / 列ペア・凡例・軸・サイズ・DPI の指定、`save_meta` の 4 スペースのインデント(v1 の `Meta.writefile` と同じ)。`unzip_inputs` は展開したファイルの一覧を返し、tar アーカイブも展開します。
- `multidata_tile.order`(`name` / `filesystem`)で、MultiDataTile のタイルの番号の付け方を選べるようになりました(#597)。
- `workflows.run(flow=..., exit_on_failure=True)` で、失敗 1、一部失敗 2 の終了コードでプロセスを終えられるようになりました。同じ値を `RunReport.exit_code` で得られます。
- `@flow(error_code=..., error_message=...)` で、flow 本体の例外を指定したコードとメッセージにまとめられるようになりました。メッセージには `{error}` と `{error_type}` を埋め込めます。flow 本体で送出した `StructuredError` は自身のコードとメッセージを保ちます。
- `rdetoolkit.runner.load_run_config` で、Runner と同じ規則で設定を読み込み、一部を上書きしてから `run(flow=..., config=...)` に渡せるようになりました。
- `rdetoolkit.testing.run_flow(flow, data_root=...)` で、本物の RDE ディレクトリをそのまま実行できるようになりました。`make_input_paths(files=...)` は指定したファイルを `rawfiles` に入れ、`inputdata/` の外を指す名前をエラーコード 1003 で拒否します。
- flow に注入される `InputPaths` に、実行全体の元 invoice を指す `invoice_org` が加わりました。
- ヘッダーだけでデータ行のない Excel invoice を、v1 の入口では 999、flow の入口では 4004(`EmptyExcelInvoice`)として報告します。
- `rde2util.Meta.assign_vals` が値 `None` を変換せずに除外するようになりました(#570)。v1 の入口にも適用されます。
- `migrate apply` が、変換したファイルのコメントや書式を保つようになりました。v1 の出力先の属性は `out.` / `paths.` の正しい側に書き換え、v2 に対応する属性がない箇所と、オブジェクトごと別の関数に渡している箇所には `TODO(rdetoolkit-migrate)` の行を付けます。

- typer 0.26 以降(click を同梱し、`click` パッケージに依存しない版)で CLI が動くようになりました(#740)。

### 非推奨

- `rdetoolkit.errors.catch_exception_with_message` は、適用すると `DeprecationWarning` を出します。代わりに `ProcessingError` を送出してください。v2 の間は v1 と同じ動作のまま残ります(#634)。

### セキュリティ

- グラフの出力先の検査(`PathValidator`)を、文字列の前方一致ではなくパスの構成要素で判定するようにしました。出力ディレクトリ内のシンボリックリンクが、名前の先頭が同じ隣のディレクトリ(`out` に対する `out2` など)を指す場合も拒否します(#720)。

:::warning[2.0.0rc1 の run report との互換性]
`RunReport.config_digest` の計算方法が変わり、設定のキーの順序に依存しなくなりました。そのため 2.0.0rc1 が書いた run report の digest は新しい計算と一致せず、`rdetoolkit repro export` は 2.0.0rc1 の run report を拒否します(終了コード 3)。設定が同じでも、この版でジョブを再実行して run report を作り直してください。
:::

## 2.0.0rc1(2026-10-19)

統合された実行基盤の最初のリリース候補です。

- すべての入口が 1 つの Runner を通るようになりました。`run(custom_dataset_function=...)` は、v1 の戻り値、終了コード、fail-fast、出力ディレクトリ構成、`data/job.failed`、`rdesys_<ts>.log` を保ちます。この挙動は、v1 の実行経路から記録して凍結した結果と比較するテストで守られています。
- v1 の実行経路を削除しました。`rdetoolkit.modeproc`、`rdetoolkit.processing`、`rdetoolkit.workflows` のモード別関数はなくなり、`impl` と `interfaces` は内部実装になりました。
- v1.7 系の変更を取り込みました。SmartTable の行 CSV を `rawfiles` から外す変更(#503)、`meta/` 列に metadata-def.json を必須にする変更(#496)、ZIP 内の cp932 のファイル名(#515)、csv2graph の追加機能です。
- manylinux i686 の wheel を作らなくなりました(#552)。32 ビット x86 の Linux では、musllinux i686 の wheel と sdist を使えます。その他の wheel の対象は変わりません。
- すべての実行が `data/logs/events_<run_id>.jsonl` を書きます(上限 64 MiB、超えると警告 W1002)。run report はアトミックに書き込まれ、`data/logs/iterations/` は実行の開始時に空にされます。
- v1 から v2 への移行ガイドを用意しました。v1 と結果が変わるケース、非推奨のヘルパー、1.7.1 へのロールバック、リリース計画を含みます。

ロールバックするには `rdetoolkit==1.7.1` を固定してください。詳しくは [v1 から v2 への移行](/rdetoolkit/migration) を参照してください。

## 2.0.0a1(2026-07-14)

PyPI には公開していないアルファ版で、git タグ `v2.0.0a1` だけで参照できます。このタグの `__version__` は `2.0.0` と表示されます。v1 の実行経路と v2 の Runner の両方を含み、2.0.0rc1 で v1 の実行経路を削除する前の切り分けに使えます。

この版で、v2 の基本的な仕組みが入りました。

- eager に実行される `@node` / `@flow` と、実行時の呼び出し記録、実行後の Call Sequence の出力。
- RDE の Runner のライフサイクル、5 つのデータ登録モード、検証、タイル失敗時の方針、Events、`RunReport`、`job.failed`、`report` / `graph` / `repro` コマンド、テスト用のフィクスチャ。
- 入力・構造化出力・メタデータ・画像・グラフの組込ノード。
- `ProcessingTemplate` と `@slot`、テンプレートの探索、`templates` コマンド、`init --processing-template` による雛形の生成。
- プラグインによるノード・ファイル形式・テンプレートの追加と、`formats list`、`nodes list --plugin`。
- dry-run を既定とする `migrate check` / `migrate apply` と、`rdetoolkit.testing.run_flow`。
- エラーカタログの文書の自動生成。
