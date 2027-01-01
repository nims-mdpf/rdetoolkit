---
title: v2 で構造化処理を 1 から作る
slug: tutorials/first-flow
---

このチュートリアルでは、CSV を 1 つ受け取り、構造化データ・メタデータ・グラフを書き出す構造化処理を、v2 の書き方で 1 から作ります。rdetoolkit を初めて使う人が、プロジェクトの作成から実行結果の確認までを一通り体験するためのページです。

所要時間は 20 分ほどです。このページに載せた出力は rdetoolkit 2.0.1 のものです。実行 ID・時刻・処理時間は実行ごとに変わります。

始める前に `pip install rdetoolkit` で rdetoolkit を入れておいてください。詳しくは [インストール](/rdetoolkit/installation) を参照してください。

## 作るものと流れ

構造化処理は、RDE に登録するデータを決まったディレクトリに決まった形で書き出すプログラムです。入力は `data/inputdata/`(測定ファイル)、`data/invoice/`(送り状(invoice)。データの名前や試料などの登録情報)、`data/tasksupport/`(スキーマとメタデータ定義)の 3 つで、出力は `data/structured/` や `data/meta/` などに書きます。

v2 ではこの処理を `@flow` を付けた普通の Python 関数として書きます。flow の中で呼ぶ部品の関数には `@node` を付けます。`@node` を付けた関数は、呼ばれた順番と結果が実行記録に残ります。

このページでは次の順に進めます。

1. `rdetoolkit init` でプロジェクトを作る
2. `main.py` を `@flow` と `@node` で書き直す
3. 入力データとメタデータ定義を置く
4. 実行する前に点検する
5. 実行して、出力と実行記録を確かめる

## 1. プロジェクトを作る

作業用のディレクトリで `rdetoolkit init` を実行します。

{/* test: init */}
```bash
mkdir my-first-flow
cd my-first-flow
rdetoolkit init
```

次のファイルが作られます。

```text
my-first-flow/
├── container/
│   ├── Dockerfile
│   ├── main.py
│   ├── modules/
│   ├── requirements.txt
│   └── data/
│       ├── inputdata/
│       ├── invoice/
│       │   └── invoice.json
│       └── tasksupport/
│           ├── invoice.schema.json
│           └── metadata-def.json
├── input/
│   ├── inputdata/
│   └── invoice/
│       └── invoice.json
└── template/
    └── tasksupport/
        ├── invoice.schema.json
        └── metadata-def.json
```

構造化処理のコードは `container/` に置きます。`container/data/` が手元で実行するときの入出力ディレクトリ(data ルート)です。`template/tasksupport/` には、RDE に登録するテンプレートのファイルが入ります。手元で実行するときには使いません。

:::note[init が書く main.py は v1 の入口です]
`rdetoolkit init` が生成する `container/main.py` は、v1 の入口 `rdetoolkit.workflows.run()` を呼ぶだけのファイルです。v2 の `@flow` を使う `main.py` は生成されません。次の手順で `main.py` を丸ごと書き換えます。
:::

## 2. main.py を `@flow` と `@node` で書く

`container/main.py` を次の内容に置き換えます。

{/* test: main-basic */}
```python title="container/main.py"
import pandas as pd

from rdetoolkit import flow, node, workflows
from rdetoolkit.nodes import build_meta, plot_lines, read_csv_with_header, save_csv, save_meta
from rdetoolkit.types import InputPaths, OutputContext


@node
def summarize(df: pd.DataFrame) -> dict[str, float]:
    """測定データからメタデータの値を求める。"""
    return {"data_points": len(df), "max_temperature": df["temperature_K"].max()}


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    source = paths.rawfiles[0]
    df = read_csv_with_header(source)
    save_csv(df, out, source.name)

    metadata = build_meta(summarize(df), paths.tasksupport / "metadata-def.json")
    save_meta(metadata, out)

    plot_lines(df, out, "temperature.png", x="time_s", y="temperature_K")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

このコードで押さえる点は 5 つです。

`pipeline` が flow です。`@flow` を付けても中身は普通の関数で、上から順に 1 行ずつ実行されます。`if` や `for` も普段どおりに書けます。

引数 `paths` と `out` には、Runner(flow を呼び出して前後の手続きを受け持つ rdetoolkit の実行部分)が値を渡します。どの値を渡すかは型注釈 `InputPaths` と `OutputContext` で決まります。`paths.rawfiles` はこのデータタイル(flow を 1 回呼ぶ単位)の入力ファイル、`out` は出力先ディレクトリの組です。詳しくは [予約型と依存性注入](/rdetoolkit/concepts/reserved-types) で説明します。

`summarize` は自分で書いたノードです。`@node` を付けると、呼び出しが実行記録に残ります。付けなくても関数としては動きますが、記録には残りません。

`read_csv_with_header` から `plot_lines` までは `rdetoolkit.nodes` の組込ノードです。CSV の読み込み、`structured/` への保存、metadata-def.json に沿ったメタデータの組み立て、`meta/metadata.json` への保存、`main_image/` への折れ線グラフの保存を受け持ちます。一覧は [組込ノード](/rdetoolkit/usage/builtin-nodes) にあります。

最後の `workflows.run(flow=pipeline, exit_on_failure=True)` は、`python main.py` で実行したときの入口です。`exit_on_failure=True` を付けると、失敗時は終了コード 1、一部のタイルだけ失敗したときは 2 でプロセスが終わります。このチュートリアルでは代わりに `rdetoolkit run` コマンドで実行します。

## 3. 入力データとメタデータ定義を置く

測定データの例として、時間と温度の 2 列を持つ CSV を `container/data/inputdata/sample.csv` に置きます。

{/* test: sample-csv */}
```csv title="container/data/inputdata/sample.csv"
time_s,temperature_K
0,300.0
10,305.2
20,311.8
30,318.1
40,322.5
```

次に、構造化処理が出力するメタデータの項目を `container/data/tasksupport/metadata-def.json` に宣言します。`init` が作るこのファイルは空の `{}` なので、次の内容で上書きします。データ点数(整数)と最高温度(数値、単位 K)の 2 項目です。

{/* test: metadata-def */}
```json title="container/data/tasksupport/metadata-def.json"
{
    "data_points": {
        "name": {"ja": "データ点数", "en": "Data points"},
        "schema": {"type": "integer"},
        "order": 1
    },
    "max_temperature": {
        "name": {"ja": "最高温度", "en": "Maximum temperature"},
        "schema": {"type": "number"},
        "unit": "K",
        "order": 2
    }
}
```

metadata-def.json の書き方の詳細は [メタデータ定義ファイル](/rdetoolkit/usage/metadata_definition_file) を参照してください。

## 4. 実行する前に点検する

実行する前に、ファイルの書き間違いや置き忘れを見つけておきます。点検のコマンドはどれもファイルを書き換えません。

### JSON ファイルを検証する

プロジェクトのルート(`my-first-flow/`)で `rdetoolkit validate all` を実行します。`container/data/tasksupport/` と `template/tasksupport/` の invoice.schema.json と metadata-def.json、`input/invoice/invoice.json` をまとめて検証します。flow が読む `container/data/invoice/invoice.json` は対象外で、次の `doctor` が点検します。

{/* test: validate-all */}
```bash
rdetoolkit validate all
echo $?
```

```text
✓ VALID: /path/to/my-first-flow/container/data/tasksupport/invoice.schema.json

✓ VALID: /path/to/my-first-flow/container/data/tasksupport/metadata-def.json

✓ VALID: /path/to/my-first-flow/template/tasksupport/invoice.schema.json

✓ VALID: /path/to/my-first-flow/template/tasksupport/metadata-def.json

✓ VALID: /path/to/my-first-flow/input/invoice/invoice.json

0
```

実際の出力では `/path/to` の部分に作業ディレクトリの絶対パスが入ります。検証に失敗したファイルがあると終了コードは 1 になります。個別のコマンドは [バリデーション](/rdetoolkit/usage/validation) を参照してください。

### 実行できる状態かを確かめる

`container/` に移り、`rdetoolkit doctor` を実行します。`doctor` は入力ファイル、設定、登録モード、invoice とメタデータ定義を点検します。`--ref main:pipeline` を付けると、`main.py` の `pipeline` を import できるか、Runner がすべての引数に値を渡せるかも確かめます。

{/* test: doctor */}
```bash
cd container
rdetoolkit doctor --ref main:pipeline
echo $?
```

```text
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
0
```

2 行目のとおり、`doctor` は flow を実行しません。合格しても、処理が最後まで成功するとは限りません。

### 何が起きるかを実行前に見る

`rdetoolkit run main:pipeline --validate-only --explain` は、実行したときに選ばれる登録モードと、データタイルの分け方を表示します。`main.py` の import も flow の呼び出しもせず、何も書き込みません。

{/* test: explain */}
```bash
rdetoolkit run main:pipeline --validate-only --explain
```

```text
Mode: invoice
Reasons: default_invoice
Selection: auto from default (supported: invoice, excelinvoice, smarttable; fallback: invoice)
Config source: defaults
Tiles: 1 (filesystem)
  0: sample.csv
Magic preview: no_templates (no_eligible_templates)
  previewed (pre_flow_snapshot): 1 tile(s)
  Checked: syntax, source_resolution, normalization, output_limits
  Not checked: invoice_schema, invoice_standard_checks, flow_side_effects
Graph preview: previewed (pre_flow_snapshot)
  tile 0 sample.csv: detected -> standard (confident_builtin_reader, 2 column(s))
  Checked: table_format_detection
  Not checked: plugin_readers, flow_plot_configuration, rendering
Warning: User preparation and flow are not invoked; this plan describes only the current input snapshot.
Warning: Filesystem ordering is not deterministic across filesystems.
```

読むところは最初の 5 行です。

- `Mode: invoice` と `Reasons: default_invoice`: 設定ファイルで登録モードを指定しておらず、特別な入力ファイルもないので、標準のインボイスモードが選ばれました。
- `Config source: defaults`: `rdeconfig.yaml` がないので、設定はすべて既定値です。
- `Tiles: 1` と `0: sample.csv`: flow は 1 回呼ばれ、そのときの入力は `sample.csv` です。

`Magic preview` は invoice のマジック変数の展開、`Graph preview` はグラフ機能が CSV をどう読むかの見込みです。このチュートリアルでは気にしなくてかまいません。登録モードの決まり方は [登録モードの考え方](/rdetoolkit/concepts/registration-modes) で説明します。

## 5. 実行する

`container/` で `rdetoolkit run` に flow を渡して実行します。`main:pipeline` は「`main` モジュールの `pipeline`」という意味で、カレントディレクトリのモジュールを指定できます。

{/* test: run-main */}
```bash
rdetoolkit run main:pipeline
echo $?
```

```text
{
  "schema_version": "2",
  "run_id": "0619df457ccc4e71b45b3136be2e4ec8",
  "status": "success",
  "flow_id": "main.pipeline",
  "mode": "invoice",
  "started_at": "2026-11-21T01:59:02",
  "duration_ms": 46.376943588256836,
  "config_digest": "sha256:b8d2bdd4a8ca0559e3cd129368e7804417080dad31886d6ef506ad977fb75825",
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
          "duration_ms": 1.5284998808056116
        },
        {
          "call_id": "rdetoolkit.nodes.structured.save_csv#2",
          "node_id": "rdetoolkit.nodes.structured.save_csv",
          "seq": 2,
          "status": "completed",
          "duration_ms": 1.17770885117352
        },
        {
          "call_id": "main.summarize#3",
          "node_id": "main.summarize",
          "seq": 3,
          "status": "completed",
          "duration_ms": 0.8257918525487185
        },
        {
          "call_id": "rdetoolkit.nodes.meta.build_meta#4",
          "node_id": "rdetoolkit.nodes.meta.build_meta",
          "seq": 4,
          "status": "completed",
          "duration_ms": 1.5139998868107796
        },
        {
          "call_id": "rdetoolkit.nodes.meta.save_meta#5",
          "node_id": "rdetoolkit.nodes.meta.save_meta",
          "seq": 5,
          "status": "completed",
          "duration_ms": 0.21087494678795338
        },
        {
          "call_id": "rdetoolkit.nodes.plot.plot_lines#6",
          "node_id": "rdetoolkit.nodes.plot.plot_lines",
          "seq": 6,
          "status": "completed",
          "duration_ms": 34.38037494197488
        }
      ],
      "error": null,
      "title": "toy dataset",
      "target": "data/inputdata",
      "stacktrace": null
    }
  ],
  "warnings": [],
  "error": null
}
0
```

表示されるのは、この実行の結果をまとめた RunReport(実行レポート)です。同じ内容が `data/logs/run_report_<run_id>.json` に保存されます。終了コードは、成功が 0、失敗が 1、一部のタイルだけ失敗したときが 2 です。

RunReport で最初に見るのは次の項目です。

- `status`: 実行全体の結果です。`success`、`partial`、`failed` のどれかになります。
- `iterations`: データタイルごとの結果です。インボイスモードではタイルは 1 つです。
- `node_calls`: flow の中で呼ばれた `@node` 関数が、呼ばれた順に並びます。自分で書いた `summarize` は `main.summarize` という ID で記録されています。ID は「モジュール名.関数名」です。

記録されるのは「どのノードが、どの順で、どれだけの時間で、成功したか」です。どの出力がどの入力になったかという値の受け渡しは記録しません。

## 6. 出力を確かめる

`data/` の下に次のファイルができます(入力として置いたものを除く)。

```text
data/
├── structured/sample.csv
├── meta/metadata.json
├── main_image/temperature.png
├── nonshared_raw/sample.csv
└── logs/
    ├── run_report_<run_id>.json
    ├── events_<run_id>.jsonl
    └── iterations/iteration_0.json
```

`structured/sample.csv` は入力と同じ内容の CSV、`main_image/temperature.png` は温度の折れ線グラフです。`nonshared_raw/sample.csv` は flow ではなく Runner が書いたものです。設定 `system.save_nonshared_raw` の既定値が `true` なので、入力ファイルがここへ複製されます。このほか `raw/` や `thumbnail/` などの空のディレクトリも作られます。ディレクトリの役割は [ディレクトリ構成](/rdetoolkit/usage/structured_process/directory) にまとめています。

`meta/metadata.json` には、metadata-def.json の型と単位に従って値が入ります。

```json title="data/meta/metadata.json"
{
    "constant": {
        "data_points": {
            "value": 5
        },
        "max_temperature": {
            "value": 322.5,
            "unit": "K"
        }
    },
    "variable": []
}
```

## 7. 実行記録を読む

保存された RunReport は `rdetoolkit report` のサブコマンドで読めます。ファイル名の実行 ID は手順 5 の出力の `run_id` に置き換えてください。`report show` は結果の要約を表示します。

{/* test: report-show */}
```bash
rdetoolkit report show data/logs/run_report_0619df457ccc4e71b45b3136be2e4ec8.json
```

```text
run_id: 0619df457ccc4e71b45b3136be2e4ec8
status: success
iterations: 1
```

`report trace` は、ノードが呼ばれた順番(Call Sequence)を表示します。`--format mermaid` を付けると Mermaid の図の形で出力します。既定は JSON で、`--format html` なら 1 枚の HTML ページになります。

{/* test: report-trace */}
```bash
rdetoolkit report trace data/logs/run_report_0619df457ccc4e71b45b3136be2e4ec8.json --format mermaid
```

```text
flowchart TB
    %% Call Sequence
    subgraph tile_0["Tile 0: completed"]
        call_0_0["1. rdetoolkit.nodes.io.read_csv_with_header#1 (rdetoolkit.nodes.io.read_csv_with_header) - completed, 1.5284998808056116 ms"]
        call_0_1["2. rdetoolkit.nodes.structured.save_csv#2 (rdetoolkit.nodes.structured.save_csv) - completed, 1.17770885117352 ms"]
        call_0_2["3. main.summarize#3 (main.summarize) - completed, 0.8257918525487185 ms"]
        call_0_3["4. rdetoolkit.nodes.meta.build_meta#4 (rdetoolkit.nodes.meta.build_meta) - completed, 1.5139998868107796 ms"]
        call_0_4["5. rdetoolkit.nodes.meta.save_meta#5 (rdetoolkit.nodes.meta.save_meta) - completed, 0.21087494678795338 ms"]
        call_0_5["6. rdetoolkit.nodes.plot.plot_lines#6 (rdetoolkit.nodes.plot.plot_lines) - completed, 34.38037494197488 ms"]
        call_0_0 -->|seq| call_0_1
        call_0_1 -->|seq| call_0_2
        call_0_2 -->|seq| call_0_3
        call_0_3 -->|seq| call_0_4
        call_0_4 -->|seq| call_0_5
    end
```

矢印が表すのはデータの流れではなく呼び出しの順序(`seq`)です。ノードごとの入力と出力の型、値の先頭部分(`repr_head`)は `data/logs/iterations/iteration_0.json` に残ります。記録の全体像は [実行記録](/rdetoolkit/concepts/run-records) にまとめています。

:::note[実行を繰り返すと記録が増えます]
`data/logs/` の `run_report_*` と `events_*` は、実行のたびに新しい実行 ID で増えていきます。最新の記録を見るときは、ファイルの更新時刻で選んでください。
:::

## 次のステップ

- [flow とノードをテストする](/rdetoolkit/tutorials/testing): このチュートリアルの `pipeline` と `summarize` に pytest のテストを付けます。
- [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging): 入力をわざと壊し、`job.failed` と `report explain` で原因を突き止めます。
- [`@node` と `@flow`](/rdetoolkit/concepts/node-and-flow): 処理を自分のノードに分ける方法と、ノード ID の決まり方を説明します。
- [登録モードの考え方](/rdetoolkit/concepts/registration-modes): 複数ファイルを扱うモードで、タイルの分け方と flow の呼ばれ方を説明します。
