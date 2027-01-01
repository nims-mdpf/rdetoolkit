---
title: 構造化処理のテスト
slug: usage/testing
---

このページでは、`rdetoolkit.testing` と同梱の pytest プラグインを使って、構造化処理をテストする方法を説明します。プロジェクトを本物の Runner で動かすテスト、データごとのテストケースの宣言、出力の比較、記録した失敗からの回帰テストの作り方を扱います。

テストを初めて書く場合は、先に [flow とノードをテストする](/rdetoolkit/tutorials/testing) を通して読んでください。このページはその続きとして、使える機能をまとめています。

## テストの 3 つの段階

テストは Runner を動かすかどうかで 3 つの段階に分けられます。確かめたい範囲を満たす、いちばん小さい段階を選んでください。

| 段階 | 使うもの | Runner を動かすか | 向いている用途 |
|---|---|---|---|
| 単体 | `@node` / `@flow` の関数を直接呼ぶ。フィクスチャ `rde_paths`・`rde_out`・`rde_config`・`rde_invoice` | 動かさない | 1 つのノードの計算や変換 |
| 結合 | フィクスチャ `rde_runner` と、戻り値の `RdeTestResult` | プロジェクトの複製の上で動かす | invoice や tasksupport を含む、実際のプロジェクトの実行 |
| 宣言的 | マーカー `rde_case` とフィクスチャ `rde_run` | プロジェクトの複製の上で動かす | 装置やデータの種類ごとのテストケース |

単体の段階は Runner を通さないので、登録モードの判定、invoice の検証、`job.failed` の書き出しは確かめられません。それらを含めて確かめたいときに、結合か宣言的の段階を使います。

## 準備する

pytest は rdetoolkit の必須の依存パッケージに含まれません。extra `testing` を付けてインストールします。

```bash
pip install "rdetoolkit[testing]"
```

rdetoolkit の pytest プラグインは `pytest11` エントリポイントで登録されています。rdetoolkit と pytest が入っていれば自動で読み込まれ、`conftest.py` は要りません。プラグインが提供するフィクスチャは次の 6 つです。どれもテストごとに新しく作られます。

| フィクスチャ | 型 | 中身 |
|---|---|---|
| `rde_paths` | `InputPaths` | `tmp_path` の下に作った最小の入力ツリー。`rawfiles` は空 |
| `rde_out` | `OutputContext` | `tmp_path / "out"` の下に、すべての出力ディレクトリを作ったもの |
| `rde_config` | `RdeConfig` | 既定値の v2 設定 |
| `rde_invoice` | `InvoiceData` | `basic.dataName` だけを持つ最小の invoice |
| `rde_runner` | `RdeTestRunner` | プロジェクトを複製して本物の Runner で実行する。後述 |
| `rde_run` | `RdeTestResult` | `rde_case` マーカーで宣言したケースを実行した結果。後述 |

以降の例は [v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow) の `container/` を前提にしています。`main.py` に flow `pipeline` があり(`@flow` に `error_code` は付けていません)、テストは `container/tests/` に置きます。`tests/cases/<名前>/` は、テストケースごとに `data/inputdata/`、`data/invoice/`、`data/tasksupport/` を置いたディレクトリです。

## rde_runner でプロジェクトを本物の Runner で実行する

`rde_runner.run(flow=..., project=...)` は、プロジェクトを一時ディレクトリに複製し、複製の上で flow を実行します。

```python title="container/tests/test_pipeline.py"
from pathlib import Path

from main import pipeline

PROJECT = Path(__file__).resolve().parent.parent  # container/


def test_pipeline(rde_runner):
    run = rde_runner.run(flow=pipeline, project=PROJECT)

    run.assert_success()
    assert (run.data_root / "structured" / "sample.csv").exists()
```

`rde_runner.run(flow=..., project=..., config=None)` は次のように動きます。

- `project` を、テストの `tmp_path` の下の新しいディレクトリ(`<tmp_path>/rde_runner/run-NNN/<プロジェクト名>`)に複製します。元のプロジェクトには書き込みません。呼び出すたびに別の複製を作るので、テストの順番に結果が左右されません。
- 複製するのは入力だけです。以前の実行が残した出力(`structured/`、`meta/`、`raw/`、`nonshared_raw/`、`main_image/`、`other_image/`、`thumbnail/`、`attachment/`、`logs/`、`temp/`、`invoice_patch/`、`divided/`、`job.failed`)は複製しません。そのため、今回の実行が書いていないファイルが存在の確認を通ってしまうことはありません。`invoice/` は入力なので複製します。
- `project` には、`data/`(その下に `inputdata/`、`invoice/`、`tasksupport/`)を持つプロジェクトのディレクトリと、`inputdata/`、`invoice/`、`tasksupport/` を直下に持つ data ルートのどちらも渡せます。data ルートは `rdetoolkit run` と同じ規則で決まります。相対パスはカレントディレクトリから解決します。
- 複製したプロジェクトをカレントディレクトリにして、`workflows.run(flow=..., config=...)` と同じ経路で実行します。実行後、カレントディレクトリは元に戻ります。
- `config` には `RdeConfig` か、設定を上書きする辞書(例: `{"system": {"extended_mode": "MultiDataTile"}}`)を渡せます。これで、どの登録モードでもテストできます。
- `flow` には flow 関数か、処理スケルトン(`ProcessingTemplate`)を継承したクラスを渡します。

失敗した実行は例外にならず、結果として返ります。テストを失敗させるかどうかは、結果を見て決めます。`KeyboardInterrupt` のように Runner 自体から送出される例外はそのまま伝わり、複製は調査のために残ります。

pytest を使わずに同じことをするには、`rdetoolkit.testing.RdeTestRunner(base_dir)` を使います。フィクスチャ `rde_runner` は `RdeTestRunner(tmp_path / "rde_runner")` を返しているだけです。

### 実行結果 RdeTestResult

`rde_runner.run(...)` の戻り値 `RdeTestResult` には、次の属性とメソッドがあります。

| 属性・メソッド | 意味 |
|---|---|
| `report` | `RunReport` |
| `status` | `"success"`、`"partial"`、`"failed"` のどれか |
| `project_root` | 複製したプロジェクト |
| `data_root` | 複製側の data ルート |
| `iterations` | タイルごとの `RdeIterationSummary`(`index`、`datatile_id`、`status`、`error_code`、`error_name`、`error_message`) |
| `report_path` | `logs/run_report_<run_id>.json`。なければ `None` |
| `events_path` | `logs/events_<run_id>.jsonl`。なければ `None` |
| `diagnostics_path` | `logs/diagnostics_<run_id>.json`(失敗診断ファイル)。書かれていなければ `None` |
| `job_failed_path` | `job.failed`。なければ `None` |
| `artifact_path(name)` | `data_root / name`。絶対パスや `..` を含む名前は `ValueError` |
| `assert_success()` | 成功でなければ `AssertionError` |
| `assert_*`、`read_*`、`iter_csv` | 出力のアサーションと読み込み。次の節を参照 |
| `assert_checks(*checks)` | 再利用できるチェックを実行する。「再利用できるチェック」を参照 |

`assert_success()` のメッセージには、状態、実行全体のエラー、失敗した各タイルのエラー(コード、名前、メッセージ、記録されたスタックトレース)と、data ルート、`job.failed`、RunReport、失敗診断ファイルの場所が入ります。

### rdetoolkit: retained runs

`rde_runner` か `rde_run` を使ったテストが失敗すると、pytest の失敗出力の後に `rdetoolkit: retained runs` という節が付きます。テストの中で実行した各実行の状態、data ルート、RunReport の場所が並びます(失敗診断ファイルと `job.failed` があれば、その場所も並びます)。

```text
-------------------------- rdetoolkit: retained runs ---------------------------
run 1: status 'success' (flow 'main.pipeline', run 451273d3c47a4745a9304905addf82b3)
  data root: /tmp/pytest-of-user/pytest-0/test_check_fails0/rde_runner/run-000/container/data
  run report: /tmp/pytest-of-user/pytest-0/test_check_fails0/rde_runner/run-000/container/data/logs/run_report_451273d3c47a4745a9304905addf82b3.json
```

表示された RunReport を `rdetoolkit report explain` に渡すと、失敗の原因を調べられます。調べ方は [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging) で説明しています。

## 出力を確かめるアサーション

`RdeTestResult` には、出力のファイルを確かめるメソッドがそろっています。名前はすべて data ルートからの相対パスで書きます(絶対パスや `..` は `ValueError`)。失敗したときのメッセージには、対象のファイル、違いの内容、data ルートと RunReport の場所が入ります。

```python
def test_outputs(rde_runner):
    run = rde_runner.run(flow=pipeline, project=PROJECT)

    run.assert_status("success")
    run.assert_artifact("structured/sample.csv")
    run.assert_artifact("job.failed", exists=False)
    run.assert_csv_columns("structured/sample.csv", {"time_s", "temperature_K"})
    run.assert_json_subset("meta/metadata.json", {"constant": {"data_points": {"value": 5}}})
    run.assert_metadata_valid()
```

| メソッド | 確かめること | 失敗したときの表示 |
|---|---|---|
| `assert_status(status)` | 実行の状態 | 状態、実行とタイルのエラー、出力の場所 |
| `assert_error_code(code)` | 実行全体かいずれかのタイルが記録したエラーコード | 記録されたコード |
| `assert_artifact(name, exists=True)` | ファイルがある(`exists=False` ならない) | パスと、同じ場所にあるファイル |
| `assert_tree(files, root=None, ignore=())` | data ルート(または `root`)の下のファイルの集合が完全に一致する | 足りないファイル、余分なファイル |
| `assert_json_subset(name, expected)` | JSON が `expected` を含む | JSON ポインタごとの違い |
| `assert_json_equal(name, expected)` | JSON が完全に一致する | 足りない・変わった・余分なポインタ |
| `assert_csv_columns(name, columns, exact=False)` | CSV の見出し行に列がある(`exact=True` なら過不足なく一致) | 足りない列(`exact` なら余分な列も) |
| `assert_csv_rows(name, rows)` | すべてのデータ行がセル単位で一致する(セルは文字列で比べる) | 行数、違いのある行番号と列 |
| `assert_metadata_valid(name="meta/metadata.json", definition="tasksupport/metadata-def.json")` | メタデータの構造が正しく、すべてのキーが定義にある(`definition=None` でキーの確認を省く) | 検証エラーか、定義にないキー |
| `assert_invoice_valid(name="invoice/invoice.json", schema="tasksupport/invoice.schema.json")` | invoice がスキーマに合う | 検証エラー |
| `assert_snapshot(artifact, golden, ...)` | レビュー済みのゴールデンファイルと一致する | 「ゴールデンスナップショット」を参照 |

JSON の値は厳密に比べます。`1`、`1.0`、`true` は別の値として扱い、`null` とキーがないことも区別します。`assert_tree` の `ignore=` には `"logs/*"` のような `fnmatch` のパターンを書きます。書いたもの以外は無視しません。

読み込み用のメソッド `read_bytes`、`read_text`、`read_json`、`read_csv`(行は `{列名: セル}` の辞書、セルは文字列)は、既定では 16 MiB を超えるファイルを拒否します。`max_bytes=None` で上限をなくせます。大きな CSV は `iter_csv` で 1 行ずつ読めます。見出し行に同じ列名が 2 回出る CSV は、行を辞書にすると片方の値しか残らないので、`read_csv`、`iter_csv`、`assert_csv_rows` が拒否します。そうした CSV は列の位置でセルを比べる `assert_snapshot` で比べてください。

同じ関数は `rdetoolkit.testing.assertions.<名前>(run, ...)` の形でも呼べます。

## rde_case でテストケースを宣言する

マーカー `rde_case` を使うと、どの flow を、どのプロジェクトで実行し、どんな結果を期待するかを、テスト関数のデコレータとして書けます。装置やデータの種類ごとに、入力を置いたディレクトリを用意してケースを並べるときに便利です。

```python title="container/tests/test_cases.py"
from rdetoolkit.testing import rde_case

from main import pipeline


@rde_case(
    flow=pipeline,
    project="tests/cases/valid",
    expect_status="success",
    expect_files=("structured/sample.csv", "main_image/temperature.png"),
)
def test_valid_measurement(rde_run):
    rde_run.assert_csv_columns("structured/sample.csv", {"time_s", "temperature_K"})


@rde_case(
    flow=pipeline,
    project="tests/cases/missing_column",
    expect_status="failed",
    expect_error_code=3001,
    expect_phase="node_execution",
)
def test_missing_column(rde_run):
    assert rde_run.job_failed_path is not None
```

`rde_case(...)` は普通の pytest のマーク(`pytest.mark.rde_case`)を返します。テストモジュールの import 時や収集時には何も実行しません。`pytest --collect-only` やエディタのテスト探索で、flow が実行されたりデータが複製されたりすることはありません。

フィクスチャ `rde_run` は、テストの準備のときにいちばん近い `rde_case` マーカーを読み、`rde_runner` でケースを実行して `RdeTestResult` を返します。テスト本体を実行する前に、宣言した期待を確かめます。期待を満たさなければ、理由を添えてテストが失敗します。

| 引数 | 意味 |
|---|---|
| `flow` | flow 関数か、処理スケルトンを継承したクラス(必須) |
| `project` | プロジェクトのディレクトリか data ルート(必須)。相対パスは pytest の rootdir から解決する |
| `expect_status` | `"success"`(既定)、`"partial"`、`"failed"` |
| `expect_files` | 存在するはずの出力。data ルートからの相対パス |
| `expect_error_code` | 実行全体かいずれかのタイルが記録するはずのエラーコード。成功以外のケースだけで指定できる |
| `expect_phase` | 失敗診断ファイルが記録するはずの段階(`node_execution` など)。成功以外のケースだけで指定できる |
| `config` | `RdeConfig` か、設定を上書きする辞書 |
| `checks` | 実行後に走らせる再利用できるチェック。「再利用できるチェック」を参照 |

宣言の誤りは、データを複製する前に、テストの準備のエラーとして該当する引数の名前付きで報告されます。たとえば、位置引数で渡した、知らない引数を渡した、`project` が存在しないかディレクトリでない、知らない状態を書いた、`expect_files` に文字列を 1 つだけ渡した、期待するパスが絶対パスか `..` を含む、成功のケースにエラーコードや段階を書いた、といった場合です。`rde_case` を付けたのに `rde_run` を受け取らないテストもエラーになります。そのままではケースが一度も実行されないためです。

### 1 つのテスト関数で複数のケースを持つ

`pytest.param(..., marks=...)` を使うと、パラメータごとに別のケースを持たせられます。`id` がテストの ID になります。

```python
import pytest
from rdetoolkit.testing import rde_case

from main import pipeline


@pytest.mark.parametrize(
    "label",
    [
        pytest.param("valid", marks=rde_case(flow=pipeline, project="tests/cases/valid"), id="valid-measurement"),
        pytest.param(
            "missing_column",
            marks=rde_case(flow=pipeline, project="tests/cases/missing_column", expect_status="failed", expect_error_code=3001),
            id="missing-column",
        ),
    ],
)
def test_measurements(rde_run, label):
    ...
```

普通の `pytest.mark.parametrize` の引数もデコレータで付けたケースと組み合わせられます。各項目がそれぞれの複製でケースを実行します。

## ゴールデンスナップショットと比べる

`assert_snapshot` は、出力のファイルかディレクトリを、レビューしてコミットしたゴールデンファイル(正解として保存したファイル)と比べます。期待する値をテストの実行中にコードから作り出すことはありません。

```python
GOLDEN = Path(__file__).parent / "golden"


def test_structured_output(rde_runner):
    run = rde_runner.run(flow=pipeline, project=PROJECT)
    run.assert_snapshot(
        "structured",
        GOLDEN / "structured",
        ignore_fields=("/run_id",),     # JSON ポインタ。'*' は任意のキーと添字
        ignore_columns=("timestamp",),  # CSV の列名
        ignore_files=("*.log",),        # ディレクトリの比較から外すファイル
    )
```

比べ方はファイルの種類で決まります。

- `.json` は JSON ポインタごとに比べます。
- `.csv` は列の位置でセルごとに比べます。見出しの重複や、見出しより長い・短い行も比べます。
- そのほかのテキスト(`.txt`、`.md`、`.yaml` など)は行の差分で比べます。
- それ以外(画像やバイナリ形式)はサイズと sha256 で比べます。

無視するのは指定したものだけです。無視したフィールドや列もキーと見出しは残り(消えれば違いとして報告します)、値だけが両側で `<rde-snapshot:ignored>` に置き換わります。足りない・余分なファイル、セルや値の変化、`null` とキーがないことの違い、`1` と `1.0` の違い、改行コードの変化はすべて報告します。相対パスの `golden` はカレントディレクトリから解決するので、`Path(__file__).parent / ...` の形で書いてください。

### 変更を承認する

ゴールデンファイルと一致しない、またはゴールデンファイルがまだないスナップショットは失敗し、変わるファイルを列挙します。

```text
E       AssertionError: golden snapshot /path/to/container/tests/golden/meta for artifact 'meta' does not exist
E         unexpected (produced, not in golden): metadata.json
E       review the artifact, then approve with 'pytest --rde-update-snapshots' locally (refused when CI is set)
```

変更をレビューしたうえで、手元で `--rde-update-snapshots` を付けて実行すると承認できます。

```bash
rdetoolkit test --rde-update-snapshots
```

ゴールデンファイルが書き換わり(生成されなくなったファイルは削除されます)、`rdetoolkit: snapshot updates` の節に変わったファイルがすべて表示されます。環境変数 `CI` が真の値のときは、このオプションは拒否されます。CI が変更を承認してしまうことはありません。承認の手段はこのオプションだけで、`assert_snapshot` にはゴールデンファイルを書き換える引数がありません。

### 公開してよいものだけを保存する

ゴールデンファイルはふつうリポジトリにコミットされて公開されます。そのため次の制限があります。

- `inputdata/`、`raw/`、`nonshared_raw/` のスナップショットは、`allow_raw=True` を渡さない限り拒否します。
- 無視したフィールドはプレースホルダとして書かれるので、実行 ID や時刻はゴールデンファイルに残りません。
- シンボリックリンクは出力側とゴールデン側のどちらでも拒否します。
- `max_bytes`(既定 16 MiB)を超えるファイルも拒否します。

共有してよいものだけをスナップショットにしてください。

## 再利用できるチェック

チェックは、`RdeTestResult` を受け取り、条件を満たさなければ例外(ふつうは `assert`)で失敗を示す関数です。「出力の温度は正の値」のような、多くのテストで使う条件を 1 か所に書けます。`rde_check(id=...)` は、失敗メッセージに出す規則の ID を付けるだけで、同じ関数を返します。デコレータなしの関数や lambda もそのまま使えます。

```python
from rdetoolkit.testing import rde_case, rde_check

from main import pipeline


@rde_check(id="temperature.positive")
def positive_temperature(run):
    rows = run.read_csv("structured/sample.csv")
    assert all(float(row["temperature_K"]) > 0 for row in rows)


@rde_case(flow=pipeline, project="tests/cases/valid", checks=(positive_temperature,))
def test_valid(rde_run):
    pass


def test_valid_without_case(rde_runner):
    run = rde_runner.run(flow=pipeline, project=PROJECT)
    run.assert_checks(positive_temperature)
```

チェックが失敗すると、メッセージは `output contract failed: rde_check '<id>'` で始まります。続いて、データセット、チェックの中で読んだ出力とそのタイル(`divided/0001/...` ならタイル 1)、失敗したアサーションとその行が並びます。

```text
AssertionError: output contract failed: rde_check 'temperature.below-300' (test_cases.below_300)
  dataset: container
  artifacts read:
    structured/sample.csv (tile 0, datatile 'sample')
  AssertionError: assert False
```

チェックの扱いには次の決まりがあります。

- チェックは、本物の Runner で実行した後、テストが指定した場所でだけ実行されます。どこにも登録されず、本番の実行から呼ばれることはありません。
- `rde_case` では、`expect_status` を満たしたときにチェックを実行し、失敗したチェックをすべて報告します。状態が期待と違うときはそれを報告し、チェックを実行しなかったことを示します。
- チェックが失敗しても、pytest のテストが失敗するだけです。実行の `RunReport.status` や `job.failed` は変わりません。
- 値を返すチェック(例: `return all(...)`)は失敗として扱います。`assert` の書き忘れが気づかないうちに通ることはありません。

不正なデータをチェックが見つけることを確かめるには、失敗を明示的に期待します。

```python
import pytest


def test_negative_temperature_is_caught(rde_runner):
    run = rde_runner.run(flow=pipeline, project="tests/cases/negative_temperature")
    with pytest.raises(AssertionError, match="temperature.positive"):
        run.assert_checks(positive_temperature)
```

## rdetoolkit test でテストを実行する

`rdetoolkit test [PATH] [PYTEST_ARGS]...` は、同じ Python とカレントディレクトリで `python -m pytest` を実行し、引数をすべてそのまま渡して、pytest の終了コードで終わります。初めての人のための入口で、`pytest` を直接実行するのと同じ結果になります。プラグインやオプションを自分で管理する CI では、`pytest` を直接実行することを勧めます。

```bash
rdetoolkit test
rdetoolkit test tests/ -k summarize -x
rdetoolkit test -- --help           # '--' より後ろは必ず pytest に渡る
```

pytest が入っていない場合は、インストールの方法を表示して終了コード 2 で終わります。そのほかの終了コードは pytest と同じです(0 すべて成功、1 失敗あり、5 テストが 1 つも集まらなかった、など)。

## 記録した失敗から回帰テストを作る

`rdetoolkit repro export` で持ち出した失敗の記録は、`rdetoolkit repro to-pytest` で回帰テスト(同じ不具合が再発しないことを確かめるテスト)にできます。生成されるのは `rde_case` を使ったテストです。

```bash
rdetoolkit repro export data/logs/run_report_<run_id>.json -o ../failure.zip
rdetoolkit repro to-pytest ../failure.zip --ref main:pipeline \
    -o tests/test_regression_failure.py --stage-inputs tests/cases/failure
```

`--ref` には、テストで実行する flow を `rdetoolkit run` と同じ形で指定します(必須)。アーカイブから flow を推測することはありません。プロジェクトは次のどちらかで指定します。

- `--stage-inputs DIR`: アーカイブを新しい(または空の)`DIR` に展開し、そこをプロジェクトにします。研究データの元のファイルがテストの横にコピーされるので、テストと一緒に保存してよいデータの場合にだけ使ってください。
- `--project DIR`: `repro import` で展開したものなど、既存のプロジェクトを使います。入力と設定がアーカイブと一致している必要があります。

:::warning[入力を直す前に export する]
`repro export` がアーカイブに入れるのは、export した時点の `data/inputdata/`、`data/invoice/`、`data/tasksupport/` です。失敗した実行の時点の入力ではありません。入力を直した後に export すると、直した後の入力が入ります。
:::

生成されるファイルは次のようになります(抜粋)。

```python title="tests/test_regression_failure.py(抜粋)"
from pathlib import Path

from rdetoolkit.testing import RdeTestResult, rde_case

from main import pipeline as flow_under_test

PROJECT = Path(__file__).parent / "cases/failure"


@rde_case(
    flow=flow_under_test,
    project=PROJECT,
    # The behaviour expected after the fix, not the archived outcome: the
    # archived run ended 'failed' (error code 3001).
    expect_status="success",
    # Artifacts the fixed flow must write, relative to the data root, such as
    # "structured/result.csv". rde_case checks them before the test body runs.
    expect_files=[],
)
def test_regression_f5d4038620cb4731934fa40598f61e83(rde_run: RdeTestResult) -> None:
    """The archived run f5d4038620cb4731934fa40598f61e83 must end 'success'."""
    assert rde_run.status == "success"
```

テスト関数の名前には実行 ID が入ります。生成されたテストは次の順に仕上げてください。

1. 何も直さずに実行します。`expect_status` は直した後の振る舞いである `success` なので、不具合が残っている間はテストが失敗します。記録した失敗が、そのまま正解として扱われることはありません。失敗するのが正しい振る舞いだと確かめた場合にだけ、`--expect-status failed` を指定して生成し直します。
2. flow を直し、テストが通るまで実行し直します。
3. 直した flow が出力すべきものを書き足します。出力を `expect_files` に挙げ、アサーションの雛形を、手で確かめた値やレビュー済みのゴールデンファイルなど、実装とは別に求めた期待に置き換えます。テストする実装の今の出力をそのままテストに写さないでください。そうしたテストは、コードがコードのとおりに動くことしか示しません。
4. テストをコミットします。`--stage-inputs` を使った場合、そのディレクトリには研究データの元のファイルが入っています。テストと一緒に保存してよいデータの場合にだけコミットしてください。

コマンドの引数の詳細は [CLI リファレンス](/rdetoolkit/reference/cli) にあります。

## pytest がない環境で使う

`rdetoolkit.testing` を import しても、pytest は import されません。`RdeTestRunner` と `RdeTestResult` のメソッドは pytest のない普通のスクリプトでも使えます。pytest が必要なのは `rde_case(...)` だけで、pytest がない環境で呼ぶと、理由を示す `ImportError` を送出します。

## 以前からある補助関数

`rde_runner` より前からある次の補助関数も、そのまま使えます。

| 関数 | 用途 |
|---|---|
| `run_flow(flow, fixture_dir)` / `run_flow(flow, data_root=...)` | Runner を通して flow を実行し、`RunReport` を返す。`fixture_dir` の形は仮の invoice.json と中身が空の invoice.schema.json を置いた一時ディレクトリで実行し、metadata-def.json は置かない |
| `make_input_paths(tmp_path, files=[...])` | `inputdata/`、`invoice/`、`tasksupport/` を作り、`files` の空ファイルを `rawfiles` に入れた `InputPaths` を返す。`inputdata/` の外を指す名前はエラーコード 1003 |
| `make_output_context(tmp_path)` | すべての出力ディレクトリを作った `OutputContext` を返す |
| `make_invoice({...})` | invoice を作る。キーが `basic` などの節の名前でなければ `custom` に入る |
| `assert_output_tree(out, golden_dir)` | `OutputContext` の下のディレクトリの集合を `golden_dir` と比べる。比べるのはディレクトリの有無だけ |

新しく書くテストでは、出力を確かめるメソッドがそろっている `rde_runner` を使ってください。使い方の例は [flow とノードをテストする](/rdetoolkit/tutorials/testing) にあります。

## 次のステップ

- [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging): テストで失敗した実行の記録を `report explain` で読みます。
- [実行結果を確認・再現する](/rdetoolkit/usage/run-reports): `repro export` / `import` / `inspect` の使い方を説明します。
- [API リファレンス](/rdetoolkit/api): `rdetoolkit.testing` の関数とクラスの引数を確認できます。
