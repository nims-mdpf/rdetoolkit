---
title: クイックスタート
slug: quick-start
search:
  keywords: ["はじめに", "rdetoolkit init", "main.py"]
---

このページでは、`rdetoolkit init` で作ったプロジェクトに 10 行ほどの `@flow` 関数を書き、CSV を読んで正規化した列を加えた構造化データを出力します。実行の前に点検し、実行した後に結果と実行記録(RunReport)を確かめるところまでを体験します。

## 1. RDEToolKit をインストールする

仮想環境を作り、RDEToolKit をインストールします。詳しくは[インストール](/rdetoolkit/installation)を参照してください。

```bash
mkdir my-rde-project
cd my-rde-project
python3 -m venv .venv
source .venv/bin/activate
pip install rdetoolkit
```

## 2. プロジェクトを作る

`rdetoolkit init` で、構造化処理に必要なディレクトリとファイルを作ります。

```bash
rdetoolkit init
```

```text title="出力"
Ready to develop a structured program for RDE.
Created: /home/user/my-rde-project/container/requirements.txt
Created: /home/user/my-rde-project/container/Dockerfile
Created: /home/user/my-rde-project/container/data/invoice/invoice.json
Created: /home/user/my-rde-project/container/data/tasksupport/invoice.schema.json
Created: /home/user/my-rde-project/container/data/tasksupport/metadata-def.json
Created: /home/user/my-rde-project/template/tasksupport/invoice.schema.json
Created: /home/user/my-rde-project/template/tasksupport/metadata-def.json
Created: /home/user/my-rde-project/input/invoice/invoice.json

Check the folder: /home/user/my-rde-project
Done!
```

構造化処理の本体は `container/` の中に作られます。`template/` と `input/` はこのページでは使いません。

```text
container
├── Dockerfile
├── data
│   ├── inputdata
│   ├── invoice
│   │   └── invoice.json
│   └── tasksupport
│       ├── invoice.schema.json
│       └── metadata-def.json
├── main.py
├── modules
└── requirements.txt
```

`data/invoice/invoice.json` は送り状(invoice)です。データを登録するときに利用者が入力する情報(データ名や試料名など)を持ちます。`data/tasksupport/` には、送り状の形を決める `invoice.schema.json` と、メタデータの項目を決める `metadata-def.json` が入ります。

## 3. main.py を書き換える

`rdetoolkit init` は v2 でも v1 形式の `main.py` を生成します。

```python title="生成された container/main.py"
# The following script is a template for the source code.

import rdetoolkit

rdetoolkit.workflows.run()
```

この内容を次の `@flow` 関数に書き換えます。

```python title="container/main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    for src in paths.rawfiles:
        df = read_csv_with_header(src)
        df["intensity_norm"] = df["intensity"] / df["intensity"].max()
        save_csv(df, out, f"{src.stem}_normalized.csv")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

このコードでは次のことをしています。

- `paths: InputPaths` と `out: OutputContext` は予約型です。Runner は引数の名前ではなく型注釈を見て、入力パスと出力先を渡します。
- `paths.rawfiles` は、このデータタイルで処理する入力ファイルのタプルです。データタイルは flow を 1 回呼ぶ単位で、この例では入力全体が 1 タイルになります。
- `read_csv_with_header` と `save_csv` は `rdetoolkit.nodes` の組込ノードです。`save_csv` は `out` の構造化データ用ディレクトリ(`data/structured/`)に CSV を保存します。
- `for` や f-string は通常の Python と同じように動きます。
- `workflows.run(flow=pipeline, exit_on_failure=True)` は Runner で flow を実行します。失敗したときは終了コード 1、一部のタイルだけ失敗したときは 2 でプロセスを終えます。

## 4. 入力データを置く

`container/data/inputdata/sample.csv` を作ります。

```text title="container/data/inputdata/sample.csv"
angle,intensity
10.0,120
10.5,480
11.0,240
```

## 5. 実行する前に点検する

`container/` に移動し、`rdetoolkit doctor` でプロジェクトを点検します。`--ref` には `<モジュール名>:<関数名>` で flow を指定します。`doctor` は入力、設定、モード、送り状とメタデータの定義を確かめ、flow を import できるかと引数を注入できるかも調べます。flow そのものは呼びません。

```bash
cd container
rdetoolkit doctor --ref main:pipeline
```

```text title="出力"
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
```

どのモードが選ばれ、どの入力が何番目のタイルになるかは、`run` に `--validate-only --explain` を付けると表示されます。この確認ではファイルは何も書かれません。

```bash
rdetoolkit run main:pipeline --validate-only --explain
```

```text title="出力(抜粋)"
Mode: invoice
Reasons: default_invoice
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 1 (filesystem)
  0: sample.csv
```

設定ファイルを置いていないので、モードは既定の invoice になり、入力全体が 1 つのタイルになります。モードの決まり方は[登録モードの考え方](/rdetoolkit/concepts/registration-modes)で説明します。

## 6. 実行する

`main.py` を実行します。成功した場合、画面には何も表示されません。

```bash
python main.py
echo $?
```

```text title="出力"
0
```

コマンドラインから flow を指定して実行することもできます。この場合は RunReport の JSON が表示されます。終了コードは、成功で `0`、失敗で `1`、一部のタイルだけ失敗で `2`、`main:pipeline` が見つからないなどの使い方の誤りで `3` です。

```bash
rdetoolkit run main:pipeline
```

## 7. 結果を確認する

`data/structured/` に、正規化した列を加えた CSV が出力されます。

```text title="container/data/structured/sample_normalized.csv"
angle,intensity,intensity_norm
10.0,120,0.25
10.5,480,1.0
11.0,240,0.5
```

`data/` の中は次のようになります。入力ファイルは既定の設定で `nonshared_raw/` にコピーされます。

```text
data
├── attachment
├── inputdata
│   └── sample.csv
├── invoice
│   └── invoice.json
├── invoice_patch
├── logs
│   ├── events_<run_id>.jsonl
│   ├── iterations
│   │   └── iteration_0.json
│   └── run_report_<run_id>.json
├── main_image
├── meta
├── nonshared_raw
│   └── sample.csv
├── other_image
├── raw
├── structured
│   └── sample_normalized.csv
├── tasksupport
│   ├── invoice.schema.json
│   └── metadata-def.json
├── temp
└── thumbnail
```

`data/logs/run_report_<run_id>.json` が実行記録(RunReport)です。データタイルごとに、どのノードをどの順で呼び、何ミリ秒かかり、成功したかが記録されます。

```json title="run_report の抜粋"
{
  "schema_version": "2",
  "status": "success",
  "flow_id": "main.pipeline",
  "mode": "invoice",
  "iterations": [
    {
      "index": 0,
      "datatile_id": "sample",
      "status": "completed",
      "node_calls": [
        {
          "call_id": "rdetoolkit.nodes.io.read_csv_with_header#1",
          "node_id": "rdetoolkit.nodes.io.read_csv_with_header",
          "seq": 1,
          "status": "completed",
          "duration_ms": 1.95
        },
        {
          "call_id": "rdetoolkit.nodes.structured.save_csv#2",
          "node_id": "rdetoolkit.nodes.structured.save_csv",
          "seq": 2,
          "status": "completed",
          "duration_ms": 1.94
        }
      ],
      "error": null
    }
  ],
  "warnings": [],
  "error": null
}
```

`flow_id` は、`python main.py` で実行すると `__main__.pipeline`、`rdetoolkit run main:pipeline` で実行すると `main.pipeline` になります。

要約は `rdetoolkit report show` で、ノードの呼び出し順は `rdetoolkit report trace` で表示できます。`<run_id>` は実際のファイル名に置き換えてください。

```bash
rdetoolkit report show data/logs/run_report_<run_id>.json
rdetoolkit report trace data/logs/run_report_<run_id>.json --format mermaid
```

```text title="report show の出力"
run_id: <run_id>
status: success
iterations: 1
```

## 8. 失敗したときの動作を見る

入力 CSV に `intensity` 列がない場合、flow の中で `KeyError` が発生し、実行は失敗します。標準エラー出力に `1 iteration(s) failed` と表示され、終了コードは 1 になります。エラーの内容は `data/job.failed` に書き出されます。

```text title="data/job.failed"
ErrorCode=3001
ErrorMessage=Node execution failed for call unknown: 'intensity' Remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.
```

`ErrorCode` はエラーカタログの番号で、3001 は「flow やノードの中で例外が起きた」ことを表します。`Remediation:` 以降が対処法です。`call unknown` は、例外がノードの中ではなく flow の本体で起きたことを示します。

どこで失敗したかは `rdetoolkit report explain` で確かめます。

```bash
rdetoolkit report explain data/logs/run_report_<run_id>.json --full-traceback
```

```text title="出力(抜粋)"
failure 1 of 1 (from the failure diagnostics):
  phase: node_execution
  iteration: 0 (input: sample)
  error: 3001 NodeExecutionFailed
  exception: KeyError
  reason: KeyError: 'intensity'
  traceback (file, line and function of each recorded frame, outermost first):
    KeyError (primary)
      rdetoolkit/runner/execute.py:159 in run_tile
      rdetoolkit/core/flow.py:177 in flow.<locals>._decorator.<locals>.wrapper
      main.py:10 in pipeline
      pandas/core/frame.py:4113 in DataFrame.__getitem__
```

`main.py:10 in pipeline` から、`main.py` の 10 行目で列を参照したところで失敗したと分かります。入力を直して再実行すると成功します。ただし、前の実行が書いた `data/job.failed` は消えないので、結果は最新の RunReport で確かめてください。エラーコードの考え方は[エラーコードの考え方](/rdetoolkit/concepts/error-codes)で、失敗の調べ方は[失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging)で説明します。

## 次のステップ

- [v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow)
- [予約型と依存性注入](/rdetoolkit/concepts/reserved-types)
- [組込ノード](/rdetoolkit/usage/builtin-nodes)
- [設定ファイル](/rdetoolkit/user-guide/config)
