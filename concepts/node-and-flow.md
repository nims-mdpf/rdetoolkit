---
title: "@node と @flow"
slug: concepts/node-and-flow
---

`@node` は関数を「記録されるノード」にし、`@flow` は関数を「Runner から呼ばれる処理の入口」にします。どちらのデコレータも関数の中身や呼び出し方を変えません。このページでは、構造化処理を関数に分けて書く方に向けて、それぞれが何をして何をしないかを説明します。

## `@node` がすること

`@node` の仕事は次の 3 つだけです。

1. 登録: デコレータが評価されたとき(つまりモジュールの import 時)に、関数のメタデータ(`NodeSpec`)をノードレジストリに登録します。登録したノードは `rdetoolkit nodes list` と `rdetoolkit nodes show` で確認できます。
2. 記録: Runner の実行中に呼ばれたときだけ、呼び出しをコールログに 1 件追加します。
3. 型チェック: 設定 `execution.type_check` を `warn` か `strict` にしたときだけ、引数と戻り値を型注釈と照合します(既定は `off`)。詳しくは [予約型と依存性注入](/rdetoolkit/concepts/reserved-types) の「実行時の型チェック」を参照してください。

Runner の外で呼んだ場合、`@node` は元の関数をそのまま呼ぶだけです。記録も型チェックもしません。

```python
from rdetoolkit import node


@node
def scale(values: list[float], factor: float = 2.0) -> list[float]:
    return [value * factor for value in values]


assert scale([1.0, 2.0]) == [2.0, 4.0]   # 普通の関数として呼べる
```

### ノードはただの関数

ノードは pytest から直接呼んでテストできます。Runner や入力ファイルを用意する必要はありません。

`@node` を付けない補助関数も flow の中で普通に使えます。ただしコールログには現れません。記録に残したい処理、再利用したい処理だけを `@node` にしてください。

組込ノード(`rdetoolkit.nodes`)も同じ `@node` で作られた普通の関数で、特別な扱いはありません。コールログには `rdetoolkit.nodes.io.read_csv_with_header` のように、ほかのノードと同じ形式の id で記録されます。

### ノード id

ノード id は `@node(id="...")` で指定した値か、指定がなければ `モジュール名.関数の qualname` です。

```python
import pandas as pd

from rdetoolkit import node


@node(id="xrd.normalize")
def normalize(df: pd.DataFrame) -> pd.DataFrame:
    ...
```

- 同じ id のノードを 2 回登録すると、import 時に [E2001](/rdetoolkit/reference/error-catalog#e2001)(`DuplicateNodeId`)になります。
- 関数の中で定義した関数は、qualname に `<locals>` が入り、id が安定しません。`rdetoolkit nodes lint` が [E2005](/rdetoolkit/reference/error-catalog#e2005)(`UnstableNodeId`)として報告します。
- 既定の id はモジュール名を含みます。`python main.py` で実行すると、モジュール名は `__main__` になり、id は `__main__.normalize` です。`rdetoolkit run main:pipeline` では `main.normalize` になります。入口によらず同じ id にしたいときは `id=` を指定してください。

`@node` は `tags`、`version`(既定 `"0.0.0"`)、`idempotent`(既定 `False`)も受け取ります。これらは `NodeSpec` に入るメタデータで、実行の仕方は変わりません。

登録された `NodeSpec` は `nodes show` で確認できます。最初の例の `scale` を `mynodes.py` に保存した場合は次のようになります。

```bash
rdetoolkit nodes show mynodes.scale --module mynodes
```

```text
id: mynodes.scale
name: scale
input_schema: {'values': {'type_name': 'list[float]', 'has_default': False, 'default_repr': None}, 'factor': {'type_name': 'float', 'has_default': True, 'default_repr': '2.0'}}
output_schema: ('list[float]',)
tags: ()
version: 0.0.0
idempotent: False
source_location: mynodes:scale
```

`--json` を付けると同じ内容を JSON で出力します。

### ノードの中からノードを呼ぶ

ノードの中で別のノードを呼ぶと、両方が記録されます。記録の通し番号 `seq` は呼び出しが終わった順に振られるので、内側のノードが先に番号を受け取ります。

```python
from rdetoolkit import node


@node
def outer(x: int) -> int:
    return inner(x) + 1      # inner が seq 1、outer が seq 2 になる


@node
def inner(x: int) -> int:
    return x * 2
```

## `@flow` がすること

`@flow` は関数をフローレジストリに登録します。登録した flow は `rdetoolkit flows list --module <モジュール>` で一覧でき、`rdetoolkit flows show <id> --module <モジュール>` で id と定義場所を確認できます。

flow を直接呼ぶと、普通の関数呼び出しになります。引数は Python の規則どおりに渡り、足りなければ素の `TypeError` になります。予約型の注入(DI)は起きません。

```python
from rdetoolkit import flow


@flow(id="docs.label_even")
def label_even(values: list[int], prefix: str = "sample") -> list[str]:
    return [f"{prefix}-{value}" for value in values if value % 2 == 0]


assert label_even([1, 2, 3, 4]) == ["sample-2", "sample-4"]
```

予約型の注入が起きるのは、Runner が flow を呼ぶときだけです。`run(flow=pipeline)` または `rdetoolkit run main:pipeline` で実行すると、Runner はタイルごとに flow のシグネチャを調べ、型注釈が予約型の引数に値を渡します。規則は [予約型と依存性注入](/rdetoolkit/concepts/reserved-types) で説明します。

flow の id は `@flow(id="...")` で指定した値か、指定がなければ `モジュール名.関数の qualname` です。この id が RunReport の `flow_id` になります。

別の flow がすでに使っている id で登録すると、デコレータが評価された時点で [E2007](/rdetoolkit/reference/error-catalog#e2007)(`DuplicateFlowId`)になります。メッセージには重複した id と、両方の定義場所が出ます。

```text
rdetoolkit.errors.RdeRegistryError: [DuplicateFlowId] Duplicate flow id registered: xrd.pipeline is already owned by dup:pipeline_a; rejected dup:pipeline_b
```

flow を定義したモジュールを `importlib.reload` で読み直したときや、ノートブックで flow を定義したセルを再実行したときも E2007 になります。この場合は Python のインタプリタ(ノートブックのカーネル)を再起動してください。パラメータ化した pytest のテスト関数の中で flow を定義するときは、ケースごとに別の `id=` を付けます。

### flow から flow を呼ぶ

flow の中で別の flow を呼ぶのは、普通の関数呼び出しです。内側の flow には予約型が注入されないので、必要な値は引数で渡してください。

```python
import pandas as pd

from rdetoolkit import flow
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def save_all(df: pd.DataFrame, out: OutputContext) -> None:
    save_csv(df, out, "structured.csv")


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    df = read_csv_with_header(paths.rawfiles[0])
    save_all(df, out)          # out を明示的に渡す
```

内側の flow で呼ばれたノードも、同じ実行のコールログに記録されます。そのときの記録の `parent_flow` は内側の flow の id です。

### 入力の前処理を宣言する

装置が 1 つのファイルに複数の測定をまとめて出力する場合など、タイルに分ける前に入力を加工したいことがあります。`@flow(prepare=fn)` で前処理の関数を宣言すると、Runner は設定を読み込んだ後、登録モードを判定する前に `fn(inputdata, config)` を 1 回だけ呼びます。前処理で `inputdata/` に書いたファイルが、モードの判定とタイルの切り方に使われます。

```python title="prep_flow.py"
from pathlib import Path

from rdetoolkit import flow
from rdetoolkit.types import InputPaths, RdeConfig


def split_inputs(inputdata: Path, config: RdeConfig) -> None:
    combined = inputdata / "combined.txt"
    if not combined.exists():          # 再実行しても同じ結果になるようにする
        return
    for i, part in enumerate(combined.read_text().split("---\n"), start=1):
        (inputdata / f"part{i}.csv").write_text(part)
    combined.unlink()


@flow(prepare=split_inputs)
def pipeline(paths: InputPaths) -> None:
    print([p.name for p in paths.rawfiles])
```

`inputdata/combined.txt` を置き、`system.extended_mode: multidatatile` の設定で `rdetoolkit run prep_flow:pipeline` を実行すると、前処理が `part1.csv` と `part2.csv` を作り、2 つのファイルがそれぞれ 1 タイルになります。

前処理の関数を書くときは、次の点に注意してください。

- `inputdata` は入力データのディレクトリの `Path`、`config` は設定の複製です。`config` を変えても実行の設定は変わりません。
- 前処理は `--validate-only` でも実行され、`inputdata/` を書き換えることがあります。`--validate-only --explain` と `rdetoolkit doctor` は前処理を呼びません。
- 再実行や `rdetoolkit repro` では、すでに前処理された入力が渡ります。何度呼んでも同じ結果になるように書いてください。
- 前処理が例外を送出すると、タイルを 1 つも処理せずに実行が失敗します。`error_code` と `error_message` の指定は前処理の失敗にも適用されます。指定がなければ、素の例外は 3001 になります。
- 前処理が呼ばれるのは Runner が実行する flow だけです。flow の中から呼んだ別の flow の `prepare` は呼ばれません。flow を直接呼んだときも呼ばれません。
- 実行中は `prepare.started`、`prepare.completed`(失敗時は `prepare.failed`)のイベントがイベントログに書かれます。

### 失敗時のエラーコードとメッセージ

`@flow(error_code=..., error_message=...)` で、flow の本体で起きた例外を、指定したエラーコードとメッセージにまとめられます。

```python
from rdetoolkit import flow
from rdetoolkit.types import InputPaths


@flow(error_code=7, error_message="Cannot read sample: {error}")
def pipeline(paths: InputPaths) -> None:
    raise ValueError("header row is missing")
```

Runner でこの flow を実行すると、`data/job.failed` は次のようになります。

```text title="data/job.failed"
ErrorCode=7
ErrorMessage=Cannot read sample: header row is missing
```

- メッセージには例外の文字列を表す `{error}` と、例外クラス名を表す `{error_type}` を埋め込めます。それ以外の波括弧は文字どおり残ります。
- `error_code` だけを指定すると、元の例外のメッセージが使われます。`error_message` だけを指定すると、コードは 3001 になります。
- 本体が `StructuredError` または `ProcessingError` を送出した場合は、指定に関係なく、その例外自身のコードとメッセージが使われます。`ProcessingError` は常に 3007 です。
- この変換は Runner 経由の実行だけで起きます。flow を直接呼んだときは、元の例外がそのまま送出されます。

エラーコードの選び方は[エラーコードの考え方](/rdetoolkit/concepts/error-codes)で説明します。

## `as_node` は移行用

`rdetoolkit.as_node` は、v1 のクラスベースの処理のメソッドを、移行期間中だけノードとして使うための関数です。

```python
from rdetoolkit import as_node


class LegacyReader:
    def read(self, name: str) -> str:
        return name.upper()


read_legacy = as_node(LegacyReader(), method="read", id="docs.migration.legacy_reader")
assert read_legacy("sample.txt") == "SAMPLE.TXT"
```

`as_node` は `@node` と同じ登録と記録の仕組みを使うだけで、特別な機能はありません。`id` を省くと `モジュール名.クラス名.メソッド名` になります。新しく書く処理は関数と `@node` で書いてください。移行の手順は [移行ガイド](/rdetoolkit/migration) を参照してください。

## 次に読むページ

- [予約型と依存性注入](/rdetoolkit/concepts/reserved-types)
- [組込ノード](/rdetoolkit/usage/builtin-nodes)
- [テストの書き方](/rdetoolkit/tutorials/testing)
