---
title: flow とノードをテストする
slug: tutorials/testing
---

このチュートリアルでは、[v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow) で書いた `pipeline` と `summarize` に pytest のテストを付けます。テストを書いたことがない人でも、ノード単体のテストから、本物の Runner を通したテストまでを順に書けるようにするページです。

前のチュートリアルを最後まで終えた `my-first-flow/container/` から始めます。このページに載せた pytest の出力は rdetoolkit 2.0.1 のものです。

## テストの 3 つの段階

テストは確かめる範囲で 3 つの段階に分けられます。確かめたいことを満たす、いちばん小さい段階を選んでください。ほとんどのテストは段階 1 と 2 で書けます。

| 段階 | 対象 | 方法 | このページ |
|---|---|---|---|
| 1 | ノード | 関数として直接呼ぶ | 手順 2 |
| 2 | flow | 入力と出力先を自分で用意して直接呼ぶ | 手順 3 |
| 3 | Runner を含む全体 | `rde_runner` でプロジェクトの複製を本物の Runner で実行する | 手順 4、5 |

段階 3 では登録モードの判定、invoice の検証、`job.failed` の書き出しまで含めて確かめられます。

## 1. 準備する

pytest は rdetoolkit の必須の依存パッケージに含まれないので、extra `testing` を付けてインストールします。テストは `container/tests/` に置きます。以降のコマンドはすべて `container/` で実行します。

{/* test: install-pytest */}
```bash
pip install "rdetoolkit[testing]"
mkdir tests
```

rdetoolkit と pytest が入っていれば、rdetoolkit の pytest プラグインが自動で読み込まれます。`conftest.py` を書かなくても、後で使うフィクスチャ `rde_out` や `rde_runner` が使えます。

## 2. ノードを直接呼ぶ

`@node` を付けた関数は Runner の外でも普通の関数として呼べます。`tests/test_pipeline.py` を作り、`summarize` を直接呼ぶテストを書きます。このページで使う import はここでまとめて先頭に書いておきます。

{/* test: test-node */}
```python title="container/tests/test_pipeline.py"
import json
import shutil
from pathlib import Path

import pandas as pd
import pytest
from rdetoolkit.errors import RdeConfigError
from rdetoolkit.testing import make_input_paths, run_flow

from main import pipeline, summarize

PROJECT = Path(__file__).resolve().parent.parent
SAMPLE_CSV = "time_s,temperature_K\n0,300.0\n10,305.2\n20,311.8\n"


def test_summarize():
    df = pd.DataFrame({"time_s": [0, 10], "temperature_K": [300.0, 305.2]})

    assert summarize(df) == {"data_points": 2, "max_temperature": 305.2}
```

`PROJECT` は `container/` を指します。`from main import pipeline, summarize` で `main.py` を読み込めるのは、`main.py` の `workflows.run(...)` が `if __name__ == "__main__":` の中にあり、import しただけでは実行されないからです。

## 3. flow を直接呼ぶ

`@flow` を付けた関数も、直接呼べば普通の関数呼び出しです。Runner は動かないので、`InputPaths` と `OutputContext` は自分で用意して渡します。

`rdetoolkit.testing.make_input_paths(tmp_path, files=[...])` は、`tmp_path` の下に `inputdata/`、`invoice/`、`tasksupport/` を作り、`files` に挙げた名前の空ファイルを `inputdata/` に作ります。戻り値の `rawfiles` には、指定した順にそのファイルのパスが入ります。出力側には、出力ディレクトリをすべて作った `OutputContext` を返すフィクスチャ `rde_out` を使います。

{/* test: test-flow-direct */}
```python title="container/tests/test_pipeline.py(続き)"
def test_pipeline_called_directly(tmp_path, rde_out):
    paths = make_input_paths(tmp_path, files=["sample.csv"])
    paths.rawfiles[0].write_text(SAMPLE_CSV, encoding="utf-8")
    shutil.copy(PROJECT / "data" / "tasksupport" / "metadata-def.json", paths.tasksupport)

    pipeline(paths, rde_out)

    metadata = json.loads((rde_out.meta / "metadata.json").read_text(encoding="utf-8"))
    assert metadata["constant"]["data_points"] == {"value": 3}
    assert metadata["constant"]["max_temperature"] == {"value": 311.8, "unit": "K"}
    assert (rde_out.struct / "sample.csv").exists()
    assert (rde_out.main_image / "temperature.png").exists()
```

直接呼び出しでは、flow の中で例外が起きると、元の例外がそのまま pytest に届きます。

`files` に渡せるのは `inputdata/` の中のファイル名だけです。絶対パス、ディレクトリ名、`inputdata/` の外を指す名前は、ファイルを作る前にエラーコード 1003 の `RdeConfigError` で拒否されます。

{/* test: test-1003 */}
```python title="container/tests/test_pipeline.py(続き)"
def test_make_input_paths_rejects_escaping_name(tmp_path):
    with pytest.raises(RdeConfigError) as excinfo:
        make_input_paths(tmp_path, files=["../outside.csv"])

    assert excinfo.value.code == 1003
```

## 4. プロジェクトを本物の Runner で実行する

フィクスチャ `rde_runner` は、プロジェクトをテスト用の一時ディレクトリに複製し、複製の上で本物の Runner を動かします。`rdetoolkit run` と同じ経路で、予約型の注入、データタイルの反復、RunReport と `job.failed` の書き出しまで行います。元のプロジェクトには何も書き込まず、以前の実行の出力も複製しません。

{/* test: test-rde-runner */}
```python title="container/tests/test_pipeline.py(続き)"
def test_pipeline_with_rde_runner(rde_runner):
    run = rde_runner.run(flow=pipeline, project=PROJECT)

    run.assert_success()
    assert [call["node_id"] for call in run.report.iterations[0]["node_calls"]] == [
        "rdetoolkit.nodes.io.read_csv_with_header",
        "rdetoolkit.nodes.structured.save_csv",
        "main.summarize",
        "rdetoolkit.nodes.meta.build_meta",
        "rdetoolkit.nodes.meta.save_meta",
        "rdetoolkit.nodes.plot.plot_lines",
    ]
    run.assert_artifact("job.failed", exists=False)
    run.assert_json_subset("meta/metadata.json", {"constant": {"data_points": {"value": 5}}})
    run.assert_metadata_valid()
```

`rde_runner.run(...)` の戻り値 `RdeTestResult` は、失敗した実行でも例外にせず、結果として返します。`assert_success()` は、成功でなければ、エラーの内容と出力の場所を添えてテストを失敗させます。`assert_artifact`、`assert_json_subset`、`assert_metadata_valid` は出力ファイルを確かめるメソッドで、パスは data ルートからの相対パスで書きます。メソッドの一覧は [構造化処理のテスト](/rdetoolkit/usage/testing) にあります。

## 5. 古い補助関数 `run_flow` を使う

`rde_runner` より前からある `rdetoolkit.testing.run_flow` でも、Runner を通して実行できます。`run_flow(flow, data_root=...)` は、`inputdata/`、`invoice/`、`tasksupport/` を持つディレクトリをその場で実行します。出力もそのディレクトリに書かれるので、次の例では入力側の 3 ディレクトリだけを `tmp_path` に複製してから渡します。

`run_flow(flow, fixture_dir)` の形では、入力ファイルだけを置いたディレクトリを渡します。一時ディレクトリに仮の invoice.json と中身が空の invoice.schema.json を置いて実行するので、metadata-def.json はありません。`pipeline` は metadata-def.json を読むので、この形では失敗します。2 つ目のテストでその挙動を確かめます。

{/* test: test-run-flow */}
```python title="container/tests/test_pipeline.py(続き)"
def test_pipeline_through_runner(tmp_path):
    data_root = tmp_path / "data"
    for name in ("inputdata", "invoice", "tasksupport"):
        shutil.copytree(PROJECT / "data" / name, data_root / name)

    report = run_flow(pipeline, data_root=data_root)

    assert report.status == "success"
    assert report.exit_code == 0
    assert (data_root / "meta" / "metadata.json").exists()
    assert not (data_root / "job.failed").exists()


def test_fixture_dir_tree_has_no_metadata_def(tmp_path):
    fixture_dir = tmp_path / "fixture"
    fixture_dir.mkdir()
    (fixture_dir / "sample.csv").write_text(SAMPLE_CSV, encoding="utf-8")

    report = run_flow(pipeline, fixture_dir)

    assert report.status == "failed"
    assert report.exit_code == 1
    assert "metadata-def.json" in report.error["message"]
```

`run_flow` の戻り値は `RunReport` です。`report.error` と `report.iterations` の各要素は辞書なので、`report.error["message"]` のように添字で読みます。新しく書くテストでは、出力の確認用のメソッドがそろっている `rde_runner` を使ってください。

## 6. テストを実行する

`container/` で `rdetoolkit test` を実行します。`rdetoolkit test` は引数をそのまま `python -m pytest` に渡すだけのコマンドです。`python -m pytest` と同じく、カレントディレクトリが import の検索パスに入るので、`from main import ...` が解決できます。

{/* test: run-pytest */}
```bash
rdetoolkit test -q tests
```

```text
......                                                                   [100%]
=============================== warnings summary ===============================
tests/test_pipeline.py::test_pipeline_with_rde_runner
tests/test_pipeline.py::test_pipeline_with_rde_runner
tests/test_pipeline.py::test_pipeline_through_runner
tests/test_pipeline.py::test_pipeline_through_runner
tests/test_pipeline.py::test_fixture_dir_tree_has_no_metadata_def
  .../site-packages/jsonschema/validators.py:1326: DeprecationWarning: The metaschema specified by $schema was not found. Using the latest draft to validate, but this will raise an error in the future.
    cls = validator_for(schema)

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
6 passed, 5 warnings in 0.98s
```

6 件すべて成功します。警告は Runner を通すテストで出る jsonschema の `DeprecationWarning` です。jsonschema 4.25.1 の環境で確認しました。rdetoolkit に同梱されているスキーマの `$schema` の書き方に対する警告で、テストの結果には影響しません。

`rde_runner` を使ったテストが失敗すると、pytest の失敗出力の後に `rdetoolkit: retained runs` という節が付きます。そこに、複製した data ルート、RunReport、失敗診断ファイル、`job.failed` の場所が出るので、失敗した実行の記録をそのまま調べられます。調べ方は [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging) で説明します。

CI では `python -m pytest` を直接使ってもかまいません。結果は同じです。あわせて `rdetoolkit nodes lint` も実行してください。ノードと flow を実行せずに検査し、型注釈のない引数や不安定なノード ID などの違反があれば終了コード 3 を返します。

{/* test: nodes-lint */}
```bash
rdetoolkit nodes lint --module main
```

```text
0 violations
```

## 次のステップ

- [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging): 入力をわざと壊し、失敗の記録を読みます。
- [構造化処理のテスト](/rdetoolkit/usage/testing): `rde_case` による宣言的なテスト、ゴールデンスナップショット、再利用できるチェックを説明します。
- [予約型と依存性注入](/rdetoolkit/concepts/reserved-types): Runner が flow に渡す 5 つの型と、注入の規則を説明します。
- [API リファレンス](/rdetoolkit/api): `rdetoolkit.testing` の関数の引数と戻り値を確認できます。
