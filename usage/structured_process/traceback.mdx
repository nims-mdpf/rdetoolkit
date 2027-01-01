---
title: 従来のトレースバック機能との互換性
slug: usage/structured_process/traceback
sidebar:
  label: 従来のトレースバック機能
---

このページは v1 から引き継いだトレースバックの機能(`handle_exception`、`CompactTraceFormatter`、`SecretsSanitizer`、`TRACE_VERBOSE` / `TRACE_FORMAT` の環境変数)が v2 でどう扱われるかを説明します。v1 の構造化処理でこれらを使っている方と、失敗の情報を AI エージェントやスクリプトに渡したい方が対象です。

要点は次の 3 つです。

- これらの機能は v2 でも動作を変えずに残ります。公開している名前の削除や移動はなく、新しい警告も出ません。
- このトレースバックを標準エラー出力に書くのは、v1 形式の入口(`workflows.run(custom_dataset_function=...)`、`rdetoolkit run --legacy`)だけです。v2 の flow の入口は書きません。
- 失敗の情報をエージェントやスクリプトに渡すときは、このトレースバックではなく `rdetoolkit report diagnose --json` を使ってください。

```bash
rdetoolkit report diagnose data/logs/run_report_<run_id>.json --json
```

`report diagnose --json` は失敗したタイル、ノードと call の id、エラーコード、対処法を、決まった形の JSON で出力します。例外のメッセージ、ソースの行、ローカル変数、環境変数の値、入力ファイルのパスはコピーしません。形式と制限は [診断コマンドで原因を調べる](/rdetoolkit/usage/diagnostics) を参照してください。

## 互換性の一覧

次の v1 の機能は v2 でもそのまま使えます。変わったのは、`<STACKTRACE>` のコンパクト形式を「AI エージェントに渡す主な形式」として勧めるのをやめた点だけです。

| 機能 | v2 での扱い | 保たれる動作 |
| --- | --- | --- |
| `rdetoolkit.errors.handle_exception` | v1 互換として維持 | `StructuredError` を返す。トレースバックの形式は、明示した `Config.traceback`、環境変数、従来の Python 形式の順に選ぶ |
| `errors.handle_generic_error`、`handle_and_exit_on_structured_error`、`format_simplified_traceback` | v1 互換として維持 | 標準エラー出力への表示、例外の包み方、終了の動作 |
| `rdetoolkit.traceback.formatter.CompactTraceFormatter`(`errors.CompactTraceFormatter` からも参照可) | v1 互換として維持 | `<STACKTRACE>` の `CFG`、`E`、`F`、`RC` 行 |
| `rdetoolkit.traceback.masking.SecretsSanitizer` | v1 互換として維持 | 変数名によるマスキング、追加のパターン、値の切り詰め |
| `rdetoolkit.models.config.TracebackSettings`、`Config.traceback` | v1 互換として維持 | `compact`、`python`、`duplex` の形式と、従来のフィールドと既定値 |
| `config.get_traceback_settings_from_env` | v1 互換として維持 | `TRACE_VERBOSE` / `TRACE_FORMAT` による制御 |
| v1 形式の入口 `workflows.run(custom_dataset_function=...)` | 維持 | トレースバックの設定と優先順位。新しい警告はなし |
| `<STACKTRACE>` を AI エージェントに渡す使い方、LLM や issue への自動送信の例 | 推奨を取りやめ | 代わりに `report diagnose --json` を使い、外部に出す前に中身を確かめる |

## どこで出力され、どこで出力されないか

v1 形式の入口では v1.7.1 と同じフォーマッタ、設定、優先順位でトレースバックを出力します。コールバックの中の失敗だけでなく、設定の読み込み、モードの判定、送り状や出力の検証など、コールバックの外の失敗でも、`job.failed` に書かれるエラーのトレースバックを出力します。

v1 形式の入口で素の例外が起きた場合、トレースバックのいちばん外側の例外は、ユーザーの例外から連鎖した `TileExecutionError` になります。メッセージは `[NodeExecutionFailed] Dataset callback <モジュール>.<関数> failed (<例外の型>): <例外の文>` の形です。v1.7.1 では `StructuredError: Unexpected error in <mode> mode: ...` でした。

v2 の flow の入口(`workflows.run(flow=...)`、`rdetoolkit run REF`)は、このトレースバックを出力しません。`TRACE_VERBOSE` を設定しても同じです。失敗の詳細は RunReport の `iterations[].stacktrace`、失敗の診断ファイル `data/logs/diagnostics_<run_id>.json`、`rdetoolkit report explain` で確かめます([診断コマンドで原因を調べる](/rdetoolkit/usage/diagnostics))。

設定ファイルの `traceback:` セクションの扱いは設定ファイルの形式で変わります。

| 設定ファイル | `traceback:` の扱い |
| --- | --- |
| v1 形式の `data/tasksupport/rdeconfig.yaml` | 受け付けます。v1 形式の入口ではフォーマッタの設定として使われ、flow の入口では無視されます |
| プロジェクト直下の v2 形式の `rdeconfig.yaml` | 設定エラー 1002(`ConfigLoadFailed`)で実行が失敗します |

## ローカルで調べるときの設定

コンパクト形式は既定で無効です。`TracebackSettings()` の既定値は `enabled=False`、`format="duplex"`、`include_context=False`、`include_locals=False`、`include_env=False`、ローカル変数の値ごとの上限 `max_locals_size=512`(UTF-8 のバイト数)です。プログラムや設定ファイルで明示した設定は、環境変数より優先されます。

| 環境変数 | 意味 |
| --- | --- |
| `TRACE_VERBOSE` が未設定、または空 | 環境変数による設定なし。従来の Python 形式のトレースバックは出る |
| `TRACE_VERBOSE=off`(`false`、`disable`、`disabled` も同じ。大文字小文字は区別しない) | コンパクト形式を無効にする。Python のトレースバックを止めたり匿名化したりするものではない |
| `TRACE_VERBOSE=context,locals,env` | それぞれ、ソースの行、ローカル変数、実行環境(Python と OS の情報)を含める |
| `TRACE_FORMAT=compact`、`python`、`duplex` | 形式を選ぶ。有効にしたときの既定は `duplex`(両方を出力) |

`include_env` が加えるのは Python と OS の情報で、環境変数の一覧ではありません。

プログラムの中から使う例です。

```python
from rdetoolkit.errors import handle_exception
from rdetoolkit.models.config import Config, TracebackSettings


def validate_data(data):
    if not data.get("required_field"):
        raise ValueError("Invalid input data")


config = Config(traceback=TracebackSettings(enabled=True, format="compact", include_context=True))

try:
    validate_data({})
except Exception as e:
    structured_error = handle_exception(e, config=config)
    print(structured_error.traceback_info)
```

```text
<STACKTRACE>
CFG v=1 ctx=1 locals=0 env=0
E ts=2026-11-21T02:11:26Z type="ValueError" msg="Invalid input data"
F0 mod="tb" fn="<module>" file="tb.py:13" in_app=1
F1 mod="tb" fn="validate_data" file="tb.py:7" in_app=1 context="raise ValueError(\"Invalid input data\")"
RC frame="F0" hint="Invalid input data"
</STACKTRACE>
```

`CFG` 行は実際に使われた設定、`E` 行は例外、`F` 行は呼び出しのフレーム、`RC` 行は原因の手がかりです。`RC` はフレームと例外の文からの推定で、原因を突き止めたものではありません。必要なときは、ローカルで Python の例外の連鎖を確かめてください。

v1 形式の設定ファイルでは次のように書きます。

```yaml title="data/tasksupport/rdeconfig.yaml"
traceback:
  enabled: true
  format: duplex
  include_context: true
  include_locals: false
  include_env: false
```

## マスキングでできないこと

`SecretsSanitizer` は値を表示する前に変数の名前を照合し、`password` や `token` のような名前の変数の値を隠します。照合するのは名前だけです。次のものは隠せません。

- 一般的な名前の変数の中に入れ子になった認証情報
- 例外のメッセージ、ソースの行、ファイル名
- 任意のオブジェクトの `repr` の出力

正規表現とサイズの上限は、情報が出てしまうのを一部減らす補助にすぎません。研究データ、認証情報、個人情報が取り除かれたことの証明にはなりません。ソースの行とローカル変数を両方とも無効にしても、例外のメッセージやファイル名に含まれる情報は残ります。

詳しいトレースバックや `rdetoolkit repro export` の zip は、中身を確かめるまで手元に置いてください。外部に渡すときは `report diagnose --json` を優先し、ファイルの構成が必要なら `rdetoolkit repro export --manifest-only` を使います。`--manifest-only` の zip もダイジェストやサイズから既知のファイルを特定されることがあるので、匿名とは限りません。どちらの zip も外部のサービスへ自動で添付しないでください。

## 関連ドキュメント

- [診断コマンドで原因を調べる](/rdetoolkit/usage/diagnostics)
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)
- [実行結果を確認・再現する](/rdetoolkit/usage/run-reports)
- [設定ファイル](/rdetoolkit/user-guide/config)
