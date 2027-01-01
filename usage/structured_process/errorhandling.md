---
title: エラーハンドリングする方法
slug: usage/structured_process/errorhandling
sidebar:
  label: エラーハンドリング
search:
  keywords: ["ProcessingError", "StructuredError", "例外", "job.failed"]
---

このページは構造化処理が失敗したときに RDEToolKit が何を書き出すか、v2 の flow の中で失敗をどう伝えるか、複数タイルの途中で失敗したときにどう振る舞うかを説明します。処理を書く方が、データを登録した人に「何が起きて、次に何をすればよいか」を正しく伝えるためのページです。

結論を先に書きます。入力を処理できないことを利用者に伝えたいときは、`ProcessingError` を送出してください。

```python title="modules/flows.py"
from rdetoolkit import flow
from rdetoolkit.exceptions import ProcessingError
from rdetoolkit.types import InputPaths


@flow
def pipeline(paths: InputPaths) -> None:
    csv_files = [src for src in paths.rawfiles if src.suffix == ".csv"]
    if not csv_files:
        raise ProcessingError(
            "測定ファイル(.csv)が見つかりません。",
            remediation="inputdata に CSV ファイルを置いてから登録し直してください。",
        )
```

```text title="data/job.failed"
ErrorCode=3007
ErrorMessage=測定ファイル(.csv)が見つかりません。 Remediation: inputdata に CSV ファイルを置いてから登録し直してください。
```

エラーコードの番号の決まりは [エラーコードの考え方](/rdetoolkit/concepts/error-codes) で説明しています。

## 前提条件

- `@flow` 関数と `@node` 関数の基本的な使い方([`@node` と `@flow`](/rdetoolkit/concepts/node-and-flow))
- データ登録モードとタイルの考え方([データ登録モードの概要](/rdetoolkit/usage/mode/mode))

## 失敗したときに書き出されるもの

構造化処理が失敗すると、Runner は次のものを書き出します。どれも Runner が最後にまとめて書くので、flow の中で書く必要はありません。

- `data/job.failed`: RDE に失敗を伝えるファイルです。書式は v1 と同じで、`ErrorCode=<整数>` と `ErrorMessage=<文>` の 2 行です。
- `data/logs/run_report_<run_id>.json`: 実行結果の RunReport です。`error` にエラーコード、名前、メッセージ、対処法(`remediation`)が入り、失敗したタイルの `iterations[].stacktrace` に Python のトレースバックが入ります。
- `data/logs/diagnostics_<run_id>.json`: 失敗の診断ファイルです。失敗した段階、例外の連鎖、ソースのファイルと行を記録します。`rdetoolkit report explain` がこのファイルを読みます。
- `data/logs/iterations/iteration_<N>.json`: タイルごとのノード呼び出しの記録です。
- 標準エラー出力: 失敗したタイルの数(`1 iteration(s) failed` など)。

たとえばノードの中で `ValueError("cannot parse sample.csv")` が送出されると、`job.failed` は次のようになります。

```text title="data/job.failed"
ErrorCode=3001
ErrorMessage=Node execution failed for call modules.flows.parse#1: cannot parse sample.csv Remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.
```

`modules.flows.parse#1` は失敗したノード呼び出しの id(call id)です。ノードの外、たとえば flow の本体で直接送出された例外では `call unknown` になります。失敗の原因の調べ方は [診断コマンドで原因を調べる](/rdetoolkit/usage/diagnostics) を参照してください。

## 失敗の伝え方を選ぶ

flow の中で失敗を伝える方法は 4 つあります。迷ったら `ProcessingError` を使ってください。

| 方法 | エラーコード | 使う場面 |
| --- | --- | --- |
| `ProcessingError(message, remediation=...)` | 3007(固定) | 利用者に、何が起きて次に何をすればよいかを伝えたい。推奨 |
| `StructuredError(emsg, ecode=...)` | 指定したコード | RDE 側で決めた独自のコードを返す必要がある |
| `@flow(error_code=..., error_message=...)` | 指定したコード | flow 全体の素の例外を、1 つのコードとメッセージにまとめて変える |
| 素の例外(`ValueError` など) | 3001 | 想定していない失敗。メッセージに元の例外の文が入る |

### ProcessingError で何が起きたかと対処法を伝える

`ProcessingError` は処理できない入力があったことを報告するための例外です。何が起きたかを `message` に、次に何をすればよいかを `remediation` に、データを登録した人に向けて書きます。エラーコードは選びません。Runner が 3007 `ProcessingFailed` として、RunReport、タイルの記録、`job.failed` に書きます。`job.failed` のメッセージは `<message> Remediation: <remediation>` の形になります(このページの最初の例を参照)。

```python title="modules/flows.py"
from pathlib import Path

from rdetoolkit import node
from rdetoolkit.exceptions import ProcessingError


@node
def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ProcessingError(
            f"{path.name} を UTF-8 として読めません。",
            remediation="ファイルを UTF-8 で保存し直してから登録してください。",
        ) from exc
```

- `raise ... from exc` で元の例外を残せます。残した例外(この例では `UnicodeDecodeError`)とその文は、`rdetoolkit report explain` の `reason` に表示されます。
- `remediation` を省くと、カタログ 3007 の一般的な対処法が使われます。
- `@flow(error_code=...)` を付けた flow の中でも、`ProcessingError` は変換されず 3007 のままです。
- v1 のコールバック(`rdetoolkit run --legacy`)から送出しても 3007 になります。

### StructuredError で独自のコードを返す

RDE 側の取り決めで独自のエラーコードが必要なときは、v1 と同じく `StructuredError` を送出します。コードとメッセージは変換されずに `job.failed` と RunReport の `error` に入ります。

```python title="modules/flows.py"
from rdetoolkit import flow
from rdetoolkit.exceptions import StructuredError
from rdetoolkit.types import InputPaths


@flow
def pipeline(paths: InputPaths) -> None:
    raise StructuredError("CSV ファイルが見つかりません", ecode=42)
```

```text title="data/job.failed"
ErrorCode=42
ErrorMessage=CSV ファイルが見つかりません
```

`ecode` を省くと 1 になります。RunReport の `error.name` は `StructuredError` になり、`remediation` は入りません。独自のコードはカタログの番号と重なることがあるため、`rdetoolkit report diagnose` では名前が `ExecutionError` と表示されます。

### 素の例外は 3001 になる

`ProcessingError` や `StructuredError` 以外の例外(`ValueError`、`KeyError` など)が flow から送出されると、エラーコードは 3001 `NodeExecutionFailed` になります。メッセージには元の例外の文が入ります。v1 ではこの場合 999 でした。

### @flow(error_code=, error_message=) でまとめて変える

`@flow` に `error_code` と `error_message` を指定すると、flow の本体から送出された素の例外を、指定したコードとメッセージに変えられます。`error_message` の中の `{error}` は例外の文に、`{error_type}` は例外のクラス名に置き換わります。それ以外の波括弧はそのまま残ります。

```python title="modules/flows.py"
from rdetoolkit import flow
from rdetoolkit.types import InputPaths


@flow(error_code=7, error_message="試料データを読めません: {error} ({error_type})")
def pipeline(paths: InputPaths) -> None:
    raise ValueError("cannot parse bad.dat")
```

```text title="data/job.failed"
ErrorCode=7
ErrorMessage=試料データを読めません: cannot parse bad.dat (ValueError)
```

指定の組み合わせによる違いは次のとおりです。

| 指定 | エラーコード | メッセージ |
| --- | --- | --- |
| `error_code` と `error_message` | 指定したコード | 指定したメッセージ |
| `error_code` だけ | 指定したコード | 元の例外の文 |
| `error_message` だけ | 3001 | 指定したメッセージ |
| 本体が `StructuredError` を送出 | `StructuredError` のコード | `StructuredError` のメッセージ |
| 本体が `ProcessingError` を送出 | 3007 | `ProcessingError` のメッセージと対処法 |

この変換は Runner から実行したときだけ行われます。テストなどで `pipeline(...)` を直接呼んだ場合は、元の例外がそのまま送出されます。実行中の停止(SIGTERM、3004)も変換されません。

### prepare= の失敗

`@flow(prepare=fn)` で指定した入力の準備関数が失敗すると、タイルを 1 つも処理しないまま実行が失敗します。素の例外ならエラーコードは 3001 で、メッセージは `Input preparation <関数> failed (<例外の型>): <例外の文>` の形です。`error_code` と `error_message` は準備関数の失敗にも本体と同じように適用されます。

```text title="data/job.failed(prepare= で ValueError)"
ErrorCode=3001
ErrorMessage=Input preparation modules.flows.broken_prepare failed (ValueError): cannot split the instrument file. Remediation: Inspect the chained original exception (__cause__) and the prepare.failed run event; fix the preparation function or the files in inputdata. Preparations are plain functions - reproduce directly with pytest.
```

### v1 の catch_exception_with_message は非推奨

v1 のデコレータ `rdetoolkit.errors.catch_exception_with_message` は非推奨になりました。デコレータを付けた時点で `DeprecationWarning` が出ます。動作は変わらず、v2 で削除される予定もありません。新しいコードでは `ProcessingError` を送出してください。デコレータは `ProcessingError` を変換せず、そのまま通します。

v1 のデコレータは素の例外をコード 1 の `StructuredError` に変え、メッセージの先頭に `Error: ` を付けていました。デコレータを `@flow` の引数に置き換えるときは、`error_code=1` を明示してください。`error_message` だけを移すとコードが 3001 になり、`job.failed` の `ErrorCode` が v1 と変わります。

| v1 の `catch_exception_with_message` の引数 | `@flow` の引数 |
| --- | --- |
| `error_message="m"` | `error_code=1, error_message="Error: m"` |
| なし | `error_code=1, error_message="Error: {error}"` |
| `error_code=c, error_message="m"` | `error_code=c, error_message="Error: m"` |
| `error_code=c` | `error_code=c, error_message="Error: {error}"` |

どの行でも、本体の素の例外に対して、v1 のデコレータと同じ `ErrorCode` と `ErrorMessage` が `job.failed` に書かれます。`Error: ` の接頭辞が要らなければ外して構いません。

## エラーコードの体系

RDEToolKit 自身が出すエラーは、1 つのエラーカタログで番号が決まっています。千の位で分類され、すべてのコードに対処法が付いています。`job.failed` と RunReport の `error.code` には数字だけが入ります。

| 番号帯 | 分類 | 主なコード |
| --- | --- | --- |
| 1xxx | 設定・呼び出し方の誤り | 1001 `RunArgumentUsageError`、1002 `ConfigLoadFailed`、1005 `ModeInputConflict`、1007 `AmbiguousModeInput`、1008 `ModeInputMissing` |
| 2xxx | 登録・宣言の誤り | 2001 `DuplicateNodeId`、2003 `UnresolvableFlowParam`、2005 `UnstableNodeId`、2007 `DuplicateFlowId`、2101〜2105 処理スケルトンの検証 |
| 3xxx | 実行中の失敗 | 3001 `NodeExecutionFailed`、3002 `NodeTypeMismatch`、3004 `RunInterrupted`、3005 `ArtifactPublicationFailed`、3006 `InvoiceArtifactFailed`、3007 `ProcessingFailed`、3008 `RunRootBusy` |
| 4xxx | 検証の失敗 | 4001 `InvoiceSchemaInvalid`、4002 `MetadataDefinitionInvalid`、4003 `RequiredArtifactMissing`、4004 `EmptyExcelInvoice`、4005 `SmartTableMappingInvalid`、4007〜4010 マジック変数、4011〜4013 送り状の custom 項目 |
| 5xxx | RDEToolKit 自身の不具合 | 5001 `InternalInvariantViolation` |
| W1xxx | 警告(実行は止まらない) | W1001 `ModeOverriddenByFileDetection`、W1002 `EventsLogTruncated`、W1101 `TemplateSelfStateUsage`、W1102 `InterpolationDiagnostic` |

`E2001` のように `E` を付けた書き方は、人向けの表示(`nodes lint` の出力など)で使います。警告の `W1001` と、エラーの 1001 は別物です。全コードのメッセージと対処法は [エラーカタログ](/rdetoolkit/reference/error-catalog) にあります。

検証のエラーは flow の前後で起きます。flow の入口では、送り状が送り状のスキーマ(`invoice.schema.json`)に合わない場合、flow を呼ぶ前に 4001 で止まり、タイルの成果物は作られません。flow のあとには、書き出した `metadata.json` などが検証され、問題があれば 4002 や 4003 になります。

## 複数タイルの途中で失敗したとき

ExcelInvoice、SmartTable、MultiDataTile、RDEFormat モードでは、1 回の実行で複数のタイルを処理します。途中のタイルが失敗したときの扱いは、flow の入口では `execution.on_iteration_error` で決まります。

- `continue`: 失敗したタイルを記録して、残りのタイルを処理します。一部のタイルだけ失敗した実行は `partial` になり、`job.failed` は書きません。
- `fail_fast`: 最初に失敗したタイルで実行を止めます。実行は `failed` になり、`job.failed` を書きます。

flow の入口での既定値は `continue` です。ただし、v1 形式の `data/tasksupport/rdeconfig.yaml` を読み込んだ場合は `fail_fast` から始まります(`multidata_tile.ignore_errors: true` のときだけ `continue`)。実際の構造化処理の多くは `data/tasksupport/rdeconfig.yaml` を持つので、多くの場合は `fail_fast` が実際の値になります。

`execution.on_iteration_error` を書けるのは、プロジェクト直下の v2 形式の `rdeconfig.yaml` か、`workflows.run(flow=..., config={...})` に渡すマッピングです。v1 形式の `data/tasksupport/rdeconfig.yaml` に `execution:` を書いても反映されません。

```yaml title="rdeconfig.yaml(プロジェクト直下、v2 形式)"
system:
  extended_mode: MultiDataTile
execution:
  on_iteration_error: continue
```

2 つの入力ファイルのうち 1 つで失敗する flow をこの設定で実行すると、終了コードは 2(`partial`)で、`job.failed` は書かれません。`fail_fast` にすると、終了コードは 1 で `job.failed` が書かれます。設定例と全タイルが失敗した場合の扱いは [MultiDataTile モード](/rdetoolkit/usage/mode/mode_multidatatile) を参照してください。

## 実行結果と終了コード

flow の入口の実行結果は `RunReport.status` の 3 種類です。

| `status` | 意味 | `job.failed` | `rdetoolkit run` の終了コード |
| --- | --- | --- | --- |
| `success` | すべてのタイルが成功 | 書かない | 0 |
| `partial` | `continue` で一部のタイルが失敗 | 書かない | 2 |
| `failed` | 失敗(`fail_fast` での失敗、全タイルの失敗、設定や検証のエラーなど) | 書く | 1 |

`rdetoolkit run` は、`REF` が不正で flow を読み込めないときは終了コード 3 で終わります。終了コードと、`job.failed` のエラーコード(3001 など)は別のものです。

Python から `workflows.run(flow=...)` を呼んだ場合は、失敗しても一部失敗しても例外にならず、RunReport が返ります。プロセスの終了コードに結果を反映させるには、`exit_on_failure=True` を付けるか、`report.exit_code` を使います。

```python title="main.py"
from rdetoolkit import workflows

from modules.flows import pipeline

if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

`exit_on_failure=True` は RunReport、`job.failed`、完了済みの成果物を書き終えてから、失敗なら 1、一部失敗なら 2 でプロセスを終了します。

### 停止された場合と同時に実行した場合

実行中に SIGTERM でプロセスが停止された場合は、`job.failed` に `ErrorCode=3004`(`RunInterrupted`)が書かれ、RunReport も書き出されます。完了したタイルの成果物は残ります。v1 ではプロセスが終わるだけで、`job.failed` も記録も残りませんでした。

同じ `data/` で 2 つの実行を同時に起動すると、あとから起動した実行は何も書かずに 3008(`RunRootBusy`)で止まります。先の実行が終わるのを待つか、別の `data/` を使ってください。

## v1 のコールバックで変わること・変わらないこと

`workflows.run(custom_dataset_function=...)` や `rdetoolkit run --legacy` で v1 形式のコールバックを動かす場合は、v1 の失敗の約束が保たれます。

- 失敗すると、`data/job.failed` を書いたあとで終了コード 1 で終わります。
- 複数タイルでは最初の失敗で止まります。`multidata_tile.ignore_errors: true` を指定した MultiDataTile モードだけ、失敗したタイルを飛ばして続けます。
- `StructuredError(emsg, ecode)` のコードとメッセージは、そのまま `job.failed` に入ります。
- 標準エラー出力へのトレースバックと `traceback:` の設定は、v1 の入口だけで使えます([従来のトレースバック機能との互換性](/rdetoolkit/usage/structured_process/traceback))。
- `data/logs/rdesys_<タイムスタンプ>.log` が書き出されます。

v1 と結果が変わるのは次の点です。

- コールバックから素の例外が送出された場合、エラーコードは 999 ではなく 3001 になります。メッセージは `Dataset callback <モジュール>.<関数> failed (<例外の型>): <例外の文>` の形で、対処法が続きます。
- 送り状の内容の検証はコールバックを呼んだあとに行います。コールバックが送り状の必須項目を補えるようにするためです。送り状がスキーマに合わないまま残れば、コールバックのあとで 4001 になります。ファイルがあるかの確認(4003)と、スキーマ自体の検証(4001)は、これまでどおり先に行います。

ExcelInvoice と SmartTable モードでは、flow の入口でも、アップロードされた送り状の内容は先に検証しません。行の値で送り状が補われるためです。ほかの差分は [v1 と結果が変わるケース](/rdetoolkit/migration/differences) にまとめています。

## 結果を確かめる

エラーを直したあとは、次の順に確かめてください。

```bash
rdetoolkit doctor --ref modules.flows:pipeline           # 入力、設定、flow の引数を点検する
rdetoolkit run modules.flows:pipeline --validate-only    # 送り状の検証まで通るか
rdetoolkit run modules.flows:pipeline                    # 実行する
rdetoolkit report explain data/logs/run_report_<run_id>.json  # 失敗したら原因を見る
```

`rdetoolkit run` が終了コード 0 で終わり、`data/job.failed` がなければ成功です。

## トラブルシューティングチェックリスト

### 実行前

- [ ] `inputdata`、`invoice`、`tasksupport` に必要なファイルがある(`rdetoolkit doctor` で確かめられます)
- [ ] 設定ファイルにキーの打ち間違いがない(未知のキーは 1002 になります)
- [ ] `invoice.json` が `invoice.schema.json` に合っている(`rdetoolkit run REF --validate-only` か `rdetoolkit validate invoice` で確かめられます)
- [ ] flow の引数に予約型の型注釈がある(`rdetoolkit doctor --ref` で確かめられます)

### エラー発生時

- [ ] `data/job.failed` のエラーコードを [エラーカタログ](/rdetoolkit/reference/error-catalog) で引き、対処法を読む
- [ ] `rdetoolkit report explain` で、失敗したタイル、ノード、ソースの行を見る
- [ ] 複数タイルのモードでは、どのタイルが失敗したかを `rdetoolkit report diagnose` で確かめる

## 次のステップ

- [診断コマンドで原因を調べる](/rdetoolkit/usage/diagnostics)
- [エラーコードの考え方](/rdetoolkit/concepts/error-codes)
- [エラーカタログ](/rdetoolkit/reference/error-catalog)
- [実行結果を確認・再現する](/rdetoolkit/usage/run-reports)
- [MultiDataTile モード](/rdetoolkit/usage/mode/mode_multidatatile)
