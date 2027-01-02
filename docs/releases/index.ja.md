# Changelog

## バージョン一覧

| バージョン | リリース日 | 主な変更点 | 詳細セクション |
| ---------- | ---------- | ---------- | -------------- |
| v1.7.2     | unreleased | SmartTableの`inputdataN`でzip内のフォルダを指定可能に / `uri` / `uuid` / `markdown`形式の文字列を日付として解釈せずそのまま保持 / csv2graphの既定の軸フォーマットで文字列軸・日時軸の目盛りラベルを保持 / `polars`を2.0未満、`charset-normalizer`を3.5未満に制限 / `artifact`が既定で空のZIPを作成する問題を修正 | [v1.7.2](#v172-unreleased) |
| v1.7.1     | 2026-07-29 | 日本語Windowsで作成されたZIPのcp932ファイル名を正しくデコード / ZIP展開時のパストラバーサルを防止 | [v1.7.1](#v171-2026-07-29) |
| v1.7.0     | 2026-07-13 | **破壊的変更**: SmartTableの行CSVを`rawfiles`から除外 / `smarttable_rowfile`を`smarttable_rawfile`に改名 / `save_table_file: true`時の元ファイル登録先を`divided/0001`に変更 / SmartTableの`meta/`列に`metadata-def.json`を必須化 / csv2graphに凡例配置ポリシーと軸目盛りフォーマットを追加 | [v1.7.0](#v170-2026-07-13) |
| v1.6.4     | 2026-06-03 | SmartTableデータ登録順序をテーブル行順に修正 / CLIからclick直接依存を除去 | [v1.6.4](#v164-2026-06-03) |
| v1.6.3     | 2026-04-13 | SmartTable新規試料登録時の`sampleId`を空文字ではなく`None`に修正 / サムネイルコピーで大文字画像拡張子をサポート | [v1.6.3](#v163-2026-04-13) |
| v1.6.2     | 2026-03-16 | SmartTableで`sample/names`指定時にダミー試料の`sampleId`が黙って継承される問題を修正 / SmartTableのファイル参照がzip内に存在しない場合のエラーメッセージ改善 | [v1.6.2](#v162-2026-03-16) |
| v1.6.1     | 2026-03-10 | chardet公開API移行（Python 3.14互換） / SmartTableカスタムフィールドの型キャスト修正 | [v1.6.1](#v161-2026-03-10) |
| v1.6.0     | 2026-02-18 | **破壊的変更**: Python 3.9サポート終了（最小バージョン3.10+） / `pytz`の直接依存を削除 / `gen-invoice`コマンド追加 / AIエージェントガイド埋め込み / Agent Skills追加 | [v1.6.0](#v160-2026-02-18) |
| v1.5.3     | 2026-02-03 | SmartTable sample.ownerId自動設定 / 欠損rawfileエラー改善 / invoicefile.pyバグ修正 | [v1.5.3](#v153-2026-02-03) |
| v1.5.2     | 2026-01-27 | CLI validate終了コード標準化 / metadata-def検証修正 / 設定エラーメッセージ改善 / Python 3.9非推奨警告 / PBTインフラ導入 | [v1.5.2](#v152-2026-01-27) |
| v1.5.1     | 2026-01-21 | SmartTable行データ直接アクセス / variable配列のfeature説明欄転記 | [v1.5.1](#v151-2026-01-21) |
| v1.5.0     | 2026-01-09 | Result型 / Typer CLI+validate / タイムスタンプログ / 遅延import / Python 3.14対応 | [v1.5.0](#v150-2026-01-09) |
| v1.4.3     | 2025-12-25 | SmartTable行データの整合性修復 / csv2graph HTML出力先と凡例・対数軸調整 | [v1.4.3](#v143-2025-12-25) |
| v1.4.2     | 2025-12-18 | Invoice overwrite検証 / Excelインボイス統合 / csv2graph単一系列自動判定 / MultiDataTile空入力実行 | [v1.4.2](#v142-2025-12-18) |
| v1.4.1     | 2025-11-05 | SmartTable行CSVアクセサ / 旧`rawfiles`フォールバック警告 | [v1.4.1](#v141-2025-11-05) |
| v1.4.0     | 2025-10-24 | SmartTableの`metadata.json`自動生成 / LLM向けスタックトレース / CSV可視化ユーティリティ / `gen-config` | [v1.4.0](#v140-2025-10-24) |
| v1.3.4     | 2025-08-21 | SmartTable検証の安定化 | [v1.3.4](#v134-2025-08-21) |
| v1.3.3     | 2025-07-29 | `ValidationError`修正 / 再構造化用`sampleWhenRestructured`追加 | [v1.3.3](#v133-2025-07-29) |
| v1.3.2     | 2025-07-22 | SmartTableの必須項目検証の強化 | [v1.3.2](#v132-2025-07-22) |
| v1.3.1     | 2025-07-14 | Excelインボイス空シート生成の修正 / `extended_mode`厳密化 | [v1.3.1](#v131-2025-07-14) |
| v1.2.0     | 2025-04-14 | MinIO対応 / アーカイブ生成 / レポート生成 | [v1.2.0](#v120-2025-04-14) |

# リリース詳細

## v1.7.2 (unreleased)

!!! info "参照"
    - 主な課題: [#622](https://github.com/nims-mdpf/rdetoolkit/issues/622)、[#787](https://github.com/nims-mdpf/rdetoolkit/issues/787)、[#789](https://github.com/nims-mdpf/rdetoolkit/issues/789)
    - プルリクエスト: [#650](https://github.com/nims-mdpf/rdetoolkit/pull/650)、
      [#551](https://github.com/nims-mdpf/rdetoolkit/pull/551)、
      [#544](https://github.com/nims-mdpf/rdetoolkit/pull/544)、
      [#530](https://github.com/nims-mdpf/rdetoolkit/pull/530)、
      [#552](https://github.com/nims-mdpf/rdetoolkit/pull/552)、
      [#795](https://github.com/nims-mdpf/rdetoolkit/pull/795)

#### ハイライト

- SmartTableの`inputdataN`列に、zip内のフォルダを指定できるように変更。
  フォルダ内のファイルを、サブフォルダ内のものも含めて1つのデータタイルに登録する
- `format`が`"uri"`、`"uuid"`、`"markdown"`の文字列項目が、Excelインボイス、
  SmartTableの`custom/`・`meta/`列、metadata-defの値で失敗しなくなり、
  値がそのまま保持されるように修正
- csv2graphの既定の軸フォーマットが、文字列(カテゴリ)軸と日時軸の目盛り
  ラベルを数値に置き換えていた問題を修正
- `--exclude`なしの`rdetoolkit artifact`が空のZIPを作成する問題を修正
- polars 2.xが入った環境で`make-excelinvoice`が失敗するため、`polars`を
  2.0未満に制限
- `charset-normalizer`を3.5未満に制限
- 32bit Linux(glibc、manylinux i686)向けwheelの提供を終了

### 新機能

#### SmartTableの`inputdataN`でフォルダを指定 (Issue #789)

**背景**: これまで`inputdataN`列はzip内のファイルだけを受け付け、フォルダを
指定すると`SmartTable row N references missing file in uploaded zip`で
失敗していました。装置が出力するフォルダをそのまま1つのデータタイルに
するには、フォルダ内のファイルを1つずつ列に書く必要がありました。

**変更内容**:

- `inputdataN`の値は、これまでどおりまずファイルとして照合する。どの
  ファイルにも一致しない場合だけ、zip内のフォルダとして照合する。現在
  成功している入力の結果は変わらない
- フォルダに一致した場合、そのフォルダ内のファイルをサブフォルダ内の
  ものも含めてすべて、セルの位置にパスの順で入れる。`rawfiles`には
  ファイルだけが入る
- フォルダの照合はパス要素の単位で行う(`folder1`は`wrap/folder1`に一致し、
  `xfolder1`には一致しない)。値の前後の`/`・`\`は無視する
- 同じ名前のフォルダが2か所以上にある場合は、新しいエラー
  `SmartTable row N references folder that matches multiple folders in uploaded zip`
  になる。親フォルダまで書けば指定できる
- ファイルを含まないフォルダ、ファイルにもフォルダにも一致しない値は、
  これまでと同じメッセージのエラー
- フォルダ内に同じ名前のファイルが複数あっても登録できる。`raw`・
  `nonshared_raw`フォルダへはファイル名だけで保存するため、同じ名前の
  ファイルはパスの順で最後のものだけが残る(ExcelInvoiceのフォルダモードと
  同じ)

### ドキュメント

- ファイルモードとフォルダモードの説明を実装に合わせて修正。モードは
  ExcelInvoiceのA列の見出し(`data_file_names/name`かそれ以外か)で決まり、
  zipの構造では判定しない。存在しない`determine_excel_invoice_mode`関数の
  例を削除
- SmartTableの`inputdataN`の説明で、`data1/file1.txt`と書いた場合に必要な
  zip内のパスを正しい記述に修正

### バグ修正

#### 日付以外の文字列フォーマットを日付として解釈しない (Issue #622)

**問題**: `castval(value, "string", fmt)`は、空でない`fmt`をすべて日付変換に
渡していましたが、日付変換が扱えるのは`date`、`date-time`、`time`だけです。
そのため、`invoice.schema.json`で有効な`format: "uri"`、`"uuid"`、
`"markdown"`の文字列項目は`Unknown string format: ...`で失敗し、値が偶然
日付として読める場合(例: markdown項目の`"12"`)は
`ERROR: unknown format in metaDef`で失敗していました。

**修正内容**:

- 文字列の値を変換するのは、`format`が`date`、`date-time`、`time`の場合だけに
  変更。それ以外の`format`は、`format`が無い場合と同じく値をそのまま返す
- `castval`を使うすべての箇所(Excelインボイスのcustom列、SmartTableの
  `custom/`・`meta/`列、`Meta.assign_vals`)に修正が適用される

#### `artifact`が既定で空のZIPを作成する問題を修正 (Issue #787)

**問題**: 既定の除外パターン`.*`が正規表現として絶対パスに対して検索され、
すべてのファイルに一致していました。そのため`--exclude`なしの
`rdetoolkit artifact`は、空のZIPを作成して正常終了していました。

**修正内容**:

- `--exclude`なしの場合に除外するのは、ソースディレクトリ内の`.`で始まる
  パス要素、`venv`、`site-packages`だけに変更
- 明示した`--exclude`の正規表現は、ソースディレクトリからの相対パスに対して
  検索する。`.checkout/`のような隠し親ディレクトリには一致しない。明示した
  パターンが既定の除外を置き換える点は変更なし
- `/tests/`のように区切り文字で始まるパターンは、これまでどおり直下の
  エントリにも一致する。ソースディレクトリより上位を指すパターン
  (例: `^/home/...`)は、どのパスにも一致しなくなる
- リンク先がソースディレクトリの外にあるファイルリンクは、リンク先の内容を
  ZIPに入れず、警告を表示してスキップする
- 出力ZIPとそのレポートをソースディレクトリ内に書き出す場合、それらをZIPに
  含めない

#### csv2graphの既定の軸フォーマットで文字列軸・日時軸の目盛りラベルを保持 (PR #551)

**問題**: v1.7.0 (Issue #483) 以降、既定の`tick_format="auto"`は、対数軸以外の
すべての軸に数値用のフォーマッタとロケータ(`ScalarFormatter`と
`MaxNLocator`)を適用していました。そのため、Matplotlibが文字列(カテゴリ)
データや日時データ用に設定する目盛りが上書きされ、試料名を入れたX列は
`0.0, 0.4, ... 2.0`、日付の列はオフセット付きの小数で描画されていました。

**修正内容**:

- `auto`が数値用のフォーマットを適用するのは数値軸だけに変更。カテゴリ軸と
  日時軸では、Matplotlibが設定したフォーマッタとロケータを保持
- 明示的に指定した`plain`、`sci`、`eng`は、これまでどおり対数軸以外の
  すべての軸に適用
- Plotlyレンダラは既定で目盛りフォーマットを適用しないため、影響なし

### 依存関係

#### `polars`を2.0未満に制限 (PR #544)

**問題**: polars 2.0.0で、行のシーケンスからDataFrameを作る処理の挙動が
変わりました。Excelインボイステンプレートの生成はpolars 1.x系の挙動に
依存しているため、polars 2.xが入った環境では`make-excelinvoice`が
`row at index 1 has length 14 (expected 13)`で失敗していました。v1.7.1までの
依存関係は`polars>=1.9.0`で上限がなく、新規にインストールすると2.xが
入ります。

**修正内容**:

- 依存関係を`polars>=1.9.0,<2`に変更
- v1.7.1以前を使う場合は、`pip install "polars<2"`で同じ状態にできる

#### `charset-normalizer`を3.5未満に制限 (PR #530)

- 依存関係を`charset-normalizer>=3.2.0,<3.5`に変更
- charset-normalizer 3.5系で文字コード検出の結果が変わり、UTF-8のZIP
  エントリ名を別の文字コードと誤判定する事例が旧実装で確認されたため、
  検証済みの3.4系に制限
- v1.7.1以降、UTF-8フラグ付きのZIPエントリ名は文字コード検出を通さないため、
  この事例自体は発生しない。文字コード検出を使う残りの経路に対する予防的な
  制限

### 移行 / 互換性

- **32bit Linux(glibc)向けwheelの提供を終了 (PR #552)**: ビルドに使う
  `manylinux2014_i686`イメージがパッケージリポジトリに接続できなくなり、
  後継のイメージも提供されていないため、manylinux i686のwheelをビルド
  対象から外した。該当する環境では、pipがsdistからビルドする。x86_64、
  aarch64などのほかのLinux向けwheel、musllinux i686、macOS、Windowsの
  wheelは変更なし

### テスト

- CLIが`rdetoolkit.workflows`を公開する遅延プロキシを、pytest 9.2以降の
  `monkeypatch.setattr`で差し替えても元に戻るように修正(v2系のPR #557を
  移植)。pytest 9.2.0では差し替えの解除に失敗し、スタブが後続のテストに
  残っていた

## v1.7.1 (2026-07-29)

!!! info "参照"
    - 主な課題: [#515](https://github.com/nims-mdpf/rdetoolkit/issues/515)
    - プルリクエスト: [#518](https://github.com/nims-mdpf/rdetoolkit/pull/518)

#### ハイライト

- 日本語Windowsで作成され、UTF-8言語エンコーディングフラグが設定されて
  いないZIPについて、cp932で格納されたエントリ名の文字化けを修正
- SmartTable、RDEFormat、MultiFile、ExcelInvoiceのファイル・フォルダ
  展開処理へファイル名復元を一貫して適用
- UTF-8・ASCIIファイル名、およびUTF-8フラグ付きエントリとcp932の
  フラグなしエントリが混在するZIPを引き続きサポート
- ZIPエントリの展開先を検証し、出力先ディレクトリ外へ解決される
  エントリを警告付きでスキップすることでパストラバーサルを防止

### バグ修正

#### cp932のZIPファイル名を正しくデコード (Issue #515)

**問題**: Pythonの`zipfile`は、ZIPの言語エンコーディングフラグがない
エントリ名をcp437としてデコードします。日本語Windowsで作成されたZIPは、
フラグを設定せずにcp932でエントリ名を格納する場合があるため、日本語や
マルチバイト文字を含むSmartTableのファイル参照が文字化けし、検証に
失敗していました。

**修正内容**:

- `zipfile`がcp437として表現したファイル名から元のバイト列を復元し、
  cp932としてデコード
- cp932でデコードできない場合のみ文字コード検出へフォールバック
- 影響を受けるすべての入力モードで共通のZIP展開ヘルパを使用
- 書き込み前に、解決後の各エントリが展開先ディレクトリ内に収まることを検証

## v1.7.0 (2026-07-13)

!!! warning "破壊的変更"
    SmartTableInvoiceモードにおいて、`paths.rawfiles`に自動生成される行CSVが
    含まれなくなり、`smarttable_rowfile`アクセサは`smarttable_rawfile`に
    改名されました。`smarttable.save_table_file: true`利用時の元テーブル
    ファイルの登録位置も変更されます。

!!! info "参照"
    - 主な課題: [#503](https://github.com/nims-mdpf/rdetoolkit/issues/503), [#497](https://github.com/nims-mdpf/rdetoolkit/issues/497), [#496](https://github.com/nims-mdpf/rdetoolkit/issues/496), [#483](https://github.com/nims-mdpf/rdetoolkit/issues/483), [#491](https://github.com/nims-mdpf/rdetoolkit/issues/491)
    - プルリクエスト: [#507](https://github.com/nims-mdpf/rdetoolkit/pull/507), [#499](https://github.com/nims-mdpf/rdetoolkit/pull/499), [#505](https://github.com/nims-mdpf/rdetoolkit/pull/505), [#506](https://github.com/nims-mdpf/rdetoolkit/pull/506), [#498](https://github.com/nims-mdpf/rdetoolkit/pull/498)

#### ハイライト
- SmartTableInvoiceモードの`paths.rawfiles`には、その行に紐づく
  ユーザーのデータファイルのみが含まれるようになり、自動生成される
  行CSV（`fsmarttable_*.csv`）は含まれなくなった。これにより
  Invoiceモード向けの構造化処理プログラムを改修なしにSmartTableモードで
  流用できる
- `smarttable_rowfile`を`smarttable_rawfile`に改名（誤記修正）。
  `rawfiles[0]`フォールバックヒューリスティックは削除
- `smarttable.save_table_file: true`利用時、元テーブルファイルの登録先が
  `data/`ルート（最後）から`divided/0001`（最初）に変更
- `rdetoolkit gen-config smarttable`が生成するテンプレートの
  `save_table_file`のデフォルトを`false`に変更
- SmartTableの`meta/<key>`列を使う際、`tasksupport/metadata-def.json`が
  存在しない場合はサイレントにスキップせず`StructuredError`を送出するよう変更
- `csv2graph()`に`legend_policy`オプションを追加し、プロット領域を
  縮小せずに凡例配置（`auto` / `inside` / `outside_right` /
  `outside_bottom` / `hide`）を柔軟に指定可能に
- `csv2graph()`に`tick_format`オプションを追加し、大きい値・小さい値の
  範囲でも読みやすい軸目盛りラベルを表示可能に

### 破壊的変更

#### SmartTableの行CSVを`rawfiles`から除外 (Issue #503)

**問題**: 自動生成される行CSV（`fsmarttable_*.csv`）が`paths.rawfiles`の
要素として紛れ込んでいたため、Invoiceモード向けに書かれた構造化処理
プログラム（拡張子・件数・`rawfiles[0]`を前提に`rawfiles`を走査するもの）を
SmartTableモードにそのまま流用できませんでした。

**修正内容**:

- `SmartTableChecker.parse()`が行CSVを`rawfiles`に混入させないよう修正。
  `paths.rawfiles`はすべてのモードでユーザーのデータファイルのみを
  含むようになった
- 行CSV自体を取得したい場合は、新しい`paths.smarttable_rawfile`
  アクセサ（`Path | None`）を使用する
- 行CSVは`system.save_raw` / `save_nonshared_raw`の設定に関わらず、
  `raw` / `nonshared_raw`にコピーされなくなった

#### `smarttable_rowfile`を`smarttable_rawfile`に改名 (Issue #503)

**問題**: アクセサ名`smarttable_rowfile`には誤記があり、また
（行CSVが未設定の場合に`rawfiles[0]`を使う）フォールバック
ヒューリスティックは、上記の変更により前提が崩れていました。

**修正内容**:

- `RdeOutputResourcePath.smarttable_rowfile`・
  `RdeDatasetPaths.smarttable_rowfile`・
  `ProcessingContext.smarttable_rowfile`を`smarttable_rawfile`に改名
- 旧名`smarttable_rowfile`は、3クラスすべてで`DeprecationWarning`を
  発する非推奨エイリアス（getter/setter）として引き続き利用可能
  （v2.0で削除予定）
- `rawfiles[0]`フォールバックヒューリスティックは完全に削除され、
  アクセサは実際の行CSVパス（または`None`）のみを反映するようになった

#### `save_table_file: true`時、元ファイルが`divided/0001`に登録される (Issue #503)

**問題**: `smarttable.save_table_file: true`を設定した場合、元の
SmartTableファイルは`data/`ルート（最後）に登録され、データ行が
`divided/0001`以降を占めていました。

**修正内容**:

- 元のSmartTableファイルは`divided/0001`（最初）に登録されるように変更
- データ行は`divided/0002`以降にずれ、最後のデータ行が`data/`ルートに
  登録される。データ行同士の順序自体は変わらない
- `save_table_file: false`（デフォルト）時の挙動は変更なし: 最後の
  データ行が`data/`ルートに、それ以前の行が`divided/0001+`に登録される

#### SmartTableの`meta/`列に`metadata-def.json`を必須化 (Issue #496)

**問題**: SmartTableInvoiceモードで`meta/<key>`列を指定した際、
`tasksupport/metadata-def.json`が存在しない場合に`metadata.json`への
書き込みがサイレントにスキップされており、テンプレート作成者が
ファイル配置を忘れていることに気づけませんでした。

**修正内容**:

- `meta/<key>`列を使用する際に`tasksupport/metadata-def.json`が
  存在しない場合、既存の「metadata-def.jsonにキー未定義」エラーと
  整合する形で`StructuredError`を送出するよう変更
- `meta/`列を使用しないテンプレートには影響なし

### 追加

#### csv2graphの凡例配置ポリシー (Issue #497)

**問題**: `csv2graph()`には凡例の配置を制御する手段がなく、系列数が
多い場合`tight_layout`がプロット領域を縮小していました（例:
30系列のプロットでouter-right凡例を使うと、軸領域が8.85×8インチ中
5.05×0.91インチまで圧縮）。

**修正内容**:

- `csv2graph()`・`plot_from_dataframe()`・`Csv2GraphCommand`・CLIに
  `legend_policy`（`legacy` / `auto` / `inside` / `outside_right` /
  `outside_bottom` / `hide`）・`legend_outside_threshold`・
  `legend_bottom_threshold`・`legend_ncol`オプションを追加
  （`--legend-policy`・`--legend-outside-threshold`・
  `--legend-bottom-threshold`・`--legend-ncol`）
- `auto`は凡例項目数に応じて配置を自動解決: `legend_outside_threshold`
  （デフォルト8）以下は`inside`、それを超えると`outside_right`、
  `legend_bottom_threshold`（デフォルト21、`None`で無効化）以上は
  `outside_bottom`、`max_legend_items`を超えると凡例を非表示
- 外側配置の凡例はプロット領域を縮小しなくなった: レンダラーが軸の
  ジオメトリを確定し、凡例のはみ出し量を計測してから、その分だけ
  図のキャンバスを拡大する（`tight_layout`による軸圧縮は行わない）
- Plotly HTML出力も、両レンダラーで共有される
  `rdetoolkit.graph.legend_policy`モジュールを通じて`legend_policy`に
  対応
- 不正な`legend_policy`値は、Python API・ビルダー・CLIのいずれの経路でも
  実行時に`ValueError`を送出するよう変更

#### csv2graphの軸目盛りラベルフォーマット (Issue #483)

**問題**: MatplotlibのPNG出力では、非常に大きい・小さい軸の値が
`1e-5`のような窮屈な目盛りラベルで表示され、すでに指数オフセット
表記を使用していたPlotly HTML出力と見た目が揃っていませんでした。

**修正内容**:

- 線形軸向けに`ScalarFormatter`（`set_powerlimits((-3, 4))`）と
  `MaxNLocator(nbins=6)`を用いた`_apply_linear_axis_formatting()`を追加。
  範囲外の値はmathtextの`×10ⁿ`オフセット表記で表示し、通常範囲の値
  （例: 0〜100）は従来通り
- `AxisConfig`に`tick_format: Literal["auto", "plain", "sci", "eng"] =
  "auto"`と`scilimits: tuple[int, int] = (-3, 4)`を追加。`plain`は
  従来表記への退避手段、`sci`は常に指数オフセット表記、`eng`は
  工学表記（例: `3.6 M`）
- `csv2graph()`・`plot_from_dataframe()`・CLI
  （`--x-tick-format` / `--y-tick-format`、不正値はエラー）に
  `x_tick_format` / `y_tick_format`を追加
- 軸ラベルに単位が含まれていない場合、`AxisConfig.unit`から
  `f"{label} ({unit})"`の形で自動的に単位を付与するよう変更

### 変更

- `rdetoolkit gen-config smarttable`が生成するテンプレートの
  `save_table_file`のデフォルトを`false`に変更し、Pydanticモデルの
  既定値・対話モードの既定値と整合させた（非破壊的変更: 新規生成する
  設定ファイルにのみ影響）

### 修正

#### csv2graphのPlotly凡例項目カウント修正 (Issue #483)

**問題**: Plotlyレンダラーが凡例項目数を誤ってカウントしており、
設定した`legend_policy`の閾値と一致しない形で凡例が表示・非表示に
なることがありました。

**修正内容**:

- `plotly_renderer.py`の凡例項目カウントを修正し、解決された
  `legend_policy`と凡例の表示・非表示が一致するよう修正

#### マジック変数ドキュメントの例を修正 (Issue #491)

**問題**: マジック変数ドキュメントの`${filename}`の例が誤っており、
自動補完される対象に関する日本語の説明もわかりにくいものでした。

**修正内容**:

- `magic_variable.en.md`・`magic_variable.ja.md`の`${filename}`の例を修正
- 自動補完される対象の説明を「データセット名」から「データ名」に修正し、
  拡張モードではデータタイル名になる旨を明記

#### `save_table_file: true`時に`divided/0001`タイルの`invoice.json`が存在しない問題 (Issue #503)

**問題**: `smarttable.save_table_file: true`を設定した場合、（上記の変更で
移動先となった）`divided/0001`タイル（元のSmartTableファイル）には
`SmartTableInvoiceInitializer`を一度も通らないため`invoice.json`が
存在せず、`SmartTableEarlyExitProcessor`が存在しないファイルの
`dataName`を更新しようとして`FileNotFoundError`が発生し、
ワークフロー全体が中断していました。

**修正内容**:

- `SmartTableEarlyExitProcessor._seed_tile_invoice()`が、
  `_update_invoice_data_name()`で`dataName`を元ファイル名に更新する前に、
  `invoice_org`からタイルの`invoice.json`をシードするよう修正

### 移行ガイド

`rawfiles`から行CSVを走査していた、または`rawfiles[0]`に依存していた
SmartTableモード向けテンプレートは、`paths.smarttable_rawfile`への
書き換えが必要です。

```python
# Before (v1.6.x): rawfilesを走査して行CSVを取得
def custom_module(srcpaths, resource_paths):
    csv_file = next(f for f in resource_paths.rawfiles if f.name.startswith("fsmarttable_"))
    ...

# After (v1.7.0+): 専用アクセサを使用
def custom_module(srcpaths, resource_paths):
    csv_file = resource_paths.smarttable_rawfile
    ...
```

`smarttable.save_table_file: true`を利用している場合は、元テーブル
ファイルのタイル番号を前提としたロジックがないか確認してください
（従来の`data/`ルート・最後に登録 → `divided/0001`・最初に登録に変更、
データ行は`divided/0002`以降にずれます）。Invoiceモード・
Excelインボイスモード向けのテンプレートは、本リリースの変更による
影響を受けません。

### テスト

- `tests/test_smarttable_workflow_integration.py`（新規）:
  無改修のInvoiceモード向け`custom_dataset_function`をSmartTableモードで
  実行するエンドツーエンドテスト。登録順序、`rawfiles`から行CSVが
  除外されていること、行CSVが`raw` / `nonshared_raw`にコピーされない
  ことを検証
- `tests/test_smarttable_rawfile_deprecation.py`（新規）:
  `smarttable_rowfile`非推奨エイリアスと`rawfiles[0]`フォールバック
  削除の回帰テスト
- `tests/test_smarttable_checker.py`・`tests/test_generate_folder_paths_iterator.py`・
  `tests/test_smarttable_file_copier.py`および関連するprocessor/context
  テストを、新しい`rawfiles` / `smarttable_rawfile`構造に合わせて更新
- `tests/test_invoice_metadata.py`・`tests/test_invoice.py`・
  `tests/test_invoice_smarttable.py`を`metadata-def.json`必須化の挙動に
  合わせて更新
- `tests/graph/test_renderer_linear_formatting.py`・
  `tests/graph/test_models.py`・`tests/graph/test_renderer_tick_format.py`・
  `tests/graph/test_csv2graph_helpers.py`・`tests/test_cli.py`・
  `tests/test_csv2graph_unit.py`: 目盛りフォーマットの値範囲、
  フォーマッタ種別の選択、オフセットのフォントサイズ、目盛り数の上限、
  従来表記の回帰、単位の合成、APIの伝播、CLIバリデーションを検証
- `tests/graph/test_matplotlib_renderer.py`・
  `tests/graph/test_graph_legend_policy.py`（プロパティベース）・
  `tests/graph/test_config.py`・`tests/graph/test_renderers.py`・
  `tests/test_cli.py`: 凡例配置ポリシーの境界値解決、プロット領域の維持、
  `legend_ncol`、Plotly側の凡例挙動、CLIバリデーションを検証

---

## v1.6.4 (2026-06-03)

!!! info "参照"
    - 主な課題: [#479](https://github.com/nims-mdpf/rdetoolkit/issues/479), [#484](https://github.com/nims-mdpf/rdetoolkit/issues/484)
    - プルリクエスト: [#485](https://github.com/nims-mdpf/rdetoolkit/pull/485), [#486](https://github.com/nims-mdpf/rdetoolkit/pull/486)

#### ハイライト
- SmartTableのデータ登録順序を修正し、RDEがテーブル行順にタイルを登録するよう修正（`data/divided/0001..N`を先に、`data/`ルートを最後に登録）
- CLIモジュールおよびテストから`click`の直接importをすべて除去し、最小限の環境で発生していた`ModuleNotFoundError`を解消

### バグ修正

#### SmartTableデータ登録順序の修正 (Issue #479)

**問題**: `SmartTableChecker.parse()`が`raw_files`を誤った順序で組み立てていたため、RDEがデータタイルをテーブル行順以外の順序で登録していました。

**修正内容**:

- `src/rdetoolkit/impl/input_controller.py`の`raw_files`順序をRDE登録順序（`data/divided/0001..N`を先に、`data/`ルート（index 0）を最後）に修正
- `save_table_file=True`時: SmartTableファイルを`data/`ルートに配置（最後に登録）、行データを`data/divided/0001+`にテーブル行順で配置
- `save_table_file=False`時（デフォルト）: 最終行データを`data/`ルートに配置し、それ以前の行を`data/divided/0001+`に配置することで、すべての行がテーブル行順に登録される
- 登録順序とインデックスマッピングを説明する詳細なdocstringを追加

#### CLIのclick直接依存除去 (Issue #484)

**問題**: CLIモジュールが`click`を直接importしており、`pyproject.toml`に未宣言の暗黙的な依存が存在していました。最小限の環境では`ModuleNotFoundError: No module named 'click'`が発生していました。また、CLIのエラー出力に内部例外の詳細が露出していました。

**修正内容**:

- `src/rdetoolkit/cli/app.py`および`src/rdetoolkit/cli/__init__.py`から`import click`をすべて除去
- `click.ClickException`を`typer.BadParameter` / `typer.Exit(code=1)`に置き換え
- `click.Group`のisinstance検査を`Any`による型チェックに変更
- テストの更新: `click.Abort`→`typer.Abort`、`click.termui.strip_ansi`→`re.sub`、`runner.isolated_filesystem()`→`tempfile.TemporaryDirectory()`
- CLIのrunコマンドエラー出力を修正し、内部例外の詳細をユーザーに露出しないよう改善

### テスト

- `tests/test_smarttable_checker.py`: 全順序アサーションを更新し、両`save_table_file`モードとエッジケースのパラメータ化テストを追加
- `tests/cmd/test_run.py`: click依存を除去し、`re.sub`でエラー出力アサーションを正規化
- `tests/test_cli.py`: clickのimportをすべて除去し、`typer.Abort`と`tempfile.TemporaryDirectory`を使用

### 移行 / 互換性

- 破壊的変更はありません。SmartTable登録順序の修正は以前の正しい動作を復元するものです。誤った順序に依存していたワークフローは動作確認を推奨します
- CLI内部エラーメッセージがサニタイズされ、例外の詳細はエンドユーザーに表示されなくなりました（ログには引き続き記録されます）

---

## v1.6.3 (2026-04-13)

!!! info "参照"
    - 主な課題: [#470](https://github.com/nims-mdpf/rdetoolkit/issues/470), [#473](https://github.com/nims-mdpf/rdetoolkit/issues/473)
    - プルリクエスト: [#474](https://github.com/nims-mdpf/rdetoolkit/pull/474), [#475](https://github.com/nims-mdpf/rdetoolkit/pull/475)

#### ハイライト
- SmartTableで新規試料を登録する際に`sampleId`が空文字`""`に設定され、サーバー側で「存在しない試料IDが指定されました」エラーが発生する問題を修正
- 大文字拡張子の画像ファイル（`.JPG`、`.JPEG`、`.PNG`）がcase-sensitiveなファイルシステム上でサムネイルフォルダにコピーされない問題を修正

### バグ修正

#### SmartTable新規試料登録時のsampleId修正 (Issue #470)

**問題**: SmartTableで新規試料を登録する際、`_clear_sample_for_new_registration()`が`sampleId`を空文字`""`に設定していました。サーバーはこれを存在しない試料IDへの参照と解釈し、「存在しない試料IDが指定されました」というエラーが発生していました。

**修正内容**:

- `src/rdetoolkit/processing/processors/invoice.py`の`_clear_sample_for_new_registration()`で`sampleId`を`""`ではなく`None`に設定するよう変更
- `None`が新規試料登録を意味し、空文字がサーバーエラーを引き起こすことをdocstringに明記
- 既存テストのアサーションを`== ""`から`is None`に修正
- 回帰テスト`test_new_sample_sampleid_is_none_not_empty_string__issue_470`を追加

#### サムネイルコピーでの大文字画像拡張子サポート (Issue #473)

**問題**: 大文字拡張子の画像ファイル（`.JPG`、`.JPEG`、`.PNG`）が`data/thumbnail`フォルダにコピーされていませんでした。Pythonの`glob.glob()`はOSのファイルシステムのcase-sensitivityに依存しており、Linux（ext4）やDockerコンテナ（case-sensitive）では小文字のみの拡張子リストに大文字拡張子がマッチしませんでした。macOS（APFS、デフォルトでcase-insensitive）では問題が発現しないため、開発時に検出が困難でした。

**修正内容**:

- `src/rdetoolkit/img2thumb.py`の`copy_images_to_thumbnail`関数で、`path.suffix.lower()`によるcase-insensitiveな拡張子判定に変更
- これまで対応対象に含まれていなかった`.tif`/`.tiff`を追加し、これらもcase-insensitiveに判定されるよう修正
- 単一ディレクトリスキャンによるcase-insensitive拡張子マッチングにリファクタリングし、効率を改善
- `tests/test_thumbnail.py`に大文字拡張子処理を検証するテストケース4件を追加
- `src/rdetoolkit/graph/renderers/plotly_renderer.py`の既存mypy型エラーを修正（Issue外）

### テスト

- `tests/processing/processors/test_invoice_smarttable.py`: アサーション更新およびIssue #470の回帰テストを追加
- `tests/test_smarttable_invoice_initializer.py`: アサーションを`== ""`から`is None`に更新
- `tests/test_thumbnail.py`: 大文字拡張子処理のテストケース4件を追加

### 移行 / 互換性

- `_clear_sample_for_new_registration()`後の`sampleId`が空文字`""`から`None`に変更されます。これはRDEサーバーでの新規試料登録に必要な正しい動作です
- サムネイルコピーが大文字画像拡張子（`.JPG`、`.JPEG`、`.PNG`等）と`.tif`/`.tiff`形式をサポートするようになりました。case-sensitiveなファイルシステムで以前無視されていたファイルもコピーされます。ユーザーの対応は不要です

---

## v1.6.2 (2026-03-16)

!!! info "参照"
    - 主な課題: [#455](https://github.com/nims-mdpf/rdetoolkit/issues/455), [#462](https://github.com/nims-mdpf/rdetoolkit/issues/462)
    - プルリクエスト: [#457](https://github.com/nims-mdpf/rdetoolkit/pull/457), [#465](https://github.com/nims-mdpf/rdetoolkit/pull/465)

#### ハイライト
- SmartTableモードで`sample/names`のみを指定して新規試料を登録しようとした場合に、元のinvoice.jsonのダミー試料`sampleId`が黙って残る問題を修正
- SmartTableの`inputdata`列で指定したファイルがzip内に存在しない場合、汎用エラーではなく行番号・列名・ファイル名を含む具体的なエラーメッセージを表示するよう改善

### バグ修正

#### SmartTableのダミー試料sampleId継承防止 (Issue #455)

**問題**: SmartTableの行で`sample/names`を指定し、`sample/sampleId`を省略した場合、送り状画面で選択したダミー参照試料の`sampleId`がそのまま出力結果に残っていました。ユーザーは新規試料として登録したいのに、既存参照試料に紐づいたような結果になっていました。

**修正内容**:

- `SmartTableInvoiceInitializer._apply_smarttable_row()`を2パス方式に変更し、CSV列の走査で`sample/names`の有無と`sample/sampleId`の値有無を先に判定するようにしました
- 条件に合致する場合、CSV値の適用前に`_clear_sample_for_new_registration()`を呼び出してダミー試料フィールドをクリアします
- クリア対象フィールド:
    - `sample.sampleId` → 空文字
    - `sample.description` / `sample.composition` / `sample.referenceUrl` → null
    - `sample.generalAttributes[*].value` / `sample.specificAttributes[*].value` → null（構造は維持）
- `sample.ownerId`はIssue #389のルールどおり`basic.dataOwnerId`の継承に委ねており、今回の修正では変更していません

#### SmartTableのzip内ファイル参照エラーの改善 (Issue #462)

**問題**: SmartTableの`inputdata`列に指定したファイルがアップロードされたzipファイル内に存在しない場合、後段の処理で汎用的な「Error: ERROR: failed in data processing」が表示され、登録者がどのファイルが不足しているか特定できませんでした。

**修正内容**:

- `SmartTableFile.generate_row_csvs_with_file_mapping()`で`inputdata...`列の参照ファイルを全行にわたって検証するよう変更
- zip内に存在しない参照を検出した場合、`StructuredError`を送出し、SmartTable上の行番号・列名・basenameを含む具体的なメッセージを表示
- `job.failed`にはbasenameのみを含む短い文面（先頭の代表例1件）を記載し、全件の詳細はloggerに出力
- `StructuredError`を汎用メッセージで再ラップしないようにし、利用者に具体的な原因が伝わるよう改善

**エラーメッセージ例**:

`job.failed`:
```text
ErrorCode=1
ErrorMessage=SmartTable row 3 references missing file in zip: inputdata1=doc1.txt
```

ログ出力（複数不一致時）:
```text
SmartTable references files missing from the uploaded zip:
row 3: inputdata1=doc1.txt
row 4: inputdata1=doc2.txt
row 5: inputdata1=doc3.txt
```

### テスト

- `tests/test_smarttable_invoice_initializer.py`: TC-EP-005〜009, TC-BV-004/005を追加
- `tests/processing/processors/test_invoice_smarttable.py`: 結合回帰テスト4件を追加
- `tests/test_smarttable_file.py`: 不足ファイル1件/複数件の`StructuredError`、SmartTable行番号変換、制御文字エスケープの回帰テストを追加

### ドキュメント

- SmartTableドキュメント（日英）に試料フィールドの自動クリアルールを追記

### 移行 / 互換性

- これまで暗黙的に元invoice.jsonの`sampleId`を継承する運用をしていた場合、v1.6.2から挙動が変わります。`sample/names`のみを指定した行では、ダミー試料のフィールドがクリアされ新規試料として扱われます
- `sample/sampleId`を明示的に指定している行は、従来どおり指定値が維持されます
- Issue #389で導入した`sample.ownerId`の`basic.dataOwnerId`自動設定は影響を受けません
- SmartTableの`inputdata`列でzip内に存在しないファイルを参照した場合、従来の汎用エラーではなく具体的な行番号・列名・ファイル名を含むエラーが表示されます。エラーハンドリングの変更はありません

---

## v1.6.1 (2026-03-10)

!!! info "参照"
    - 主な課題: [#427](https://github.com/nims-mdpf/rdetoolkit/issues/427), [#429](https://github.com/nims-mdpf/rdetoolkit/issues/429)
    - プルリクエスト: [#433](https://github.com/nims-mdpf/rdetoolkit/pull/433)

#### ハイライト
- `chardet.universaldetector`の内部モジュールパスへの依存を除去し、公開APIに移行（Python 3.14 + chardet>=7.0での互換性を確保）
- SmartTableのカスタムフィールド型キャストで、スキーマ未定義フィールドが暗黙的にstringにフォールバックしていた問題を修正

### バグ修正

#### chardet公開API移行 (Issue #427)

**問題**: Python 3.14 + chardet>=7.0 環境で`chardet.universaldetector.UniversalDetector`の内部モジュールパスが利用できなくなり、インポートエラーが発生していました。

**修正内容**:

- `_ensure_universal_detector()`関数（`chardet.universaldetector.UniversalDetector`内部モジュールパスに依存）を削除
- `CharDecEncoding.__detect()`を`chardet.detect(bytes)`公開APIを使用するよう書き換え
- 既読バイトデータの再利用により二重ファイルI/Oを回避
- `encoding=None`ブランチをカバーするテスト`test_detect_encoding_none_from_chardet`を追加

#### SmartTableスキーマキャストエラーの厳格化 (Issue #429)

**問題**: SmartTableのカスタムフィールドで、スキーマに未定義のフィールドや型情報が欠落しているフィールドが、エラーなくstringにフォールバックしていました。

**修正内容**:

- `SmartTableInvoiceInitializer`の`custom/...`フィールドスキーマ解決を`custom`セクションのみを検索するよう厳格化
- スキーマ未定義または型情報欠落の`custom`フィールドに対して即座に`StructuredError`を発生（暗黙的なstringフォールバックを廃止）
- キャストエラーメッセージにソーススキーマファイルを明示:
    - `custom`フィールド: `"...does not match the type defined in invoice.schema.json (expected: number)."`
    - `meta`フィールド: `"...does not match the type defined in metadata-def.json (expected: string)."`
- `invoicefile._invoice`のキャスト失敗メッセージを同一フォーマットに統一
- 包括的な回帰テストとプロパティベーステストを追加

### テスト

- `test_detect_encoding_none_from_chardet`: chardet検出でencodingがNoneを返すケースのカバレッジ追加
- `tests/test_smarttable_invoice_initializer_issue_429.py`: SmartTableカスタムフィールド型キャストの回帰テスト
- `tests/property/test_smarttable_invoice_initializer_issue_429.py`: プロパティベーステスト

---

## v1.6.0 (2026-02-18)

!!! warning "破壊的変更"
    このリリースではPython 3.9のサポートが終了しました。最小Pythonバージョンは **3.10以上** です。

!!! info "参照"
    - 主な課題: [#351](https://github.com/nims-mdpf/rdetoolkit/issues/351), [#363](https://github.com/nims-mdpf/rdetoolkit/issues/363), [#371](https://github.com/nims-mdpf/rdetoolkit/issues/371), [#380](https://github.com/nims-mdpf/rdetoolkit/issues/380)

### 破壊的変更: Python 3.9サポート終了

#### 概要
rdetoolkit v1.6.0からPython 3.9のサポートが削除されました。サポートされる最小Pythonバージョンは **3.10** です。

#### 理由
- **サポート終了**: Python 3.9は **2025年10月31日** にEnd of Lifeを迎えました
- **セキュリティ**: サポート継続はメンテナンスとセキュリティのリスクを増大させます
- **モダン化**: Python 3.10以上では、改善された型ヒント機能、より良いパフォーマンス、言語拡張が提供されます

#### 影響
- **Python 3.9ユーザー**: `pip install rdetoolkit` は、Python 3.9で利用可能な最後の互換バージョンに自動的に解決されます（現時点では **v1.5.3**）
- **CI/CDパイプライン**: GitHub ActionsとtoxはPython 3.9でのテストを行わなくなりました
- **PyPIメタデータ**: パッケージメタデータからPython 3.9分類子が削除されました

#### 移行オプション

**オプション1: Pythonのアップグレード（推奨）**
```bash
# Python 3.10以上をインストール
# その後、rdetoolkitを再インストール
pip install --upgrade rdetoolkit
```

サポート対象バージョン: Python 3.10, 3.11, 3.12, 3.13, 3.14

**オプション2: 最後の互換バージョンに固定**
```bash
# Python 3.9で利用可能な最後の互換バージョンを使用（現時点では v1.5.3）
pip install "rdetoolkit<1.6.0"
```

!!! warning
    最後の互換バージョン（現時点では v1.5.3）に固定すると、v1.6.0以降の新機能、バグ修正、セキュリティ更新を受け取れません。

Pythonバージョンサポートのライフサイクルに関する詳細は、以下を参照してください: [https://endoflife.date/python](https://endoflife.date/python)

---

### 技術的な変更

#### パッケージメタデータ
- `pyproject.toml`の`requires-python`を`>=3.10`に更新
- `Programming Language :: Python :: 3.9`分類子を削除
- ruff設定をPython 3.10ターゲットに更新（`target-version = "py310"`）

#### CI/CDパイプライン
- GitHub Actionsワークフロー（`pypi-release.yml`、`docs-ci.yml`）からPython 3.9を削除
- tox設定をPython 3.10-3.14環境のみをテストするように更新
- `tox.ini`からすべての`py39-*`テスト環境セクションを削除

#### コードクリーンアップ
- Python 3.9互換性コードとバージョン分岐を削除:
  - `__init__.py`、`result.py`、`command.py`の`sys.version_info`チェック
  - バージョン固有のdataclassパラメータ処理（`_DATACLASS_KWARGS`）
  - 条件付き`slots=True`ロジック（現在は常に有効）
- Python 3.10以上の組み込み型ヒントを使用するように最適化:
  - `typing`モジュールから`Never`、`ParamSpec`、`TypeAlias`（`typing_extensions`ではなく）
  - ネイティブユニオン構文（`X | Y`）を使用した型注釈の簡素化

#### ドキュメント
- インストールドキュメント（英語版・日本語版）をPython 3.10以上の要件を反映するように更新
- 使用ドキュメント（CLI、クイックスタート、検証、オブジェクトストレージ）をPython 3.10以上を指定するように更新
- 開発ドキュメントからPython 3.9への言及を削除
- README.mdの非推奨通知をv1.6.0での削除を反映するように調整

#### 依存関係
- Python 3.10以上の制約でロックファイル（`uv.lock`、`requirements.lock`、`requirements-dev.lock`）を再生成
- Python 3.9固有のパッケージwheelとマーカーを2,986行削除
- `rdetoolkit`から`pytz`および`types-pytz`の直接依存を削除し、全てのタイムゾーン処理を`datetime.timezone.utc`に移行 ([#375](https://github.com/nims-mdpf/rdetoolkit/issues/375))

---

### 新機能

#### invoice.json生成機能 (Issue #371)

invoice.schema.jsonから直接invoice.jsonを生成するAPI・CLI機能を追加しました。

**API使用例**
```python
from rdetoolkit.invoice_generator import generate_invoice_from_schema

# すべてのフィールドとデフォルト値を含めてファイル出力
invoice_data = generate_invoice_from_schema(
    schema_path="tasksupport/invoice.schema.json",
    output_path="invoice/invoice.json",
    fill_defaults=True,
    required_only=False,
)

# 必須フィールドのみ、ファイル出力なしで辞書を取得
invoice_data = generate_invoice_from_schema(
    schema_path="tasksupport/invoice.schema.json",
    fill_defaults=False,
    required_only=True,
)
```

**CLI使用例**
```bash
# 基本的な使用 - カレントディレクトリにinvoice.jsonを生成
rdetoolkit gen-invoice tasksupport/invoice.schema.json

# 出力先を指定
rdetoolkit gen-invoice tasksupport/invoice.schema.json -o container/data/invoice/invoice.json

# 必須フィールドのみ
rdetoolkit gen-invoice tasksupport/invoice.schema.json --required-only

# コンパクトなフォーマット
rdetoolkit gen-invoice tasksupport/invoice.schema.json --format compact
```

**デフォルト値の優先順位**
1. スキーマの`default`フィールド
2. スキーマの`examples`の最初の項目
3. 型に基づくデフォルト値: string→"", number→0.0, integer→0, boolean→false

---

#### Result型の拡張: unwrap_or_elseメソッド (Issue #363)

Result型に`unwrap_or_else`メソッドを追加しました。失敗時にエラーを引数として受け取るデフォルト値生成関数を呼び出します。

```python
from rdetoolkit.result import Success, Failure

# Success: 値をそのまま返す（default_fnは呼ばれない）
result = Success(42)
value = result.unwrap_or_else(lambda e: 0)  # 42

# Failure: default_fnを呼び出す
result = Failure(ValueError("error"))
value = result.unwrap_or_else(lambda e: -1)  # -1
```

---

#### AIコーディングアシスタント向けエージェントガイド (Issue #380)

AIコーディングアシスタント（Claude Code、GitHub Copilot、Cursor等）向けの組み込みガイドを追加しました。

**機能**
- `rdetoolkit.agent_guide()`: ガイドテキストを取得する関数
- `rdetoolkit agent-guide`: CLIコマンドでガイドを表示

**使用例**
```python
import rdetoolkit

# エージェントガイドを取得
guide = rdetoolkit.agent_guide()
print(guide)
```

```bash
# CLIからガイドを表示
rdetoolkit agent-guide
```

---

#### AIコーディングアシスタント向けAgent Skills

AIコーディングアシスタント（Claude Code等）がRDE構造化プログラムの開発をcontextual guidanceとしてサポートする Agent Skills（`.agents/SKILL.md`）を追加しました。

**既存のAgent Guide（`_agent/`）との違い**

| 項目 | Agent Guide (`_agent/`) | Agent Skills (`.agents/`) |
|------|-------------------------|---------------------------|
| 配布方法 | パッケージ同梱（pip install後に利用可能） | ソースリポジトリ内（開発時に自動認識） |
| アクセス方法 | `rdetoolkit.agent_guide()` API / CLI | Claude Codeが自動検出・適用 |
| 用途 | 汎用的なエージェントガイド | 開発セッション中のcontextual guidance |

**構成**

```
.agents/
├── SKILL.md                    # エントリポイント（アクティベーショントリガー定義）
└── references/
    ├── preferred-apis.md       # fileops / csv2graph API詳細
    ├── cli-workflow.md         # CLI実行順序ガイド
    ├── config.md               # 設定ファイル仕様（YAML/TOML）
    └── modes.md                # 5モード詳細リファレンス
```

**主要な機能**

- エンコーディング安全なファイルI/O（`rdetoolkit.fileops`）の必須使用ガイダンス
- 5つの処理モード（Invoice / ExcelInvoice / SmartTableInvoice / MultiDataTile / RDEFormat）の選択フローチャート
- CLIテンプレート編集・バリデーションの正しい実行順序ガイド
- `rdeconfig.yaml` / `pyproject.toml` 設定ファイル仕様リファレンス
- よくある間違いと修正方法のトラブルシューティング表

---

#### csv2graphモジュールのリファクタリング

csv2graphモジュールをモジュール性とテスト可能性の観点から大幅にリファクタリングしました。

- dataclass（`MatplotlibArtifact`、`NormalizedColumns`、`RenderCollections`）を`models.py`に抽出
- 内部ヘルパー関数を適切なモジュールに分離（`config.py`、`normalizers.py`等）
- レンダリング調整レイヤーとして`strategies/render_coordinator.py`を新設
- csv2graph.pyを662行から512行に削減（22.7%削減）
- 100%のAPI後方互換性を維持

---

#### dataclassのメモリ効率改善

Python 3.9サポートの終了に伴い、`rde2types.py`の全13個のdataclassに`slots=True`を有効化しました。これによりインスタンスあたりのメモリ使用量が削減され、属性アクセスのパフォーマンスが向上します。

---

### テスト
Python 3.10-3.14でのすべてのコアテストが正常に通過:
- **ユニットテスト**: 1,603通過
- **品質チェック**: ruff、mypy、pytestすべて通過
- **統合テスト**: すべてのワークフローで検証済み

---

## v1.5.3 (2026-02-03)

!!! info "参照"
    - 主な課題: [#389](https://github.com/nims-mdpf/rdetoolkit/issues/389), [#398](https://github.com/nims-mdpf/rdetoolkit/issues/398), [#399](https://github.com/nims-mdpf/rdetoolkit/issues/399)

#### ハイライト
- SmartTableモードでの試料登録時に`sample.ownerId`が`basic.dataOwnerId`に自動設定されるよう修正。CSVで明示的に指定された場合はその値を優先
- `check_exist_rawfiles`のエラーメッセージを改善し、欠損しているすべてのrawファイルをアルファベット順で報告
- `invoicefile.py`の古いTODOコメント削除、`mapping_rules`パラメータが無視されていたバグ修正、docstringのタイポ修正

---

### SmartTable sample.ownerId自動設定 (Issue #389)

#### 不具合修正
- **問題**: SmartTableモードで試料を新規登録する際、`sample.ownerId`が送状画面で選択した仮試料の試料管理者IDのままとなり、データ登録者のIDに更新されませんでした。これにより：
  - 新規登録の試料管理者がデータ登録者ではない状況が発生
  - 試料管理者が研究チームに所属していない場合、登録時にエラーが発生

- **解決策**: `SmartTableInvoiceInitializer._apply_smarttable_row`メソッドに`sample.ownerId`の自動設定機能を追加

#### 優先順位ルール

| ケース | 動作 |
|-------|------|
| SmartTableに`sample/ownerId`が**指定あり** | CSVの値を使用（ユーザー意図を尊重） |
| SmartTableに`sample/ownerId`が**指定なし/空** | `basic.dataOwnerId`を使用 |
| `basic.dataOwnerId`も欠損 | 警告ログを出力し、元の値を保持 |

#### 実装内容
- `_set_sample_owner_id`ヘルパーメソッドを追加
- CSVで`sample/ownerId`が明示的に指定されているかを追跡する`csv_has_sample_owner_id`フラグを追加
- 新規テストケースを追加（エッジケース、優先順位検証を含む）

---

### check_exist_rawfilesエラーメッセージ改善 (Issue #398)

#### 不具合修正
- **問題**: `check_exist_rawfiles`関数は`.pop()`を使用して欠損ファイルを1つだけ報告していました。このため：
  - 複数のrawファイルが欠損している場合、ユーザーは繰り返し実行しないとすべての欠損ファイル名を知ることができませんでした
  - setの順序に依存するためエラーメッセージが実行ごとに変わり、ログ比較やスナップショットテストが不安定になりました

- **解決策**: `.pop()`から`sorted()`と`', '.join()`に変更し、すべての欠損ファイルをアルファベット順で報告するよう改善

#### エラーメッセージ例

```
# 以前: 1ファイルのみ報告（非決定的）
ERROR: raw file not found: file_b.dat

# 現在: すべてのファイルをアルファベット順で報告
ERROR: raw file not found: file_a.dat, file_b.dat, file_c.dat
```

---

### invoicefile.pyの品質改善 (Issue #399)

#### 不具合修正
- **古いTODOコメントの削除**: v0.1.6時代の`# [TODO] Correction of type definitions in version 0.1.6`を削除
- **mapping_rulesパラメータのバグ修正**: `get_apply_rules_obj`メソッドで`mapping_rules`パラメータが無視され、常に`self.rules`が使用されていた問題を修正
- **docstringタイポ修正**: `check_exist_rawfiles`関数のRaisesセクションで`tructuredError`を`StructuredError`に修正

---

### 移行 / 互換性

#### SmartTable sample.ownerId
- **後方互換**: CSVで`sample/ownerId`を指定していないワークフローは自動的に`basic.dataOwnerId`が使用されます
- **明示的な指定**: CSVで`sample/ownerId`を指定していた場合、その値が引き続き優先されます
- **リンク登録**: `sample.ownerId`は設定されますが、リンク登録では使用されません（安全策として常に設定）

#### エラーメッセージ
- **エラー文字列の変更**: `check_exist_rawfiles`のエラーメッセージ形式が変更されました。文字列比較テストを行っている場合は更新が必要です
- **機能的な互換性**: 動作は後方互換です

#### invoicefile.py
- **後方互換**: 変更は内部的な品質改善であり、APIの互換性に影響はありません

---

#### 既知の問題
- 現時点で報告されている既知の問題はありません。

---

## v1.5.2 (2026-01-27)

!!! info "参照"
    - 主な課題: [#358](https://github.com/nims-mdpf/rdetoolkit/issues/358), [#359](https://github.com/nims-mdpf/rdetoolkit/issues/359), [#360](https://github.com/nims-mdpf/rdetoolkit/issues/360), [#361](https://github.com/nims-mdpf/rdetoolkit/issues/361), [#362](https://github.com/nims-mdpf/rdetoolkit/issues/362), [#370](https://github.com/nims-mdpf/rdetoolkit/issues/370), [#372](https://github.com/nims-mdpf/rdetoolkit/issues/372), [#373](https://github.com/nims-mdpf/rdetoolkit/issues/373), [#381](https://github.com/nims-mdpf/rdetoolkit/issues/381), [#382](https://github.com/nims-mdpf/rdetoolkit/issues/382)

#### ハイライト
- CI/CDパイプライン統合のためのCLI `validate`コマンド終了コード（0/1/2）の標準化
- `metadata-def.json`検証で正しいPydanticモデル（`MetadataDefinitionValidator`）を使用するよう修正
- 設定エラーメッセージの改善（ファイルパス、行/列情報、ドキュメントリンクを含む詳細なコンテキスト）
- v2.0での削除タイムラインを明記したPython 3.9非推奨警告の追加
- 5モジュールにわたる75テストを含むHypothesis Property-Based Testing（PBT）インフラの導入

---

### CLI Validate終了コード標準化 (Issue #362, #381)

#### 機能強化
- **終了コード標準化**: CI/CD統合のための一貫した終了コードを実装：
  - 終了コード 0: すべての検証に成功
  - 終了コード 1: 検証失敗（データ/スキーマの問題）
  - 終了コード 2: 使用/設定エラー（無効な引数、ファイル未検出など）
- **バグ修正**: `typer.Exit`が`except Exception`ハンドラで誤ってキャッチされ、「Internal error during validation:」という誤ったメッセージが表示される問題を修正
- **CLIヘルプ更新**: すべてのvalidateサブコマンドのdocstringに終了コードドキュメントを追加
- **ユーザードキュメント**: GitHub Actions、GitLab CI、シェルスクリプト向けのCI/CD統合例を追加

#### 使用例

```bash
# CI/CDパイプライン例
rdetoolkit validate --all ./data

if [ $? -eq 0 ]; then
    echo "検証成功"
elif [ $? -eq 1 ]; then
    echo "検証失敗 - 出力を確認してください"
    exit 1
elif [ $? -eq 2 ]; then
    echo "コマンドエラー - 引数を確認してください"
    exit 2
fi
```

---

### メタデータ定義検証の修正 (Issue #382)

#### 機能強化
- **新Pydanticモデル**: `metadata-def.json`スキーマ検証用の`MetadataDefEntry`と`MetadataDefinition`モデルを追加
  - 必須フィールド: `name.ja`, `name.en`, `schema.type`
  - オプションフィールド: `unit`, `description`, `uri`, `mode`, `order`, `originalName`
  - `extra="allow"`で未定義フィールド（例: `variable`）を無視
- **新バリデータ**: メタデータ定義ファイル検証用の`MetadataDefinitionValidator`クラスを追加
- **CLI修正**: `MetadataDefCommand`が誤った`MetadataValidator`ではなく`MetadataDefinitionValidator`を使用するよう更新

---

### 設定エラーメッセージの改善 (Issue #361)

#### 機能強化
- **ConfigError例外**: 包括的なエラー情報を含む新しいカスタム例外クラス：
  - 読み込みに失敗したファイルパス
  - パースエラー時の行/列情報（利用可能な場合）
  - スキーマエラー時のフィールド名と検証理由
  - 解決ガイダンスのためのドキュメントリンク
- **ファイル未検出**: `gen-config`コマンドのガイダンスを含む明確なエラーメッセージ
- **パースエラー**: YAML/TOML構文エラーに行/列情報を含む
- **検証エラー**: Pydantic検証エラーで特定のフィールド名と有効な値を表示

#### エラーメッセージ例

```python
# ファイル未検出
ConfigError: 設定ファイルが見つかりません: '/path/to/rdeconfig.yaml'
設定ファイルを作成するか、'rdetoolkit gen-config'で生成してください。
参照: https://nims-mdpf.github.io/rdetoolkit/usage/config/config/

# 行情報付きパースエラー
ConfigError: '/path/to/rdeconfig.yaml'のパースに失敗しました: 15行目でYAML構文エラー

# スキーマ検証エラー
ConfigError: '/path/to/rdeconfig.yaml'の設定が無効です:
'extended_mode'は['MultiDataTile', 'RDEFormat']のいずれかである必要があります。
```

---

### Python 3.9非推奨警告 (Issue #360)

#### 機能強化
- **DeprecationWarning**: Python 3.9環境でrdetoolkitをインポートした際に警告を表示
- **明確なタイムライン**: 警告メッセージでv2.0での削除を明記
- **セッション安全**: ノイズを避けるためセッションごとに1回のみ警告を表示
- **ドキュメント**: README、CHANGELOG、インストールドキュメント（英語/日本語）に非推奨通知を追加

#### 警告メッセージ

```
DeprecationWarning: Python 3.9のサポートは非推奨であり、rdetoolkit v2.0で削除されます。
Python 3.10以上にアップグレードしてください。
```

---

### Property-Based Testingインフラ導入 (Issue #372)

#### 機能強化
- **Hypothesisライブラリ**: 開発依存に`hypothesis>=6.102.0`を追加
- **テストディレクトリ**: 共有ストラテジーとプロファイル設定を含む`tests/property/`を作成
- **75のPBTテスト**（5モジュール）：
  - `graph.normalizers`（14テスト）: 列の正規化と検証
  - `graph.textutils`（20テスト）: ファイル名サニタイズ、テキスト変換
  - `graph.io.path_validator`（13テスト）: パス安全性検証
  - `rde2util.castval`（15テスト）: 型キャストとエラー処理
  - `validation`（10テスト）: インボイス検証の不変条件
- **CI統合**: 最適化されたCI実行のための`HYPOTHESIS_PROFILE: ci`環境変数を追加
- **Tox統合**: すべてのtox環境に`passenv = HYPOTHESIS_PROFILE`を追加

#### PBTテストの実行

```bash
# すべてのテストを実行（例ベース + プロパティベース）
tox -e py312-module

# プロパティベーステストのみ実行
pytest tests/property/ -v -m property

# CIプロファイルで実行（高速、例数削減）
HYPOTHESIS_PROFILE=ci pytest tests/property/ -v -m property
```

---

### ワークフロードキュメントの整合性修正 (Issue #370)

#### 機能強化
- **Docstring更新**: `workflows.run`のNoteセクションを実際の実装に合わせて更新
- **モード選択**: 実際のモード優先順位と許可される`extended_mode`値をドキュメント化
- **新テスト**: 優先順位と失敗処理をカバーする`_process_mode`のEP/BVテーブルとユニットテストを追加

---

### ドキュメント修正 (Issue #358, #359)

#### 修正
- **バッジURL**: READMEのバッジ（リリース、ライセンス、イシュートラッキング、ワークフロー）を`nims-dpfc`から`nims-mdpf`組織に更新
- **タイポ修正**: READMEと日本語ドキュメントの`display_messsage`を`display_message`に修正

---

### 依存関係の修正 (Issue #373)

#### 修正
- **pytz依存関係**: CI失敗を修正するためランタイム依存に`pytz>=2024.1`を追加
  - 根本原因: pandas 2.2がpytz依存を削除したが、`archive.py`とテストは依然としてpytzを直接インポート
  - 解決策: `pyproject.toml`に明示的なpytz依存を追加し、ロックファイルを再生成

---

### 移行 / 互換性

#### CLI Validate終了コード
- **終了コードの変更**: 内部エラーは一貫性のため終了コード2を返すようになりました（以前は3）
- **CIスクリプト**: 終了コード3をチェックしているスクリプトは終了コード2をチェックするよう更新が必要

#### メタデータ定義検証
- **後方互換**: 既存の有効な`metadata-def.json`ファイルは正しく検証されるようになります
- **エラーメッセージ**: 無効なメタデータ定義に対してより正確なエラーメッセージを表示

#### Python 3.9
- **非推奨のみ**: Python 3.9は引き続き動作しますが、非推奨警告が表示されます
- **必要なアクション**: rdetoolkit v2.0までにPython 3.10+へのアップグレードを計画してください

#### 設定エラー
- **後方互換**: ConfigErrorは新しい例外タイプですが、既存のエラー処理は引き続き動作します
- **デバッグ強化**: 設定に関する問題に対してより有益なエラーメッセージを提供

---

#### 既知の問題
- 現時点で報告されている既知の問題はありません。

---

## v1.5.1 (2026-01-21)

!!! info "参照"
    - 主な課題: [#207](https://github.com/nims-mdpf/rdetoolkit/issues/207), [#210](https://github.com/nims-mdpf/rdetoolkit/issues/210)

#### ハイライト
- SmartTableモードで行データに直接アクセスできる`smarttable_row_data`プロパティを`RdeDatasetPaths`に追加。ユーザーがCSVファイルを手動で読み込み・解析する必要がなくなりました
- `metadata.json`の`variable`配列内にある`_feature`フラグ付き項目を配列形式（`[A,B,C]`）で説明欄に転記する機能を追加
- 説明欄への自動転記を制御する`feature_description`設定フラグを追加

---

### SmartTable行データ直接アクセス (Issue #207)

#### 機能強化
- **新属性**: `RdeOutputResourcePath`データクラスに`smarttable_row_data: dict[str, Any] | None`を追加
- **新プロパティ**: ユーザーコールバックからアクセスできる`smarttable_row_data`プロパティを`RdeDatasetPaths`に追加
- **プロセッサ更新**: `SmartTableInvoiceInitializer`でCSVを解析し、行データをcontextに保存するよう変更
- **型スタブ**: IDE自動補完のための`.pyi`ファイルを更新
- **包括的テスト**: 新旧シグネチャをカバーするユニットテストと統合テストを追加

#### 使用例

**Before（既存の方法も引き続き動作）:**
```python
def custom_dataset(paths: RdeDatasetPaths):
    csv_path = paths.smarttable_rowfile
    if csv_path:
        df = pd.read_csv(csv_path)
        sample_name = df.iloc[0]["sample/name"]
```

**After（新しい改善されたAPI）:**
```python
def custom_dataset(paths: RdeDatasetPaths):
    row_data = paths.smarttable_row_data  # dict[str, Any] | None
    if row_data:
        sample_name = row_data.get("sample/name")
```

---

### variable配列のfeature説明欄転記対応 (Issue #210)

#### 機能強化
- **新ヘルパー関数**: `__collect_values_from_variable`で`variable`配列から指定キーの全値を収集
- **新ヘルパー関数**: `__format_description_entry`でフォーマット処理を共通化（DRY原則）
- **関数拡張**: `update_description_with_features`がvariable配列の検索に対応
  - `constant`の値が`variable`より優先（後方互換）
  - 複数値: `[A,B,C]`形式、単一値: 従来形式
- **新設定フラグ**: `SystemSettings`に`feature_description`ブール値を追加
  - デフォルト: `True`（後方互換）
  - 説明欄への自動転記を制御
  - `rdeconfig.yaml`または`pyproject.toml`で設定可能

#### 設定例

**rdeconfig.yaml:**
```yaml
system:
  feature_description: false  # 自動転記を無効化
```

**pyproject.toml:**
```toml
[tool.rdetoolkit.system]
feature_description = false
```

---

### 移行 / 互換性

#### SmartTable行データアクセス
- **後方互換**: 既存の`smarttable_rowfile`パスアクセスは引き続き動作
- **段階的移行**: 旧方式（ファイルパス）と新方式（dict）の両方が共存可能
- **非SmartTableモード**: SmartTableモード以外では`smarttable_row_data`は`None`を返す

#### variable配列のfeature対応
- **後方互換**: 既存のconstantのみのfeature動作は変更なし
- **優先規則**: `constant`の値は常に`variable`より優先
- **設定デフォルト**: `feature_description`は`True`がデフォルトで、既存の動作を維持
- **オプトアウト可能**: `feature_description: false`で自動転記を無効化

---

#### 既知の問題
- 現時点で報告されている既知の問題はありません。

---

## v1.5.0 (2026-01-09)

!!! info "参照"
    - 主な課題: [#3](https://github.com/nims-mdpf/rdetoolkit/issues/3), [#247](https://github.com/nims-mdpf/rdetoolkit/issues/247), [#249](https://github.com/nims-mdpf/rdetoolkit/issues/249), [#262](https://github.com/nims-mdpf/rdetoolkit/issues/262), [#301](https://github.com/nims-mdpf/rdetoolkit/issues/301), [#323](https://github.com/nims-mdpf/rdetoolkit/issues/323), [#324](https://github.com/nims-mdpf/rdetoolkit/issues/324), [#325](https://github.com/nims-mdpf/rdetoolkit/issues/325), [#326](https://github.com/nims-mdpf/rdetoolkit/issues/326), [#327](https://github.com/nims-mdpf/rdetoolkit/issues/327), [#328](https://github.com/nims-mdpf/rdetoolkit/issues/328), [#329](https://github.com/nims-mdpf/rdetoolkit/issues/329), [#330](https://github.com/nims-mdpf/rdetoolkit/issues/330), [#333](https://github.com/nims-mdpf/rdetoolkit/issues/333), [#334](https://github.com/nims-mdpf/rdetoolkit/issues/334), [#335](https://github.com/nims-mdpf/rdetoolkit/issues/335), [#336](https://github.com/nims-mdpf/rdetoolkit/issues/336), [#337](https://github.com/nims-mdpf/rdetoolkit/issues/337), [#338](https://github.com/nims-mdpf/rdetoolkit/issues/338), [#341](https://github.com/nims-mdpf/rdetoolkit/issues/341)

#### ハイライト
- 例外を使用しない明示的で型安全なエラーハンドリングのためのResult型パターン(`Result[T, E]`)を導入
- システムログファイル名が静的な`rdesys.log`からタイムスタンプ付き(`rdesys_YYYYMMDD_HHMMSS.log`)に変更され、実行ごとのログ管理が可能になり、並行実行や連続実行時のログ衝突を防止
- CLIをTyperに刷新し、`validate`サブコマンド、`rdetoolkit run`、`init`のテンプレートパス指定を追加しつつ`python -m rdetoolkit`互換を維持
- コア/ワークフロー/CLI/グラフの遅延import化で起動負荷を軽減し、重い依存を必要時にのみロード
- `structured`への`invoice.json`保存（任意）とMagic Variable拡張、Python 3.14公式対応を追加

---

### Result型パターン (Issue #334)

#### 機能強化
- **新しいResultモジュール** (`rdetoolkit.result`):
  - `Success[T]`: 値を持つ成功結果のためのイミュータブルなfrozen dataclass
  - `Failure[E]`: エラーを持つ失敗結果のためのイミュータブルなfrozen dataclass
  - `Result[T, E]`: `Success[T] | Failure[E]`の型エイリアス
  - `try_result`デコレータ: 例外ベースの関数をResult返却関数に変換
  - `TypeVar`と`ParamSpec`による完全なジェネリック型サポートで型安全性を実現
  - 関数型メソッド: `is_success()`, `map()`, `unwrap()`
- **Resultベースのワークフロー関数**:
  - `check_files_result()`: 明示的なResult型によるファイル分類
  - `Result[tuple[RawFiles, Path | None, Path | None], StructuredError]`を返却
- **Resultベースのモード処理関数**:
  - `invoice_mode_process_result()`: Result型によるインボイス処理
  - `Result[WorkflowExecutionStatus, Exception]`を返却
- **型スタブ**: IDE自動補完と型チェックのための完全な`.pyi`ファイル
- **ドキュメント**: 英語と日本語の包括的なAPIドキュメント(`docs/api/result.en.md`, `docs/api/result.ja.md`)
- **公開API**: `rdetoolkit.__init__.py`からResult型をエクスポートし、簡単にインポート可能
- **100%テストカバレッジ**: Resultモジュールの包括的な40ユニットテスト

#### 使用例

**Resultベースのエラーハンドリング:**
```python
from rdetoolkit.workflows import check_files_result

result = check_files_result(srcpaths, mode="invoice")
if result.is_success():
    raw_files, excel_path, smarttable_path = result.unwrap()
    # ファイル処理
else:
    error = result.error
    print(f"Error {error.ecode}: {error.emsg}")
```

**従来の例外ベース (引き続き動作):**
```python
from rdetoolkit.workflows import check_files

try:
    raw_files, excel_path, smarttable_path = check_files(srcpaths, mode="invoice")
except StructuredError as e:
    print(f"Error {e.ecode}: {e.emsg}")
```

---

### タイムスタンプ付きログファイル名 (Issue #341)

#### 機能強化
- ファイルシステムセーフなタイムスタンプ文字列を生成する`generate_log_timestamp()`ユーティリティ関数を追加
- 各ワークフロー実行でユニークなタイムスタンプ付きログファイルを生成するように`workflows.run()`を変更
- P2バグを修正: 同一プロセス内で`run()`を複数回呼び出した際のハンドラ蓄積問題
  - 根本原因: Loggerシングルトンが異なるファイル名の古いLazyFileHandlerを保持
  - 解決策: 新しいハンドラを追加する前に既存のLazyFileHandlerをクリア
  - 影響: 1実行=1ログファイルを保証し、ログのクロスコンタミネーションを防止
- 保守性向上のためカスタム`LazyFileHandler`を標準の`logging.FileHandler(delay=True)`に置き換え
- 新しいタイムスタンプ付きログファイル名パターンを参照するようにすべてのドキュメントを更新

#### 利点
- **実行ごとの分離**: 各ワークフロー実行が個別のログファイルを作成し、ログの混在を防止
- **並行実行**: 複数のワークフローを同時実行してもログが衝突しない
- **比較が容易**: 手動で分離することなく、異なる実行のログを比較可能
- **監査の簡素化**: デバッグやコンプライアンスのために実行ごとのログを収集・アーカイブ
- **保守性の向上**: 標準ライブラリのFileHandlerは十分にテストされ、広く理解されている

---

### CLI刷新とバリデーション (Issue #247, #262, #337, #338)

#### 機能強化
- CLIをTyperへ移行し遅延import化。`python -m rdetoolkit`の起動とコマンド名（`init`/`version`/`gen-config`/`make-excelinvoice`/`artifact`/`csv2graph`）を維持
- `rdetoolkit run <module_or_file::attr>`を追加し、動的関数ロード、クラス/呼び出し可能オブジェクトの除外、2引数受け取り可否の検証を実装
- `rdetoolkit validate`コマンド（`invoice-schema`/`invoice`/`metadata-def`/`metadata`/`all`）を追加し、`--format text|json`、`--quiet`、`--strict/--no-strict`、終了コード（0/1/2/3）を提供
- `init`テンプレートパスオプション（`--entry-point`/`--modules`/`--tasksupport`/`--inputdata`/`--other`）を追加し、`pyproject.toml`/`rdeconfig.yaml`に保存

#### Initテンプレートパスオプション詳細 (Issue #262)

`rdetoolkit init`コマンドにテンプレートパスオプションを追加し、カスタムテンプレートからプロジェクトを初期化できるようになりました。

**想定用途**:

- よく使う機能をまとめたファイル群を`modules/`フォルダに配置した状態で初期化
- `main.py`を好みの形式でカスタマイズ
- いつも使う設定ファイルをテンプレートとして初期化
- 独自のオブジェクト指向スクリプトのひな形を指定

**追加されたオプション**:

- `--entry-point`: container/ディレクトリにエントリーポイント（.pyファイル）を配置
- `--modules`: container/modules/ディレクトリにモジュールを配置（フォルダ指定でサブディレクトリ含む）
- `--tasksupport`: tasksupport/ディレクトリに設定ファイルを配置（フォルダ指定でサブディレクトリ含む）
- `--inputdata`: container/data/inputdata/ディレクトリに入力データを配置（フォルダ指定でサブディレクトリ含む）
- `--other`: container/ディレクトリにその他のファイルを配置（フォルダ指定でサブディレクトリ含む）

**設定の永続化**:

- CLI指定されたパスは`pyproject.toml`または`rdeconfig.yaml(yml)`に自動保存
- 設定ファイルが存在しない場合は`pyproject.toml`を自動生成
- 既存の設定がある場合は上書き

**安全対策**:

- 自己コピー（同一パス）の検知とスキップ
- 不正パスや空文字のバリデーションとエラー報告

**設定ファイル例** (`pyproject.toml`):
```toml
[tool.rdetoolkit.init]
entry_point = "path/to/your/template/main.py"
modules = "path/to/your/template/modules/"
tasksupport = "path/to/your/template/config/"
inputdata = "path/to/your/template/inputdata/"
other = [
    "path/to/your/template/file1.txt",
    "path/to/your/template/dir2/"
]
```

**設定ファイル例** (`rdeconfig.yaml`):
```yaml
init:
  entry_point: "path/to/your/template/main.py"
  modules: "path/to/your/template/modules/"
  tasksupport: "path/to/your/template/config/"
  inputdata: "path/to/your/template/inputdata/"
  other:
    - "path/to/your/template/file1.txt"
    - "path/to/your/template/dir2/"
```

---

### 起動パフォーマンス改善 (Issue #323-330)

#### 機能強化
- `rdetoolkit`および`rdetoolkit.graph`で遅延エクスポートを導入し、未使用時の重いサブモジュール読み込みを回避
- インボイス/検証/エンコード、コアユーティリティ、ワークフロー、CLI、グラフレンダラーの重い依存を必要時のみロード
- 遅延importを行う対象ファイルで`PLC0415`を許可するRuffのper-file ignoreを追加

---

### 型安全性とリファクタ (Issue #333, #335, #336)

#### 機能強化
- `models.rde2types`の型エイリアスをNewType定義と検証付きパス型に刷新し、`FileGroup`/`ProcessedFileGroup`を追加
- 読み取り専用の入力を`Mapping`、変更を伴う入力を`MutableMapping`へ拡張し、`Validator.validate()`は`Mapping`を受け取り`dict`へ正規化
- `rde2util.castval`、インボイスシート処理、アーカイブ形式判定のif/elif連鎖をディスパッチテーブルへ置換し、互換性テストで挙動を維持

---

### ワークフロー/設定の拡張 (Issue #3, #301)

#### 機能強化
- `system.save_invoice_to_structured`（デフォルト`false`）と`StructuredInvoiceSaver`を追加し、サムネイル生成後に`structured`へ`invoice.json`を任意でコピー
- Magic Variableパターンを拡張：`${invoice:basic:*}`、`${invoice:custom:*}`、`${invoice:sample:names:*}`、`${metadata:constant:*}`。欠損時の警告と厳密な検証を追加

---

### ツール/プラットフォーム対応 (Issue #249)

#### 機能強化
- Python 3.14を公式サポートし、classifier/`tox`/CIのビルド・テストマトリクスを更新

---

### 移行 / 互換性

#### Result型パターン
- **後方互換性**: すべての元の例外ベース関数は変更なし
- **段階的な移行**: 両方のパターン(例外ベースとResultベース)が共存可能
- **委譲パターン**: 元の関数は内部的に`*_result()`バージョンに委譲
- **型安全性**: `isinstance(result, Failure)`を使用した型安全なエラーチェック
- **エラー情報の保持**: すべてのエラー情報(StructuredError属性、Exception詳細)がFailureに保持

#### タイムスタンプ付きログファイル名
- **ログファイル名の変更**: システムログは`data/logs/rdesys.log`ではなく`data/logs/rdesys_YYYYMMDD_HHMMSS.log`に書き込まれます
- **ログの検索**: ワイルドカードパターンを使用してログを検索：`ls -t data/logs/rdesys_*.log | head -1`で最新のログを確認
- **スクリプトとツール**: `rdesys.log`を直接参照するスクリプトや監視ツールを、`rdesys_*.log`のパターンマッチングを使用するように更新してください
- **ログ収集**: 自動ログ収集システムは、単一の静的ファイルではなく、複数のタイムスタンプ付きファイルを処理するように更新が必要です
- **古いログファイル**: 以前のバージョンからの既存の`rdesys.log`ファイルはそのまま残り、自動的には削除されません
- **設定不要**: 新しい動作は自動的に適用され、設定変更は必要ありません

#### CLI（Typer移行と新コマンド）
- **起動互換**: `python -m rdetoolkit ...`の呼び出しは継続し、コマンド名/主要オプションも維持
- **依存関係**: Click依存は削除。`rdetoolkit.cli`のClick依存オブジェクトを直接利用していた場合は見直しが必要
- **validateコマンド**: `rdetoolkit validate`は終了コード0/1/2/3を返し、CI自動化に利用可能

#### initテンプレートパス
- **設定への保存**: 指定したテンプレートパスは`pyproject.toml`/`rdeconfig.yaml`に保存され、既存設定はそのまま利用可能

#### invoice.jsonのstructured保存
- **オプション制**: `system.save_invoice_to_structured`は`false`が既定。`true`にすると`structured/invoice.json`が生成されます

#### Magic Variables
- **拡張パターン**: `${invoice:basic:*}`、`${invoice:custom:*}`、`${invoice:sample:names:*}`、`${metadata:constant:*}`を追加
- **エラー/警告**: 必須フィールド欠損はエラー、空要素は警告付きでスキップされ`__`連結を防止

#### Mapping型ヒント
- **型のみ変更**: `Mapping`/`MutableMapping`の採用で入力型が拡張されるが、実行時の挙動は維持
- **validate入力**: `Validator.validate(obj=...)`は`Mapping`を`dict`へコピーして正規化

#### Python 3.14対応
- **互換性**: Python 3.14を公式サポートし、CI/配布設定を更新

---

#### 既知の問題
- `invoice_mode_process`のみがResultベースバージョンを持ちます。他のモードプロセッサは将来のリリースで移行される予定です

---

## v1.4.3 (2025-12-25)

!!! info "参照資料"
    - 対応Issue: [#292](https://github.com/nims-mdpf/rdetoolkit/issues/292), [#310](https://github.com/nims-mdpf/rdetoolkit/issues/310), [#311](https://github.com/nims-mdpf/rdetoolkit/issues/311), [#302](https://github.com/nims-mdpf/rdetoolkit/issues/302), [#304](https://github.com/nims-mdpf/rdetoolkit/issues/304)

#### ハイライト
- SmartTable 分割処理で `sample.ownerId` と boolean 列が失われず、空欄が前行から継承されないよう修正し、行単位のデータ整合性を回復。
- csv2graph の HTML 出力を CSV 保存先（structured）にデフォルト固定し、`html_output_dir` で任意ディレクトリへ振り分け可能に。Plotly/Matplotlib の凡例表示とログ目盛を統一し再現性を向上。

#### 追加機能 / 改善
- SmartTableInvoiceInitializer で元 invoice を一度だけ読み込み、各行処理に deepcopy を渡すことで分割後も `sample.ownerId` を保持。
- SmartTable 行の空欄セルを検出して既存値をクリアし、basic/custom/sample いずれも前行値を引き継がないようマッピングを整理。
- SmartTable boolean 変換で `"TRUE"` / `"FALSE"`（大文字小文字無視）をスキーマの boolean 型に従って確定し、Excel 由来の文字列を正しく反映。
- csv2graph に `html_output_dir` / `--html-output-dir` を追加し、HTML を CSV と同じディレクトリへ保存するデフォルトを導入。ドキュメントとサンプル（英/日）も更新。
- グラフレンダラーで Plotly 凡例をシリーズ名のみに統一し、ログ軸を 10 の累乗目盛・10^n 表記に固定（Plotly/Matplotlib 両方）。
- EP/BV 表付きの回帰テストを SmartTable・csv2graph・レンダラーに追加し、ownerId 継承、空欄クリア、boolean 変換、HTML 出力先、凡例/ログ目盛を網羅。

#### 不具合修正
- SmartTable 分割時に 2 行目以降の `sample.ownerId` が消失する問題を解消。
- SmartTable の空欄セルが前行の basic/description や sample/composition などを引き継いでしまう問題を解消。
- `"FALSE"` が真と解釈される boolean 変換の不具合を修正し、スキーマ型に基づいたキャストを強制。
- csv2graph で `output_dir=other_image` を指定した際に HTML が構造化ディレクトリ外へ出力される問題を修正し、デフォルトで CSV 直下（structured）へ保存。
- Plotly 凡例にヘッダー全体（例: `total:intensity`）が表示される挙動と、ログ軸の 2・5 の補助目盛/非指数表記を修正。

#### 移行ガイド / 互換性
- csv2graph の HTML 出力は既定で CSV 配下（通常は `data/structured`）に保存されます。別ディレクトリに出力したい場合は `html_output_dir`（API）または `--html-output-dir`（CLI）を指定してください。
- SmartTable で空欄セルが自動的に既存値を再利用する挙動は廃止されました。必要な値は各行に明示的に入力してください。
- `"TRUE"` / `"FALSE"` の文字列は boolean 型に強制キャストされます。旧挙動（非空文字列は常に真）に依存したワークフローがある場合は見直しを推奨します。
- その他の後方互換性への影響はありません。

#### 既知の問題
- 現時点で報告されている既知の問題はありません。

---

## v1.4.2 (2025-12-18)

!!! info "参照資料"
    - 対応Issue: [#30](https://github.com/nims-mdpf/rdetoolkit/issues/30), [#36](https://github.com/nims-mdpf/rdetoolkit/issues/36), [#246](https://github.com/nims-mdpf/rdetoolkit/issues/246), [#293](https://github.com/nims-mdpf/rdetoolkit/issues/293)

#### ハイライト
- `InvoiceFile.overwrite()` が辞書入力を受け付け、`InvoiceValidator` での検証と `invoice_path` へのフォールバック保存に対応。
- Excel インボイスの読み込みを `ExcelInvoiceFile` に集約し、`read_excelinvoice()` は v1.5.0 で削除予定の警告付き互換ラッパーへ移行。
- csv2graph が単一系列を自動検出し、CLI フラグの明示がない限り個別プロット生成を抑止して CLI / API のデフォルト動作を統一。
- MultiDataTile パイプラインが Excel のみ / 空ディレクトリでも実行され、必ずデータセット検証が発火。

#### 追加機能 / 改善
- `InvoiceFile.overwrite()` のシグネチャをマッピング受け取りに拡張し、`InvoiceValidator` によるスキーマ検証とインスタンス `invoice_path` へのデフォルト書き込みを追加。docstring と `docs/rdetoolkit/invoicefile.md` も更新。
- `read_excelinvoice()` を警告付きラッパーとして `ExcelInvoiceFile.read()` に委譲し、`src/rdetoolkit/impl/input_controller.py` がクラス API を直接利用するよう変更。`df_general` / `df_specific` が `None` を取り得ることをドキュメントと型定義で明確化。
- `Csv2GraphCommand` の `no_individual` を `bool | None` 型に改め、CLI では `ctx.get_parameter_source()` を用いて明示指定を検出。`docs/rdetoolkit/csv2graph.md` に新しい自動判定の仕様を追記。
- `assert_optional_frame_equal` を追加し、csv2graph CLI/API・MultiFileChecker（Excelのみ/空/単体/複数ファイル）を網羅する新規テストで退行を防止。

#### 不具合修正
- 単一系列の自動検出により空の個別グラフ生成を回避し、CLI と Python API の出力整合性を確保。
- `_process_invoice_sheet()` / `_process_general_term_sheet()` / `_process_specific_term_sheet()` が一貫して `pd.DataFrame` を返すように修正し、フレーム操作の前提崩壊を防止。
- 入力ファイルが存在しない場合に `MultiFileChecker.parse()` が `[()]` を返すよう変更し、MultiDataTile でも空ディレクトリ時に検証が必ず実行されるよう統一。

#### 移行ガイド / 互換性
- `InvoiceFile.overwrite()` には辞書を直接渡せるようになった。出力先を省略した場合はインスタンスの `invoice_path` に書き込まれ、不正なスキーマは検証エラーとして通知される。
- `read_excelinvoice()` は非推奨となり v1.5.0 で削除予定のため、`ExcelInvoiceFile().read()` への移行を推奨。
- `csv2graph` は `--no-individual` を指定しない単一系列入力でオーバーレイのみを生成する。旧挙動を維持するには `--no-individual=false` を指定し、常に抑止したい場合は `--no-individual` を付与する。
- MultiDataTile では空ディレクトリでも処理と検証が走るため、これまで静かにスキップされていたケースでも不足ファイルのエラーが表に出る。

#### 既知の問題
- 現時点で報告されている既知の問題はありません。

---

## v1.4.1 (2025-11-05)

!!! info "参照資料"
    - 対応Issue: [#204](https://github.com/nims-mdpf/rdetoolkit/issues/204), [#272](https://github.com/nims-mdpf/rdetoolkit/issues/272), [#273](https://github.com/nims-mdpf/rdetoolkit/issues/273), [#278](https://github.com/nims-mdpf/rdetoolkit/issues/278)

#### ハイライト
- SmartTable 行CSVへの専用アクセサを追加し、`rawfiles[0]` 依存の既存コールバックとの互換性を維持。
- MultiDataTile ワークフローが必ずステータスを返し、失敗モード名付きで `StructuredError` を通知するよう改善。
- CSV パーサーがメタデータ行と空データに対応し、`ParserError` / `EmptyDataError` を防止。
- グラフ可視化ヘルパー（`csv2graph`, `plot_from_dataframe`）を `rdetoolkit.graph` 直下からインポート可能に。

#### 追加機能 / 改善
- `RdeOutputResourcePath` に `smarttable_rowfile` を追加し、`ProcessingContext.smarttable_rowfile` と `RdeDatasetPaths` から参照可能に。
- SmartTable 系処理で行CSVを自動設定し、フォールバックで `rawfiles[0]` を参照した場合は移行を促す `FutureWarning` を発行。
- SmartTable の開発者向けドキュメントを更新し、行CSVの取得方法を新アクセサ基準に整理。
- `rdetoolkit.graph` パッケージで `csv2graph` / `plot_from_dataframe` を再エクスポートし、ドキュメントとサンプルのインポート例を統一。

#### 不具合修正
- MultiDataTile モードが `WorkflowExecutionStatus` を必ず返し、応答がない場合は失敗したモード名付きで `StructuredError` を送出するよう修正。
- `CSVParser._parse_meta_block()` / `_parse_no_header()` で `#` 始まりのメタデータ行を無視し、データが空のときは空の `DataFrame` を返すことで `ParserError` / `EmptyDataError` を解消。

#### 移行ガイド / 互換性
- `resource_paths.rawfiles[0]` を利用するコードは動作を継続するが、`smarttable_rowfile` へ移行しないと警告が表示される。
- `rawfiles` タプル自体は引き続きユーザー投入ファイルの一覧として利用される。先頭要素が常に SmartTable 行CSVであるという前提のみ段階的に解消する方針。
- CSV 取り込み側での追加対応は不要。今回の改修は後方互換。
- 推奨インポートは `from rdetoolkit.graph import csv2graph, plot_from_dataframe`。従来の `rdetoolkit.graph.api` パスは当面利用可能。

#### 既知の問題
- 現時点で報告されている既知の問題はありません。

---

## v1.4.0 (2025-10-24)

!!! info "参照資料"
    - 主なIssues: [#144](https://github.com/nims-mdpf/rdetoolkit/issues/144), [#188](https://github.com/nims-mdpf/rdetoolkit/issues/188), [#197](https://github.com/nims-mdpf/rdetoolkit/issues/197), [#205](https://github.com/nims-mdpf/rdetoolkit/issues/205), [#236](https://github.com/nims-mdpf/rdetoolkit/issues/236)

#### ハイライト
- SmartTableInvoice で `meta/` 列を `metadata.json` に自動書き込み
- LLM/AI 向けコンパクト・スタックトレース（デュプレックス出力）
- CSV 可視化ユーティリティ `csv2graph`
- 設定ファイル雛形生成コマンド `gen-config`

#### 追加機能 / 改善
- `csv2graph` API を追加。複数CSVフォーマット、方向フィルタ、Plotly HTML 出力、220件超のテストを整備。
- `gen-config` CLI を追加。テンプレート生成、日英対応対話モード、`--overwrite` オプションをサポート。
- SmartTableInvoice で `meta/` プレフィックス列を型変換付きで `metadata.json` の `constant` セクションへ反映。既存値は温存し、`metadata-def.json` がない場合はスキップ。
- 例外処理で `compact` / `python` / `duplex` を選択可能なスタックトレース出力を導入し、センシティブ情報の自動マスキングを実装。
- RDE データセットコールバックを `RdeDatasetPaths` 単一引数に集約し、旧シグネチャには非推奨警告を追加。

#### 不具合修正
- MultiDataTile モードで `ignore_errors=True` 時に `StructuredError` が停止しないバグを修正。
- SmartTable 周辺のエラーハンドリングと型注釈を整理し、処理失敗時の挙動を安定化。

#### 移行ガイド / 互換性
- 旧来の 2 引数コールバックは当面動作するが、`RdeDatasetPaths` 単一引数への移行を推奨。
- SmartTable の `meta/` 列自動書き込みを利用する場合は、各プロジェクトに `metadata-def.json` を配置する。
- スタックトレース形式の切り替えは任意。既存設定に影響はない。

#### 既知の問題
- 現時点で報告されている既知の問題はありません。

---

## v1.3.4 (2025-08-21)

!!! info "参照資料"
    - 主なIssue: [#217](https://github.com/nims-mdpf/rdetoolkit/issues/217)（SmartTable/Invoice 検証の安定化）

#### ハイライト
- SmartTable/Invoice の検証フローを安定化

#### 追加機能 / 改善
- バリデーションと初期化フローを整理し、不要なフィールド混入と例外の出力形式を改善。

#### 不具合修正
- SmartTableInvoice の検証で発生し得た例外伝播と型注釈の不整合を解消。

#### 移行ガイド / 互換性
- 互換性を損なう変更はありません。

#### 既知の問題
- 現時点で報告されている既知の問題はありません。

---

## v1.3.3 (2025-07-29)

!!! info "参照資料"
    - 主なIssue: [#201](https://github.com/nims-mdpf/rdetoolkit/issues/201)

#### ハイライト
- `ValidationError` 構築不備を修正し、Invoice パイプラインを安定化
- コピー再構造化向け `sampleWhenRestructured` スキーマパターンを追加

#### 追加機能 / 改善
- スキーマに `sampleWhenRestructured` を追加し、再構造化ワークフローで `sampleId` のみが必須となるシナリオを正式サポート。
- すべてのサンプル検証パターンに包括的なテストを追加し、後方互換性を担保。

#### 不具合修正
- `_validate_required_fields_only` に起因する `ValidationError.__new__()` 例外を `SchemaValidationError` へ置き換えて解消。
- `InvoiceSchemaJson` と `Properties` 生成時にオプションフィールドを明示し、mypy 型チェックエラーを修正。

#### 移行ガイド / 互換性
- 追加の設定変更は不要。既存の `invoice.json` も後方互換性が保たれる。

#### 既知の問題
- 現時点で報告されている既知の問題はありません。

---

## v1.3.2 (2025-07-22)

!!! info "参照資料"
    - 主なIssue: [#193](https://github.com/nims-mdpf/rdetoolkit/issues/193)

#### ハイライト
- SmartTableInvoice の必須項目検証を強化

#### 追加機能 / 改善
- `invoice.json` 検証で必須項目のみを許容する仕組みを導入し、不要なフィールド混入を防止。
- 早期終了（EarlyExit）時にもバリデーションが確実に実行されるよう統合。

#### 不具合修正
- 検証過程での例外伝播と型注釈の不具合を整理し、安定性を向上。

#### 移行ガイド / 互換性
- 後方互換。`invoice.json` に不要フィールドを付与している場合は除去を推奨。

#### 既知の問題
- 現時点で報告されている既知の問題はありません。

---

## v1.3.1 (2025-07-14)

!!! info "参照資料"
    - 主なIssues: [#144](https://github.com/nims-mdpf/rdetoolkit/issues/144), [#161](https://github.com/nims-mdpf/rdetoolkit/issues/161), [#163](https://github.com/nims-mdpf/rdetoolkit/issues/163), [#168](https://github.com/nims-mdpf/rdetoolkit/issues/168), [#169](https://github.com/nims-mdpf/rdetoolkit/issues/169), [#173](https://github.com/nims-mdpf/rdetoolkit/issues/173), [#174](https://github.com/nims-mdpf/rdetoolkit/issues/174), [#177](https://github.com/nims-mdpf/rdetoolkit/issues/177), [#185](https://github.com/nims-mdpf/rdetoolkit/issues/185)

#### ハイライト
- Excel インボイス空シート生成の不具合を修正
- `extended_mode` の厳密バリデーションを導入

#### 追加機能 / 改善
- `invoice_schema.py` に `serialization_alias` を追加し、`invoice.schema.json` の `$schema` / `$id` を正しく出力。
- `models/config.py` の `extended_mode` で許可値を限定し、検証を強化。
- `save_raw` / `save_nonshared_raw` の挙動を再設計し、テストを拡充。
- SmartTable モードに `save_table_file` オプションと `SkipRemainingProcessorsError` を追加し、処理制御を柔軟化。
- `models/rde2types.py` の型注釈を拡張し、DataFrame 警告を抑制。
- Rust 側の文字列整形・`build.rs`・CI ワークフローを整理し、品質と速度を向上。

#### 不具合修正
- Raw ディレクトリ存在チェックを追加し、コピー時の例外を防止。
- Excel テンプレート生成で `generalTerm` / `specificTerm` シート欠落を修正し、変数名の誤りを解消。
- `FixedHeaders` クラスで `orient` を明示し、将来の警告を抑制。

#### 移行ガイド / 互換性
- `extended_mode` に非許可値が設定されている場合はエラーとなるため、設定ファイルの見直しが必要。
- SmartTable モードで `save_table_file` のデフォルト挙動が変わる可能性があるため、必要に応じて設定を追加。
- `tqdm` 依存を削除したため、外部スクリプトで利用している場合は対応を検討。

#### 既知の問題
- 現時点で報告されている既知の問題はありません。

---

## v1.2.0 (2025-04-14)

!!! info "参照資料"
    - 主なIssue: [#157](https://github.com/nims-mdpf/rdetoolkit/issues/157)

#### ハイライト
- MinIO ストレージ対応
- 成果物アーカイブ生成とレポート生成ワークフローを追加

#### 追加機能 / 改善
- `MinIOStorage` クラスを実装し、オブジェクトストレージ連携を公式サポート。
- 成果物の圧縮（ZIP / tar.gz）およびレポート生成コマンドを追加。
- オブジェクトストレージ利用手順やレポート API を含むドキュメントを拡充。

#### 不具合修正
- 依存パッケージの更新と CI 設定の近代化を実施。

#### 移行ガイド / 互換性
- 後方互換。MinIO を利用する場合はオプション依存をインストールすること。

#### 既知の問題
- 現時点で報告されている既知の問題はありません。
