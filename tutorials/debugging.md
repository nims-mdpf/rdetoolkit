---
title: 失敗した実行の原因を調べる
slug: tutorials/debugging
---

このチュートリアルでは、構造化処理をわざと失敗させ、rdetoolkit が残す記録から原因の行までたどります。実行が失敗したときに、どのファイルとどのコマンドから見ればよいかを知りたい人のためのページです。

[v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow) と [flow とノードをテストする](/rdetoolkit/tutorials/testing) を終えた `my-first-flow/container/` から始めます。このページに載せた出力は rdetoolkit 2.0.1 のものです。

## 失敗したときに見る順番

実行が失敗すると、rdetoolkit は `data/` の下に次の記録を残します。

| 記録 | 中身 | 読む人 |
|---|---|---|
| `data/job.failed` | エラーコードとメッセージの 2 行。RDE に失敗を伝えるファイル | RDE と、データを登録する人 |
| `data/logs/run_report_<run_id>.json` | 実行全体の結果。失敗したタイルとノード、エラーの内容 | 構造化処理の作者 |
| `data/logs/diagnostics_<run_id>.json` | 失敗診断ファイル。失敗した段階、例外の連鎖、ソースの位置。失敗した実行だけが書く | 構造化処理の作者、ツール |

この記録を次の順に読むと原因にたどり着きやすくなります。

1. `job.failed` でエラーコードとメッセージを見る
2. `rdetoolkit report diagnose` で、どのタイルのどのノードで失敗したかを見る
3. `rdetoolkit report explain` で、例外の種類とソースの行を見る

## 1. わざと失敗させる

CSV の列名 `temperature_K` を `temp` に変えて実行します。`rdetoolkit run` が標準出力に出す RunReport は `data/logs/` にも保存されるので、ここでは表示を捨て、標準エラーのメッセージと終了コードだけを見ます。

{/* test: break-input */}
```bash
printf 'time_s,temp\n0,300.0\n10,305.2\n' > data/inputdata/sample.csv
rdetoolkit run main:pipeline > /dev/null
echo $?
```

```text
1 iteration(s) failed
1
```

終了コードは 1(失敗)です。

## 2. job.failed を読む

失敗した実行は `data/job.failed` を書きます。

{/* test: read-job-failed */}
```bash
cat data/job.failed
```

```text
ErrorCode=3001
ErrorMessage=Node execution failed for call main.summarize#3: 'temperature_K' Remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.
```

1 行目がエラーコード、2 行目がメッセージです。`3001` はノードや flow の中で Python の例外が起きたことを表します。メッセージには、失敗した呼び出し `main.summarize#3`(3 番目に呼ばれたノード `main.summarize`)と、元の例外の内容 `'temperature_K'` が入ります。`Remediation:` の後は対処の手順です。[エラーカタログ](/rdetoolkit/reference/error-catalog)に載っているエラーには、どれも対処の手順が付いています。コードの意味は [エラーコードの考え方](/rdetoolkit/concepts/error-codes) で説明しています。

## 3. report diagnose で失敗した場所を知る

`rdetoolkit report diagnose` に RunReport を渡すと、失敗したタイル、呼び出し、エラーコードを 1 行ずつ表示します。ファイル名の実行 ID は実行ごとに変わるので、`data/logs/` にあるいちばん新しい `run_report_<run_id>.json` を指定してください。

{/* test: report-diagnose */}
```bash
rdetoolkit report diagnose data/logs/run_report_e520259a8de54d0d9f8568ae53d9d1f1.json
```

```text
run_id: e520259a8de54d0d9f8568ae53d9d1f1
status: failed
iteration 0: main.summarize#3: NodeExecutionFailed (3001)
  Remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.
```

`iteration 0` はタイル 0、`main.summarize#3` は失敗した呼び出しです。`report diagnose` は例外の文やトレースバックを表示しません。そのため出力を他の人や AI エージェントにそのまま渡せます。`--json` を付けると機械が読みやすい JSON で出力します。

`report diagnose` は、実行が失敗していても終了コード 0 で終わります。CI で失敗を検出したいときは `--fail-on-error` を付けると、失敗があったときに終了コード 1 になります。

## 4. report explain で原因の行を知る

`rdetoolkit report explain` は失敗した段階、例外の種類、ソースの位置、理由を表示します。

{/* test: report-explain */}
```bash
rdetoolkit report explain data/logs/run_report_e520259a8de54d0d9f8568ae53d9d1f1.json
```

```text
run_id: e520259a8de54d0d9f8568ae53d9d1f1
status: failed (1 of 1 iterations failed)
mode: invoice
flow: main.pipeline

failure 1 of 1 (from the failure diagnostics):
  phase: node_execution
  iteration: 0 (input: sample)
  node: main.summarize
  call_id: main.summarize#3
  error: 3001 NodeExecutionFailed
  exception: KeyError
  location: pandas/_libs/hashtable_class_helper.pxi:7096 in pandas._libs.hashtable.PyObjectHashTable.get_item
  reason: KeyError: 'temperature_K'
  remediation: Inspect the chained original exception (__cause__) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest.

files:
  run report: data/logs/run_report_e520259a8de54d0d9f8568ae53d9d1f1.json
  failure diagnostics: data/logs/diagnostics_e520259a8de54d0d9f8568ae53d9d1f1.json (verified)
  iteration 0 detail: data/logs/iterations/iteration_0.json (verified)
  events: data/logs/events_e520259a8de54d0d9f8568ae53d9d1f1.jsonl
```

読むところは次の行です。

- `phase: node_execution`: ノードの実行中に失敗しました。設定の読み込みや invoice の検証で失敗したときは、ここが `config_load` や `pre_validate` になります。
- `iteration: 0 (input: sample)`: 入力 `sample` のタイルで失敗しました。
- `exception: KeyError` と `reason: KeyError: 'temperature_K'`: 存在しない列 `temperature_K` を読もうとしました。

`location` は例外が最後に通ったソースの位置です。この例では pandas の内部になっています(行番号は pandas のバージョンで変わります)。自分のコードのどの行かを知るには、`--full-traceback` を付けて、記録されたすべての位置を表示します。ここでは自分のファイル `main.py` の行だけを取り出します。

{/* test: explain-own-frames */}
```bash
rdetoolkit report explain data/logs/run_report_e520259a8de54d0d9f8568ae53d9d1f1.json --full-traceback | grep main.py
```

```text
      main.py:20 in pipeline
      main.py:11 in summarize
```

位置は外側の呼び出しから順に並びます。`pipeline` の 20 行目で呼んだ `summarize` の 11 行目、`df["temperature_K"]` で失敗したことが分かります。

## 5. 失敗診断ファイルの中身

`report explain` が読んでいるのは、失敗した実行だけが書く失敗診断ファイル `data/logs/diagnostics_<run_id>.json` です。`data/logs/` を見ると、成功した前回の実行と、今回の失敗した実行の記録が並んでいます。

{/* test: list-logs */}
```bash
ls data/logs
```

```text
diagnostics_e520259a8de54d0d9f8568ae53d9d1f1.json
events_0619df457ccc4e71b45b3136be2e4ec8.jsonl
events_e520259a8de54d0d9f8568ae53d9d1f1.jsonl
iterations
run_report_0619df457ccc4e71b45b3136be2e4ec8.json
run_report_e520259a8de54d0d9f8568ae53d9d1f1.json
```

失敗診断ファイルの主な項目は次のとおりです(抜粋)。

```json title="data/logs/diagnostics_e520259a8de54d0d9f8568ae53d9d1f1.json(抜粋)"
{
  "schema_version": "1",
  "format": "rdetoolkit.failure-diagnostics",
  "run_id": "e520259a8de54d0d9f8568ae53d9d1f1",
  "run_status": "failed",
  "diagnostics": [
    {
      "phase": "node_execution",
      "code": 3001,
      "name": "NodeExecutionFailed",
      "category": "execution",
      "iteration_index": 0,
      "node_id": "main.summarize",
      "call_id": "main.summarize#3",
      "exception": {
        "relation": "primary",
        "type": "KeyError",
        "message": "'temperature_K'",
        "frames": [
          {"file": "main.py", "line": 20, "function": "pipeline"},
          {"file": "main.py", "line": 11, "function": "summarize"}
        ]
      }
    }
  ]
}
```

`frames` には、ソースのファイル名、行番号、関数名だけが入ります。変数の値は記録しません。実際のファイルの `frames` には rdetoolkit と pandas の内部の位置も並びますが、ここでは省いています。各項目の意味は [失敗診断ファイルのスキーマ](/rdetoolkit/reference/diagnostics) にあります。

## 6. エラーコードとメッセージを決める

`job.failed` は RDE に失敗を伝えるファイルなので、データを登録する人にも分かるコードと文にしたいことがあります。`@flow` の `error_code` と `error_message` を指定すると、flow の中で起きた例外を、指定したコードとメッセージに置き換えられます。v1 の `@catch_exception_with_message(error_code=..., error_message=...)` に当たる指定です。`main.py` のデコレータを次のように変えます。

{/* test: main-error-code */}
```python title="container/main.py(変更箇所)"
@flow(error_code=50, error_message="入力 CSV を処理できません ({error_type}: {error})")
def pipeline(paths: InputPaths, out: OutputContext) -> None:
```

`{error_type}` は例外のクラス名、`{error}` は例外のメッセージに置き換わります。壊れた CSV のまま、もう一度実行します。

{/* test: rerun-broken */}
```bash
rdetoolkit run main:pipeline > /dev/null
cat data/job.failed
```

```text
1 iteration(s) failed
ErrorCode=50
ErrorMessage=入力 CSV を処理できません (KeyError: 'temperature_K')
```

この置き換えは Runner から実行したときだけ行われます。テストで `pipeline(...)` を直接呼んだ場合は、元の `KeyError` がそのまま送出されます。置き換えた後も、`report explain` の `reason` には元の例外 `KeyError: 'temperature_K'` が表示されます。

:::tip[入力の誤りを利用者に伝えるなら ProcessingError]
入力の誤りを自分で見つけたときは、`ProcessingError(message, remediation=...)` を送出する方法もあります。エラーコードは 3007 に決まっていて、書いたメッセージと対処の手順がそのまま `job.failed` に入ります。`@flow(error_code=...)` の置き換えの対象にもなりません。使い分けは [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling) で説明しています。
:::

## 7. 直して再実行する

原因は入力の列名でした。CSV を元の内容に戻して実行すると、終了コードは 0 に戻ります。

{/* test: restore-input */}
```bash
cat > data/inputdata/sample.csv <<'EOF'
time_s,temperature_K
0,300.0
10,305.2
20,311.8
30,318.1
40,322.5
EOF
rdetoolkit run main:pipeline > /dev/null
echo $?
cat data/job.failed
```

```text
0
ErrorCode=50
ErrorMessage=入力 CSV を処理できません (KeyError: 'temperature_K')
```

実行は成功しましたが、`data/job.failed` は前回の失敗の内容のまま残っています。

:::warning[成功した再実行は job.failed を消しません]
`job.failed` は実行が失敗したときに書かれるだけで、成功した実行では削除されません。手元で直しては再実行を繰り返すときは、`job.failed` があるかどうかで結果を判断しないでください。最新の `run_report_<run_id>.json` の `status` を見るか、実行の前に `data/job.failed` を削除します。失敗したタイルが書いた途中の出力も、同じく残ります。
:::

{/* test: remove-job-failed */}
```bash
rm data/job.failed
```

## 次のステップ

- [診断コマンド](/rdetoolkit/usage/diagnostics): `doctor`、`report diagnose`、`report explain` の出力の読み方と JSON 形式を説明します。
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling): `ProcessingError`、`StructuredError`、`@flow(error_code=...)` の使い分けを説明します。
- [エラーカタログ](/rdetoolkit/reference/error-catalog): rdetoolkit が出すエラーコードの一覧です。
- [実行結果を確認・再現する](/rdetoolkit/usage/run-reports): 失敗した実行を `repro export` で持ち出し、別の環境で再現する方法を説明します。
