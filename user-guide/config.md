---
title: 設定ファイル
slug: user-guide/config
sidebar:
  label: 設定ファイル
---

このページでは、構造化処理の動作を設定ファイルで変える方法を説明します。生データのコピー、サムネイルの作成、データ登録モード、タイルが失敗したときの続け方などを設定できます。v2 には、v1 と同じ `data/tasksupport/` に置く v1 形式と、プロジェクト直下に置く v2 形式の 2 つの設定ファイルがあります。どちらも Runner の中で同じ `RdeConfig` に変換され、flow には `config: RdeConfig` として渡されます。

## 2 つの形式

| | v1 形式 | v2 形式 |
|---|---|---|
| 置き場所 | `data/tasksupport/` | プロジェクト直下(`main.py` を実行するディレクトリ) |
| ファイル名 | `rdeconfig.yaml`、`rdeconfig.yml`、`pyproject.toml` の `[tool.rdetoolkit]` | `rdeconfig.yaml`、`pyproject.toml` の `[tool.rdetoolkit]` |
| 書けるセクション | `system`、`multidata_tile`、`smarttable`、`traceback`、`custom` | `system`、`execution`、`provenance`、`custom`、`smarttable`、`multidata_tile`(`order` だけ) |
| 未知のトップレベルの節 | `custom` の下に移される。v1 の節名に似た綴り(`sytem:` など)のときは `UserWarning` が出る | エラー(1002 `ConfigLoadFailed`) |
| `on_iteration_error` の既定値 | `fail_fast` | `continue` |
| 読み込み方 | v1 の読み込み処理で読み、`RdeConfig` に変換する | `RdeConfig` としてそのまま検証する |

RDE に提出する構造化処理では、v1 と同じく `data/tasksupport/rdeconfig.yaml` に置く v1 形式が基本です。`execution` や `provenance` の設定が必要なときは v2 形式を使います。

## 探索の順序

`run(flow=...)` を `config` なしで呼ぶと、Runner は次の順に設定ファイルを探し、最初に見つかった 1 つだけを使います。複数のファイルの内容は合成しません。

1. プロジェクト直下の `rdeconfig.yaml`(v2 形式)
2. プロジェクト直下の `pyproject.toml` の `[tool.rdetoolkit]`(v2 形式)
3. `data/tasksupport/rdeconfig.yaml`(v1 形式)
4. `data/tasksupport/rdeconfig.yml`(v1 形式)
5. `data/tasksupport/pyproject.toml` の `[tool.rdetoolkit]`(v1 形式)
6. どれもなければ既定値

プロジェクト直下の `pyproject.toml` に `[tool.rdetoolkit]` がなければ、そのファイルは飛ばして次を探します。プロジェクト直下の `rdeconfig.yml` は探しません。

:::warning[プロジェクト直下の設定ファイルが優先されます]
プロジェクト直下に `rdeconfig.yaml` があると、`data/tasksupport/rdeconfig.yaml` は読まれません。v1 の構造化処理を v2 で動かすときに、`data/tasksupport/` の設定が効かない場合は、プロジェクト直下に設定ファイルがないか確認してください。
:::

## system セクション

`system` セクションはどちらの形式でも同じキーを持ち、既定値も v1 と同じです。次の例は入力ファイルを `nonshared_raw/` ではなく `raw/` にコピーし、サムネイルを作る設定です。既定値ではありません。既定値は例の下の表を見てください。

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: null
  save_raw: true
  save_nonshared_raw: false
  save_thumbnail_image: true
  magic_variable: false
  save_invoice_to_structured: false
  feature_description: true
```

| キー | 型 | 既定値 | 内容 |
|---|---|---|---|
| `extended_mode` | string | 未指定 | データ登録モード。書ける値は[次の節](#extended_mode)を参照 |
| `save_raw` | boolean | `false` | 入力ファイルを `raw/` にコピーする |
| `save_nonshared_raw` | boolean | `true` | 入力ファイルを `nonshared_raw/` にコピーする |
| `save_thumbnail_image` | boolean | `false` | `main_image/` の画像からサムネイルを作る |
| `magic_variable` | boolean | 未指定 | 送り状のデータ名などのマジック変数(`${filename}` など)を置換する。未指定のときの動作は入口で違う(下記) |
| `save_invoice_to_structured` | boolean | `false` | `invoice.json` を `structured/` にも保存する |
| `feature_description` | boolean | `true` | `_feature` を付けたメタデータの値を説明欄に転記する |

`save_raw` と `save_nonshared_raw` を両方 `true` にすると、入力ファイルは `raw/` と `nonshared_raw/` の両方にコピーされます。どちらか一方だけを `true` にしてください。

入力ファイルのコピーは flow を呼ぶ前に、サムネイルの作成、マジック変数の置換、説明欄への転記は flow が成功した後に、Runner が行います。flow でこれらを書く必要はありません。各機能の詳細は[マジック変数](/rdetoolkit/usage/config/magic_variable)と[データタイル説明欄の自動転記](/rdetoolkit/usage/structured_process/feature_description)を参照してください。

`magic_variable` を書かなかったとき、v1 の入口(`run(custom_dataset_function=...)`)では v1 と同じく `false` として扱います。flow の入口(`run(flow=...)`)では `auto` として扱い、`basic.dataName` と `basic.description` に `${...}` が書かれているときだけ置換します。`true` と書けば常に置換し、`false` と書けば置換しません。flow の入口での置換の規則とエラーは[マジック変数](/rdetoolkit/usage/config/magic_variable)を参照してください。

### extended_mode

`extended_mode` は入力をどのデータ登録モードで処理するかを指定します。書ける値は設定ファイルの形式で違います。

| 値 | モード | v1 形式 | v2 形式 |
|---|---|---|---|
| 未指定または `null` | 入力から自動で選ぶ(下記) | 可 | 可 |
| `MultiDataTile` | マルチデータタイル | 可 | 可 |
| `rdeformat` | RDEFormat | 可 | 可 |
| `invoice`、`excelinvoice`、`multidatatile`、`smarttable` | 各モード | 不可(1002) | 可 |
| `Invoice`、`ExcelInvoice`、`SmartTableInvoice`、`RDEFormat` | 各モード(旧表記) | 不可(1002) | 可 |

値は大文字と小文字を区別して、完全に一致するものだけを受け付けます。v1 形式では v1 と同じく `MultiDataTile` と `rdeformat` だけが書けます。v2 形式では正式な名前(`invoice`、`excelinvoice`、`multidatatile`、`smarttable`、`rdeformat`)と旧表記を書けます。それ以外の値はどちらの形式でも設定の読み込みでエラー(1002)になります。

```text
[ConfigLoadFailed] Invalid system.extended_mode. Valid names: invoice, excelinvoice, multidatatile, smarttable, rdeformat. Legacy aliases: Invoice, MultiDataTile, SmartTableInvoice, ExcelInvoice, RDEFormat.
```

`extended_mode` を書かない(または `null`)と、入力ファイルからモードを選びます。`inputdata/` に `smarttable_*.xlsx`(`.csv`、`.tsv`)があれば SmartTable、`*_excel_invoice.xlsx`(`.xls`)があれば ExcelInvoice、どちらもなければ invoice モードです。

`extended_mode` を書いたときの扱いは入口で違います。設定ファイルの形式ではなく、どちらの入口で実行したかで決まります。

| 入口 | 書いたモードと入力ファイルが食い違うとき |
|---|---|
| flow の入口(`run(flow=...)`、`rdetoolkit run REF`) | エラー(1005 `ModeInputConflict`)。たとえば `invoice` や `MultiDataTile` を書いたのに `smarttable_*.csv` がある場合 |
| v1 の入口(`run(custom_dataset_function=...)`) | v1 と同じく入力ファイルの判定を優先し、警告 W1001(`ModeOverriddenByFileDetection`)を出す |

flow の入口では、ほかに次の場合もエラーになります。特殊な形式のファイルが 2 つ以上あるときは 1007(`AmbiguousModeInput`)、`smarttable` や `excelinvoice`、`rdeformat` を書いたのに対応する入力がないときは 1008(`ModeInputMissing`)です。自動で選んでほしいときは、`extended_mode` を書かないでください。`invoice` と書くと「自動で選ばずに invoice モードで処理する」という意味になります。

1 つのテンプレートで複数のモードを受け付けたいときは、`extended_mode` の代わりに `registration` の節を書きます(v1 形式と v2 形式のどちらにも書けます)。`registration` と `extended_mode` を両方書くと 1002 になります。書き方は[設定リファレンス](/rdetoolkit/reference/config#registration)と[登録モードの考え方](/rdetoolkit/concepts/registration-modes#multi-mode-templates)を参照してください。

各モードの詳細は[データ登録モード](/rdetoolkit/usage/mode/mode)を参照してください。

## タイルが失敗したときの続け方

複数のデータタイルを登録するモードで、あるタイルの flow が失敗したときに、残りのタイルを続けるか止めるかは `execution.on_iteration_error` で決まります。

| 値 | 動作 |
|---|---|
| `continue` | 残りのタイルを続ける。一部のタイルだけ失敗すると、実行の状態は `partial` になる |
| `fail_fast` | 最初に失敗したタイルで止める |

既定値は設定ファイルの形式で変わります。

- 設定ファイルがない場合と、v2 形式の場合は `continue` です。
- v1 形式(`data/tasksupport/` の設定ファイル)の場合は `fail_fast` です。`multidata_tile.ignore_errors: true` のときだけ `continue` になります。

`execution` セクションは v1 形式には書けません。`data/tasksupport/rdeconfig.yaml` に `execution:` を書いても、ほかの独自の節と同じく `custom.execution` に移されるだけで、設定は効きません。警告も出ないので注意してください。v1 形式で残りのタイルを続けるには `multidata_tile.ignore_errors: true` を使います。

```yaml title="data/tasksupport/rdeconfig.yaml(v1 形式)"
system:
  extended_mode: "MultiDataTile"

multidata_tile:
  ignore_errors: true
```

```yaml title="rdeconfig.yaml(v2 形式、プロジェクト直下)"
system:
  extended_mode: "MultiDataTile"

execution:
  on_iteration_error: fail_fast
```

v1 の入口(`run(custom_dataset_function=...)`)は、どちらの形式でも v1 と同じ規則で動きます。失敗の扱いと終了コードは[エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)を参照してください。

## タイルの順序

MultiDataTile モードで、入力ファイルをどの順にデータタイル(`data/`、`divided/0001`、…)へ割り当てるかは `multidata_tile.order` で決まります。v1 形式と v2 形式のどちらにも書けます。

| 値 | 動作 |
|---|---|
| `name`(既定) | パスの文字列順に並べる。v1 の MultiDataTile と同じ。`10.txt` は `2.txt` より前になる |
| `filesystem` | `inputdata` を `Path.glob("*")` で列挙した順のまま割り当てる |

`filesystem` は、v1 の構造化処理が `for f in inputdata.glob("*")` のように自分で入力を列挙してタイルを作っていた場合に、その順序を再現するためのものです。列挙順はファイルシステムに依存し、マシンが変わっても同じになるとは限りません。`name` と `filesystem` 以外の値は、flow の入口では設定エラー(1002)、v1 の入口では v1 と同じ設定ファイルのエラー(999)になります。

```yaml title="data/tasksupport/rdeconfig.yaml(v1 形式)"
system:
  extended_mode: "MultiDataTile"

multidata_tile:
  order: filesystem
```

v2 形式の `multidata_tile` に書けるのは `order` だけです。v1 形式の `multidata_tile.ignore_errors` を v2 形式に書くとエラー(1002)になります。代わりに `execution.on_iteration_error` を使います。

## v2 形式だけのセクション

### execution

| キー | 値 | 既定値 | 内容 |
|---|---|---|---|
| `on_iteration_error` | `continue`、`fail_fast` | `continue` | タイルが失敗したときに残りを続けるか |
| `type_check` | `off`、`warn`、`strict` | `off` | `@node` の引数と戻り値を型注釈で検査するか。`warn` は警告、`strict` は失敗(3002)にする。この 3 つ以外の値(`Strict` などの大文字を含む)は、設定の読み込みでエラー(1002)になる |

### provenance

実行記録(コールログ)に、ノードの入出力の値の先頭部分を残すかを決めます。

| キー | 値 | 既定値 | 内容 |
|---|---|---|---|
| `repr_head` | `on`、`off` | `on` | 値の文字列表現の先頭を記録するか |
| `repr_head_len` | 整数 | `80` | 記録する文字数 |

### smarttable

| キー | 値 | 既定値 | 内容 |
|---|---|---|---|
| `save_table_file` | boolean | `false` | SmartTable の元のファイルをデータタイルとして登録する |

`smarttable.save_table_file` は v1 形式にも書けます。`true` にしたときの登録先の変化は[SmartTableInvoice モード](/rdetoolkit/usage/mode/mode_smarttableinvoice)を参照してください。

```yaml title="rdeconfig.yaml(v2 形式の全体の例)"
system:
  save_raw: true
  save_nonshared_raw: false
  save_thumbnail_image: true

execution:
  on_iteration_error: continue
  type_check: "off"

provenance:
  repr_head: "on"
  repr_head_len: 80

smarttable:
  save_table_file: false

custom:
  threshold: 0.5
```

YAML では `off` と `on` が真偽値と解釈されることがあるため、`type_check` と `repr_head` の値は引用符で囲んでください。

## v1 形式のキーとの対応

| v1 形式のキー | v2 の `RdeConfig` | 補足 |
|---|---|---|
| `system.*` | `system.*` | 同じキー、同じ既定値 |
| `multidata_tile.ignore_errors` | `execution.on_iteration_error` | `true` は `continue`、`false` と未指定は `fail_fast` |
| `multidata_tile.order` | `multidata_tile.order` | 同じキー、同じ既定値(`name`) |
| `smarttable.save_table_file` | `smarttable.save_table_file` | |
| `custom` | `custom` | |
| `traceback.*` | なし | flow の入口では警告なしで無視される。v1 の入口では v1 と同じく使われる |
| その他のトップレベルの節(`sem:`、`xps:` など) | `custom.<節の名前>` | 警告は出ない。v1 の節名に似た綴り(`sytem:` など)と、マッピングでない値(`threshold: 0.5` など)のときは `UserWarning` が出る |

`traceback:` は v1 形式でだけ書けます。v2 形式の `rdeconfig.yaml` に書くとエラー(1002)になります。トレースバックの設定は[従来のトレースバック機能](/rdetoolkit/usage/structured_process/traceback)を参照してください。

## flow の中で設定を読む

flow の引数に `config: RdeConfig` を書くと、Runner が実際に使っている設定を受け取れます。`custom` セクションの値は辞書として読めます。

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_thumbnail_image: true

custom:
  thumbnail_image_name: "inputdata/sample_image.png"
  analysis_parameters:
    threshold: 0.5
    iterations: 100
```

```python title="modules/process.py"
from rdetoolkit import flow
from rdetoolkit.types import RdeConfig


@flow
def pipeline(config: RdeConfig) -> None:
    print(config.system.extended_mode)
    print(config.system.save_raw)

    params = config.custom.get("analysis_parameters", {})
    threshold = params.get("threshold", 0.5)
    print(threshold)
```

`custom` は既定で空の辞書です。キーがない場合に備えて `get()` で既定値を指定してください。

```yaml title="YAML形式"
custom:
  image_quality: 85
  analysis_parameters:
    threshold: 0.5
    iterations: 100
```

```toml title="TOML形式"
[tool.rdetoolkit.custom]
image_quality = 85

[tool.rdetoolkit.custom.analysis_parameters]
threshold = 0.5
iterations = 100
```

## main.py で設定を渡す

`workflows.run(flow=..., config=...)` の `config` に何を渡すかで、設定ファイルの扱いが変わります。

| `config` に渡すもの | 動作 |
|---|---|
| なし(`None`) | 設定ファイルを探して使う |
| 辞書 | 見つけた設定ファイルの内容に、辞書の値を再帰的に上書きする |
| `RdeConfig` | そのオブジェクトだけを設定として使う。設定ファイルは読まない |
| v1 の `Config` | v1 形式として変換し、そのオブジェクトだけを使う。設定ファイルは読まない |

```python title="main.py"
from rdetoolkit import workflows

from modules.process import pipeline

if __name__ == "__main__":
    workflows.run(flow=pipeline, config={"system": {"save_raw": True}}, exit_on_failure=True)
```

### load_run_config で設定を読み込む

`rdetoolkit.runner.load_run_config(root=None, *, overrides=None)` は、Runner と同じ探索で設定を読み込み、`RdeConfig` を返します。`root` はプロジェクトのディレクトリまたは `data` ディレクトリで、省略するとカレントディレクトリです。`overrides` は見つけた設定に再帰的に上書きされます。戻り値を `run(flow=..., config=...)` に渡すと、その内容がそのまま設定になります。

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.runner import load_run_config
from rdetoolkit.types import RdeConfig


@flow
def pipeline(config: RdeConfig) -> None:
    print(config.system.extended_mode)


config = load_run_config(overrides={"system": {"extended_mode": "MultiDataTile"}})
report = workflows.run(flow=pipeline, config=config)
if report.status != "success":
    raise SystemExit(1)
```

`overrides` で `"extended_mode": None` を指定すると、設定ファイルで指定したモードを取り消して未指定に戻せます。

### CLI で設定を上書きする

`rdetoolkit run` の `--config` に YAML ファイルを指定すると、その内容が見つけた設定ファイルに上書きされます。`--config` は flow の入口でだけ使えます。

```bash
rdetoolkit run modules.process:pipeline --config override.yaml
```

## 設定ファイルの雛形を作る

`rdetoolkit new config` で、v1 形式の `rdeconfig.yaml` の雛形を作れます。`--preset` には `minimal`(既定)、`full`、`multitile`、`rdeformat`、`smarttable`、`interactive`(質問に答えて作る。`--lang ja` で日本語)を指定できます。出力先は `-o` で指定し、省略するとカレントディレクトリです。同じ名前のファイルがあるときは、確認に答えるか `--force` を付けたときだけ上書きします。

```bash
rdetoolkit new config -o data/tasksupport
rdetoolkit new config --preset multitile -o data/tasksupport
```

`--preset minimal` では次のファイルができます。

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_raw: false
  save_nonshared_raw: true
  magic_variable: false
  save_thumbnail_image: true
  save_invoice_to_structured: false
  extended_mode: null

traceback: # custom traceback settings
  enabled: false
```

:::warning
`new config` が作るファイルには `traceback:` セクションが含まれます。プロジェクト直下に置くと v2 形式として読まれ、エラー(1002)になります。出力先には `data/tasksupport` を指定してください。
:::

## 設定例

### 標準的な設定(invoice モード)

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_raw: true
  save_nonshared_raw: false
  magic_variable: false
  save_thumbnail_image: true
```

### 生データを非公開のディレクトリに登録する

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_raw: false
  save_nonshared_raw: true
  save_thumbnail_image: true
```

### 複数のデータを登録する(MultiDataTile)

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_raw: true
  magic_variable: true
  save_thumbnail_image: true
  extended_mode: "MultiDataTile"
```

### システム間の連携(RDEFormat モード)

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: "rdeformat"
  save_raw: false
  save_nonshared_raw: false
```

## トラブルシューティング

### エラー 1002 ConfigLoadFailed になる

設定ファイルを読み込めないか、内容が不正です。`data/job.failed` と RunReport のエラーに、原因のキーと対処方法(`Remediation:`)が書かれます。次は v2 形式のファイルに `traceback:` を書いたときの `job.failed` です。

```text title="data/job.failed"
ErrorCode=1002
ErrorMessage=Failed to load RDE configuration: invalid fields: traceback (extra_forbidden) Remediation: Fix the reported issue in rdeconfig.yaml (or [tool.rdetoolkit] in pyproject.toml). Unknown keys are rejected: check for typos and remove settings this version does not support.
```

- v2 形式(プロジェクト直下)のファイルに、v2 にないキー(`traceback`、`multidata_tile.ignore_errors` など)やキーの書き間違いがないか確認してください。
- `extended_mode` の値を確認してください。v1 形式に書けるのは `MultiDataTile` と `rdeformat` だけです。v2 形式では[上の表](#extended_mode)の値だけが書けます。
- `execution.type_check` は `off`、`warn`、`strict` のどれかを小文字で書いてください。
- YAML のインデントを確認してください。

```yaml
# 正しい例
system:
  extended_mode: "MultiDataTile"
  save_raw: true

# 間違った例(インデントがない)
system:
extended_mode: "MultiDataTile"
save_raw: true
```

### 設定が反映されない

1. プロジェクト直下に `rdeconfig.yaml` や `[tool.rdetoolkit]` を含む `pyproject.toml` がないか確認します。あれば `data/tasksupport/` の設定は読まれません。
2. ファイル名と置き場所を確認します。プロジェクト直下の `rdeconfig.yml` は読まれません。
3. v1 形式のファイルに `execution` や `provenance` を書いていないか確認します。これらは警告なしで `custom` に移され、効きません。
4. v1 形式の節の名前を書き間違えていないか確認します。`sytem:` のような綴りは `custom` に移され、`UserWarning`(`Legacy configuration key 'sytem' is preserved under custom and its settings are not applied ...`)が出ます。
5. `config: RdeConfig` を受け取る flow で `print(config)` を実行し、実際に使われている値を確認します。

## 次のステップ

- [設定ファイル仕様](/rdetoolkit/reference/config): `RdeConfig` の全フィールド
- [Runner と実行の流れ](/rdetoolkit/concepts/runner): 設定の読み込みからレポートまでの流れ
- [データ登録モード](/rdetoolkit/usage/mode/mode)
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)
