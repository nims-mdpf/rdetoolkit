---
title: API リファレンス
slug: api
sidebar:
  label: 概要
---

RDEToolKit の公開 API を、モジュールごとに一覧できます。各モジュールのページは冒頭の短い説明と、ソースコードの docstring から生成した関数・クラスの仕様でできています。生成部分は docstring の原文どおり英語です。

## ページの読み方

関数やクラスごとに、見出し、シグネチャ、docstring の本文が並びます。docstring に Google 形式のセクションがあれば、次の表に変換されます。

- `Parameters`: 引数名、型、説明、既定値。既定値の欄が *required* の引数は省略できません。
- `Returns` / `Yields`: 戻り値の型と説明。
- `Raises`: 送出する例外と条件。
- `Attributes`: クラスの属性。

クラスの下には、公開メソッドと属性が 1 段深い見出しで続きます。名前が `_` 1 文字で始まるメンバーは載せていません。

## どこから読むか

v2 で新しく書く構造化処理は、[v2 コア API](</rdetoolkit/rdetoolkit/core>) の `@flow` / `@node`、[予約型](</rdetoolkit/rdetoolkit/types>)、[組込ノード](</rdetoolkit/rdetoolkit/nodes>) を中心に使います。v1 から続くモジュールは、v1 の入口 `run(custom_dataset_function=...)` で書かれた既存の構造化処理と、flow の中から v1 の部品を呼ぶ場合に使います。

v1 の API と v2 の API の対応は [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) にまとめています。

## v2 で削除されたモジュール

次のモジュールと関数は v2 で削除されたため、このリファレンスにはありません。v1 の API ページはバージョン切り替えで v1 を選ぶと読めます。

- `rdetoolkit.modeproc`
- `rdetoolkit.processing` パッケージ全体(`Pipeline`、`ProcessingContext`、各 `Processor`)
- `rdetoolkit.workflows` のモード別関数(`invoice_mode_process`、`excel_invoice_mode_process`、`multifile_mode_process`、`rdeformat_mode_process`、`smarttable_invoice_mode_process`)

`rdetoolkit.impl` と `rdetoolkit.interfaces` は Runner の内部実装として残っていますが、公開 API ではなくなりました。このリファレンスでは扱いません。

v2 のリリース候補版にだけあった `rdetoolkit.get_agent_guide()` と、`rdetoolkit.errors` の `ErrorCode`、`RdeIOError`、`RdeCompileError` などは、最初の正式版(2.0.1)の前に削除されました。

## モジュール一覧

### v2 コア API

- [rdetoolkit パッケージ](</rdetoolkit/rdetoolkit>): トップレベルから import できる名前と、その定義場所
- [rdetoolkit.core](</rdetoolkit/rdetoolkit/core>): `@node` / `@flow` デコレータ(`@flow(prepare=...)` を含む)と Rust 拡張の関数
- [rdetoolkit.types](</rdetoolkit/rdetoolkit/types>): 予約型(`InputPaths`、`OutputContext` ほか)と `RdeConfig`
- [rdetoolkit.nodes](</rdetoolkit/rdetoolkit/nodes>): 組込ノード(読み込み、保存、invoice、メタデータ、画像、raw、グラフ、外部プログラム、ログファイル)と `as_node`
- [rdetoolkit.workflows](</rdetoolkit/rdetoolkit/workflows>): 実行入口 `run()` と入力ファイル分類の関数
- [rdetoolkit.runner](</rdetoolkit/rdetoolkit/runner>): 設定の読み込み(`load_run_config`)とモード判定(`resolve_mode_decision`、`ModeDecision`)
- [rdetoolkit.templates](</rdetoolkit/rdetoolkit/templates>): 処理スケルトンを作る `ProcessingTemplate` と `@slot`
- [rdetoolkit.testing](</rdetoolkit/rdetoolkit/testing>): flow とノードのテスト用ヘルパー、`RdeTestRunner` / `rde_case` による結合テスト、pytest フィクスチャ
- [rdetoolkit.report](</rdetoolkit/rdetoolkit/report>): `RunReport` と実行イベント(`Event`、`EventSink`)
- [rdetoolkit.plugin](</rdetoolkit/rdetoolkit/plugin>): `rdetoolkit.plugins` エントリポイントの検出
- [rdetoolkit.result](</rdetoolkit/api/result>): 例外を使わずに成否を返す `Result` 型
- [rdetoolkit.graph](</rdetoolkit/rdetoolkit/graph>): グラフエンジン(`render_graph`、`GraphSpec`、表の読み取り、描画エンジン)
- [rdetoolkit.domain.magic](</rdetoolkit/rdetoolkit/domain/magic>): マジック変数を、ファイルを書かずに展開・点検する API

### エラーとトレースバック

- [rdetoolkit.errors](</rdetoolkit/rdetoolkit/errors>): エラーカタログ、v2 例外階層と `ProcessingError`、v1 のエラー処理関数
- [rdetoolkit.exceptions](</rdetoolkit/rdetoolkit/exceptions>): `StructuredError` とモード別の例外
- [rdetoolkit.traceback](</rdetoolkit/rdetoolkit/traceback>): v1 から続くトレースバック整形の設定
- [rdetoolkit.traceback.formatter](</rdetoolkit/rdetoolkit/traceback/formatter>): `CompactTraceFormatter`
- [rdetoolkit.traceback.masking](</rdetoolkit/rdetoolkit/traceback/masking>): `SecretsSanitizer`

### v1 から続くモジュール

- [rdetoolkit.config](</rdetoolkit/rdetoolkit/config>): v1 形式の設定ファイルの読み込み
- [rdetoolkit.invoicefile](</rdetoolkit/rdetoolkit/invoicefile>): invoice.json と Excel invoice の読み書き
- [rdetoolkit.invoice_generator](</rdetoolkit/rdetoolkit/invoice_generator>): invoice.schema.json から invoice.json を生成
- [rdetoolkit.rde2util](</rdetoolkit/rdetoolkit/rde2util>): メタデータ書き出し(`Meta`)と型変換などのユーティリティ
- [rdetoolkit.rdelogger](</rdetoolkit/rdetoolkit/rdelogger>): ロガーの取得とログ用デコレータ
- [rdetoolkit.img2thumb](</rdetoolkit/rdetoolkit/img2thumb>): 代表画像からサムネイル画像を作成
- [rdetoolkit.graph (csv2graph)](</rdetoolkit/rdetoolkit/csv2graph>): CSV からグラフを描く v1 互換の `csv2graph` と `plot_from_dataframe`
- [rdetoolkit.validation](</rdetoolkit/rdetoolkit/validation>): invoice とメタデータの検証
- [rdetoolkit.fileops](</rdetoolkit/rdetoolkit/fileops>): 文字コードを判定する JSON の読み書き
- [rdetoolkit.protocols](</rdetoolkit/rdetoolkit/protocols>): v1 のクラスで書いた部品を v2 へ移すときに使う Protocol

### データモデル

- [rdetoolkit.models.config](</rdetoolkit/rdetoolkit/models/config>): v1 形式の設定モデル `Config`
- [rdetoolkit.models.invoice](</rdetoolkit/rdetoolkit/models/invoice>): Excel invoice テンプレート生成用のモデル
- [rdetoolkit.models.invoice_schema](</rdetoolkit/rdetoolkit/models/invoice_schema>): invoice.schema.json のモデル
- [rdetoolkit.models.metadata](</rdetoolkit/rdetoolkit/models/metadata>): metadata.json のモデル
- [rdetoolkit.models.rde2types](</rdetoolkit/rdetoolkit/models/rde2types>): v1 のパス型(`RdeInputDirPaths`、`RdeOutputResourcePath` ほか)
- [rdetoolkit.models.result](</rdetoolkit/rdetoolkit/models/result>): v1 の入口が返す実行ステータスのモデル
- [rdetoolkit.models.reports](</rdetoolkit/rdetoolkit/models/report>): `rdetoolkit package` のレポート項目モデル

### コマンド実装

- [rdetoolkit.cmd.command](</rdetoolkit/rdetoolkit/cmd/command>): `init` と `version` コマンドの実装
- [rdetoolkit.cmd.archive](</rdetoolkit/rdetoolkit/cmd/archive>): `package` コマンドの実装
- [rdetoolkit.cmd.gen_config](</rdetoolkit/rdetoolkit/cmd/gen_config>): `new config` コマンドの実装
- [rdetoolkit.cmd.gen_excelinvoice](</rdetoolkit/rdetoolkit/cmd/gen_excelinvoice>): `new excelinvoice` コマンドの実装
- [rdetoolkit.cmd.gen_invoice](</rdetoolkit/rdetoolkit/cmd/gen_invoice>): `new invoice` コマンドの実装
- [rdetoolkit.cmd.validate](</rdetoolkit/rdetoolkit/cmd/validate>): `validate` サブコマンドの実装

### ストレージとアーティファクト

- [rdetoolkit.storage.minio](</rdetoolkit/rdetoolkit/storage/minio>): MinIO(S3 互換ストレージ)クライアント
- [rdetoolkit.artifact.report](</rdetoolkit/rdetoolkit/artifact/report>): `package` コマンドのレポート生成とソースコード検査

## 関連するリファレンス

- [CLI リファレンス](</rdetoolkit/reference/cli>)
- [設定ファイル仕様](</rdetoolkit/reference/config>)
- [エラーカタログ](</rdetoolkit/reference/error-catalog>)
- [RunReport / Events スキーマ](</rdetoolkit/reference/run-report>)
