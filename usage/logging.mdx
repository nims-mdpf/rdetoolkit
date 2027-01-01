---
title: ログを残す
slug: usage/logging
sidebar:
  label: ログ出力
---

このページでは、RDEToolKit が実行ごとに `data/logs/` に書き出す記録の種類と、構造化処理から自分のログを残す方法を説明します。処理の途中経過をファイルに残したい人と、実行の記録がどこにあるかを知りたい人が対象です。

自分のログを残す方法は 2 つあります。

| 方法 | 書き出す先 | 向いている場面 |
| --- | --- | --- |
| 組込ノード `artifact_logger` | タイルの出力ディレクトリ(既定は `structured/`) | ログをデータと一緒に RDE に登録する。タイルごとに別のファイルになる |
| `rdetoolkit.rdelogger.get_logger` | 指定したパス(たとえば `data/logs/`) | 開発中の確認用のログ。v1 と同じ使い方 |

## RDEToolKit が書き出すログ

Runner は実行ごとに、次のファイルを `data/logs/` に書き出します。`data/logs/` はデータセットには登録されません。

| ファイル | 内容 | 書き出す入口 |
| --- | --- | --- |
| `events_<run_id>.jsonl` | 実行中のイベント (実行・タイル・ノードの開始と終了、警告) を 1 行 1 件の JSON で記録 | flow の入口と v1 の入口 |
| `run_report_<run_id>.json` | 実行結果の RunReport (状態、タイルごとの結果、警告、エラー) | flow の入口と v1 の入口 |
| `iterations/iteration_<N>.json` | タイルごとの詳しい結果 | flow の入口と v1 の入口 |
| `diagnostics_<run_id>.json` | 失敗の診断 (失敗した段階、例外の連鎖、`ファイル:行:関数`)。失敗した実行だけが書く | flow の入口と v1 の入口 |
| `rdesys_<タイムスタンプ>.log` | v1 と同じ形式のシステムログ | v1 の入口だけ |

`<run_id>` は実行ごとに振られる ID で、同じ実行の `events_*.jsonl`、`run_report_*.json`、`diagnostics_*.json` は同じ ID を持ちます。

flow の入口 (`workflows.run(flow=...)`、`rdetoolkit run REF`) では `rdesys_*.log` は作られません。実行の状況は `run_report_*.json` と `events_*.jsonl` で確認してください。`rdesys_<タイムスタンプ>.log` は、v1 の入口 (`workflows.run(custom_dataset_function=...)`) だけが v1 との互換のために書き出します。

### 実行をまたいだときの扱い

- `job.failed`、`run_report_*.json`、`events_*.jsonl`、`diagnostics_*.json` は実行をまたいで残ります。実行ごとに別のファイルになるので、前の実行の記録とは混ざりません。
- `iterations/` はタイルの処理を始めるときに空にされます。中身は最後の実行のものだけです。

### イベントログの中身

イベントログは次のような行の並びです(項目の一部を省いています)。1 行目は実行の情報(`run.meta`)で、その後に実行・タイル・ノードの開始と終了が続きます。

```json
{"schema_version": "1", "type": "run.meta", "run_id": "2bbcf9cb...", "timestamp": 1795226480.79}
{"schema_version": "1", "run_id": "2bbcf9cb...", "name": "iteration.started", "timestamp": 1795226480.82, "node_id": null, "payload": {"iteration_index": 0}}
{"schema_version": "1", "run_id": "2bbcf9cb...", "name": "node.invocation_started", "timestamp": 1795226480.82, "node_id": "rdetoolkit.nodes.io.read_lines", "payload": {"invocation_id": "inv-3", "iteration_index": 0}}
```

`node.invocation_started` はノードの本体を呼ぶ直前にファイルへ書き出されます。そのため、プロセスが途中で止められても、どのノードの途中だったかがイベントログに残ります。

`events_<run_id>.jsonl` は 1 実行あたり 64 MiB が上限です。上限を超えると警告 W1002 (`EventsLogTruncated`) を 1 回記録し、それ以降はノード単位のイベントだけを省きます。実行単位とタイル単位のイベントと警告は残ります。

RunReport とイベントの項目は [RunReport / Events スキーマ](/rdetoolkit/reference/run-report)、読み方は[実行結果を確認・再現する](/rdetoolkit/usage/run-reports)、失敗の調べ方は[失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging)を参照してください。

## タイルごとのログファイルを登録する

処理のログをデータと一緒に RDE に登録したいときは、組込ノード `artifact_logger` を `with` 文で使います。v1 で `rdelogger.get_logger(name, file_path=...)` を使って `structured/` にログを書いていた処理は、これに置き換えます。

```python
from rdetoolkit import flow
from rdetoolkit.nodes import artifact_logger
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    with artifact_logger(out, "process_log.txt", name="xrd") as logger:
        logger.info("processing %s", paths.rawfiles[0].name)
        ...
        logger.info("done")
```

この flow を実行すると、タイルごとの `structured/process_log.txt` に次のような行が書かれます。2 つ目以降のタイルでは `divided/0001/structured/process_log.txt` のように、タイルごとに別のファイルになります。

```text
2026-11-21 11:01:20,823 - [xrd](INFO) - processing sample.csv
2026-11-21 11:01:21,997 - [xrd](INFO) - done
```

`artifact_logger(out, filename, *, name=None, kind="struct", fmt=..., level=logging.DEBUG, mode="a", encoding="utf-8")` の引数は次のとおりです。

| 引数 | 既定値 | 内容 |
| --- | --- | --- |
| `filename` | (必須) | ディレクトリを含まないファイル名 |
| `name` | ファイル名から拡張子を除いたもの | ロガーの名前 |
| `kind` | `"struct"` | 書き出し先のディレクトリ(`"logs"`、`"attachment"` など) |
| `fmt` | v1 の `get_logger` と同じ書式 | 1 行の書式(`logging.Formatter` の形式) |
| `level` | `logging.DEBUG` | ファイルに書く最低のレベル |
| `mode` | `"a"` | `"a"` は既存のファイルに追記する(v1 と同じ)。`"w"` は最初の記録でファイルを空にする |
| `encoding` | `"utf-8"` | ファイルの文字コード |

ファイルに書かれるのは、`with` ブロックの中で記録したログだけです。ブロックを出るとファイルのハンドラーは外れるので、同じロガーを使う別のタイルのログが混ざることはありません。ブロックの中で例外が起きた場合も、例外の処理中に記録した ERROR のログまではファイルに書かれます。呼び出しはほかのノードと同じく実行記録に残ります。

## `get_logger` の振る舞い


`rdetoolkit.rdelogger.get_logger` は、v1 から変わっていない、ロガーを作る関数です。ログをデータセットに登録しない確認用のログに使います。

- `name`: ロガーを識別する名前です。通常は `__name__` を渡し、モジュールごとにロガーを分けます。
- `level`: 既定値は `logging.DEBUG` です。`logging.INFO` などを指定できます。
- `file_path`: ログファイルのパスを文字列か `Path` で渡します (キーワード引数です)。`get_logger` はディレクトリをすぐに作り、ファイルは `logging.FileHandler(delay=True)` によって最初のログ出力時に作ります。
- ハンドラーの重複防止: `get_logger` を繰り返し呼ぶと、RDEToolKit が追加したファイルハンドラーを一度削除してから登録し直すため、ハンドラーが溜まりません。ほかのハンドラーはそのまま残ります。
- `file_path=None` の場合: ハンドラーは追加されません。標準出力などに出すには、別途 `logging.basicConfig()` などでハンドラーを設定します。

ログの書式は `%(asctime)s - [%(name)s](%(levelname)s) - %(message)s` です。

## get_logger で最小構成のログを書き出す

次の例は `data/logs/structured_process.log` に INFO 以上のメッセージを記録します。

```python
import logging

from rdetoolkit.rdelogger import get_logger

logger = get_logger(__name__, file_path="data/logs/structured_process.log", level=logging.INFO)

logger.info("構造化処理を開始しました")
logger.warning("入力ファイルが不足しています")
```

最初のログ出力時に `data/logs/structured_process.log` が作られ、次のような行が追記されます。

```text
2024-06-14 10:21:35,147 - [my_module](INFO) - 構造化処理を開始しました
2024-06-14 10:21:35,148 - [my_module](WARNING) - 入力ファイルが不足しています
```

## get_logger のロガーを flow の中で使う

ロガーはモジュールの先頭で 1 回作っておき、`@flow` 関数や `@node` 関数の中で使います。

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.rdelogger import get_logger
from rdetoolkit.types import InputPaths, IterationInfo

logger = get_logger(__name__, file_path="data/logs/structured_process.log")


@flow
def pipeline(paths: InputPaths, iteration: IterationInfo) -> None:
    logger.info("タイル %d / %d を処理します", iteration.index + 1, iteration.total)
    for src in paths.rawfiles:
        logger.debug("入力ファイル: %s", src.name)


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    logger.info("実行結果: %s", report.status)
    if report.status != "success":
        raise SystemExit(1)
```

`@flow` 関数の中で起きた例外は Runner が捕まえて `job.failed` と RunReport に記録するので、ログのために `try` / `except` で囲む必要はありません。例外の内容を自分のログにも残したい場合は、`logger.exception()` を呼んでから例外を送出し直してください。`logger.exception()` は例外情報を自動で付けます。

## ログレベルの使い分け

| レベル | 用途の目安 |
| --- | --- |
| `DEBUG` | 詳しいデバッグ情報。開発や検証のときに使う |
| `INFO` | 正常な処理の進み具合や結果 |
| `WARNING` | 注意すべきことが起きたが、処理は続けられる |
| `ERROR` | 処理を続けるのが難しいエラー |
| `CRITICAL` | すぐに対応が必要な重大な障害 |

- 運用環境では `INFO` か `WARNING` を基準にし、詳しく調べたいときだけ `DEBUG` にします。
- ログのローテーションや外部への転送が必要な場合は、標準の `logging` モジュールのハンドラー (`RotatingFileHandler` など) を追加してください。

## 標準出力へ出力したい場合

`file_path` を省略するとファイルハンドラーは登録されません。標準出力に出したい場合は、`logging.basicConfig()` でハンドラーを用意してから `get_logger` を呼びます。

```python
import logging

from rdetoolkit.rdelogger import get_logger

logging.basicConfig(level=logging.INFO)
logger = get_logger(__name__)

logger.info("コンソールにログを出力します")
```

## よくある質問

**Q. 同じロガーを何度も初期化すると、二重に出力されませんか。**
A. `get_logger` は RDEToolKit が追加したファイルハンドラーを削除してから登録し直すため、二重には出力されません。

**Q. `file_path` のディレクトリがないとどうなりますか。**
A. `get_logger` がディレクトリを作ります。ファイルは最初のログ出力時に作られます。

**Q. ログを RDE に登録したいときは、どちらを使えばよいですか。**
A. `artifact_logger` を使ってください。タイルの出力ディレクトリに書くので、データと一緒に登録されます。`get_logger` で `data/logs/` に書いたログは登録されません。

**Q. flow の入口で `rdesys_*.log` がないのはなぜですか。**
A. flow の入口では実行の記録を `run_report_*.json` と `events_*.jsonl` に書き出すためです。`rdesys_*.log` は v1 の入口だけが書き出します。

## 次のステップ

- [実行結果を確認・再現する](/rdetoolkit/usage/run-reports)
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)
- [対応ディレクトリ](/rdetoolkit/usage/structured_process/directory)
