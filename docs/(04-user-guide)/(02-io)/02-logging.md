---
title: get_loggerを使ったログ記録
slug: usage/logging
sidebar:
  label: ログ出力
---

## このドキュメントについて

このページでは、RDEToolKit が実行ごとに `data/logs/` に書き出すログの種類と、`rdetoolkit.rdelogger.get_logger` で構造化処理から自分のログをファイルに残す方法を説明します。

## RDEToolKit が書き出すログ

Runner は実行ごとに、次のファイルを `data/logs/` に書き出します。

| ファイル | 内容 | 書き出す入口 |
| --- | --- | --- |
| `events_<run_id>.jsonl` | 実行中のイベント (実行・タイル・ノードの開始と終了、警告) を 1 行 1 件の JSON で記録 | flow 入口と v1 入口 |
| `run_report_<run_id>.json` | 実行結果の RunReport (状態、タイルごとの結果、警告、エラー) | flow 入口と v1 入口 |
| `iterations/iteration_<N>.json` | タイルごとの詳しい結果 | flow 入口と v1 入口 |
| `rdesys_<タイムスタンプ>.log` | v1 と同じ形式のシステムログ | v1 入口だけ |

`<run_id>` は実行ごとに振られる ID で、同じ実行の `events_*.jsonl` と `run_report_*.json` は同じ ID を持ちます。

flow 入口 (`workflows.run(flow=...)`、`python -m rdetoolkit run --flow ...`) では `rdesys_*.log` は作られません。実行の状況は `run_report_*.json` と `events_*.jsonl` で確認してください。`rdesys_<タイムスタンプ>.log` は、v1 入口 (`workflows.run(custom_dataset_function=...)`) だけが v1 との互換のために書き出します。

### 実行をまたいだときの扱い

- `job.failed`、`run_report_*.json`、`events_*.jsonl` は実行をまたいで残ります。実行ごとに別のファイルになるので、前の実行の記録とは混ざりません。
- `iterations/` は、タイルの処理を始めるときに空にされます。中身は最後の実行のものだけです。

### イベントログの上限

`events_<run_id>.jsonl` は 1 実行あたり 64 MiB が上限です。上限を超えると警告 W1002 (`EventsLogTruncated`) を 1 回記録し、それ以降はノード単位のイベントだけを省きます。実行単位とタイル単位のイベントと警告は残ります。

イベントログは次のような行の並びです。

```json
{"schema_version": "1", "run_id": "ced394c2...", "name": "iteration.started", "timestamp": 1794413701.31, "node_id": null, "payload": {"iteration_index": 0}}
{"schema_version": "1", "run_id": "ced394c2...", "name": "node.completed", "timestamp": 1794413701.31, "node_id": "rdetoolkit.nodes.io.read_text", "payload": {"call_id": "rdetoolkit.nodes.io.read_text#1", "duration_ms": 0.58}}
```

RunReport とイベントの項目は [RunReport / Events スキーマ](/reference/run-report)、読み方は[実行結果を確認・再現する](/usage/run-reports)を参照してください。

## `get_logger` の振る舞い

構造化処理の中で自分のログを残すには `rdetoolkit.rdelogger.get_logger` を使います。この関数は v1 から変わっていません。

- `name`: ロガーを識別する名前です。通常は `__name__` を渡し、モジュールごとにロガーを分けます。
- `level`: 既定値は `logging.DEBUG` です。`logging.INFO` などを指定できます。
- `file_path`: ログファイルのパスを文字列か `Path` で渡します (キーワード引数です)。`get_logger` はディレクトリをすぐに作り、ファイルは `logging.FileHandler(delay=True)` によって最初のログ出力時に作ります。
- ハンドラーの重複防止: `get_logger` を繰り返し呼ぶと、RDEToolKit が追加したファイルハンドラーを一度削除してから登録し直すため、ハンドラーが溜まりません。ほかのハンドラーはそのまま残ります。
- `file_path=None` の場合: ハンドラーは追加されません。標準出力などに出すには、別途 `logging.basicConfig()` などでハンドラーを設定します。

ログの書式は `%(asctime)s - [%(name)s](%(levelname)s) - %(message)s` です。

## 1. 最小構成でログを書き出す

次の例は、`data/logs/structured_process.log` に INFO 以上のメッセージを記録します。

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

## 2. flow の中でログを書く

ロガーはモジュールの先頭で 1 回作っておき、`@flow` 関数や `@node` 関数の中で使います。

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.rdelogger import get_logger
from rdetoolkit.types import InputPaths, IterationInfo

logger = get_logger(__name__, file_path="data/logs/structured_process.log")


@flow
def pipeline(paths: InputPaths, info: IterationInfo) -> None:
    logger.info("タイル %d / %d を処理します", info.index + 1, info.total)
    for src in paths.rawfiles:
        logger.debug("入力ファイル: %s", src.name)


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    logger.info("実行結果: %s", report.status)
    if report.status != "success":
        raise SystemExit(1)
```

`@flow` 関数の中で起きた例外は Runner が捕まえて `job.failed` と RunReport に記録するので、ログのために `try` / `except` で囲む必要はありません。例外の内容を自分のログにも残したい場合は、`logger.exception()` を呼んでから例外を送出し直してください。`logger.exception()` は例外情報を自動で付けます。

## 3. ログレベルと運用のヒント

| レベル | 用途の目安 |
| --- | --- |
| `DEBUG` | 詳しいデバッグ情報。開発や検証のときに使う |
| `INFO` | 正常な処理の進み具合や結果 |
| `WARNING` | 注意すべきことが起きたが、処理は続けられる |
| `ERROR` | 処理を続けるのが難しいエラー |
| `CRITICAL` | すぐに対応が必要な重大な障害 |

- 運用環境では `INFO` か `WARNING` を基準にし、詳しく調べたいときだけ `DEBUG` にします。
- ログのローテーションや外部への転送が必要な場合は、標準の `logging` モジュールのハンドラー (`RotatingFileHandler` など) を追加してください。

## 4. 標準出力へ出力したい場合

`file_path` を省略するとファイルハンドラーは登録されません。標準出力に出したい場合は、`logging.basicConfig()` でハンドラーを用意してから `get_logger` を呼びます。

```python
import logging

from rdetoolkit.rdelogger import get_logger

logging.basicConfig(level=logging.INFO)
logger = get_logger(__name__)

logger.info("コンソールにログを出力します")
```

## 5. よくある質問

**Q. 同じロガーを何度も初期化すると、二重に出力されませんか。**
A. `get_logger` は RDEToolKit が追加したファイルハンドラーを削除してから登録し直すため、二重には出力されません。

**Q. `file_path` のディレクトリがないとどうなりますか。**
A. `get_logger` がディレクトリを作ります。ファイルは最初のログ出力時に作られます。

**Q. flow 入口で `rdesys_*.log` がないのはなぜですか。**
A. flow 入口では、実行の記録を `run_report_*.json` と `events_*.jsonl` に書き出すためです。`rdesys_*.log` は v1 入口だけが書き出します。

## 次のステップ

- [実行結果を確認・再現する](/usage/run-reports)
- [エラーハンドリング](/usage/structured_process/errorhandling)
- [対応ディレクトリ](/usage/structured_process/directory)
