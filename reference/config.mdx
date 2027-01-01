---
title: 設定ファイル仕様
slug: reference/config
search:
  keywords: ["rdeconfig.yaml", "pyproject.toml", "設定ファイル", "on_iteration_error"]
---

RDEToolKit が読む設定について、ファイルの探索順、全フィールドの型・既定値・許される値、検証の規則、v1 形式から v2 形式への変換規則をまとめたページです。設定を書く手順は [設定ファイル](/rdetoolkit/user-guide/config) を参照してください。

## 2 つの形式と置き場所

設定には v2 形式と v1 形式があります。どちらのファイルも名前は `rdeconfig.yaml` などで同じなので、置き場所で形式が決まります。

| | v2 形式 | v1 形式 |
| --- | --- | --- |
| モデル | `rdetoolkit.types.RdeConfig` | `rdetoolkit.models.config.Config` |
| 置き場所 | プロジェクト直下(実行ディレクトリ)の `rdeconfig.yaml`、`pyproject.toml` の `[tool.rdetoolkit]` | `data/tasksupport/` の `rdeconfig.yaml`、`rdeconfig.yml`、`pyproject.toml` の `[tool.rdetoolkit]` |
| 未知のキー | 拒否(1002 `ConfigLoadFailed`) | トップレベルの未知のキーは `custom` に移す([変換の規則](#v1-形式から-v2-形式への変換) を参照) |
| 反復エラーの既定 | `execution.on_iteration_error: continue` | `multidata_tile.ignore_errors: false`(`fail_fast` に変換) |

Runner は v1 形式の設定を読むと、`RdeConfig` に変換して使います。モデルの API は [rdetoolkit.types](/rdetoolkit/rdetoolkit/types) と [rdetoolkit.models.config](/rdetoolkit/rdetoolkit/models/config) にあります。

`rdetoolkit new config` が書く `rdeconfig.yaml` は v1 形式です。`data/tasksupport/` に置いてください。

## 設定ファイルを探す順序

### flow の入口

`run(flow=...)` と `rdetoolkit run REF` はカレントディレクトリをプロジェクトのルートとして次の順に探し、最初に見つかったものだけを使います。複数のファイルを併合することはありません。

1. `<ルート>/rdeconfig.yaml`(v2 形式)
2. `<ルート>/pyproject.toml` の `[tool.rdetoolkit]`(v2 形式)。ファイルがあってもこの表がなければ飛ばします
3. `<データルート>/tasksupport/` の `rdeconfig.yaml`、`rdeconfig.yml`、`pyproject.toml` の順(v1 形式。v1 のローダーで読み、`RdeConfig` に変換します)
4. どれもなければ `RdeConfig()` の既定値

データルートは、ルート自体の名前が `data` ならルート、`<ルート>/data` があればそれ、ルートの直下に `inputdata/`、`invoice/`、`tasksupport/` のどれかがあればルート、どれでもなければ `<ルート>/data` です。

ルート直下の `rdeconfig.yml`(拡張子 `.yml`)は探しません。

### v1 の入口

`run(custom_dataset_function=...)` で `config` を省略すると、v1 のローダー `rdetoolkit.config.load_config` で `<データルート>/tasksupport/` を探します。順序は YAML(`rdeconfig.yaml`、`rdeconfig.yml`)、次に `pyproject.toml` で、どれもなければカレントディレクトリの `pyproject.toml` を読みます。読んだ `Config` は v1 形式として `RdeConfig` に変換されます。v1 の入口はルート直下の v2 形式の設定を読みません。

### 明示した設定と上書き

`run()` の `config` 引数と CLI の `--config` は次のように扱われます。

- マッピング(dict)と `--config` の YAML は、探索で見つかった設定に再帰的にマージされます。マッピングの値が優先します。
- 設定オブジェクト(`Config` または `RdeConfig`)は、設定ファイルを読まずにそのまま設定の全体として使われます。

`rdetoolkit.runner.load_run_config(root, overrides=...)` は flow の入口と同じ探索とマージをして、実行に使われる `RdeConfig` を返します。

## v2 形式(RdeConfig)

`RdeConfig` とその子モデルは、どれも未知のキーを拒否します(`extra="forbid"`)。綴りの誤り、v1 にしかないキー(`traceback:` など)、型や値の誤りは、設定の読み込みの段階で 1002 `ConfigLoadFailed` になります。メッセージには `invalid fields: system.save_rwa (extra_forbidden)` のように、問題のフィールドと理由が入ります。

```yaml title="rdeconfig.yaml(プロジェクト直下、v2 形式)"
system:
  extended_mode: multidatatile
  save_thumbnail_image: true
execution:
  on_iteration_error: fail_fast
  type_check: "warn"
custom:
  sample_rate: 100
```

### system

| キー | 型 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `extended_mode` | str | 省略(モードを自動で選ぶ) | データ登録モード。書ける値は下の表を参照してください。`null` は省略と同じです |
| `save_raw` | bool | `false` | 入力ファイルを `raw/` に保存します |
| `save_nonshared_raw` | bool | `true` | 入力ファイルを `nonshared_raw/` に保存します |
| `save_thumbnail_image` | bool | `false` | 代表画像からサムネイル画像を作ります |
| `magic_variable` | bool | 省略(flow の入口では `auto`) | invoice の `basic.dataName` と `basic.description` に書いた `${...}` を展開するか。[マジック変数の設定](#マジック変数補間の設定) を参照してください |
| `save_invoice_to_structured` | bool | `false` | 処理後の `invoice.json` を `structured/` にも保存します |
| `feature_description` | bool | `true` | メタデータ定義で `_feature` を付けた項目を invoice の説明欄へ転記します |

#### extended_mode に書ける値

`extended_mode` には次の正式名か旧名を、大文字小文字まで正確に書きます。それ以外の値(`multitile` や `Smarttable` など)は 1002 `ConfigLoadFailed` になり、メッセージに正式名と旧名の一覧が入ります。

| モード | 正式名 | 旧名(完全一致なら受け付ける) |
| --- | --- | --- |
| インボイスモード | `invoice` | `Invoice` |
| エクセルインボイスモード | `excelinvoice` | `ExcelInvoice` |
| マルチデータタイル | `multidatatile` | `MultiDataTile` |
| スマートテーブル | `smarttable` | `SmartTableInvoice` |
| RDE フォーマット | `rdeformat` | `RDEFormat` |

旧名の `RDEFormat` だけは扱いが違います。flow の入口では `rdeformat` として扱いますが、v1 コールバック入口では invoice として扱います(v1 の挙動を保つため)。設定のダイジェスト(`config_digest`)も `RDEFormat` と `rdeformat` で別の値になります。

#### モードの決まり方

flow の入口では、`extended_mode` を明示すると、そのモードで実行します。入力ファイルが別のモードを示しているときは、上書きせずにエラーで止めます。

| 状況 | flow の入口の結果 |
| --- | --- |
| `extended_mode` を省略し、`inputdata/` に `smarttable_*.csv` / `.tsv` / `.xlsx` か `*_excel_invoice.xlsx` / `.xls` が 1 つある | そのファイルが示すモード(`smarttable` か `excelinvoice`) |
| `extended_mode` を省略し、そうしたファイルがない | `invoice` |
| 明示したモードと、入力ファイルが示すモードが違う(明示した `invoice` も含む) | 1005 `ModeInputConflict` |
| `smarttable` か `excelinvoice` を明示したのに、対応するファイルがない。`rdeformat` を明示したのに ZIP がない | 1008 `ModeInputMissing` |
| SmartTable と ExcelInvoice の入力が合わせて 2 つ以上ある、ZIP が 2 つ以上ある、ZIP のメンバー名が曖昧 | 1007 `AmbiguousModeInput` |

v1 コールバック入口 `run(custom_dataset_function=...)` は v1 の優先順位を保ちます。SmartTable と ExcelInvoice のファイルは設定より優先し、`extended_mode` を明示していてそれと違うモードになったときは警告 W1001 `ModeOverriddenByFileDetection` を出して処理を続けます。モードの考え方は [登録モードの考え方](/rdetoolkit/concepts/registration-modes) を参照してください。

### execution

| キー | 型 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `on_iteration_error` | `continue` \| `fail_fast` | `"continue"` | タイルが失敗したとき残りのタイルを続けるか(`continue`)、そこで止めるか(`fail_fast`)。v1 形式から変換した設定では既定が変わります([下の表](#on_iteration_error-の実際の既定値)) |
| `type_check` | `off` \| `warn` \| `strict` | `"off"` | ノードの引数と戻り値を型注釈と照合するか。`off` は照合しません。`warn` は不一致で `UserWarning` を出します。`strict` は不一致で 3002 `NodeTypeMismatch` を送出し、その呼び出しを失敗にします |

`type_check` は上の 3 つの値しか受け付けません。`Strict` のような大文字小文字の違いや綴りの誤りは、設定の読み込みの段階で 1002 `ConfigLoadFailed`(`execution.type_check (literal_error; expected 'off', 'warn' or 'strict')`)になります。

### provenance

ノード呼び出しの記録(コールログ)に関する設定です。キー名は `provenance` ですが、記録されるのは呼び出しの順序、所要時間、成否、入出力の型の要約で、値の由来(lineage)は記録しません。

| キー | 型 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `repr_head` | `on` \| `off` | `"on"` | 入出力の型の要約に、値の `repr()` の先頭を含めるか |
| `repr_head_len` | int | `80` | `repr()` の先頭として残す文字数 |

:::warning[`on` / `off` は引用符で囲む]
YAML では、引用符のない `on` / `off` は真偽値として読まれます。`repr_head: off` や `type_check: off` と書くと値が `false` になり、設定の読み込みが 1002 `ConfigLoadFailed` で失敗します。`repr_head: "off"` のように引用符で囲んでください。
:::

### smarttable

| キー | 型 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `save_table_file` | bool | `false` | 元の SmartTable ファイルを `raw/` / `nonshared_raw/` に保存します。有効にすると元ファイルが `divided/0001` に登録され、データ行は `divided/0002` 以降になります |

### multidata_tile

| キー | 型 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `order` | `name` \| `filesystem` | `"name"` | MultiDataTile でタイルを割り当てる順序。`name` は入力ファイルの名前順(v1 の MultiDataTile と同じ)、`filesystem` は `inputdata/` を `Path.glob("*")` で列挙した順です。列挙順はファイルシステムに依存し、マシン間で同じになる保証はありません |

v2 形式の `multidata_tile` には `order` しか書けません。タイルの失敗の扱いは `execution.on_iteration_error` で指定します。

### registration

1 つのテンプレートで複数の登録モードを受け付けるときの、モードの選び方です。省略すると、従来どおり `system.extended_mode` と入力ファイルでモードを選びます。`registration` と `system.extended_mode` の両方を書くと 1002 になります。規則とモードの組み合わせの一覧は [登録モードの考え方](/rdetoolkit/concepts/registration-modes#multi-mode-templates) にあります。

| キー | 型 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `selection` | `auto` \| `fixed` | (必須) | `auto` は入力ファイルから選び、なければ `fallback_mode` にします。`fixed` は `mode` の 1 つだけを要求します |
| `mode` | モードの名前 | `null` | `selection: fixed` で要求するモード。`auto` では書けません |
| `supported_modes` | モードの名前のリスト | `null` | `selection: auto` で受け付けるモード。空にできず、重複も書けません。`fixed` では書けません |
| `fallback_mode` | モードの名前 | `null` | `selection: auto` で特殊な入力ファイルがないときのモード。`supported_modes` に含まれ、`smarttable` と `excelinvoice` 以外である必要があります。`fixed` では書けません |

モードの名前は正式な名前(`invoice`、`multidatatile`、`smarttable`、`excelinvoice`、`rdeformat`)だけを書けます。

### custom

`custom` は任意のキーと値を置けるマッピングです(既定値は空)。flow には予約型 `RdeConfig` の `config.custom` として渡されます。ただし `custom.interpolation` だけは rdetoolkit が読みます(次の節)。

## マジック変数(補間)の設定

マジック変数は、invoice の文字列に `${filename}` などの式を書き、実行時に値で置き換える機能です。flow の入口では補間仕様バージョン 1 が適用され、v1 コールバック入口は従来の挙動を保ちます。書ける式と展開の規則は [マジック変数](/rdetoolkit/usage/config/magic_variable) を参照してください。

flow の入口での動作は `system.magic_variable` と `custom.interpolation` の組み合わせで決まります。

| 設定 | 補間のポリシー |
| --- | --- |
| `system.magic_variable` を省略 | `auto`。対象フィールドの文字列に `${...}` が含まれるときだけ、厳密に解析して展開します。含まない文字列は変更しません |
| `system.magic_variable: true` | `enabled`。式を展開します |
| `system.magic_variable: false` | `disabled`。式を展開せず、そのまま残します。対象フィールドに式が残っていると診断を出します |

```yaml title="custom.interpolation で明示する"
custom:
  interpolation:
    policy: auto
    missing: error
```

| キー | 値 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `policy` | `auto` \| `enabled` \| `disabled` | `system.magic_variable` から決まる(省略なら `auto`) | 補間のポリシー |
| `missing` | `error` \| `omit` | `error` | 参照元がない、キーがない、null、空文字、空リストのときの扱い。`error` はエラーにし、`omit` はその値を省きます |

`custom.interpolation` に `policy` と `missing` 以外のキーがある場合、値が上の候補にない場合、`system.magic_variable` を明示したうえでそれと矛盾する `policy` を書いた場合は、4009 `InvalidMagicExpression` になります。

v1 コールバック入口では、`system.magic_variable` の既定値は `false` で、`true` のときだけ `${filename}` などを置き換えます。`custom.interpolation` は使いません。

設定のダイジェストは `magic_variable` を省略した場合と `false` を明示した場合を区別します。

## v1 形式(Config)

`data/tasksupport/` に置く設定です。トップレベルの `Config` は未知のキーを受け付けます(`extra="allow"`)。

### system(v1)

| キー | 型 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `extended_mode` | str \| null | `null` | `rdeformat` か `MultiDataTile`(大文字小文字も一致させる)。それ以外の値は読み込みのエラーで、flow の入口では 1002 になります。`null` はモード未設定です |
| `save_raw` | bool | `false` | v2 形式と同じ |
| `save_nonshared_raw` | bool | `true` | v2 形式と同じ |
| `save_thumbnail_image` | bool | `false` | v2 形式と同じ |
| `magic_variable` | bool | `false` | `true` で `${filename}` などを置き換えます |
| `save_invoice_to_structured` | bool | `false` | v2 形式と同じ |
| `feature_description` | bool | `true` | v2 形式と同じ |

v1 形式では SmartTable と ExcelInvoice を `extended_mode` に書きません。入力ファイルの名前から判定されます。

### multidata_tile(v1)

| キー | 型 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `ignore_errors` | bool | `false` | `true` でタイルの失敗を無視して続けます |
| `order` | `name` \| `filesystem` | `"name"` | v2 形式と同じ |

### smarttable(v1)

| キー | 型 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `save_table_file` | bool | `false` | v2 形式と同じ |

### traceback(v1)

失敗時に標準エラー出力へ出すトレースバックの整形設定です。使われるのは v1 の入口 `run(custom_dataset_function=...)` だけです。

| キー | 型 | 既定値 | 説明 |
| --- | --- | --- | --- |
| `enabled` | bool | `false` | 整形したトレースバックを有効にします |
| `format` | str | `"duplex"` | `compact`、`python`、`duplex` のいずれか |
| `include_context` | bool | `false` | ソースコードの前後を含めます |
| `include_locals` | bool | `false` | ローカル変数を含めます |
| `include_env` | bool | `false` | 環境情報を含めます |
| `max_locals_size` | int | `512` | ローカル変数の表現の上限(UTF-8 のバイト数)。1 以上 |
| `sensitive_patterns` | list[str] | `[]` | マスクする機密情報のパターンを追加します |

`TracebackSettings` の docstring には `include_context` の既定値が `True` と書かれていますが、実際の既定値は `false` です。

## v1 形式から v2 形式への変換

Runner が v1 形式の設定を `RdeConfig` に変換するときの規則です。

| v1 のキー | v2 のキー | 変換 |
| --- | --- | --- |
| `system.extended_mode` | `system.extended_mode` | 値をそのまま移します。`null` のときはキーを省き、モード未設定として扱います |
| `system.save_raw` ほか `system.*` の 6 キー | `system.*` の同名キー | 値をそのまま移します。`magic_variable` は v1 の側で書いたときだけ移します |
| `multidata_tile.ignore_errors` | `execution.on_iteration_error` | `true` は `continue`、`false` は `fail_fast` |
| (`multidata_tile.ignore_errors` なし) | `execution.on_iteration_error` | `fail_fast` |
| `multidata_tile.order` | `multidata_tile.order` | 値をそのまま移します |
| `registration`(`selection` を持つ節) | `registration` | 値をそのまま移します。`selection` を持たない `registration:` の節は、下の「その他のトップレベルの節」の規則で `custom.registration` に入ります |
| `smarttable.save_table_file` | `smarttable.save_table_file` | 値をそのまま移します |
| `traceback.*` | なし | Runner の設定には含めず、警告も出しません。v1 の入口のトレースバック整形にだけ使われます |
| `custom` | `custom` | 値をそのまま移します |
| その他のトップレベルの節(マッピング) | `custom.<キー>` | `sem:` や `xps:` のような独自の節は、警告なしで `config.custom["sem"]` として読めます |
| v1 の節名に似た綴りの節(`sytem:` など) | `custom.<キー>` | `custom` に移しますが、設定は適用されません。`UserWarning`(`Legacy configuration key 'sytem' is preserved under custom and its settings are not applied; 'sytem' looks like the v1 section 'system'. ...`)を出します |
| その他のトップレベルのキー(マッピングでない値) | `custom.<キー>` | `custom` に移し、`custom:` の下に移すよう促す `UserWarning` を出します |

`execution.*`、`provenance.*` に対応する v1 のキーはありません。v1 形式のファイルに `execution:` の節を書いても、上の規則で `custom.execution` に入るだけで、`type_check` などとしては使われません。v1 形式から変換した設定では、これらはいつも既定値です(`on_iteration_error` だけは上の規則で決まります)。

## on_iteration_error の実際の既定値

`execution.on_iteration_error` の既定値は `continue` ですが、v1 形式の設定を読んだときは変換が `fail_fast` から始まります。そのため、実際の既定値は設定の置き場所で変わります。

| 設定 | 実際の値 |
| --- | --- |
| 設定ファイルなし | `continue` |
| プロジェクト直下の v2 形式 `rdeconfig.yaml`(`execution` の指定なし) | `continue` |
| `data/tasksupport/rdeconfig.yaml`(`multidata_tile.ignore_errors` の指定なし) | `fail_fast` |
| `data/tasksupport/rdeconfig.yaml` で `multidata_tile.ignore_errors: true` | `continue` |

v1 形式の設定は `data/tasksupport/` に置くものなので、既存の構造化処理を flow の入口で実行すると、多くの場合 `fail_fast` で動きます。flow の入口で残りのタイルを続けたい場合は、プロジェクト直下の v2 形式の設定に `execution.on_iteration_error: continue` を書くか、`--config` で上書きしてください。

`continue` で一部のタイルだけが失敗すると、RunReport の `status` は `partial` になります。flow の入口ではすべてのタイルが失敗すると `failed` です。v1 の入口は v1 の契約を保ち、`continue` で全タイルが失敗しても `partial` として扱います。
