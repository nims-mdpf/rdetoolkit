---
title: データ登録モードとは
slug: usage/mode/mode
sidebar:
  label: 概要
---

データ登録モード（以下、モード）は、`inputdata/` に置いたファイルをいくつのデータタイルに分けて RDE に登録するかを決める仕組みです。このページでは、5 つのモードの違いと選び方、モードを指定する方法、実行前にモードとタイルを確かめる方法を説明します。モードが決まる規則の考え方は[登録モードの考え方](/rdetoolkit/concepts/registration-modes)で詳しく説明しています。

データタイル（以下、タイル）は、RDE に登録する 1 件分のデータです。Runner はタイルごとに `@flow` 関数を 1 回呼びます。`@flow` 関数はどのモードでも同じ書き方で、モードの判定とタイルの分け方は Runner が受け持ちます。

## 5 つのモード

| モード | 使う場面 | 有効にする方法 | タイル数 |
| --- | --- | --- | --- |
| Invoice（`invoice`） | 送り状（Web の登録画面）から 1 件ずつ登録する | 既定。設定は不要 | 1 |
| ExcelInvoice（`excelinvoice`） | Excel の送り状で、試料や条件が異なる複数件を一括登録する | `*_excel_invoice.xlsx` を `inputdata/` に置く | Excel のデータ行数 |
| SmartTable（`smarttable`） | 表（Excel / CSV / TSV）の各行から送り状を作って一括登録する | `smarttable_*.xlsx` / `.csv` / `.tsv` を `inputdata/` に置く | 表のデータ行数 |
| MultiDataTile（`multidatatile`） | 同じ送り状の内容で複数のファイルを 1 件ずつ登録する | `system.extended_mode: multidatatile`（v1 形式の設定では `MultiDataTile`） | `inputdata/` のファイル数 |
| RDEFormat（`rdeformat`） | RDE の登録形式に整ったデータを zip でそのまま登録する | `system.extended_mode: rdeformat` | zip 内の 4 桁の番号のフォルダの数（なければ 1） |

括弧内は v2 形式の設定ファイルに書く正式名です。SmartTable モードの旧名は SmartTableInvoice で、このマニュアルのページ名にも使っています。

## どのモードを選ぶか

初めて使う場合は Invoice モードから始めてください。設定が不要で、1 件のデータから試せます。`@flow` 関数の書き方は他のモードでも変わらないため、あとから別のモードに切り替えても処理本体はそのまま使えます。

複数のデータを一括で登録したい場合は、データの性質で選びます。

- 試料情報やデータ所有者、実験条件がデータごとに異なり、1 件ずつ細かく調整したい場合は ExcelInvoice モードを選びます。
- 送り状の一部の項目だけがデータごとに変わる場合や、1 つのタイルに複数のファイルを登録したい場合は SmartTable モードを選びます。
- 同じ試料を複数の手法や条件で測定したデータを、同じ送り状の内容で登録したい場合は MultiDataTile モードを選びます。

すでに RDE の登録形式に整ったデータがあり、そのまま登録したい場合は RDEFormat モードを使います。別のシステムとの連携や、用意済みのデータで見本用のデータセット（モック）を作る場合に向きます。

:::caution[Invoice モードでは複数のファイルが 1 タイルになります]
Invoice モードで `inputdata/` に複数のファイルを置くと、すべてが同じ 1 つのタイルに入ります。zip も展開せず、そのまま 1 つの入力ファイルとして扱います。1 ファイルを 1 件として登録したい場合は `multidatatile` を指定してください。
:::

## モードの決まり方

flow の入口（`rdetoolkit run REF`、`run(flow=...)`）では、Runner は `inputdata/` 直下のファイルと `system.extended_mode` の両方を見て、次のようにモードを決めます。

| 状況 | 結果 |
| --- | --- |
| `extended_mode` を書かない、または `null` | 自動で選ぶ。SmartTable の表か ExcelInvoice の Excel が 1 つあればそのモード、なければ Invoice |
| `extended_mode` を書き、入力ファイルと矛盾しない | 書いたモード |
| `extended_mode` を書いたが、入力に別のモードの特殊ファイルがある（`invoice` を書いたのに `smarttable_*.csv` がある、など） | エラー 1005（`ModeInputConflict`）。モードを置き換えることはしない |
| SmartTable の表や ExcelInvoice の Excel が 2 つ以上ある | エラー 1007（`AmbiguousModeInput`） |
| `smarttable` / `excelinvoice` を書いたのに該当ファイルがない、`rdeformat` で zip がない | エラー 1008（`ModeInputMissing`） |

特殊ファイルの見分け方は次のとおりです。

- 名前が `smarttable_` で始まる `.xlsx` / `.csv` / `.tsv` は SmartTable の表です。
- 拡張子を除いた名前が `_excel_invoice` で終わる `.xlsx` / `.xls` は ExcelInvoice の Excel です。

`extended_mode: invoice` と書くのは「自動で選ばず、Invoice モードで登録する」という指定です。SmartTable の表が混ざっていると 1005 になります。ファイルで自動的に選ばせたい場合は、`extended_mode` を書かないでください。

1 つのテンプレートで、SmartTable の表があるときは SmartTable、ないときは MultiDataTile、のように複数のモードを受け付けたい場合は、`extended_mode` の代わりに `registration` で受け付けるモードを宣言します。この宣言は v1 のコールバック入口にも効きます。

```yaml title="rdeconfig.yaml"
registration:
  selection: auto
  supported_modes: [multidatatile, smarttable]
  fallback_mode: multidatatile
```

宣言していないモードの特殊ファイル(この例では ExcelInvoice の Excel)があるとエラー 1009(`UnsupportedModeInput`)です。宣言できる組み合わせは[登録モードの考え方](/rdetoolkit/concepts/registration-modes#multi-mode-templates)を参照してください。

v1 のコールバック入口では規則が異なります。[後の節](#v1-のコールバック入口でのモードの決まり方)を参照してください。

## extended_mode に書ける値

書ける値は設定ファイルの形式で変わります。値は大文字と小文字を区別します。

| 設定ファイル | 書ける値 | それ以外の値 |
| --- | --- | --- |
| プロジェクト直下の `rdeconfig.yaml`、`pyproject.toml` の `[tool.rdetoolkit]`（v2 形式） | 正式名 `invoice`、`excelinvoice`、`multidatatile`、`smarttable`、`rdeformat`。旧名 `Invoice`、`ExcelInvoice`、`MultiDataTile`、`SmartTableInvoice`、`RDEFormat` も完全に一致すれば使える | 設定エラー 1002 |
| `data/tasksupport/rdeconfig.yaml`（v1 形式） | `MultiDataTile` と `rdeformat` だけ | flow の入口では設定エラー 1002、v1 のコールバック入口ではエラー 999 |

v2 形式で `Multidatatile` のように綴りを誤ると、次のエラーで止まります。

```text title="data/job.failed"
ErrorCode=1002
ErrorMessage=Invalid system.extended_mode. Valid names: invoice, excelinvoice, multidatatile, smarttable, rdeformat. Legacy aliases: Invoice, MultiDataTile, SmartTableInvoice, ExcelInvoice, RDEFormat.
```

flow の入口では、旧名 `RDEFormat` は `rdeformat` と同じ意味になります。v1 のコールバック入口で RDEFormat モードにするには、小文字の `rdeformat` と書いてください。2 つの綴りは設定のダイジェスト（`repro` が設定の同一性を確かめる値）も異なります。

設定ファイルの置き場所と書き方は[設定ファイル](/rdetoolkit/user-guide/config)を参照してください。

## 実行前にモードとタイルを確かめる

`rdetoolkit run REF --validate-only --explain` は、ファイルを書かず、flow も呼ばずに、モードの判定とタイルの分け方を表示します。思ったモードになるか、ファイルが思ったタイルに入るかを、登録する前に確かめられます。

```bash
rdetoolkit run modules.processing:pipeline --validate-only --explain
```

SmartTable の表に 3 行のデータがある場合の出力は次のようになります（抜粋）。

```text
Mode: smarttable
Reasons: unique_file_evidence
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 3 (table_registration_order)
  0: in.zip!/c.txt
  1: in.zip!/a.txt
  2: in.zip!/b.txt
```

`Reasons` はモードを選んだ理由です。`default_invoice`（特殊ファイルがないので Invoice）、`unique_file_evidence`（特殊ファイルが 1 つあった）、`explicit_mode`（`extended_mode` の指定どおり）のどれかになります。モードを決められない場合は、`Validation failed [1005]: ...` のようにエラーコード付きで表示し、終了コード 1 で終わります。`--format json` を付けると、各タイルの入力ファイル（`input_names`）、ExcelInvoice や SmartTable の元の行（`source_row`）、出力先、後処理の段階も JSON で受け取れます。

## flow から見たモード

`@flow` 関数はモードを意識せずに書けます。Runner はタイルごとに `@flow` 関数を 1 回呼び、そのタイルの入力ファイルを `InputPaths.rawfiles` に、そのタイルの出力先を `OutputContext` に入れて渡します。今が何番目のタイルか、どのモードかを知りたいときは、引数に `IterationInfo` 型を宣言します。

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.types import InputPaths, IterationInfo, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext, info: IterationInfo) -> None:
    print(f"{info.mode}: タイル {info.index + 1} / {info.total}")
    for src in paths.rawfiles:
        out.write_bytes("struct", f"{src.stem}.txt", src.read_bytes())


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

`IterationInfo.mode` には正式名（`invoice`、`excelinvoice`、`multidatatile`、`smarttable`、`rdeformat`）が入ります。実行後は `RunReport.mode` で、実際に使われたモードを確認できます。

`IterationInfo.index` は 0 から始まります。出力先は次の規則で決まります。

- 最初のタイル（`index` が 0）は `data/` 直下の `structured/`、`meta/`、`raw/` などに書き出します。
- 2 番目以降のタイル（`index` が 1 以上）は `data/divided/0001/`、`data/divided/0002/` … の下に書き出します。

`OutputContext` の `out.struct` や `out.meta` は、Runner がこの規則で決めたタイルのディレクトリを指します。`@flow` 関数の中でパスを組み立てる必要はありません。

## モードごとのタイルの分け方

| モード | 1 タイルの中身 | タイルの順序 |
| --- | --- | --- |
| Invoice | `inputdata/` のファイルすべて（zip は展開しない） | 1 タイルだけ |
| ExcelInvoice | Excel の 1 行に対応するファイル（zip から展開したもの） | Excel の行の順 |
| SmartTable | 表の 1 行の `inputdataN` 列で指定したファイル | 最後の行がタイル 0、それより前の行は表の順にタイル 1 以降 |
| MultiDataTile | `inputdata/` のファイル 1 つ | 既定はパスの文字列順（`multidata_tile.order` で変更できる） |
| RDEFormat | zip 内の 4 桁の番号のフォルダ 1 つ | 番号の小さい順 |

各モードの詳細はそれぞれのページで説明します。

## v1 のコールバック入口でのモードの決まり方

`workflows.run(custom_dataset_function=...)` や `rdetoolkit run --legacy` で v1 形式のコールバックを動かす場合は、v1 と同じ優先順位でモードを決めます。

1. `inputdata/` に SmartTable の表があれば SmartTable
2. ExcelInvoice の Excel があれば ExcelInvoice
3. `data/tasksupport/rdeconfig.yaml` の `system.extended_mode` が `MultiDataTile` なら MultiDataTile、`rdeformat` なら RDEFormat
4. どれにも当てはまらなければ Invoice

```mermaid
flowchart TD
    A[inputdata を確認] --> B{smarttable_* がある}
    B -->|はい| ST[SmartTable]
    B -->|いいえ| C{*_excel_invoice.xlsx がある}
    C -->|はい| EX[ExcelInvoice]
    C -->|いいえ| D{system.extended_mode}
    D -->|MultiDataTile| MD[MultiDataTile]
    D -->|rdeformat| RF[RDEFormat]
    D -->|未指定| IV[Invoice]
```

ファイルによる判定が設定より優先されます。`extended_mode` を明示しているのに SmartTable の表や ExcelInvoice の Excel が見つかってモードが置き換わった場合、Runner は警告 `W1001 ModeOverriddenByFileDetection` を標準エラー出力とイベントログに出し、処理を続けます。`extended_mode` を書いていない場合や `null` の場合は、W1001 は出ません。

```text
ModeOverriddenByFileDetection: Configured mode was overridden by input file detection: smarttable
```

同じ入力でも、flow の入口では 1005 のエラーになります。v1 の処理を flow に書き直すときは、設定と入力ファイルが矛盾していないか確かめてください。

タイルの分け方、出力ディレクトリの構成、後処理の順番は、どちらの入口でも同じです。コールバックは従来どおり `(srcpaths, resource_paths)` を受け取り、タイルの入力は `resource_paths.rawfiles` に入ります。途中のタイルが失敗したときの既定の扱いは入口で異なります。詳しくは[MultiDataTile モード](/rdetoolkit/usage/mode/mode_multidatatile#一部のファイルの処理が失敗したとき)と[エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)を参照してください。

## 次のステップ

- [Invoice モード](/rdetoolkit/usage/mode/mode_invoice)
- [ExcelInvoice モード](/rdetoolkit/usage/mode/mode_excelinvoice)
- [SmartTable モード](/rdetoolkit/usage/mode/mode_smarttableinvoice)
- [MultiDataTile モード](/rdetoolkit/usage/mode/mode_multidatatile)
- [RDEFormat モード](/rdetoolkit/usage/mode/mode_rdeformat)
- [登録モードの考え方](/rdetoolkit/concepts/registration-modes)で規則の背景を知る
- [Runner と実行の流れ](/rdetoolkit/concepts/runner)
