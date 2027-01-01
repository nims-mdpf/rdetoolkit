---
title: v1 から v2 への移行
slug: migration
search:
  keywords: ["v1", "移行", "custom_dataset_function", "1.7.1"]
---

このページは v1 で書いた構造化処理を v2 で動かしたい方のための入口です。何がそのまま使え、何がなくなったかと、移行の進め方を説明します。内容は v2.0.1 に合わせています。

v2 では v1 の実行経路(反復ループとモード別の処理)を削除し、どの入口も 1 つの Runner を通るようにしました。それでも v1 の入口 `workflows.run(custom_dataset_function=...)` は残っています。入口、成果物、終了の仕方という v1 の約束(契約)も変わりません。v1 の入口の出力は、v1.7.1 の出力と比べるテストで確かめています。

## v1 の入口のまま使うか flow に書き換えるか

最初に決めるのは、v1 の入口のまま使い続けるか、flow デコレータ(`@flow`)を付けた関数に書き換えるかです。

- v1 の入口のまま使う場合: 下の「削除されたもの」を直接 import していなければ、`main.py` もコールバックも変えずに v2 で動きます。戻り値の JSON、失敗時の `SystemExit(1)`、最初の失敗で止まる動作、`job.failed` の書式、出力ディレクトリの構成は v1 と同じです。ただし、v1 と結果が変わるケースがいくつかあります。たとえば、コールバックが送出した素の例外は、`job.failed` に 999 ではなく 3001 として記録されます。[v1 と結果が変わるケース](/rdetoolkit/migration/differences) を確認してください。
- flow に書き換える場合: 実行レポート(RunReport)、ノード単位の呼び出し記録、`rdetoolkit report show` / `rdetoolkit report trace` による確認、`rdetoolkit.testing` によるテストが使えるようになります。v1 の API との対応は [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) にまとめています。

v1 の入口のまま v2 に上げ、動作を確かめてから flow へ少しずつ移る進め方もできます。

:::tip[AI エージェントに手伝ってもらう]
Claude Code などのコーディングエージェントを使う場合は、[AI エージェントで v1 の処理を v2 に置き換える](/rdetoolkit/ai/migrate-v1) の手順で進められます。エージェントに渡す Agent Skills の導入方法も、そのページから辿れます。
:::

## そのまま使えるもの

- 入口: `rdetoolkit.workflows.run(custom_dataset_function=...)` のシグネチャ。コールバックは従来どおり `(srcpaths, resource_paths)` を受け取ります。
- v1 の契約: 戻り値の JSON(各タイルの status の一覧)、失敗時の `SystemExit(1)`、既定の即時停止(fail-fast)、`data/job.failed` の書式、出力ディレクトリの構成(`raw/`、`structured/`、`divided/NNNN/` など)、`data/logs/rdesys_<タイムスタンプ>.log`。
- Tier 1 API(互換を保証する公開 API): `rdetoolkit.models.rde2types`、`rdetoolkit.rde2util`、`rdetoolkit.invoicefile`、`rdetoolkit.errors`、`rdetoolkit.exceptions`、`workflows.check_files` / `check_files_result`、`workflows.generate_folder_paths_iterator`。
- v1 の CLI コマンド: `rdetoolkit init` と `rdetoolkit validate` は名前もそのままです。名前が変わった v1 のコマンドも、v2.0.x では非推奨の別名として動きます。新しい名前は [CLI コマンド名の変更](/rdetoolkit/migration/cli-renames) を参照してください。

## 削除されたもの

### 2.0.0rc1 で削除

- `rdetoolkit.modeproc` モジュール。
- `rdetoolkit.processing` パッケージ(`Pipeline`、`ProcessingContext`、`Processor` とその派生クラス一式)。
- `rdetoolkit.workflows` のモード別の関数 `invoice_mode_process`、`excel_invoice_mode_process`、`multifile_mode_process`、`rdeformat_mode_process`、`smarttable_invoice_mode_process`。
- `rdetoolkit` パッケージからの `impl` と `interfaces` の公開 export。両モジュールは Runner の内部実装として残りますが、公開 API ではありません。

これらを直接 import しているコードは、`run(custom_dataset_function=...)` 経由の呼び出しに戻すか、flow 関数へ移行してください。

### GA(2.0.1)で削除

- v1.6.0 で追加した、パッケージ同梱の AI エージェント向けガイド: `rdetoolkit.get_agent_guide()`、CLI の `agent-guide` コマンド、内部モジュール `rdetoolkit._agent` と同梱の Markdown、パッケージ内の `.agents/` ガイド(#644)。代わりの API はありません。呼び出しているコードやスクリプトから削除してください。v2 向けのエージェント用の手引きは、バージョンを合わせて別に配布する [Agent Skills](/rdetoolkit/usage/agent_skills) で提供します。
- v2 のプレリリースにあった草案のエラー体系: 文字列の `rdetoolkit.errors.ErrorCode` 列挙(`E001`〜`E025`)、`RdeGraphError`、`RdeCompileError`、`RdeIOError`、`UnconnectedInputError`、定数 `E_CYCLE` / `E_UNCONNECTED_INPUT` / `E_DUPLICATE_ID` / `E_AMBIGUOUS_DEPENDENCY`(#646)。どれも 2.0.0a1 / 2.0.0rc1 のプレリリースにだけあり、v1 にはありません。`ERROR_CATALOG` の整数コードを持つ `RdeError` の派生クラス(`RdeConfigError`、`RdeRegistryError`、`RdeExecutionError`、`RdeValidationError`、`RdeInternalError`)を使ってください。
- 2.0.0rc1 にだけあった CLI の名前(`run --flow`、`templates`、`nodes describe` など)。置き換え先は [CLI コマンド名の変更](/rdetoolkit/migration/cli-renames) にあります。

## 非推奨のもの

次の 2 つは呼び出し元がなく、互換のためだけに残っています。新しいコードでは使わないでください。

- `rdetoolkit.errors.handle_and_exit_on_structured_error`
- `rdetoolkit.models.result.WorkflowResultManager`

`RdeOutputResourcePath` の `smarttable_rowfile=` 引数も v1.7 と同じく `smarttable_rawfile` への非推奨の別名です。

デコレータ `catch_exception_with_message` も非推奨になりました。付けた時点で `DeprecationWarning` が出ますが、動作は変わらず、v2 では削除しません。置き換え方は [エラーコードの指定](/rdetoolkit/migration/api-mapping#error-codes) を参照してください。

## 挙動の変更

### v1.7 系で入った変更(v2 でもそのまま)

v1.6 系以前から上げる場合は、次の変更も影響します。

- SmartTable モードの行 CSV(`fsmarttable_*.csv`)は `rawfiles` に含まれません(#503)。行 CSV が必要な場合は `smarttable_rawfile` を使います(旧名 `smarttable_rowfile` は誤記を直した改名です)。
- `smarttable.save_table_file: true` のとき、元の SmartTable ファイルは `divided/0001` として先頭に登録され、データ行は `divided/0002` 以降にずれます(#503)。
- SmartTable の `meta/<key>` 列を使うには `tasksupport/metadata-def.json` が必須です。ない場合は無視されず、`StructuredError` で失敗します(#496)。

### 2.0.0rc1 で入った変更

- 実行ごとのイベントログ `data/logs/events_<run_id>.jsonl` が既定で出力されます。ファイルは 1 実行あたり 64 MiB が上限です。超えた時点で警告 W1002(`EventsLogTruncated`)を 1 回記録し、以降はノード単位のイベントだけを省きます(実行単位・タイル単位のイベントと警告は残ります)。`data/logs/**` は v1 の成果物の契約の対象外です。
- `data/logs/iterations/` はタイルの反復を始めるときに空にされます。`job.failed`、`run_report_*`、`events_*` は従来どおり実行をまたいで残ります。

### GA(2.0.1)で入った変更: `templates/` を `template/` に改名

`rdetoolkit init` が作るディレクトリは `container/`、`input/`、`template/` で、すべて単数形になりました(#615)。設定やスキーマの置き場所は `templates/tasksupport/` ではなく `template/tasksupport/` です。v1 で作ったプロジェクトは `rdetoolkit migrate apply` で改名できます。手順は [templates/ を template/ に改名する](/rdetoolkit/migration/migrate-command#rename-templates) を参照してください。

v1 と結果そのものが変わるケースは [v1 と結果が変わるケース](/rdetoolkit/migration/differences) にまとめています。

## 移行の進め方

flow へ書き換える場合は、既存のハンドラークラスを一度に捨てず、小さな書き換えを積み重ねて進めます。

1. 検査する: `rdetoolkit migrate check` で、`custom_dataset_function` の呼び出し、v1 のハンドラークラス、名前が変わった CLI コマンドの位置を一覧にします。読み取り専用のコマンドです。使い方は [migrate check で移行箇所を探す](/rdetoolkit/migration/migrate-command) を参照してください。
2. 手で書き換える: 一覧の箇所を、[実装レシピ](/rdetoolkit/migration/recipes) と [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) を見ながら flow に書き換えます。既存のハンドラークラスのメソッドは、移行の間だけ `as_node` で通常のノードにしてつなげます。最終的な形は 2 通りです。対応する処理スケルトン(処理の骨格を共有する雛形)がある定型の処理は、その穴(slot)を埋めます。スケルトンがない処理は flow 関数を 1 つ書き、保存には `rdetoolkit.nodes` の組込ノードを使います。
3. テストして v1 と比べる: 書き換えた flow のテストを書き、同じ入力で v1 と v2 を実行して、出力ディレクトリの中身と成否が一致することを確かめます。テストの書き方は [flow とノードをテストする](/rdetoolkit/tutorials/testing) にあります。

`as_node` は、インスタンスとメソッド名からノードを作ります。

{/* test: as-node-bridge */}
```python
from rdetoolkit import as_node


class LegacyReader:
    def read(self, name: str) -> str:
        return name.upper()


read_legacy = as_node(LegacyReader(), method="read", id="docs.migration.legacy_reader")
result = read_legacy("sample.txt")
assert result == "SAMPLE.TXT"
```

この段階ではクラスを残せますが、ノード間の値は明示的な引数で渡し、`self.df` のような隠れた状態を増やさないでください。`as_node` は移行の補助であり、新しく書く処理の入口ではありません。

:::note[処理スケルトンについて]
処理スケルトンは `rdetoolkit skeletons show <name>` で穴(slot)を確認し、`rdetoolkit new processing <name>` で雛形を生成して使います。ただし rdetoolkit 本体にはスケルトンを同梱していません。スケルトンを提供するパッケージを入れていない環境では、`rdetoolkit skeletons list` は何も表示しません。その場合は flow 関数を書いてください。考え方は [処理スケルトンと段階的な書き方](/rdetoolkit/concepts/templates) にあります。
:::

公開されている v1 のテンプレートを実際に書き換えた記録は [公開テンプレートの書き直し](/rdetoolkit/migration/cases) にあります。よくある処理を今の API で書いた例は [実装レシピ](/rdetoolkit/migration/recipes) にあります。

## 問題が出たときに v1 へ戻す

v2 で問題が出た場合は、v1 系の最新版 `1.7.1` に固定してください(例: `requirements.txt` に `rdetoolkit==1.7.1`)。旧経路を含む開発版は PyPI になく、git タグ `v2.0.0a1` からのソースインストールだけができます。これは問題の切り分け用です。このタグの `__version__` は `2.0.0` と表示されます。

## 版番号

v2 の最初の正式版(GA)は `2.0.1` です。版番号 `2.0.0` は欠番で、正式版としては公開していません。

## 次のステップ

- [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping): v1 の API ごとに、v2 での書き方を引けます。
- [migrate check で移行箇所を探す](/rdetoolkit/migration/migrate-command): 書き換えが必要な箇所の探し方と、`templates/` の改名の手順です。
- [v1 と結果が変わるケース](/rdetoolkit/migration/differences): エラーコード、出力、登録モードの選び方が v1 と異なるケースの一覧です。
- [CLI コマンド名の変更](/rdetoolkit/migration/cli-renames): スクリプトや CI の書き換えに使う対応表です。
- [v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow): flow で構造化処理を書く手順を、最初から通して試せます。
