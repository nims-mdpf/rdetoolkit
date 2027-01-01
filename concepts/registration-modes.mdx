---
title: 登録モードの考え方
slug: concepts/registration-modes
sidebar:
  label: 登録モードの考え方
search:
  keywords: ["extended_mode", "ExcelInvoice", "SmartTable", "MultiDataTile", "RDEFormat", "--explain"]
---

データ登録モード(以下、モード)は、`inputdata/` に置かれた入力を何回の flow 呼び出しに分けるかを決める規則です。このページでは、モードがなぜあるのか、5 つのモードでタイルがどう切られるか、そして v2 の flow でモードがどう選ばれるかを説明します。各モードの具体的な使い方は[データ登録モード](/rdetoolkit/usage/mode/mode)を参照してください。

## モードがある理由

RDE への 1 回のデータ登録で、入力の形はさまざまです。1 つの測定の入力ファイル一式を 1 件のデータとして登録することもあれば、複数の測定ファイルを 1 ファイルずつ別のデータとして登録することもあります。Excel や CSV の表に試料ごとの送り状(invoice)の内容を並べ、行ごとに登録することもあります。

flow はこうした違いを意識せずに「1 つのデータ分の処理」として書けるようになっています。入力をデータ 1 件分ずつに分けるのが Runner の仕事で、その分け方を決めるのがモードです。分けられた 1 件分をデータタイル(以下、タイル)と呼び、Runner はタイルごとに flow を 1 回呼びます。

## 5 つのモードとタイル

| モード | 設定に書く値 | 入力の目印 | 1 タイルになるもの | タイル数 |
|---|---|---|---|---|
| インボイス | `invoice` | なし(既定) | `inputdata/` のファイルすべて。ZIP は展開しない | 1 |
| エクセルインボイス | `excelinvoice` | 名前が `_excel_invoice` で終わる `.xls`・`.xlsx` | Excel の送り状の 1 データ行 | データ行の数 |
| マルチデータタイル | `multidatatile` | なし(設定で選ぶ) | 入力ファイル 1 つ | ファイル数。空なら 1 |
| スマートテーブル | `smarttable` | 名前が `smarttable_` で始まる `.csv`・`.tsv`・`.xlsx` | 表の 1 データ行が参照するファイル群 | データ行の数 |
| RDE フォーマット | `rdeformat` | なし(設定で選ぶ)。ZIP が 1 つ必要 | ZIP の中の 4 桁の数字のフォルダ 1 つ | フォルダの数 |

`invoice`、`MultiDataTile`、`SmartTableInvoice`、`ExcelInvoice`、`RDEFormat` という v1 の表記も、綴りと大文字小文字が完全に一致すれば受け付けます。それ以外の値は設定を読み込んだ時点で [E1002](/rdetoolkit/reference/error-catalog#e1002) になります。

モードごとの細かな規則は次のとおりです。

- インボイスでは入力ファイルが何個あっても 1 タイルです。1 ファイルを 1 タイルにしたいときは、`multidatatile` を明示します。
- マルチデータタイルでは既定でファイル名の順にタイルを作ります(設定 `multidata_tile.order: name`)。
- スマートテーブルでは表の最後のデータ行がタイル 0 になり、それより前の行は表の順にタイル 1、2、... になります。`smarttable.save_table_file: true` を設定すると、元の表ファイルを保存するタイルが 1 つ加わります。このタイルでは flow は呼ばれません。
- エクセルインボイスで、データ行がない Excel の送り状は、flow の入口では [E4004](/rdetoolkit/reference/error-catalog#e4004)(`EmptyExcelInvoice`)、v1 の入口では 999 になります。「flow の入口」と「v1 の入口」の意味は[Runner と実行の流れ](/rdetoolkit/concepts/runner#どの入口も同じ-runner-を通る)で説明しています。
- スマートテーブル、エクセルインボイス、RDE フォーマットで ZIP が 2 つ以上ある場合や、ZIP の中に危険なパスや重複した名前がある場合は [E1007](/rdetoolkit/reference/error-catalog#e1007) です。

タイル 0 の出力は `data/` 直下に、タイル 1 以降は `data/divided/0001/` のように `divided/` の下に書かれます。flow は何番目のタイルを処理しているかを知る必要がありません。必要なときだけ、予約型 `IterationInfo` を引数に書きます。

## v2 の flow でのモードの選ばれ方

`workflows.run(flow=...)` と `rdetoolkit run <モジュール>:<関数>` では、次の規則でモードを 1 つに決めます。設定で明示した値を優先し、入力ファイルと食い違うときは知らせずに上書きすることはせず、エラーにします。

1. `inputdata/` の直下で、スマートテーブルの表とエクセルインボイスの送り状を探します。この 2 種類を「特殊な入力ファイル」と呼びます。
2. 特殊な入力ファイルが 2 つ以上あれば、E1007(`AmbiguousModeInput`)で止まります。
3. `system.extended_mode` を明示していれば、そのモードにします。ただし、明示したモードと特殊な入力ファイルが食い違えば [E1005](/rdetoolkit/reference/error-catalog#e1005)(`ModeInputConflict`)、`smarttable` や `excelinvoice` を明示したのに対応するファイルがなければ [E1008](/rdetoolkit/reference/error-catalog#e1008)(`ModeInputMissing`)です。
4. 明示していなければ、特殊な入力ファイルが 1 つあればそのモードに、なければ `invoice` にします。

| 設定 `system.extended_mode` | `inputdata/` の中身 | 結果 |
|---|---|---|
| 書かない、または `null` | 通常のファイルだけ | `invoice` |
| 書かない、または `null` | `smarttable_x.csv` と ZIP | `smarttable` |
| `multidatatile` | 通常のファイル 2 つ | `multidatatile`(2 タイル) |
| `invoice` | `smarttable_x.csv` | E1005 |
| `MultiDataTile`(`data/tasksupport/rdeconfig.yaml`) | `smarttable_x.csv` | E1005 |
| 書かない | `smarttable_x.csv` と `s_excel_invoice.xlsx` | E1007 |
| `smarttable` | 通常のファイルだけ | E1008 |
| `rdeformat` | ZIP がない | E1008 |
| `Smarttable` | 何でも | E1002(綴りの誤り) |

E1005 のメッセージは、どの設定とどのファイルが食い違ったかを示します。

```text
Validation failed [1005]: Configured registration mode conflicts with input evidence: system.extended_mode=invoice conflicts with smarttable_x.csv (smarttable) Remediation: Remove the conflicting special input or explicitly request its matching mode. Omit extended_mode for automatic selection.
```

### 書かないことと `invoice` と書くことは違う

`extended_mode` を書かない(YAML で `null` と書くのも同じ)と、入力ファイルから自動で選びます。一方、`extended_mode: invoice` と書くと「自動で選ばず、インボイスにせよ」という指定になり、スマートテーブルの表が置かれていると E1005 になります。入力に合わせて自動で選んでほしいときは、`extended_mode` を書かないでください。

この違いは RunReport の `config_digest` と `rdetoolkit repro` にも引き継がれます。同じ結果になる設定でも、書かなかった場合と `invoice` と書いた場合は別の設定として扱われます。

### 設定ファイルの形式で書ける値が違う

5 つの値すべてを書けるのは、v2 形式の設定(プロジェクト直下の `rdeconfig.yaml`、`pyproject.toml` の `[tool.rdetoolkit]`、`rdetoolkit run --config` のファイル、`workflows.run(config=...)`)です。v1 形式の `data/tasksupport/rdeconfig.yaml` に書けるのは、v1 と同じく `MultiDataTile` と `rdeformat` だけで、ほかの値は設定の読み込みで失敗します。

## 複数のモードを受け付けるテンプレート [#multi-mode-templates]

1 つのテンプレートで、スマートテーブルの登録とファイルごとの登録(マルチデータタイル)の両方を受け付けたい場合があります。このときは `system.extended_mode` の代わりに `registration` セクションで、受け付けるモードを宣言します。`main.py` も設定も、実行ごとに変える必要はありません。

```yaml title="rdeconfig.yaml"
registration:
  selection: auto
  supported_modes: [multidatatile, smarttable]
  fallback_mode: multidatatile
```

`selection: auto` では、特殊な入力ファイルが 1 つあり、そのモードが `supported_modes` にあれば、そのモードにします。特殊な入力ファイルがなければ `fallback_mode` にします。上の例では、スマートテーブルの表があれば表の行ごとに、なければファイルごとに 1 タイルを登録します。

`selection: fixed` と `mode: <名前>` を組み合わせると、1 つのモードだけを要求します。`system.extended_mode` でモードを明示したときと同じ規則で、入力との食い違いを調べます。

`registration` には次の決まりがあります。

- モードの名前は正式な名前(`invoice`、`multidatatile`、`smarttable`、`excelinvoice`、`rdeformat`)だけを書けます。
- プロジェクト直下の `rdeconfig.yaml` にも、`data/tasksupport/rdeconfig.yaml` にも書けます。`selection` を持たない `registration:` セクションは、従来どおりテンプレートの設定として `custom` に入ります。
- `registration` を宣言すると、flow の入口でも v1 のコールバックの入口でも、この規則でモードを選びます。宣言しなければ、どちらの入口の動きも変わりません。
- `registration` を使うと、コールバックから見た `config.system.extended_mode` は未設定(`None`)になります。モードで処理を分ける場合は、登録の入力を見て判断してください。

次の宣言は、設定を読み込んだ時点で E1002 になります。

- `registration` と `system.extended_mode` の両方を書く。どちらがどちらを上書きするかを決めないためです。`rdetoolkit run --config` の上書きで一方を指定するときは、もう一方を `null` にしてください(例: `{registration: null, system: {extended_mode: multidatatile}}`)。上書きの `registration` は、プロジェクトの `registration` を丸ごと置き換えます。
- `selection: auto` で、`supported_modes` が空か重複している、または `fallback_mode` がないか `supported_modes` に含まれない。
- `smarttable` や `excelinvoice` を `fallback_mode` にする。どちらも自分の入力ファイルが要るためです。
- 入力ファイルで選ばれることがなく、`fallback_mode` でもないモードを `supported_modes` に入れる。入力ファイルで選ばれるのはスマートテーブルとエクセルインボイスだけです。インボイス、マルチデータタイル、RDE フォーマットは `fallback_mode` としてだけ選ばれます。そのため、ZIP があるだけでは RDE フォーマットを選びません。

実行時には、特殊な入力ファイルが 2 つ以上あれば E1007 です。見つかったモードが `supported_modes` にない場合は、成果物を書く前に [E1009](/rdetoolkit/reference/error-catalog#e1009)(`UnsupportedModeInput`)で止まります。モードが決まった後は、明示したモードと同じように入力を検証します(E1007、E1008)。

`selection: auto` で 2 つのモードを組み合わせた場合の結果は次のとおりです。

| `supported_modes` | 宣言できるか | 選ばれるモード | エラー |
| --- | --- | --- | --- |
| `invoice` + `multidatatile` | できない(片方が選ばれない) | — | 読み込みで E1002 |
| `invoice` + `rdeformat` | できない(片方が選ばれない) | — | 読み込みで E1002 |
| `multidatatile` + `rdeformat` | できない(片方が選ばれない) | — | 読み込みで E1002 |
| `excelinvoice` + `smarttable` | できない(`fallback_mode` にできるモードがない) | — | 読み込みで E1002 |
| `invoice` + `smarttable` | できる(`fallback_mode: invoice`) | 表があればスマートテーブル、なければインボイス | 送り状のブックは E1009、表とブックの両方は E1007 |
| `invoice` + `excelinvoice` | できる(`fallback_mode: invoice`) | ブックがあればエクセルインボイス、なければインボイス | 表は E1009、両方は E1007 |
| `multidatatile` + `smarttable` | できる(`fallback_mode: multidatatile`) | 表があればスマートテーブル、なければマルチデータタイル | ブックは E1009、両方は E1007 |
| `multidatatile` + `excelinvoice` | できる(`fallback_mode: multidatatile`) | ブックがあればエクセルインボイス、なければマルチデータタイル | 表は E1009、両方は E1007 |
| `rdeformat` + `smarttable` | できる(`fallback_mode: rdeformat`) | 表があればスマートテーブル、なければ RDE フォーマット(ZIP が 1 つ要る。なければ E1008) | ブックは E1009、両方は E1007 |
| `rdeformat` + `excelinvoice` | できる(`fallback_mode: rdeformat`) | ブックがあればエクセルインボイス、なければ RDE フォーマット(ZIP が 1 つ要る。なければ E1008) | 表は E1009、両方は E1007 |

3 つ以上のモードを組み合わせる場合も同じ規則です。入力ファイルで選ばれないモードは、`fallback_mode` の 1 つだけにできます。表が 2 つ、またはブックが 2 つある入力は、どの設定でも E1007 です。1 回の実行で複数のモードを使うことはありません。

選び方の設定は、`--explain` の出力の `Selection:` の行と、JSON の `decision.selection` で確かめられます(下の「実行の前にモードとタイルを確かめる」)。

## v1 のコールバックでのモードの選ばれ方

`workflows.run(custom_dataset_function=...)` と `rdetoolkit run --legacy` では、v1 と同じ優先順位でモードを決めます。

| 順 | 条件 | モード |
|----|------|--------|
| 1 | `inputdata/` にスマートテーブルの表がある | スマートテーブル |
| 2 | `inputdata/` にエクセルインボイスの送り状がある | エクセルインボイス |
| 3 | 設定 `system.extended_mode` が `rdeformat` | RDE フォーマット |
| 4 | 設定 `system.extended_mode` が `MultiDataTile`(または `multidatatile`) | マルチデータタイル |
| 5 | どれにも当てはまらない | インボイス |

ファイルによる判定(1 と 2)は設定より優先されます。`system.extended_mode` を明示しているのにファイルの判定で別のモードになった場合、Runner はエラーにせず、警告 W1001(`ModeOverriddenByFileDetection`)を標準エラーとイベントログに出して処理を続けます。

```text
ModeOverriddenByFileDetection: Configured mode was overridden by input file detection: smarttable
```

v2 形式の設定で `extended_mode: RDEFormat` と書いた場合、コールバックの入口ではインボイスとして扱われ、flow の入口では RDE フォーマットになります。v1 の構造化処理から flow に移すときは、モードが変わらないことを次の方法で確かめてください。

## 実行の前にモードとタイルを確かめる

`rdetoolkit run <モジュール>:<関数> --validate-only --explain` は、flow の入口の規則でモードを決め、その理由とタイルごとの入力ファイルを表示します。利用者のモジュールは import せず、何もファイルを書きません。

```bash
rdetoolkit run main:pipeline --validate-only --explain
```

```text title="スマートテーブルの表に 3 行あるときの出力(抜粋)"
Mode: smarttable
Reasons: unique_file_evidence
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 3 (table_registration_order)
  0: f3.zip!/c.csv
  1: f3.zip!/a.csv
  2: f3.zip!/b.csv
```

`Reasons` はモードを選んだ理由です。`explicit_mode` は設定で明示した値、`unique_file_evidence` は特殊な入力ファイルが 1 つあったこと、`default_invoice` は何もなかったので既定のインボイスにしたこと、`fallback_mode` は `registration` の `fallback_mode` にしたことを表します。`Selection` は選び方の設定で、`auto`(入力から選ぶ)か `fixed`(1 つに決める)か、どこで決めたか(`default`、`system.extended_mode`、`registration`)、受け付けるモード、`fallback_mode` を示します。v1 のコールバックの入口では `legacy` と表示します。`--format json` を付けると、同じ内容を JSON で出力します(`decision.selection`)。

## 次に読むページ

- [データ登録モード](/rdetoolkit/usage/mode/mode)
- [Runner と実行の流れ](/rdetoolkit/concepts/runner)
- [エラーコードの考え方](/rdetoolkit/concepts/error-codes)
