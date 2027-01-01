---
name: rdetoolkit-documentation
description: "Read the RDEToolKit Documentation instead of answering from memory. Use when a task involves RDEToolKit Documentation: how it works, how to set it up or configure it, or its API."
---

# RDEToolKit Documentation

This skill points you at the RDEToolKit Documentation, at https://nims-mdpf.github.io/rdetoolkit. When a task involves RDEToolKit Documentation, read the relevant page before relying on what you remember: the docs are the source of truth, and they change.

## Reading the docs

- Any page as Markdown: add `.md` to its URL (the home page is https://nims-mdpf.github.io/rdetoolkit/index.md). Every page link below already points at the Markdown.
- [llms.txt](https://nims-mdpf.github.io/rdetoolkit/llms.txt): every page with a one-line summary.
- [llms-full.txt](https://nims-mdpf.github.io/rdetoolkit/llms-full.txt): every page in one file, for when you need all of it.
- [JSON API](https://nims-mdpf.github.io/rdetoolkit/api/docs/pages.json): the page index, with each page as JSON and Markdown.

## Pages

- [RDEToolKit](https://nims-mdpf.github.io/rdetoolkit/index.md)
- [リリースノート](https://nims-mdpf.github.io/rdetoolkit/releases.md)

### はじめに

- [RDEToolKit とは](https://nims-mdpf.github.io/rdetoolkit/overview.md)
- [インストール](https://nims-mdpf.github.io/rdetoolkit/installation.md)
- [クイックスタート](https://nims-mdpf.github.io/rdetoolkit/quick-start.md)

#### v2 の新機能

- [v2 の新機能](https://nims-mdpf.github.io/rdetoolkit/whats-new.md)
- [v2 の設計思想と eager 実行](https://nims-mdpf.github.io/rdetoolkit/concepts/eager-execution.md)
- [@node と @flow](https://nims-mdpf.github.io/rdetoolkit/concepts/node-and-flow.md)
- [予約型と依存性注入](https://nims-mdpf.github.io/rdetoolkit/concepts/reserved-types.md)
- [Runner と実行の流れ](https://nims-mdpf.github.io/rdetoolkit/concepts/runner.md)
- [登録モードの考え方](https://nims-mdpf.github.io/rdetoolkit/concepts/registration-modes.md)
- [エラーコードの考え方](https://nims-mdpf.github.io/rdetoolkit/concepts/error-codes.md)
- [実行記録: コールログ・RunReport・Events](https://nims-mdpf.github.io/rdetoolkit/concepts/run-records.md)
- [処理スケルトンと段階的な書き方](https://nims-mdpf.github.io/rdetoolkit/concepts/templates.md)

### チュートリアル

- [v2 で構造化処理を 1 から作る](https://nims-mdpf.github.io/rdetoolkit/tutorials/first-flow.md)
- [flow とノードをテストする](https://nims-mdpf.github.io/rdetoolkit/tutorials/testing.md)
- [失敗した実行の原因を調べる](https://nims-mdpf.github.io/rdetoolkit/tutorials/debugging.md)

#### 実装事例

- [XRD データの構造化処理を作る](https://nims-mdpf.github.io/rdetoolkit/tutorials/examples/xrd.md)

### ユーザーガイド

- [ユーザーガイド](https://nims-mdpf.github.io/rdetoolkit/user-guide.md)

#### 構造化処理の基本

- [構造化処理とは](https://nims-mdpf.github.io/rdetoolkit/user-guide/structured-processing.md)
- [サポートするディレクトリ構造](https://nims-mdpf.github.io/rdetoolkit/usage/structured_process/directory.md)
- [構造化処理中のディレクトリパスのアクセス](https://nims-mdpf.github.io/rdetoolkit/usage/structured_process/rdepath.md)
- [設定ファイル](https://nims-mdpf.github.io/rdetoolkit/user-guide/config.md)

#### データの読み書き

- [組込ノードで読み書きする](https://nims-mdpf.github.io/rdetoolkit/usage/builtin-nodes.md)
- [ログを残す](https://nims-mdpf.github.io/rdetoolkit/usage/logging.md)
- [データタイル説明欄への自動転記とは](https://nims-mdpf.github.io/rdetoolkit/usage/structured_process/feature_description.md)

#### グラフを描く

- [CSV をグラフにする(csv2graph と rdetoolkit plot)](https://nims-mdpf.github.io/rdetoolkit/usage/structured_process/csv2graph.md)
- [csv2graph サンプル集](https://nims-mdpf.github.io/rdetoolkit/usage/structured_process/csv2graph_samples.md)
- [グラフエンジンで描く](https://nims-mdpf.github.io/rdetoolkit/usage/structured_process/graph_engine.md)

#### 送り状とメタデータ

- [スキーマファイル](https://nims-mdpf.github.io/rdetoolkit/usage/metadata_definition_file.md)
- [バリデーション機能](https://nims-mdpf.github.io/rdetoolkit/usage/validation.md)
- [マジック変数で送り状の値を自動で埋める](https://nims-mdpf.github.io/rdetoolkit/usage/config/magic_variable.md)

#### データ登録モード

- [データ登録モードとは](https://nims-mdpf.github.io/rdetoolkit/usage/mode/mode.md)
- [Invoiceモードとは](https://nims-mdpf.github.io/rdetoolkit/usage/mode/mode_invoice.md)
- [ExcelInvoiceモードとは](https://nims-mdpf.github.io/rdetoolkit/usage/mode/mode_excelinvoice.md)
- [SmartTableInvoiceモードとは](https://nims-mdpf.github.io/rdetoolkit/usage/mode/mode_smarttableinvoice.md)
- [MultiDataTileモードとは](https://nims-mdpf.github.io/rdetoolkit/usage/mode/mode_multidatatile.md)
- [RDEFormatモードとは](https://nims-mdpf.github.io/rdetoolkit/usage/mode/mode_rdeformat.md)
- [ファイルモードとフォルダモードとは](https://nims-mdpf.github.io/rdetoolkit/usage/config/file_folder_mode.md)

#### 実行と確認

- [CLI の使い方](https://nims-mdpf.github.io/rdetoolkit/usage/cli.md)
- [実行結果を確認・再現する](https://nims-mdpf.github.io/rdetoolkit/usage/run-reports.md)
- [診断コマンドで原因を調べる](https://nims-mdpf.github.io/rdetoolkit/usage/diagnostics.md)
- [エラーハンドリングする方法](https://nims-mdpf.github.io/rdetoolkit/usage/structured_process/errorhandling.md)
- [従来のトレースバック機能との互換性](https://nims-mdpf.github.io/rdetoolkit/usage/structured_process/traceback.md)

#### テストと処理スケルトン

- [構造化処理のテスト](https://nims-mdpf.github.io/rdetoolkit/usage/testing.md)
- [処理スケルトンを使う・作る](https://nims-mdpf.github.io/rdetoolkit/usage/processing-templates.md)

#### 外部ツールとの連携

- [オブジェクトストレージ（MinIO）の利用方法](https://nims-mdpf.github.io/rdetoolkit/usage/object_storage.md)
- [DockerでRDEToolKitを使用する方法](https://nims-mdpf.github.io/rdetoolkit/usage/docker.md)

### リファレンス

- [設定ファイル仕様](https://nims-mdpf.github.io/rdetoolkit/reference/config.md)
- [CLI リファレンス](https://nims-mdpf.github.io/rdetoolkit/reference/cli.md)
- [エラーカタログ](https://nims-mdpf.github.io/rdetoolkit/reference/error-catalog.md)
- [RunReport / Events スキーマ](https://nims-mdpf.github.io/rdetoolkit/reference/run-report.md)
- [診断のスキーマ](https://nims-mdpf.github.io/rdetoolkit/reference/diagnostics.md)

#### API リファレンス

- [API リファレンス](https://nims-mdpf.github.io/rdetoolkit/api.md)

##### v2 コア API

- [rdetoolkit パッケージ](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit.md)
- [rdetoolkit.core](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/core.md)
- [rdetoolkit.types](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/types.md)
- [rdetoolkit.nodes](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/nodes.md)
- [rdetoolkit.workflows](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/workflows.md)
- [rdetoolkit.runner](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/runner.md)
- [rdetoolkit.templates](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/templates.md)
- [rdetoolkit.testing](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/testing.md)
- [rdetoolkit.report](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/report.md)
- [rdetoolkit.plugin](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/plugin.md)
- [rdetoolkit.result](https://nims-mdpf.github.io/rdetoolkit/api/result.md)
- [rdetoolkit.graph](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/graph.md)
- [rdetoolkit.domain.magic](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/domain/magic.md)

##### エラーとトレースバック

- [rdetoolkit.errors](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/errors.md)
- [rdetoolkit.exceptions](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/exceptions.md)
- [rdetoolkit.traceback](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/traceback.md)
- [rdetoolkit.traceback.formatter](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/traceback/formatter.md)
- [rdetoolkit.traceback.masking](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/traceback/masking.md)

##### v1 から続くモジュール

- [rdetoolkit.config](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/config.md)
- [rdetoolkit.invoicefile](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/invoicefile.md)
- [rdetoolkit.invoice_generator](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/invoice_generator.md)
- [rdetoolkit.rde2util](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/rde2util.md)
- [rdetoolkit.rdelogger](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/rdelogger.md)
- [rdetoolkit.img2thumb](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/img2thumb.md)
- [rdetoolkit.graph (csv2graph)](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/csv2graph.md)
- [rdetoolkit.validation](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/validation.md)
- [rdetoolkit.fileops](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/fileops.md)
- [rdetoolkit.protocols](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/protocols.md)

##### データモデル

- [rdetoolkit.models.config](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/models/config.md)
- [rdetoolkit.models.invoice](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/models/invoice.md)
- [rdetoolkit.models.invoice_schema](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/models/invoice_schema.md)
- [rdetoolkit.models.metadata](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/models/metadata.md)
- [rdetoolkit.models.rde2types](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/models/rde2types.md)
- [rdetoolkit.models.result](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/models/result.md)
- [rdetoolkit.models.reports](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/models/report.md)

##### コマンド

- [rdetoolkit.cmd.command](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/cmd/command.md)
- [rdetoolkit.cmd.archive](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/cmd/archive.md)
- [rdetoolkit.cmd.gen_config](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/cmd/gen_config.md)
- [rdetoolkit.cmd.gen_excelinvoice](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/cmd/gen_excelinvoice.md)
- [rdetoolkit.cmd.gen_invoice](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/cmd/gen_invoice.md)
- [rdetoolkit.cmd.validate](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/cmd/validate.md)

##### ストレージとアーティファクト

- [rdetoolkit.storage.minio](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/storage/minio.md)
- [rdetoolkit.artifact.report](https://nims-mdpf.github.io/rdetoolkit/rdetoolkit/artifact/report.md)

### 移行ガイド

- [v1 から v2 への移行](https://nims-mdpf.github.io/rdetoolkit/migration.md)
- [v1 → v2 API 対応表](https://nims-mdpf.github.io/rdetoolkit/migration/api-mapping.md)
- [migrate check で移行箇所を探す](https://nims-mdpf.github.io/rdetoolkit/migration/migrate-command.md)
- [v1 と結果が変わるケース](https://nims-mdpf.github.io/rdetoolkit/migration/differences.md)
- [CLI コマンド名の変更](https://nims-mdpf.github.io/rdetoolkit/migration/cli-renames.md)

#### 実装レシピ

- [実装レシピ](https://nims-mdpf.github.io/rdetoolkit/migration/recipes.md)
- [複数の装置形式を 1 つのテンプレートで扱う](https://nims-mdpf.github.io/rdetoolkit/migration/recipes/format-dispatch.md)
- [解析せずにファイルを登録する](https://nims-mdpf.github.io/rdetoolkit/migration/recipes/register-files.md)
- [モードの判定の前に入力を作り替える](https://nims-mdpf.github.io/rdetoolkit/migration/recipes/prepare-inputs.md)
- [測定データから CSV、メタデータ、グラフを作る](https://nims-mdpf.github.io/rdetoolkit/migration/recipes/measurement-outputs.md)
- [外部の変換プログラムを呼ぶ](https://nims-mdpf.github.io/rdetoolkit/migration/recipes/external-converter.md)
- [変換できない入力で明示的に止める](https://nims-mdpf.github.io/rdetoolkit/migration/recipes/stop-on-unsupported.md)

##### 公開テンプレートの書き直し

- [公開テンプレートの書き直し](https://nims-mdpf.github.io/rdetoolkit/migration/cases.md)
- [RDE_SIMPLE_REGISTRATION: 解析の無いテンプレートを移す](https://nims-mdpf.github.io/rdetoolkit/migration/cases/simple_registration.md)
- [RDE_ELN: モード判定の前の前処理と、入力の消費](https://nims-mdpf.github.io/rdetoolkit/migration/cases/eln.md)
- [RDE_XRD: 領域ごとの状態を値の受け渡しにする](https://nims-mdpf.github.io/rdetoolkit/migration/cases/xrd.md)
- [RDE_SAXS: 重い計算と書き出しを分ける](https://nims-mdpf.github.io/rdetoolkit/migration/cases/saxs.md)
- [RDE_SEM: 形式ごとの振り分けと Runner の raw コピー](https://nims-mdpf.github.io/rdetoolkit/migration/cases/sem.md)
- [RDE_VSM: ファクトリとクラス階層を分岐に置き換える](https://nims-mdpf.github.io/rdetoolkit/migration/cases/vsm.md)
- [RDE_XPS: 行単位のパーサと、検証できない経路の止め方](https://nims-mdpf.github.io/rdetoolkit/migration/cases/xps.md)
- [RDE_ELECTRON_MICROSCOPE_STANDARD: 設定で分かれる 2 系統とライブラリの書き込み](https://nims-mdpf.github.io/rdetoolkit/migration/cases/electron_microscope_standard.md)

### AI エージェントとの連携

- [Agent Skills を導入する](https://nims-mdpf.github.io/rdetoolkit/usage/agent_skills.md)
- [AI エージェントで構造化処理を 1 から作る](https://nims-mdpf.github.io/rdetoolkit/ai/build-from-scratch.md)
- [AI エージェントで v1 の処理を v2 に置き換える](https://nims-mdpf.github.io/rdetoolkit/ai/migrate-v1.md)

### コントリビューション

- [開発者ガイド](https://nims-mdpf.github.io/rdetoolkit/development.md)
- [ドキュメント作成方法](https://nims-mdpf.github.io/rdetoolkit/development/docs.md)
- [コントリビューション方法](https://nims-mdpf.github.io/rdetoolkit/development/contributing.md)
