---
title: v1 と結果が変わるケース
slug: migration/differences
---

このページは v2 で v1 と結果が変わるケースの一覧です。v1 から上げた処理のエラーコードや出力が変わったとき、それが意図した変更かどうかを確かめるために使います。比較の基準は v1 系の最新リリース 1.7.1 です。

ページは 4 つに分かれます。

- v1 の入口 `run(custom_dataset_function=...)` のまま v2 に上げたときに変わるもの
- flow の入口(`workflows.run(flow=...)`、`rdetoolkit run <module>:<flow>`)に移ったときに変わるもの。登録モードの選び方もここにあります
- グラフ(`csv2graph`、`rdetoolkit plot`、`plot_lines`)で変わるもの
- 失敗の調べ方と repro で変わるもの

## v1 の入口でも変わるもの

v2 の Runner は入力と送り状(invoice)の検証の一部をコールバックの前に行います。そのため、異常な入力に対するエラーコードや、失敗したときに残る出力が v1 と異なる場合があります。

| ケース | v1(1.7.1) | v2 |
|---|---|---|
| コールバックが `StructuredError(msg, ecode)` を送出 | `job.failed` に `ecode` と `msg` | 同じ |
| コールバックが素の例外を送出 | `ErrorCode=999`、`Unexpected error in <mode> mode: ...` | `ErrorCode=3001`。メッセージはコールバックの名前と例外の型を示し、ユーザーの例外メッセージを含む(例: `Dataset callback main.dataset failed (BadZipFile): File is not a zip file Remediation: ...`、#783)。コールバックから呼んだノードの中の失敗は、そのノード呼び出しの id で報告される |
| `invoice.schema.json` 自体が不正で、コールバックも失敗 | コールバック側のエラーコード(検証はコールバックの後) | `ErrorCode=4001`(スキーマの検証の理由付き)。コールバックは呼ばれない |
| invoice の必須項目を、行やコールバックで補う | 行の反映とコールバックの後に検証する | ExcelInvoice と SmartTable は、両方の入口で元の invoice の内容の検証を省き、行を反映した後のタイルを検証する。v1 の入口では、すべてのモードで内容の検証を後に回すので、コールバックで必須項目を補える(#647)。ファイルの存在の確認(4003)とスキーマ自体の検証(4001)は先に行う |
| 最終的な invoice がスキーマに違反 | モードごとに異なるコード。一部のモードではコールバックが実行済みで、出力も生成済み | 最終成果物の検証で `ErrorCode=4001`。作成済みの成果物は残る。この検証は最後のタイルの後に行うので、複数タイルの実行ではすべてのコールバックが実行済み(1.7.1 は invoice が不正な最初のタイルで停止)。flow の入口の違いは下の「元の invoice の事前検証」を参照 |
| 設定ファイルの探索(`config=None`) | `data/tasksupport` から読み込む | 同じ。不正な設定ファイルは v1 と同じく `ErrorCode=999` |
| `rdesys_<タイムスタンプ>.log` の場所 | `data/logs` | 標準構成では同じ |
| 実行中の SIGTERM | プロセスが終了するだけで、`job.failed` も記録も残らない | `job.failed` に `ErrorCode=3004`(`RunInterrupted`)。`RunReport` も書き出し、完了済みのタイルの成果物は残る。公開入口の終了コードは 1 |
| 同じデータルートで 2 つの実行が同時に動く | 両方の実行が同じタイルのファイルに書き込む。片方が書き換え中の送り状を読んで失敗する(例: `ErrorCode=4010`、`4003`、`1`)か、公開される送り状に両方の実行が混ざることがあった | 後から始めた実行を `ErrorCode=3008`(`RunRootBusy`)で拒否する(#737)。下の「同じデータルートでの同時実行」を参照 |
| `multidata_tile.ignore_errors: true` で全タイルが失敗 | MultiDataTile だけ、全件 `failed` の JSON を返して終了コード 0。他のモードではフラグは無視され、最初の失敗で停止 | v1 の入口は全モードで v1 と同じ。flow の入口では、全タイルの失敗は `failed` となり `job.failed` を書く |
| SmartTable で `invoice_org` から元の invoice を読む | 後のタイルは元の invoice を読めなかった | どのタイルからも元の invoice を読める(#525)。下の「SmartTable の invoice_org」を参照 |

### データ行のない Excel invoice

ヘッダーだけでデータ行がない Excel invoice は、タイルを実行する前に検出されます。v1 の入口では v1 の汎用エラー(999)を保ち、flow の入口では入力検証のエラー `EmptyExcelInvoice`(4004)と、データ行を追加するよう求める案内を返します。invoice シート自体がないブックについては、既存のエラーの扱いを変えていません。

### コールバックが失敗したときのトレースバック

v1 では、コールバックが失敗すると `errors.handle_exception` が標準エラー出力にトレースバックを出します。形式(`compact` / `python` / `duplex`)は `Config.traceback`、なければ環境変数 `TRACE_*`、なければ python 形式の順で決まります。

v2 の v1 の入口も、同じフォーマッタ、同じ設定、同じ優先順でトレースバックを出し、この設定に警告は出しません。違いは次の 3 点です。

- コールバックが素の例外を送出した場合、最も外側の例外は `StructuredError: Unexpected error in <mode> mode: ...` ではなく、[E3001](/rdetoolkit/reference/error-catalog#e3001) のメッセージを持つ `TileExecutionError` になります。ユーザーの例外はその原因として連鎖します。
- `run()` 自体を `except` ブロックの中から呼んだ場合も、例外の連鎖は Python が記録したとおりに表示されます。1.7.1 はこの場合、コールバック自身の暗黙の連鎖を失っていました。
- コールバックの外での失敗(設定、invoice の検証、出力の検証など)でも、`job.failed` が報告するエラーのトレースバックを同じ形式で出力します。

flow の入口(`run(flow=...)`、`rdetoolkit run <module>:<flow>`)は、このトレースバックを出しません。プロジェクト直下に置く v2 形式の `rdeconfig.yaml` に `traceback:` を書くと、設定エラー(1002)になります。v2 で失敗を調べる方法は、下の「失敗の調べ方と repro で変わるもの」を参照してください。

### `rde2util.Meta.assign_vals` が `None` を受け取ったとき(#570)

v1(1.7.1)は値 `None` を文字列 `"None"` として変換します。

- `number` / `integer` / `boolean` の項目は `StructuredError`(`ERROR: failed to cast metaDef value` など)になります。コールバックが捕捉しなければ `job.failed` に `ErrorCode=1` が書かれ、`metadata.json` など以降の出力は作られません。
- `string` の項目は値 `"None"`、`$` 参照の単位は `"unit": "None"` として書き出されます。

v2 では、そのキーは代入されません。`metadata.json` はそのキー(参照単位の場合は `unit`)を含めずに書き出され、コールバックの他の出力もそのまま作られます。`None` 以外の変換できない値は従来どおり `ErrorCode=1` です。

これは Tier 1 API の不具合修正なので、v1 の入口にも適用されます。同じ不具合は 1.7 系にもありますが、修正を含む 1.7.x はまだリリースされていません。1.7.1 にロールバックすると旧挙動に戻ります。今後 1.7.x に同じ修正が入った場合、そのバージョンとの比較ではこの差はなくなります。

### 同じデータルートでの同時実行(#737)

v2 では、先に始まった実行がレポートを書き終えるまでデータルートを占有します。

- 2 つ目の実行は直ちに `ErrorCode=3008`(`RunRootBusy`)で拒否され、そのルートには何も書きません。`job.failed`、実行レポート、イベントログは作られません(v1 の入口が自分で作る `rdesys_<タイムスタンプ>.log` は除きます)。
- v1 の入口と `rdetoolkit run` の終了コードは 1 です。`Runner.run` は失敗の `RunReport` を返します。
- 別のデータルートでの実行には影響しません。
- プロセス間のロックはシステムの一時ディレクトリにあるファイルです。占有したプロセスが終了すると OS が解放します。一時ディレクトリが異なるプロセスどうしは排他されません。

同時に実行する場合は、実行ごとに別のデータルートを使うか、前の実行が終わってから次を始めてください。

### 実行全体の invoice(`invoice_org`)への書き込み(#603)

コールバックや flow が処理の途中で、実行全体の invoice(`paths.invoice_org`)に書き込む使い方は、v2 ではサポートしません。このファイルは、MultiDataTile、ExcelInvoice、RDEFormat では `data/temp/invoice_org.json`、SmartTable では `data/logs/invoice_org.json` です。

- v1(1.7.1)では、後続のタイルの invoice が書き換え後のファイルから作られるため、前のタイルが書いた値がタイルの順に後続へ引き継がれました。
- v2 では、`paths.invoice_org` は読み取り専用の入力です。Runner は各タイルの invoice を登録時の invoice から作ります(ExcelInvoice と SmartTable は、その行で上書きします)。タイル固有の値はそのタイルの flow の中で求め、`save_invoice` でそのタイルの `invoice.json` に書いてください。
- v2 の MultiDataTile では、v1 の入口でも flow の入口でも、1 つ目のタイルが `invoice_org` に書いた値が 2 つ目以降のタイルの invoice に現れることを確かめました。ただし、`invoice_org` への書き込みが後続のタイルに届くかどうかは v2 では定めていません。この挙動に頼らないでください。

### SmartTable の invoice_org(#525)

v1 の SmartTable モードでは、`invoice_org` は `invoice/invoice.json` そのものでした。タイル 0 がこのファイルをその行とマージした invoice で上書きするため、上書きの後に処理されるタイルは元の invoice を読めませんでした。

v2 では元の invoice を `logs/invoice_org.json` にバックアップします。flow の `paths.invoice_org` も、コールバックの `resource_paths.invoice_org` も、このファイルを指します。どのタイルからも元の invoice を読め、`${invoice:...}` のマジック変数も元の invoice を参照します。SmartTable はアップロードされた ZIP を `temp/` に展開するので、`invoice_org.json` という名前の ZIP のメンバーを上書きしないよう、バックアップは `temp/` に置きません。

## flow の入口に移ると変わるもの

ここからは、`run(flow=...)` や `rdetoolkit run <module>:<flow>` で実行したときの違いです。v1 の入口には当てはまりません。

### 戻り値と終了コード

| 項目 | v1 の入口 | flow の入口 |
|---|---|---|
| 戻り値 | 各タイルの status の一覧の JSON 文字列 | `RunReport`(`status` は `success` / `partial` / `failed`) |
| 失敗時のプロセス | `SystemExit(1)` | 既定では `RunReport` を返すだけで、プロセスは 0 で終わる。`exit_on_failure=True` で失敗 1、一部失敗 2 |
| `rdetoolkit run` CLI の終了コード | `run <モジュールまたはファイル>::<関数>` は成功で `0`、例外で `1`(この形は v2 でも使える。[CLI コマンド名の変更](/rdetoolkit/migration/cli-renames)を参照) | `0` 成功 / `1` 失敗 / `2` 一部失敗 / `3` 使い方の誤り |

`exit_on_failure=True` を指定すると、RunReport、`job.failed`、完了済みの成果物を確定してから終了します。同じ値は `RunReport.exit_code` でも得られます。`exit_code` は `status` から決まる値で、run report の JSON には書かれません。本番の `main.py` では、失敗をプロセスの終了コードに反映するため、次のように書いてください。

{/* test: ga572-main */}
```python title="main.py(末尾)"
if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

### タイルが失敗したときの続行と停止

`on_iteration_error` は、あるタイルが失敗したときに、残りのタイルを続けるか(`continue`)、そこで止めるか(`fail_fast`)を決める設定です。v1 の入口は v1 の規則(即時停止)を保ちます。flow の入口では、どの設定ファイルから読んだかで既定値が変わります。

| 設定の読み込み元 | 既定値 |
|---|---|
| 設定ファイルなし、または `run(flow=..., config={...})` に辞書を渡した場合 | `continue` |
| プロジェクト直下の v2 形式の `rdeconfig.yaml` | `continue` |
| `data/tasksupport/rdeconfig.yaml`(v1 形式) | `fail_fast`。`multidata_tile.ignore_errors: true` のときだけ `continue` |

実際の構造化処理は `data/tasksupport/rdeconfig.yaml` を持つことが多いため、そのまま flow の入口に移ると、v1 と同じ即時停止になります。v1 形式の設定は Runner が v2 の設定に変換し、その変換が `fail_fast` から始まるためです。

3 ファイルの MultiDataTile の実行で 2 番目のファイルだけが失敗する flow を使い、それぞれの場合を確かめました。

| 設定 | 実行されたタイル | `status` |
|---|---|---|
| 設定ファイルなし(モードは `config=` の辞書で指定) | 3(成功・失敗・成功) | `partial` |
| `data/tasksupport/rdeconfig.yaml` | 2(成功・失敗で停止) | `failed` |
| `data/tasksupport/rdeconfig.yaml` に `multidata_tile.ignore_errors: true` | 3 | `partial` |
| プロジェクト直下の `rdeconfig.yaml`(`execution` の指定なし) | 3 | `partial` |
| プロジェクト直下の `rdeconfig.yaml` に `execution.on_iteration_error: fail_fast` | 2 | `failed` |

どちらの動作が必要かは、明示的に書くことをすすめます。プロジェクト直下の `rdeconfig.yaml` は v2 形式で、`execution.on_iteration_error` を書けます。v1 にしかないキー(`multidata_tile.ignore_errors` など)を書くと、未知のキーとして設定エラー(1002)になります。v2 形式の `multidata_tile` に書けるのは `order` だけです。

```yaml title="rdeconfig.yaml(プロジェクト直下)"
execution:
  on_iteration_error: fail_fast
```

### 元の invoice の事前検証

invoice、MultiDataTile、RDEFormat の flow の入口は、元の invoice もタイルの前に検証します。そのため、flow の中で必須項目の欠けを補うことはできません。この早期の検証で失敗した場合、flow は呼ばれず、タイルの成果物も作られません(`job.failed`、ログ、run report は残ります)。v1 の入口ではコールバックで必須項目を補えます(上の表を参照)。

### SmartTable の未定義のマッピング列(#782)

SmartTable のマッピング列の書き込み先(`custom/<key>`、`basic/<key>`、`sample/<key>`)が `invoice.schema.json` に定義されていない場合の扱いが変わります。

- v1(1.7.1)は、空のセル(NaN、または `strip()` の後に空)をスキーマを引く前に読み飛ばすので、全行が空の列は無視されます。空でない `custom/` のセルは、それより前の行を処理した後、その行に着いた時点で `ErrorCode=1`(`Field 'custom.<key>' is not defined in invoice.schema.json.`)で失敗します。空でない `basic/` / `sample/` のセルはそのままタイルの invoice に書き込まれます。
- v2 の v1 の入口は v1 と同じです。
- v2 の flow の入口は行を処理する前に表全体を検査します。全行が空の列は同じく無視しますが、どこか 1 行でも空でないセルがあれば `ErrorCode=4005`(`unknown_custom_field` / `unknown_invoice_field`)で失敗し、どの行も処理しません。マッピングのヘッダーの形式の誤り(重複、不正なパス、未知のプレフィックス、マッピングのヘッダーがない)と、`meta/` の定義の誤りは、列が空でも 4005 で失敗します。

### invoice の custom の値の変換(#603)

v1 の `castval` / `_assign_invoice_val` を v2 の `set_custom_fields` に置き換えると、次の点で結果が変わります。使い方は [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) にあります。

| 入力 | v1 の `castval` / `_assign_invoice_val` | v2 の `set_custom_fields` |
|---|---|---|
| format が `uri` / `uuid` / `markdown` などの `string` の項目 | v1.7.1 までは、日付として解釈しようとして失敗する(v1.7.2 と v2 で #622 により修正) | 値をそのまま保持する。日付として解釈するのは `date` / `date-time` / `time` だけ |
| 解釈できない日付、日付の format に文字列以外の値 | dateutil の `ValueError` / `TypeError` がそのまま送出される | v1 と同じ型の不一致のメッセージの `StructuredError`(コード 1)。原因の例外を連鎖する |
| `None` | `boolean` は `False`、`integer` / `number` は失敗 | どの型でも `None` として格納する。NaN、`NaT`、`pd.NA`(NumPy の NaN / NaT を含む)も同じ。NumPy のスカラーは Python の値に変換してから型を変換する |
| 空文字列、空白だけの文字列 | `string` の項目には `""` を格納し、他の型では失敗する | 適用しない(#619)。`keep_empty_strings=True` で v1 の動作になる |
| スキーマにないキー | `KeyError` | コード 4011 `InvoiceCustomKeyUndefined` の `StructuredError`(#621) |
| 整数値の float(`3.0`)を `integer` に | 失敗する | `3` になる |
| `date` / `datetime` オブジェクトを日付の format に | dateutil の `TypeError` で失敗する | 受け付ける |

#622 の修正で `castval` も `set_custom_fields` と同じ扱いになった点を除き、v1 の関数自体は変更していません。

### 登録モードの選び方 [#mode-selection]

登録モードは、入力をどのデータタイルに分けて登録するかの決まりです(invoice、MultiDataTile、SmartTable、ExcelInvoice、RDEFormat)。flow の入口では `system.extended_mode` を登録の単位の明示的な指定として扱います(#609、#705)。考え方は [登録モードの考え方](/rdetoolkit/concepts/registration-modes) にあります。

モードの名前は次のとおりです。

- 正式な名前は `invoice`、`multidatatile`、`smarttable`、`excelinvoice`、`rdeformat` です。
- 従来の `Invoice`、`MultiDataTile`、`SmartTableInvoice`、`ExcelInvoice`、`RDEFormat` も、綴りが完全に一致すれば別名として使えます。
- その他の綴りや大文字小文字の違いは、有効な名前を示す設定エラー(1002)になります。

モードと入力の関係は次のとおりです。

- 設定の省略と `null` は自動選択です。入力のファイルからモードを決めます。SmartTable / ExcelInvoice の検出で W1001 は出ません。
- 明示した `invoice` は Invoice モードの要求です。そのため、SmartTable や ExcelInvoice の入力と競合すると拒否します(1005 `ModeInputConflict`)。競合するファイルを取り除くか、その形式のモードを明示してください。
- 明示したモードと検出した形式が食い違う場合も、上書きせずに 1005 で拒否します。`smarttable` / `excelinvoice` を明示したのに、その形式の入力がない場合は 1008 `ModeInputMissing` です。
- 特殊な形式のファイルが複数ある場合や、あいまいな特殊アーカイブは、登録の前に拒否します(1007 `AmbiguousModeInput`)。
- 通常のファイルが複数あっても、Invoice では 1 タイルです。1 ファイルずつ登録する場合は `multidatatile` を指定してください。

v1 の入口は従来のファイル検出の優先順位と W1001(`ModeOverriddenByFileDetection`)を保ちます。同じ競合した入力でも、flow の入口では設定エラーになります。設定ファイルが v1 形式でも、flow の選択の規則は v2 です。

#### 複数のモードを受け付けるテンプレート [#multi-mode-registration]

v1 では、`extended_mode: MultiDataTile` を設定したまま SmartTable の登録も受け付けるテンプレートがありました。これはコールバックのファイル検出の優先順位に頼った動きです。flow の入口では、同じ設定のまま SmartTable の入力を登録すると 1005 で拒否されます。設定を消すと、複数の通常のファイルが Invoice の 1 タイルになります。

このようなテンプレートでは `system.extended_mode` を消し、`rdeconfig.yaml` または `data/tasksupport/rdeconfig.yaml` の `registration` セクションで両方のモードを宣言してください。

{/* test: multi-mode-registration */}
```yaml
registration:
  selection: auto
  supported_modes: [multidatatile, smarttable]
  fallback_mode: multidatatile
```

この設定では、SmartTable の入力はテーブルの行ごとに、それ以外の入力はファイルごとに 1 タイルを登録します。`registration` は v1 の入口にも効きます。

- `main.py` が `config.system.extended_mode` を読んでいなければ、`main.py` は変えなくてかまいません。この値は MultiDataTile で実行されるときも未設定(`None`)です。モードで処理を分ける必要があれば、登録の入力を見て判断してください。
- `selection` を持たないトップレベルの `registration:` セクションは、従来どおりテンプレートの設定として `custom` に入ります。
- 宣言していない ExcelInvoice のブックは 1009(`UnsupportedModeInput`)、SmartTable と ExcelInvoice を同時に入れると 1007 で拒否します。
- `registration` と `system.extended_mode` を両方書くと 1002 です。`run --config` の上書きで一方を指定した場合も同じなので、上書きではもう一方を `null` にしてください(例: `{registration: null, system: {extended_mode: multidatatile}}`)。上書きの `registration` は、プロジェクトの設定を丸ごと置き換えます。
- `selection: fixed` と `mode: <名前>` の組み合わせは、`system.extended_mode` でモードを明示するのと同じ意味です。
- ZIP だけでは RDEFormat を選びません。ZIP を RDEFormat で登録するには、`rdeformat` を `fallback_mode` に指定してください。

`rdetoolkit run --validate-only --explain` は、選び方の設定を `decision.selection` に出力します。5 つのモードのすべての組み合わせと競合の一覧は、[登録モードの考え方](/rdetoolkit/concepts/registration-modes#multi-mode-templates) にあります。

`RDEFormat` という綴りは設定の読み込みと repro でそのまま保持します。v1 の入口では `RDEFormat` は Invoice、`rdeformat` は RDEFormat として扱われるので、両者の config digest(設定の要約値)は異なります。flow の入口では実行の境界で `RDEFormat` を `rdeformat` に正規化します。repro の後も同じ入口で再実行すれば、モードとタイルの数は変わりません。

設定の正規化と新しい repro のアーカイブは、`invoice` を明示したかどうかを保持します。config digest も自動選択と明示した `invoice` を区別します。以前の export がすでに省いた明示の有無は、復元できません。

:::warning[古い repro のアーカイブ]
モードが省略されていた、または既定値で保存されていた過去のアーカイブや、`RDEFormat` と `rdeformat` を同じ digest にしていたバージョンのアーカイブは、現行バージョンの import で config digest が一致せず、終了コード 3 になる場合があります。その場合は、アーカイブを作った RDEToolKit のバージョンで import し、復元した `rdeconfig.yaml` に意図したモードを書いてから、現行バージョンで再実行し、新しいレポートとアーカイブを export してください。アーカイブの中の設定だけを書き換えても、manifest とレポートの digest は直りません。
:::

#### 実行前にモードとタイルを確かめる

`rdetoolkit run pkg.mod:pipeline --validate-only --explain --format json` は、現在の入力を読み取り専用で説明します。ユーザーの prepare も flow も実行せず、成果物もレポートも出力しません。タイルのグループ、順序、出力先、モードごとの段階(stage)を確認できます。`--validate-only` だけを付けた場合は、従来どおり prepare を実行し、レポートを出力します。prepare が入力を変更する場合、後の実行では変更後の入力が対象になります。

#### モードごとのタイルの作り方

システムファイルを除いた後、各モードは次の登録グループを作ります。タイル 0 は解決済みの data ルートの直下に、タイル 1 以降は `divided/0001/`、`divided/0002/` のように出力します。この番号は出力タイルの index で、RDEFormat のアーカイブの中のディレクトリの番号とは異なる場合があります。

| モード | グループと順序 | タイルの数 |
| --- | --- | --- |
| `invoice` | 通常のファイルと ZIP をすべて 1 グループにする。ZIP は展開せず、生の入力として扱う。通常のファイル、ZIP の順で、それぞれの中はファイルシステムの順 | 空の入力を含めて 1 |
| `multidatatile` | 1 入力ファイルを 1 グループにする。既定の `name` はファイル名の順、`filesystem` はディレクトリの列挙の順 | ファイルの数。空の入力は空のタイル 1 つ |
| `smarttable` | 各データ行が参照するファイルをグループにする。最終行がタイル 0、それより前の行は表の順。`save_table_file=true` なら元の表がタイル 1 で、前の行はタイル 2 から | データ行の数。元の表を保存する場合はさらに 1 |
| `excelinvoice` | ブックのデータ行ごとに 1 グループを作り、ブックの順に並べる。ZIP がなければ生のファイルは空。フォルダのグループが 1 つなら全行で共有できる。ファイルを指定する場合は、アーカイブの中で一意なファイル名が必要 | データ行の数。データ行がないブックは拒否 |
| `rdeformat` | ZIP のパスで最初に現れる 4 桁の数字のディレクトリごとにグループにし、該当しないメンバーはグループ 0 に入れる。グループは数字の順、中はアーカイブの中の順 | グループの数。空の ZIP は空のタイル 1 つ |

ヘッダーだけの SmartTable は 0 タイルですが、`save_table_file=true` なら元の表だけをタイル 0 にします。元の表のタイルでは flow を呼びません。この SmartTable の index は、ルートのタイルを最後に登録する RDE の慣例を守っています。

v2 の RDEFormat は、数字のディレクトリでグループを並べ、各グループの中はアーカイブの中の順序を、プレビューと実行で共有します。v1 の入口では従来のファイルシステムの順序を保ちます。MultiDataTile の `filesystem` 指定では、順序が決まらないことを説明の出力に示します。

RDEFormat のレポートの `datatile_id` と `target` は、従来どおり最初の入力から決まります。v2 はアーカイブの順の先頭を使うので、v1 の入口のファイルシステムの順の先頭とは値が異なる場合があります。タイルの index と成果物の出力先は、既存の契約を保ちます。v2 の特殊な入力の不正なレイアウトは、展開や invoice の不足の検証より先に、計画のエラーになる場合があります。v1 の入口は従来のエラーの優先順位と部分的な成果物を保ちます。

#### ExcelInvoice の行とフォルダの対応

ExcelInvoice で親フォルダと子フォルダの両方にファイルがある場合は、従来どおり親を先にグループにしてから、ブックの順を当てはめます。各ファイルと、対応する行の invoice の組は保ちます。

ZIP のフォルダ構成で行を対応させる場合(`data_file_names/name` 列がない場合)、v2 は v1 と同じ位置による規則を使います(#760)。あいまいな識別子もエラーにしません。

1. ファイルを含むフォルダごとに 1 グループを作り、パスの要素の順に並べます。親フォルダは子フォルダより先に並びます。
2. 各グループの先頭のファイルについて、アーカイブの中の相対パスの要素(フォルダ名とファイル名)を求めます。ブックの 1 列目を上の行から調べ、いずれかの要素と完全に一致する(大文字小文字を区別する)最初の行の番号をグループに付けます。一致する行がなければ、どの行よりも後ろの番号を付けます。
3. その番号でグループを安定ソートします。番号が同じなら、手順 1 の順を保ちます。
4. ソートしたグループを、ブックの行に上から順に割り当てます。

手順 4 は位置による割り当てで、識別子はグループの並べ替えにだけ使います。したがって、識別子が一致した行に、必ずそのフォルダが割り当たるとは限りません。

| 識別子の状態 | 結果 |
| --- | --- |
| 各グループのパスに含まれる識別子がちょうど 1 つで、グループごとに異なる | 各行に、一致したフォルダが割り当たる。ブックの行の順を逆にしても同じ |
| 識別子はすべて異なるが、ある識別子が別のグループのパス(祖先のフォルダ名やファイル名)にも含まれる | そのグループは、パスに含まれる識別子のうち最も上の行の番号になる。例えば `parent/root.txt`、`parent/a/a.txt`、`parent/b/b.txt` に対して行が `parent`、`b`、`a` の順なら、3 グループとも 1 行目の番号でフォルダの順になり、2 行目(`b`)に `a/a.txt`、3 行目(`a`)に `b/b.txt` が割り当たる |
| どの行も一致しない | フォルダの順で行に割り当てる |
| 同じ識別子が複数の行にある | その識別子に一致するグループは同じ番号になり、フォルダの順で割り当てる |
| 親フォルダの名前を識別子にする | 子フォルダのパスにも親の名前が含まれるので、親と子は同じ番号になる。子の名前を書いた行がそれより上にあれば、子はその行の番号になる |
| 一部の行だけ一致しない | 一致したグループが先、一致しないグループが後に並び、位置で割り当てる。例えばフォルダ `a`・`b` に対して行が `missing`、`a` の順なら、1 行目に `a`、2 行目に `b` が割り当たる |

フォルダの数と行の数が異なる場合(フォルダが 1 つで全行に共有する場合を除く)は、従来どおり入力検証のエラー(4006)です。

v1 との違いは 1 点です。v1 は展開先の絶対パスの要素とも照合していたので、`data` や `temp` のように展開先のディレクトリと同じ名前の識別子は、すべてのグループに一致していました。v2 はアーカイブの中の相対パスだけと照合するので、このような識別子は一致しない扱いになります。

識別子が互いに異なるだけでは、正しい対応は保証されません。各グループの先頭のファイルのパスに、ブックの識別子がちょうど 1 つだけ含まれ、その識別子がグループごとに異なるときに限り、各行に一致したフォルダが割り当たります。確実に対応させるには、行ごとのフォルダをアーカイブの直下に入れ子にせずに並べ、各行の 1 列目にそのフォルダの名前を書いてください。フォルダの名前はアーカイブの中の他のフォルダ名やファイル名と重ならないようにします。対応は `rdetoolkit run ... --validate-only --explain` の各タイルの `input_names` と `source_row` で、実行の前に確認できます。プレビューと実行は、同じ入力のスナップショットから同じ対応を作ります。

### その他の違い

- flow の入口は `data/logs/rdesys_<タイムスタンプ>.log` を書きません。実行の記録は `data/logs/run_report_<run_id>.json`、`data/logs/events_<run_id>.jsonl`、`data/logs/iterations/` に残ります。v1 の入口の実行では `rdesys_*.log` が作られ、flow の入口の実行では作られないことを確かめました。
- flow に注入される `InputPaths` のパスは v1 と同じく作業ディレクトリからの相対パスです。入力パスを含むユーザーのエラーメッセージも、v1 と同じ表記になります。
- flow デコレータの `error_code` / `error_message` は、flow 本体と prepare の例外を、指定したコードとメッセージにまとめます。flow 本体で送出した `StructuredError` は v1 の `catch_exception_with_message` と同じく自身のコードとメッセージを保ちます。詳しくは [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping#error-codes) を参照してください。
- MultiDataTile のタイル(`data/`、`divided/0001`、…)は、v1 の MultiDataTile と同じくファイル名の順に割り当てられます。v1 の構造化処理が `for f in inputdata.glob("*")` のように自分で `inputdata` を列挙してタイルを作っていた場合は、ディレクトリの列挙の順でした。同じ順序が必要なら、`multidata_tile.order: filesystem` を設定してください(既定は `name`、#597)。列挙の順はファイルシステムに依存します。設定の書き方は [MultiDataTile モード](/rdetoolkit/usage/mode/mode_multidatatile) を参照してください。
- `rdetoolkit report trace` が出力するのは、実行前の DAG ではなく、実行後に記録された呼び出しの順(Call Sequence)です。flow の中では `if` や `for` などの Python の構文をそのまま使えます。

## グラフ(csv2graph / Graph Engine)で変わるもの

グラフの入口で意図して変えた振る舞いには、IC-1 から IC-16 までの固定の ID が付いています。以下の表は話題ごとにまとめ、各表の行は ID の順に並べています。仕様から始める API(`render_graph`、`GraphSpec`、独自の表の読み取りと描画エンジン)は [Graph Engine](/rdetoolkit/usage/structured_process/graph_engine) を参照してください。

### 依頼の検証

`csv2graph`、`plot_from_dataframe`、`rdetoolkit plot` は、図を描く前に依頼の内容を検証します。次の依頼は `PlotRequestError` になります。これは `PlotConfigError` であり、同時に `ValueError` でもあるので、`ValueError` を捕捉する既存のコードはそのまま動きます。理由は属性 `reason` で判別できます。エラーはファイルやディレクトリを作る前に起きます。CLI は同じ条件を、終了コード 2 の使い方の誤りとして扱います。

| ID | 変更 | v1 | v2 | 対処 |
|---|---|---|---|---|
| IC-1 | `mode` に `"overlay"` / `"individual"` 以外の値を渡す(大文字小文字の違いや `"dual_axis"` を含む) | 個別グラフとして描画 | `PlotRequestError`(`reason="invalid_mode"`) | 正しい `mode` を渡す |
| IC-2 | `mode="individual"` と `no_individual=True`(CLI では `--mode individual --no-individual`)を同時に指定 | 何も出力せずに終了 | `PlotRequestError`(`reason="contradictory_switches"`)。CLI は終了コード 2 | どちらか一方を外す |

列が 1 つもない表は従来どおり `ColumnNotFoundError`、y の系列がない表は従来どおり `ValueError` です。

### 個別グラフのファイル名

個別グラフのファイル名は、最初の図を描く前に全系列の分が確保されるので、1 回の実行の中で成果物が互いを上書きすることはありません。

| ID | 変更 | v1 | v2 | 対処 |
|---|---|---|---|---|
| IC-3 | 個別グラフのファイル名が、大文字小文字・空白・Unicode の正規化の違いしかない 2 系列(例: `Voltage` と `voltage`、`A B` と `A_B`)、または `/`・`\`・`..` を含むヘッダー | 後の図が先の図を上書き。危険なヘッダーは、重ね描きの画像を書いた後にエラー | 衝突した系列すべてに系列 ID を付ける(`plot_voltage_s000.png`、`plot_voltage_s001.png`)。`GraphUserWarning` を出す。危険な文字は `_` に置き換える。衝突しない名前は従来どおり | 特定のファイル名が必要なら列名を変える |

### 軸の範囲、スタイル、単位

軸の範囲は、`csv2graph`、`plot_from_dataframe`、`rdetoolkit plot`、`GraphSpec`(`AxisSpec.limits`)で共通の規則で検証されます。`None` の側は自動の範囲のままなので、`xlim=(0, None)` は下限だけを固定します。逆順の範囲(`min > max`)は従来どおり受け付け、軸を反転します。CLI では `--xmin`、`--xmax`、`--ymin`、`--ymax` で片側だけを指定できます。同じ軸で `--xlim` / `--ylim` と一緒に使うと、使い方の誤り(終了コード 2)です。

| ID | 変更 | v1 | v2 | 対処 |
|---|---|---|---|---|
| IC-4 | `(0, None)` や `(None, 10)` のような片側だけの `xlim` / `ylim`。有限でない値、上下限が等しい範囲、対数軸(`logx` / `logy`)での 0 以下の値 | 片側だけの指定は無視(両側とも自動)。不正な範囲は Matplotlib に渡され、警告とともに無視 | 指定した側だけを適用し、もう片側は自動のまま。不正な範囲は、何も書き出す前に `PlotRequestError`(`reason="invalid_axis_limits"`)となり、軸と値をメッセージで示す。CLI は終了コード 2 | 従来の完全な自動にしたい場合は範囲を省く。対数軸では正の値を渡す |
| IC-5 | `csv2graph`・`plot_from_dataframe`・`rdetoolkit plot` を実行した後の Matplotlib のスタイルと図 | グラフ用のスタイル(`font.size` 20、内向きの目盛りなど)がプロセス全体の `rcParams` に残り、後の描画にも影響した。保存に失敗した場合も含め、図はすべて開いたまま残った | スタイルは図の描画と保存の間だけ適用され、呼び出しの後の `rcParams` は変わらない。保存した図は、書き込みに失敗した場合も閉じる。`return_fig=True` で返す図は開いたまま呼び出し側の所有になり(`plt.close` で閉じる)、レイアウトが固定されるので、300 dpi で保存すると従来と同じ画像になる。バックエンドは切り替えない | 後の描画が従来のグローバルなスタイルに頼っていた場合は、描画の前に `apply_matplotlib_config()` を呼ぶ |
| IC-6 | `csv2graph`・`plot_from_dataframe`・`rdetoolkit plot` の重ね描きに単位の異なる系列(例: `voltage (V)` と `current (A)`)があり、`y_label` を指定しない | y 軸のラベルは最初の列だけから作られ(`Voltage (V)`)、重ね描きにもすべての個別グラフにも使われた | 重ね描きは従来どおり描くが、`GraphUserWarning` を出し、y 軸のラベルにすべての単位を並べる(`Voltage (V) / Current (A)`)。個別グラフは、それぞれの列から作ったラベルになる(`Current (A)`)。単位は文字列として比べ、換算しない(`mV` と `V` は別の単位)。単位のない列は互換とみなす。`render_graph` は同じ重ね描きを既定で `PlotRequestError`(`reason="unit_mismatch"`)とし、`GraphSpec(unit_policy="split")`(単位ごとに重ね描き)、`"warn"`、`"allow"` を選べる | すべての図で同じラベルにしたい場合は `y_label=` を渡す。単位ごとに分けて描いてもよい |
| IC-7 | `PlotMode.DUAL_AXIS` または `y2_axis` を含む従来の `PlotConfig` を描く(例: `collect_render_results(df, config, PlotMode.DUAL_AXIS)`、`MatplotlibRenderer.render_overlay`、`PlotlyRenderer.render_html`、描画のストラテジー) | `collect_render_results` に `PlotMode.DUAL_AXIS` を渡すと、代わりに個別グラフを黙って描いた。`y2_axis` は無視された。`DualAxisStrategy` は `PlotConfigError` | 2 軸のプロットは非対応。図やファイルを作る前に `PlotRequestError`(`reason="dual_axis_unsupported"`、従来どおり `PlotConfigError` でもある)となり、別の図に代えて描くことはしない。メッセージに代わりの手段を示す。`PlotMode.DUAL_AXIS`・`set_y2_axis`・`y2_axis`・`DualAxisStrategy`・`DualAxisError` は引き続き import できるが、`DualAxisStrategy` は `rdetoolkit.graph.strategies.__all__` から外した。`csv2graph`・`plot_from_dataframe`・`rdetoolkit plot` の `mode="dual_axis"` は、従来どおり不正なモード(IC-1) | 単位ごとに分けて描く。`render_graph` に `GraphSpec(unit_policy="split")`、`mode="individual"`、または `Axes.twinx()` で作った Matplotlib の図を `save_figure` ノードで保存 |
| IC-10 | `build()` の前に `PlotConfigBuilder.set_figure_size(...)` または `set_matplotlib_params(...)` を呼び、その設定を `MatplotlibRenderer` や描画のストラテジーで描く。`render_graph` に `GraphSpec.style` を渡す | どちらの設定も無視され、図は常に 8.85 x 8 インチ、グラフ用の既定のスタイルだった | 生成された `PlotConfig.style`(`StyleSpec`)が図の大きさを決め、rcParams を既定のスタイルの上に、その呼び出しの図にだけ適用する。HTML は、大きさを明示した場合だけその大きさになる。不正な大きさや rcParam は、図を作る前に `PlotRequestError`(`reason="invalid_figure_size"` または `"invalid_rc_param"`)となる。設定のメソッド自体は従来どおりどの値も受け付ける | 従来の図のままにしたい場合は、設定のメソッドを呼ばない |

### 系列の計画と凡例

Matplotlib(PNG / SVG / PDF)と Plotly(HTML)の図は、1 つに解決された系列の計画から描かれます。列の位置、x と y の対応、方向による分割と絞り込み、凡例の項目、系列の色は描く前に一度だけ決まるので、不正な列の指定は図を作る前にエラーになります。凡例のラベルは各バックエンドで v1 の形を保ちます(画像では整形済み、HTML では列名どおり)。

| ID | 変更 | v1 | v2 | 対処 |
|---|---|---|---|---|
| IC-11 | 同じ見出しを持つ 2 つの y 列を、位置または既定の選択で指定する。`direction_cols` が `y_cols` より少ない状態で `PlotlyRenderer.render_html` を直接呼ぶ。凡例のラベルが等しい系列 | 同じ見出しは `ValueError`("resolved to a slice")。Plotly は短い方向列のリストで `ValueError`。HTML はラベルの等しい系列をすべて凡例に並べ、同じ色にした | 両方の列をそれぞれのデータで描く。短い方向列のリストは、画像と同じく補う(足りない系列は方向列なし)。等しいラベルは凡例に 1 回だけ載り、色は画像でも HTML でも系列の位置で決まる。共有された見出しを名前で指定すると `PlotRequestError`(`reason="ambiguous_column"`) | 対処は要らない。凡例で区別したい場合は、列名かラベルを変える |

### 描画エンジンと表の形式の判定

描画エンジンは差し替えられます。`render_graph` の `renderers` に `RendererRegistry` を渡すと、成果物ごとに、その形式と図の種類を `RendererCapabilities` で宣言している最初の描画エンジンが使われます。`GraphRenderer` プロトコル(`capabilities`、`render`、`export`、`close`)を満たす任意のオブジェクトを登録でき、rdetoolkit の内部を書き換える必要はありません。省略時は呼び出しごとに新しい `builtin_renderers()`(画像は Matplotlib、重ね描きの HTML は Plotly)を使います。対応しない形式、個別グラフの HTML、Plotly が入っていない環境での HTML は、ファイルやディレクトリを作る前に `UnsupportedFormatError` または `RendererUnavailableError` になります。`RendererUnavailableError` は `ImportError` の一種で、`pip install "rdetoolkit[plotly]"` を案内します。`csv2graph` と `plot_from_dataframe` の `html=True` も描き始める前に Plotly の有無を確かめます。従来も Plotly がなければファイルを書き出す前に `ImportError` で失敗していたので、`ImportError` を捕捉するコードはそのまま動きます。

表の形式の自動判定(`csv_format="auto"`、`--csv-format auto`、`render_graph` の既定の `reader="auto"`)は、ファイルの先頭の限られた範囲(最大 64 KiB・50 行)だけを読み取り専用で調べ、判断の根拠を `DetectionDecision` として返します。確信が持てないファイルは、推測せずにエラーにします。`csv2graph` と `rdetoolkit plot` の既定は従来どおり `standard` です。`rdetoolkit plot --detect` で、描かずに判定の結果(選ばれる読み取りの方法、根拠、列名、行数)を確かめられます。

| ID | 変更 | v1 | v2 | 対処 |
|---|---|---|---|---|
| IC-8 | `ParserFactory.auto_detect` に、1 行目がすべて数値のファイルや、1 行目に文字と数値が混ざるファイルなど、形式を決めきれないファイルを渡す | ヘッダーなしの形式(`NoHeaderParser`)と推測した。ヘッダー付きで最初のデータ行が数値のファイルも、ヘッダーをデータとして読んでいた | `AmbiguousFormatError` を出し、候補、根拠、対処(`--csv-format`)をメッセージに示す。ヘッダー付きのファイルはヘッダーとして読み、転置・タブ区切り・Shift-JIS・メタデータのブロックのファイルには、それに合う parser を返す。空のファイルは `InvalidCSVFormatError` | 形式を明示する(`ParserFactory.create(...)`、`csv_format=...`、`--csv-format ...`) |

### 出力先と成果物

成果物の出力先は `render_graph` の `OutputSpec(sink=...)` で指定します。`DirectorySink` は通常のディレクトリへ、`OutputContextSink` は RDE の `OutputContext` のディレクトリへ書き込みます。振り分けは従来の csv2graph と同じで、重ね描きの画像は `main_image`、個別グラフの画像は個別グラフ用のディレクトリ(`OutputContextSink` では `other_image`)、HTML は HTML 用のディレクトリ(`OutputContextSink` では `struct`)です。

- 画像は PNG・SVG・PDF を重ね描きと個別グラフに、HTML は重ね描きにだけ出力できます。それ以外の組み合わせは、何かを書き込む前に `UnsupportedFormatError` に、Plotly がない場合の HTML は `RendererUnavailableError` になります。
- 出力先は名前と実際のパス(シンボリックリンクの先を含む)の両方で検査され、ディレクトリの外を指すものは `OutputPathError`(`ValueError`)です。
- 既存のファイルは既定で上書きし、`Artifact.replaced_existing` に記録します。`OutputSpec(on_existing="error")` では、描く前に `ArtifactCollisionError` になります。
- `GraphResult.manifest_json()` は、すべての成果物を計画の順に、ファイル名だけで列挙します(表の形式の判定結果も構造化して含みます)。同じ依頼なら、出力先のディレクトリが違っても同じ内容になり、HTML のバイト列も同じです。

| ID | 変更 | v1 | v2 | 対処 |
|---|---|---|---|---|
| IC-9 | 出力先のファイルがシンボリックリンクで、出力ディレクトリと文字列の先頭が同じ別のディレクトリ(例: `out` に対する `out2`)を指す。`csv2graph`・`plot_from_dataframe`・`rdetoolkit plot`・`FileWriter` が使う `PathValidator` | 文字列の前方一致で判定していたので、ディレクトリの内側として書き込んだ | パスの構成要素で判定し、`ValueError`("Security violation")とする。従来の保存の処理は、最初のファイルを書く前にすべての出力先を検査する | なし(セキュリティの修正) |
| IC-13 | `OutputConfig.formats` に PNG 以外の画像の形式(例: `["png", "svg"]`)を指定して `IndividualStrategy` で描く | 個別グラフは常に PNG だけ | 系列ごとに、HTML 以外の各形式で 1 ファイルずつ(同じファイル名で拡張子だけが異なる)出力する。画像の形式が 1 つもなければ従来どおり PNG。`csv2graph` と `plot_from_dataframe` の出力は変わらない | PNG だけにしたい場合は `formats=["png"]` を指定する |
| IC-14 | `xlim` / `ylim`(または `AxisSpec.limits`)を指定して HTML を出力する(`html=True`、`PlotlyRenderer`、`render_graph`) | HTML では軸の範囲を無視し、常に自動の範囲 | 画像と同じ範囲を HTML の軸にも適用する。対数軸は 10 を底とする対数で指定し、`None` の側は自動のまま | 自動の範囲にしたい場合は範囲を指定しない |
| IC-15 | `MatplotlibRenderer.render_individual(df, config, y_col_index)` に、フレームの列の数を超える `y_col_index` を渡す | 描画の途中で pandas の `IndexError` | 図を作る前に `PlotRequestError`(`reason="unknown_column"`、`ValueError` であり `IndexError` ではない)。フレームにあるが `config.y_cols` に含まれない列は、v1 と同じく描く | `IndexError` ではなく `ValueError` か `PlotRequestError` を捕捉する |
| IC-16 | `invert_x` / `invert_y`(または `AxisSpec.invert`)を指定して HTML を出力する(`html=True`、`PlotlyRenderer`、`render_graph`) | 画像では軸が反転するのに、HTML では反転を無視して通常の向きのまま | 画像と同じく HTML の軸も反転する。自動の範囲の軸はそのまま反転し、範囲を指定した場合は反転した範囲になる(対数軸は 10 を底とする対数)。`None` の側は自動のまま | 通常の向きにしたい場合は `invert_x` / `invert_y` を指定しない |

### 組込ノード `plot_lines` と `plot_scatter`

組込ノード `plot_lines` と `plot_scatter` は、列・ペア・複数のフレーム・系列のラベルの解決と、軸の範囲の検証に、`render_graph` と同じ計画と検証の処理を使います。同じ依頼は両方の API で同じ系列・ラベル・データになります。ノードの ID、引数、呼び出しの記録、出力先、画像は変わらず、csv2graph 用のスタイルも適用しません。`save_figure` は、従来どおり呼び出し側の図を閉じずに保存します。この表の比較の対象は v1 ではなく v2 のプレリリースです。

| ID | 変更 | v2 のプレリリース | v2 | 対処 |
|---|---|---|---|---|
| IC-12 | `plot_lines`・`plot_scatter` に、存在しない列名や、複数の列が持つ列名を渡す。`plot_lines` に不正な `xlim` / `ylim`(有限でない値、上下限が等しい範囲、`"log"` の軸での 0 以下の値)を渡す | 存在しない列は `KeyError`。重複した列名は、`plot_lines` では該当する列すべてを 1 つのラベルで描き、`plot_scatter` では Matplotlib の `ValueError`。不正な範囲は Matplotlib に渡され、警告とともに無視、または自動で広げられた | 図を作る前に `PlotRequestError`(`ValueError` の一種)。`reason` は `"unknown_column"`、`"ambiguous_column"`、`"invalid_axis_limits"` | `KeyError` を捕捉していた場合は、`ValueError` か `PlotRequestError` を捕捉する。列名を一意にし、対数軸では正の値を渡す |

## 失敗の調べ方と repro で変わるもの

v2 で失敗を調べるときは、コーディングエージェントを使うかどうかにかかわらず、`rdetoolkit report diagnose <run_report.json> --json` を使います。バージョン付きの出力は、例外のメッセージ、ローカル変数、環境変数の値、入力ファイルのパスを含みません。使い方は [診断コマンド](/rdetoolkit/usage/diagnostics) にあります。

従来のトレースバックの API(`handle_exception`、`CompactTraceFormatter`、`SecretsSanitizer`、`Config.traceback`、`TRACE_VERBOSE` / `TRACE_FORMAT`)は変えておらず、新しい非推奨の警告も出しません。`<STACKTRACE>` の形式は v1 の入口での手元の利用のために残しますが、エージェントに渡す形式としてはすすめません。変数名によるマスクは匿名化ではありません。詳しくは [トレースバック](/rdetoolkit/usage/structured_process/traceback) の互換性の表を参照してください。

`repro export` のアーカイブは 2 種類になりました。1 つは生の入力を含む完全なアーカイブで、手元から外に出す前に中身の確認が要ります。もう 1 つは、ダイジェストと診断だけを含み、再実行には使えない `--manifest-only` のアーカイブです。`repro export` は既存の `-o` のファイルを置き換えなくなり、`repro import` は安全でないアーカイブや整合しないアーカイブを拒否します。どちらも自動でアップロードはしません。コマンドの使い方は [コマンドライン](/rdetoolkit/usage/cli) にあります。

## 次のステップ

- [v1 から v2 への移行](/rdetoolkit/migration): そのまま使えるもの、削除されたもの、v1 へ戻す方法です。
- [登録モードの考え方](/rdetoolkit/concepts/registration-modes): flow の入口でモードがどう決まるかを説明します。
- [設定ファイル仕様](/rdetoolkit/reference/config): `execution.on_iteration_error` を含む設定項目の一覧です。
- [エラーカタログ](/rdetoolkit/reference/error-catalog): 3001、3008、4001、4005 などのエラーコードの意味と対処です。
