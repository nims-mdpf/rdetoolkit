---
title: 診断のスキーマ
slug: reference/diagnostics
sidebar:
  order: 5.5
---

rdetoolkit の診断コマンドが出す JSON と、失敗した実行が書く診断ファイルの形式をまとめたページです。スクリプトや CI、コーディングエージェントで診断結果を読むときに使います。コマンドの使い分けと読み方は [診断コマンド](/rdetoolkit/usage/diagnostics) と [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging) を参照してください。

このページで扱う形式は 3 つです。

| 形式 | 書くもの | `format` / `$id` | JSON Schema |
| --- | --- | --- | --- |
| 診断の共通形式(diagnostics envelope) | `nodes lint --json`、`doctor --format json`、`report diagnose --json`、`report explain --format json`、`repro inspect --format json` | `rdetoolkit.diagnostics` | [`docs/usage/diagnostics.schema.json`](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/docs/usage/diagnostics.schema.json)、`report diagnose` の全体は [`docs/usage/diagnostics-report.schema.json`](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/docs/usage/diagnostics-report.schema.json) |
| 失敗診断ファイル | 失敗した実行の Runner(`data/logs/diagnostics_<run_id>.json`) | `rdetoolkit.failure-diagnostics` | なし(このページの表) |
| 登録の説明 | `run REF --validate-only --explain --format json` | `https://nims-mdpf.github.io/rdetoolkit/schemas/registration-explain-v1.json` | [`src/rdetoolkit/static/registration-explain.schema.json`](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/src/rdetoolkit/static/registration-explain.schema.json) |

どの形式も `schema_version` は `"1"` です。読む側はまず `schema_version` と `format` を確かめてください。同じバージョンの中で知らないキーが増えていても、無視してかまいません。

## 診断の共通形式

診断の共通形式は、コマンドが調べた結果を「指摘」の配列として返す JSON です。標準出力には UTF-8 の JSON オブジェクトが 1 つだけ出ます。import したプロジェクトのモジュールが出力した文字列は、標準エラー出力に回します。

```json title="report diagnose --json の出力(抜粋)"
{
  "schema_version": "1",
  "format": "rdetoolkit.diagnostics",
  "producer": {"name": "rdetoolkit", "version": "2.0.1"},
  "command": "report diagnose",
  "status": "failed",
  "diagnostics": [
    {
      "code": 3001,
      "severity": "error",
      "name": "NodeExecutionFailed",
      "message": "Node execution failed for call {call_id}: {reason}",
      "remediation": "Inspect the chained original exception (__cause__) …",
      "subject": "flows.parse#2"
    }
  ],
  "truncated": false,
  "source": {"format": "rdetoolkit.run-report", "schema_version": "2"}
}
```

### 共通のキー

| キー | 型 | 必須 | 説明 |
| --- | --- | --- | --- |
| `schema_version` | str | はい | `"1"` |
| `format` | str | はい | `"rdetoolkit.diagnostics"` |
| `producer` | object | はい | 出力を書いたツール。`name`(`"rdetoolkit"`)と `version`(インストールされているバージョン) |
| `command` | str | はい | 出力したコマンド。`"nodes lint"`、`"doctor"`、`"report diagnose"`、`"report explain"`、`"repro inspect"` |
| `status` | str | はい | エラーの指摘が 1 件でもあれば `"failed"`、警告があれば `"warning"`、それ以外は `"passed"`。診断の結果であり、終了コードはコマンドごとに決まります([CLI リファレンス](/rdetoolkit/reference/cli)) |
| `diagnostics` | list | はい | 指摘の配列(下の表)。`subject`、`name` の順に並びます。最大 200 件 |
| `truncated` | bool | はい | 出力の上限で配列を切り詰めたとき `true` |
| `source` | object | いいえ | `report diagnose` と `report explain` がレポートを読めたときだけ付きます。`{"format": "rdetoolkit.run-report", "schema_version": "2"}` |

公開している JSON Schema の `command` の列挙は、`repro inspect` を除く 4 つです。`repro inspect --format json` も同じ共通のキーを持ちますが、このスキーマでは検証できません。

### 指摘(diagnostics の要素)

| キー | 型 | 必須 | 説明 |
| --- | --- | --- | --- |
| `code` | int \| null | はい | [エラーカタログ](/rdetoolkit/reference/error-catalog) の番号(警告なら W を除いた数字)。カタログにない検査の指摘は `null` |
| `severity` | str | はい | `error`、`warning`、`info` のいずれか |
| `name` | str | はい | 指摘の名前。`code` が `null` の指摘にも、`ModuleImportFailed` や `MissingTypeAnnotation` のような決まった名前が付きます |
| `message` | str | はい | 固定の文か、カタログのメッセージの雛形。`{reason}` や `{call_id}` は実行時の値で埋めず、そのまま出します |
| `remediation` | str | はい | 対処法 |
| `subject` | str | はい | 指摘の対象(ノード ID、call ID、ファイルなど) |
| `location` | object | いいえ | 位置。ファイルなら `path`、JSON の中の位置なら `pointer`。`nodes lint` では `source`(関数の `module:qualname`) |

### 出力しない情報

共通形式の JSON には例外のメッセージ、トレースバック、ローカル変数、環境変数、引数のプレビュー(`repr`)、invoice や入力ファイルの値、設定の値をコピーしません。研究データや認証情報が含まれるおそれがあるためです。これらを出力するオプションもありません。

出力するのは、ノード・flow・call の ID、モジュール名、run ID、プロジェクトまたはレポートからの相対パスです。これらからプロジェクトの内容が推測できる場合もあるので、組織の外に共有する前に内容を確かめてください。どのコマンドもネットワークには何も送りません。

### 上限

| 対象 | 規則 |
| --- | --- |
| ファイルから読んだ ID | `report diagnose` は、レポートの `node_id` と `call_id` を、rdetoolkit が書きうる形(単語文字で始まり、単語文字・`.`・`<`・`>`・`#`・`-` だけで 200 文字以内)のときだけ出します。それ以外は `null` にして、その失敗の `redacted` にフィールド名を入れます |
| パス | POSIX 形式の相対パスだけを出します。絶対パスや入力ファイルの名前を出すコマンドはありません |
| 入力の大きさ | `report diagnose` はレポートを 16 MiB まで読みます(超えると終了コード 3)。64 MiB を超える詳細ファイルやイベントログは読まずに `truncated` の印を付けます |
| 出力の大きさ | `diagnostics`、`failures`、`evidence.iterations` はそれぞれ先頭の 200 件まで。切り詰めたときは `truncated` が `true` です。`status` と終了コードはすべての指摘から決まります |

これらの規則は標準出力の JSON だけに当てはまります。標準エラー出力、`report show`・`report trace`・`report explain` のテキスト出力、RunReport やログ(失敗診断ファイルを含む)、`job.failed`、`repro export` のアーカイブには、生の文やパスが入ります。

### コマンドごとに加わるキー

共通のキーに加えて、コマンドごとに次のキーが入ります。

| コマンド | 加わるキー |
| --- | --- |
| `nodes lint --json` | なし。型注釈のない引数は `MissingTypeAnnotation`、import できなかったモジュールは `ModuleImportFailed`(どちらも `code` は `null`) |
| `doctor --format json` | `data_root`(`PROJECT_DIR` からの相対パス)、`mode`(事前検証ができなかったときは `null`)、`config`(`digest`、`on_iteration_error`、`repr_head` だけ)、`checks`(各点検の `check_id`、`status`、`path`)、`flow_executed`(常に `false`)、`strict` |
| `report diagnose --json` | `run_id`、`run_status`、`failures`、`evidence`(次の節) |
| `report explain --format json` | `run_id`、`run_status`、`mode`、`flow_id`、`summary`、`diagnostics_available`、`evidence`、`explanations`(次の節) |
| `repro inspect --format json` | `archive`、`inputs`(`status`、`file_count`、`verified_count`、`mismatched`)、`provenance`。指摘は `ReproChecksumMismatch`、`ReproProvenanceUnavailable`、`ReproInputsUnverifiable`、`ReproInputsNotIncluded`、`ReproSourceNotIncluded`(どれも `code` は `null`) |

`doctor` の `checks[].check_id` の例は `inputs.directory.exists`、`invoice.source.exists`、`invoice.schema.exists`、`inputs.files`、`nodes.lint` です。

### report diagnose の失敗と根拠

`report diagnose --json` の全体の形は [`diagnostics-report.schema.json`](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/docs/usage/diagnostics-report.schema.json) で定義しています。`failures` は RunReport に記録された失敗だけから作ります。

| `failures` の要素のキー | 型 | 説明 |
| --- | --- | --- |
| `iteration_index` | int \| null | 失敗したタイルの番号。タイルの前の失敗なら `null` |
| `node_id` | str \| null | 失敗したノードの ID。記録がなければ `null` |
| `call_id` | str \| null | 失敗した呼び出しの ID。記録がなければ `null` |
| `redacted` | list | 上限の規則で `null` にしたフィールドの名前。ふつうは空 |
| `code` | int | 公開されたエラーコード |
| `name` | str | カタログの名前。カタログにないコード(`StructuredError` のコードを含む)は、番号はそのままで `ExecutionError` |
| `message` | str | カタログの雛形 |
| `remediation` | str | カタログの対処法 |
| `source` | str | `"report"` |

`evidence` はレポートの隣にあるファイルの状態を示すだけで、失敗を増やすことはありません。

| キー | 説明 |
| --- | --- |
| `evidence.iterations[].iteration_detail` | `path`(`iterations/iteration_<index>.json`)、`state`、`flags`。`state` は、`schema_version` が `"1"` で `run_id` と `iteration_index` がレポートと一致するときだけ `verified`。ほかに `missing`、`corrupt`、`unverified`(バージョンが付く前のファイル)、`unsupported`、`mismatched`(別の実行のファイル)、`truncated` |
| `evidence.events` | `path`(`events_<run_id>.jsonl`)、`flags`、`verified_records`(この実行のものと確かめたレコードの数)。`run.completed` がなければ `incomplete`、W1002 があれば `truncated` の印 |

どの印も、`SupportingEvidenceMismatched` のような `SupportingEvidence<印>` という名前の警告として `diagnostics` にも入ります。

### report explain の説明

`report explain --format json` の `explanations` の各要素は失敗 1 件の説明です。成功した実行では空です。

| キー | 説明 |
| --- | --- |
| `source` | `"diagnostics"`(失敗診断ファイルから)か `"report"`(レポートだけから) |
| `phase` | 失敗した段階([失敗診断ファイル](#失敗診断ファイル) の `phase` と同じ値)。診断ファイルがなければ `null` |
| `iteration_index`、`node_id`、`call_id` | 失敗したタイル、ノード、呼び出し。わからなければ `null` |
| `parameter`、`expected_type`、`actual_type` | 型検査で拒否された引数の名前、注釈、実際の型名 |
| `artifact_path` | 関係する成果物のパス(データルートからの相対パス) |
| `redacted` | 上限の規則で `null` にしたフィールドの名前 |
| `code`、`name`、`message`、`remediation` | `report diagnose` と同じカタログの値 |
| `location` | 失敗が始まったソースの位置(`file`、`line`、`function`) |
| `exception`、`causes` | 例外と、その原因の連鎖。各要素は `relation`、`type`、`location`。`--full-traceback` を付けると `frames` と `frames_truncated` も入ります。例外のメッセージは入りません |

ほかに、`summary`(`iterations`、`failed_iterations`、`node_calls`、`failed_node_calls` の件数)、`diagnostics_available`(失敗診断ファイルを使えたか)、`evidence`(`report diagnose` の `iterations` と `events` に `diagnostics` を加えたもの)が入ります。

## 失敗診断ファイル

失敗を記録した実行では、Runner が RunReport の隣に `data/logs/diagnostics_<run_id>.json` を書きます。各失敗がどの段階のどこで起きたかを示すファイルで、`report explain` がこれを読みます。失敗のない実行では書きません。RunReport の形式(`schema_version` `"2"`)は変わらず、このファイルは別のバージョンを持つ別の文書です。

```json title="diagnostics_<run_id>.json の例(フレームは一部)"
{
  "schema_version": "1",
  "format": "rdetoolkit.failure-diagnostics",
  "producer": {"name": "rdetoolkit", "version": "2.0.1"},
  "run_id": "5b5ea49f19784c87822800fe809ef38b",
  "run_status": "failed",
  "diagnostics": [
    {
      "phase": "node_execution",
      "code": 3001,
      "name": "NodeExecutionFailed",
      "category": "execution",
      "message": "Node execution failed for call flows.parse#2: cannot parse sample Remediation: …",
      "iteration_index": 0,
      "node_id": "flows.parse",
      "call_id": "flows.parse#2",
      "parameter": null,
      "expected_type": null,
      "actual_type": null,
      "artifact_path": null,
      "location": {"file": "flows.py", "line": 5, "function": "parse"},
      "exception": {
        "relation": "primary",
        "type": "ValueError",
        "message": "cannot parse sample",
        "frames": [{"file": "flows.py", "line": 5, "function": "parse"}],
        "frames_truncated": false
      },
      "causes": [],
      "causes_truncated": false
    }
  ],
  "truncated": false
}
```

### トップレベル

| キー | 型 | 説明 |
| --- | --- | --- |
| `schema_version` | str | `"1"` |
| `format` | str | `"rdetoolkit.failure-diagnostics"` |
| `producer` | object | `name` と `version` |
| `run_id` | str | 実行の ID。`report explain` は、これが RunReport と一致するときだけファイルを使います |
| `run_status` | str | `failed` か `partial` |
| `diagnostics` | list | 失敗ごとの記録(下の表)。最大 200 件。実行全体の失敗は必ず残します |
| `truncated` | bool | 200 件を超えて切り詰めたとき `true` |

### diagnostics の要素

| キー | 型 | 説明 |
| --- | --- | --- |
| `phase` | str | 失敗した段階(下の表) |
| `code`、`name`、`message` | int、str、str | 公開されたエラー。RunReport の `error`(またはタイルの `error`)と `job.failed` と同じ値です |
| `category` | str | コードの帯から決まる分類。`config`、`registry`、`execution`、`validation`、`internal`、`unknown`。`StructuredError` のコードは `structured_error` |
| `iteration_index` | int \| null | 失敗したタイル。わかっているときだけ値が入ります |
| `node_id`、`call_id` | str \| null | 失敗したノードと呼び出し。わかっているときだけ値が入り、推測では埋めません |
| `parameter`、`expected_type`、`actual_type` | str \| null | `node_argument_validation` のときの引数名、注釈の文字列、渡された値の型名(値は書きません) |
| `artifact_path` | str \| null | 関係する成果物の、データルートからの相対パス(`meta/metadata.json` など) |
| `location` | object \| null | 失敗が始まったフレーム(`file`、`line`、`function`)。フレームがなければ `null` |
| `exception` | object | 失敗の元になった例外。`relation`(`primary`)、`type`、`message`、`frames`、`frames_truncated` |
| `causes` | list | `exception` の `__cause__` / `__context__` の連鎖。近いものから並びます。各要素は `exception` と同じ形で、`relation` は `cause` など |
| `causes_truncated` | bool | 連鎖を 8 個で切り詰めたとき `true` |

`location` は、rdetoolkit がカタログのエラーに変換した箇所ではなく、失敗が始まったフレームです。連鎖のいちばん深い例外から内側のフレームの順に探し、プロジェクト内のフレーム、rdetoolkit とインストール済みライブラリの外のフレーム、rdetoolkit のフレームの順に選びます。

### phase の値

| `phase` | 失敗した段階 |
| --- | --- |
| `config_load` | 設定の読み込み |
| `mode_resolution` | 登録モードの判定(`@flow(prepare=...)` を含む) |
| `pre_validate` | flow を呼ぶ前の検証(必須ファイル、invoice スキーマ) |
| `tile_prepare` | タイルの準備(タイルの計画、タイルの invoice の準備、flow の引数の注入) |
| `node_execution` | flow または v1 コールバックが例外を送出した |
| `node_argument_validation` | `type_check: strict` で、ノードの実行前に引数を拒否した。拒否したノードは実行されないので `call_id` は `null` です |
| `artifact_publish` | 成果物の段階(raw のコピー、サムネイル、invoice の各段階、`logs/iterations` の書き込み) |
| `post_validate` | タイルごとの invoice とメタデータの検証 |
| `finalize` | RunReport や `job.failed` の書き込み |

### プライバシーと上限

フレームは `file`、`line`、`function` だけを記録します。ローカル変数、ソースコードの行、引数の値、環境変数、入力データは書きません。ファイルのパスはプロジェクトからの相対パスか、そのファイルを含む `sys.path` のエントリからの相対パス(`rdetoolkit/...` など)です。どちらにも当てはまらないファイルは `<external>/<ファイル名>` と書くので、絶対パスは記録されません。

例外のメッセージは送出されたとおりに 1 件あたり 2000 文字まで保存します。RunReport や `job.failed` にも同じ文が入っているためです。メッセージは書き換えないので、利用者のコードやライブラリが入れたパスなどの値が含まれることがあります。組織の外に共有する前に内容を確かめてください。

上限は診断が 200 件、例外ごとのフレームが内側から 64 個(`frames_truncated`)、連鎖が 8 個(`causes_truncated`)です。このファイルを書けなかった場合でも、実行の状態、終了コード、RunReport、`job.failed` は変わらず、診断ファイルがない旨を 1 行だけ標準エラー出力に書きます。

## 登録の説明の形式

`rdetoolkit run REF --validate-only --explain --format json` は今の入力でどう登録されるかを説明する JSON を 1 つ出します。flow のモジュールは import せず、`prepare=` も flow も呼ばず、何も書きません。キーを並べ替えて出すので、同じ入力なら毎回同じバイト列になります。形式は [`registration-explain.schema.json`](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/src/rdetoolkit/static/registration-explain.schema.json) で定義しています。この JSON は診断の共通形式ではありません。

### 成功したとき(status が success)

| キー | 型 | 説明 |
| --- | --- | --- |
| `schema_version` | str | `"1"` |
| `status` | str | `"success"` |
| `decision` | object | モードの判定(下の表) |
| `tile_count` | int | タイルの数 |
| `tiles` | list | タイルごとの計画(下の表) |
| `stages` | list | 成果物の段階。各要素は `name`(`thumbnail`、`structured`、`magic`、`description`)、`enabled`、`reason`(無効の理由。例 `disabled_by_config`)、`side_effects`(書き換えるパス) |
| `config_source` | str | 設定の読み込み元(設定ファイルがなければ `defaults`) |
| `iteration_policy` | str | タイルの並べ方(例 `filesystem`) |
| `deterministic_order` | bool | タイルの順序がマシンによらず決まるか |
| `warnings` | list[str] | 警告の文 |
| `preparation` | object | `prepare=` の扱い。`status`(常に呼ばないので `not_invoked`)と `reason` |
| `magic_preview` | object | マジック変数のプレビュー。`status`、`reason`、`checks`(確かめた項目)、`not_checked`(確かめていない項目)、`tiles` |
| `graph_preview` | object | グラフ入力のプレビュー。`status`、`reason`、`checks`、`not_checked`、`tiles`(`.csv` と `.tsv` の入力ごとに、どの reader で読めるか) |

`decision` のキーは次のとおりです。

| キー | 説明 |
| --- | --- |
| `schema_version` | `"2"`。スキーマは以前の `"1"`(`selection` なし)も受け付けます |
| `configured_mode` | 設定で明示したモード。省略したときは `null` |
| `chosen_mode` | 選ばれたモード |
| `candidates` | 候補になったモード |
| `evidence` | モードの根拠になった入力ファイル(`mode`、`filename`、`indicator`) |
| `reason_codes` | 選んだ理由(`explicit_mode`、`unique_file_evidence`、`default_invoice`、`fallback_mode`、v1 のコールバックの入口の `legacy_precedence`、`legacy_file_override`) |
| `ambiguous` | 特殊な入力が 2 つ以上あったか |
| `warning_codes` | 出る警告のコード(v1 コールバック入口の W1001 なら `1001`) |
| `selection` | 選び方の設定。`policy`(`auto`、`fixed`、v1 のコールバックの入口では `legacy`)、`source`(`registration`、`system.extended_mode`、`default`)、`supported_modes`(受け付けるモード)、`fallback_mode`(特殊な入力ファイルがないときのモード。`fixed` では `null`)。[複数のモードを受け付けるテンプレート](/rdetoolkit/concepts/registration-modes#multi-mode-templates) を参照 |

`tiles` の各要素は `index`、`input_names`(タイルの入力ファイル名)、`source_row`(SmartTable や ExcelInvoice の行。なければ `null`)、`invoice_origin`(タイルの invoice の元)、`output_paths`(出力先のディレクトリ)、`invokes_flow`(flow を呼ぶか)、`stages` を持ちます。

`graph_preview` のファイルごとの `status` は `detected`(reader を 1 つに決められた)、`ambiguous`(候補とその確信度・根拠を示す)、`unreadable`(空か読めない)、`skipped`(SmartTable、ExcelInvoice、RDEFormat のアーカイブの中の入力など、実行時にだけ展開されるもの)です。列名とセルの値は出しません。`ambiguous` のファイルは `csv_format=<id>` か `--csv-format <id>` で reader を指定してください。

### 失敗したとき(status が failed)

| キー | 型 | 説明 |
| --- | --- | --- |
| `schema_version` | str | `"1"` |
| `status` | str | `"failed"` |
| `error` | object | `code`、`name`、`message`、必要なら `detail` |

失敗したときは、この JSON を 1 つ出して終了コード 1 で終わります。invoice とスキーマの検証の失敗(4001〜4003)では、拒否された値をメッセージに含めません。
