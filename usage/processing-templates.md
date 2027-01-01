---
title: 処理スケルトンを使う・作る
slug: usage/processing-templates
---

このページでは、処理スケルトンを使って構造化処理を書く方法と、処理スケルトンそのものを作って配布する方法を説明します。装置や手法ごとに同じ形の処理を何度も書く場合や、決まった流れを他の人に配りたい場合に読んでください。

## 処理スケルトンとは

処理スケルトンは、構造化処理の流れ(骨格)をあらかじめ書いておき、利用者は決められた穴だけを実装する仕組みです。穴のことをスロット(slot)と呼びます。たとえば「入力を読む部分だけは装置ごとに違うが、保存とグラフの出力は同じ」という処理なら、読み込みをスロットにした処理スケルトンを 1 つ作れば、利用者は読み込みの関数だけを書けば済みます。

Python では、処理スケルトンは `rdetoolkit.templates.ProcessingTemplate` を継承したクラスとして書きます。骨格は `__flow__` メソッドで、Runner はこれを通常の `@flow` と同じように実行します。スロットとフック(既定の実装を持ち、必要なときだけ上書きするメソッド)は `@node` として登録されるので、呼び出しは実行記録に残ります。コマンドでは `rdetoolkit skeletons` と `rdetoolkit new processing` を使います。設計上の位置づけは [処理スケルトンと段階的な書き方](/rdetoolkit/concepts/templates) で説明しています。

:::note[rdetoolkit 本体には処理スケルトンが含まれていません]
rdetoolkit 本体は仕組みだけを提供し、装置や手法ごとの処理スケルトンは同梱していません。処理スケルトンはプロジェクト内のモジュールか、`rdetoolkit.plugins` エントリポイントを持つパッケージから読み込みます。使える処理スケルトンがなければ、通常の `@flow` で処理を書いてください。
:::

## 処理スケルトンを使う

ここでは後の「処理スケルトンを作る」で書く `instrument_template.py` がカレントディレクトリにあるものとして説明します。

### 1. 処理スケルトンを探す

`rdetoolkit skeletons list` で、読み込める処理スケルトンの ID を 1 行に 1 つずつ表示します。

```bash
rdetoolkit skeletons list
```

```text
instrument_template.InstrumentTemplate
```

`--module` を省略した場合は、カレントディレクトリ直下の `.py` ファイルと `modules/` パッケージの中から処理スケルトンを探し、インストール済みのプラグインも読み込みます。別の場所にあるモジュールは `--module` で指定します(複数回指定できます)。処理スケルトンが 1 つも見つからないときは何も表示しません。

`rdetoolkit skeletons show` に ID かクラス名を渡すと、スロットとフックの引数と戻り値の型を表示します。

```bash
rdetoolkit skeletons show InstrumentTemplate
```

```text
id: instrument_template.InstrumentTemplate
name: InstrumentTemplate
slots: ({'name': 'read', 'parameters': ({'name': 'paths', 'type_name': 'rdetoolkit.types.InputPaths', 'kind': 'positional_or_keyword', 'default': None, 'default_literal': False},), 'return_type': 'pandas.core.frame.DataFrame', 'docstring': '入力ファイルを DataFrame にする。'},)
hooks: ({'name': 'transform', 'parameters': ({'name': 'df', 'type_name': 'pandas.core.frame.DataFrame', 'kind': 'positional_or_keyword', 'default': None, 'default_literal': False},), 'return_type': 'pandas.core.frame.DataFrame', 'docstring': ''},)
domain_types: ('pandas.core.frame.DataFrame',)
```

`slots` が実装しなければならないスロット、`hooks` が必要なときだけ上書きするフックです。どちらのコマンドも `--json` を付けると JSON で出力します。

### 2. 雛形を生成する

`rdetoolkit new processing` に、処理スケルトンのクラス名か ID を渡します。

```bash
rdetoolkit new processing InstrumentTemplate
```

```text
Generated /path/to/project/processing.py
Generated /path/to/project/tests/test_processing.py
Generated /path/to/project/main.py
```

カレントディレクトリに次の 3 つのファイルが作られます。

| ファイル | 中身 |
|---|---|
| `processing.py` | 処理スケルトンを継承したクラス。スロットごとに `TODO` コメントと `raise NotImplementedError` が入る。クラス名は、処理スケルトンの名前の末尾の `Template` を `Processing` に置き換えたもの |
| `main.py` | `workflows.run(flow=<クラス>)` を呼び、`report.exit_code` でプロセスを終了する入口 |
| `tests/test_processing.py` | pytest のサンプルテスト。フィクスチャ `rde_paths`、`rde_out`、`rde_config`、`rde_invoice` を受け取る |

生成された `processing.py` は次のとおりです。

```python title="processing.py(生成直後)"
"""Generated ProcessingTemplate implementation."""

from __future__ import annotations

from instrument_template import InstrumentTemplate
from pandas.core.frame import DataFrame
from rdetoolkit.types import InputPaths


class InstrumentProcessing(InstrumentTemplate):
    """TODO: implement each required domain slot."""

    def read(self, paths: InputPaths) -> DataFrame:
        # TODO: implement the read template slot.
        raise NotImplementedError
```

オプションは次の 3 つです。

| オプション | 意味 |
|---|---|
| `--module NAME` | 処理スケルトンを宣言したモジュールを、探す前に import する。複数回指定できる |
| `-o DIR` / `--output DIR` | ファイルを書き出すディレクトリ。既定はカレントディレクトリ |
| `--force` | 既存のファイルを上書きする |

3 つのファイルのどれかがすでにあると、上書きせずに終了コード 3 で止まります。知らない処理スケルトンの名前を渡したときや、モジュールを import できないときも終了コード 3 です。

```text
Refusing to overwrite existing file(s): /path/to/project/processing.py, /path/to/project/tests/test_processing.py, /path/to/project/main.py.
Remediation: rerun with --force to overwrite them, or pass -o with another directory.
```

:::note[rdetoolkit init とは別のコマンドです]
`new processing` が作るのは上の 3 つのファイルだけで、`container/` や `data/` のディレクトリは作りません。プロジェクト全体の雛形は `rdetoolkit init` で作ります。たとえば `rdetoolkit init` で作ったプロジェクトなら、`rdetoolkit new processing InstrumentTemplate -o container` で `container/` に生成できます。
:::

### 3. スロットを実装する

生成された `processing.py` のスロットを実装します。引数の名前と型注釈は処理スケルトンで宣言されたものと一致させる必要があります。

```python title="processing.py"
"""Generated ProcessingTemplate implementation."""

from __future__ import annotations

from instrument_template import InstrumentTemplate
from pandas.core.frame import DataFrame
from rdetoolkit.nodes import read_csv_with_header
from rdetoolkit.types import InputPaths


class InstrumentProcessing(InstrumentTemplate):
    def read(self, paths: InputPaths) -> DataFrame:
        return read_csv_with_header(paths.rawfiles[0])
```

スロットは値を引数と戻り値で受け渡すただの関数として書きます。`self.df` のようにインスタンスに値を保存して別のスロットから読む書き方は避けてください。`rdetoolkit nodes lint` が警告 W1101(`TemplateSelfStateUsage`)で知らせます。

### 4. 実行する

`data/` を持つディレクトリで、`rdetoolkit run` にクラスを渡して実行します。`rdetoolkit run` には処理スケルトンを継承したクラスを渡せます。Runner はそのクラスを引数なしで生成し、`__flow__` を flow として実行します。生成された `main.py` があるので、`python main.py` でも実行できます。

```bash
rdetoolkit run processing:InstrumentProcessing
```

実行記録には、スロットとフックが `processing.InstrumentProcessing.read` のような ID で残ります。`report trace` で呼び出しの順番を確かめます。

```bash
rdetoolkit report trace data/logs/run_report_<run_id>.json --format mermaid
```

```text
flowchart TB
    %% Call Sequence
    subgraph tile_0["Tile 0: completed"]
        call_0_0["1. rdetoolkit.nodes.io.read_csv_with_header#1 (rdetoolkit.nodes.io.read_csv_with_header) - completed, 3.9570420049130917 ms"]
        call_0_1["2. processing.InstrumentProcessing.read#2 (processing.InstrumentProcessing.read) - completed, 6.812125211581588 ms"]
        call_0_2["3. processing.InstrumentProcessing.transform#3 (processing.InstrumentProcessing.transform) - completed, 0.9529590606689453 ms"]
        call_0_3["4. rdetoolkit.nodes.structured.save_csv#4 (rdetoolkit.nodes.structured.save_csv) - completed, 2.0819578785449266 ms"]
        call_0_4["5. rdetoolkit.nodes.plot.plot_lines#5 (rdetoolkit.nodes.plot.plot_lines) - completed, 50.48804101534188 ms"]
        call_0_0 -->|seq| call_0_1
        call_0_1 -->|seq| call_0_2
        call_0_2 -->|seq| call_0_3
        call_0_3 -->|seq| call_0_4
    end
```

番号は呼び出しが終わった順に付きます。そのため、スロット `read` の中で呼んだ組込ノード `read_csv_with_header` が 1 番、スロット自身が 2 番として記録されています。

テストではクラスを flow の代わりに `rde_runner.run(flow=InstrumentProcessing, project=...)` へ渡せます。書き方は [構造化処理のテスト](/rdetoolkit/usage/testing) を参照してください。

## 処理スケルトンを作る

### 骨格を書く

`ProcessingTemplate` を直接継承したクラスが処理スケルトンです。

```python title="instrument_template.py"
from typing import final

import pandas as pd

from rdetoolkit.nodes import plot_lines, save_csv
from rdetoolkit.templates import ProcessingTemplate, slot
from rdetoolkit.types import InputPaths, OutputContext


class InstrumentTemplate(ProcessingTemplate):
    """CSV 1 枚を読み、構造化 CSV とグラフを出力する骨格。"""

    @slot
    def read(self, paths: InputPaths) -> pd.DataFrame:
        """入力ファイルを DataFrame にする。"""
        ...

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        return df

    @final
    def __flow__(self, paths: InputPaths, out: OutputContext) -> None:
        df = self.read(paths)
        df = self.transform(df)
        save_csv(df, out, "data.csv")
        plot_lines(df, out, "data.png")
```

処理スケルトンには次の 3 種類のメソッドを書きます。

- スロット: `@slot` を付けたメソッド。利用者が必ず実装します。docstring は `skeletons show` に表示されます。
- フック: `@slot` を付けない公開メソッド(名前が `_` で始まらないもの)。既定の実装を持ち、利用者は必要なときだけ上書きします。
- `__flow__`: 処理の流れ。予約型(`InputPaths`、`OutputContext`、`RdeConfig`、`InvoiceData`、`IterationInfo`)は、通常の `@flow` と同じく型注釈で注入されます。`typing.final` を付けて、利用者が上書きしないことを示します。

スロットの入出力には装置や分野に固有の型(例では `pd.DataFrame`)を使えます。`skeletons show` はスロットの型のうち標準ライブラリと `rdetoolkit.types` 以外のものを `domain_types` に表示します。

利用者のクラスは引数なしで生成されるため、引数を必要とする `__init__` は書けません。パラメータは `config.custom` から受け取ってください。

### 継承の制約とエラー

利用者のクラスはクラスを定義した時点(モジュールの import 時)に検査されます。違反すると `RdeRegistryError` が送出されます。

| コード | 名前 | 発生する条件 |
|---|---|---|
| [E2101](/rdetoolkit/reference/error-catalog#e2101) | `TemplateSlotMissing` | 必須のスロットを実装していない |
| [E2102](/rdetoolkit/reference/error-catalog#e2102) | `TemplateSlotSignatureMismatch` | スロットの引数名・引数の種類・型注釈・戻り値の型が宣言と一致しない |
| [E2103](/rdetoolkit/reference/error-catalog#e2103) | `TemplateFinalOverride` | 利用者のクラスで `__flow__` を定義した |
| [E2104](/rdetoolkit/reference/error-catalog#e2104) | `TemplateDeepInheritance` | 利用者のクラスをさらに継承した(継承は処理スケルトンから 1 段まで) |
| [E2105](/rdetoolkit/reference/error-catalog#e2105) | `TemplateCtorNotDefault` | クラスを引数なしで生成できない |

`rdetoolkit nodes lint --module <モジュール>` でも同じ検査を実行できます。違反があると内容を表示し、終了コード 3 で終わります。次の例は、スロット `read` の引数名を `paths` から `p` に変えたモジュールを検査したものです。

```bash
rdetoolkit nodes lint --module bad_processing
```

```text
TemplateSlotSignatureMismatch (E2102): Template slot signature mismatch: read; expected (self, paths: rdetoolkit.types.InputPaths) -> pandas.core.frame.DataFrame; actual (self, p: 'InputPaths') -> 'DataFrame' Remediation: Match the slot's declared signature (parameter names and type annotations); see 'rdetoolkit skeletons show <name>'.
```

公開済みの処理スケルトンを拡張するときは、フックを追加してください。必須のスロットを追加すると、既存の利用者のクラスが E2101 で読み込めなくなり、利用者側の実装も更新が必要になります。

### プラグインとして配布する

処理スケルトンをパッケージとして配布する場合は、`pyproject.toml` に `rdetoolkit.plugins` グループのエントリポイントを書きます。値には処理スケルトンを定義したモジュールを指定します。

```toml title="pyproject.toml"
[project]
name = "rdetoolkit-demo"
version = "0.1.0"

[project.entry-points."rdetoolkit.plugins"]
demo = "rdetoolkit_demo"
```

パッケージをインストールすると、`--module` を付けなくても `skeletons list` や `new processing` から見つかるようになります。読み込みに失敗したプラグインは読み飛ばされ、標準エラーに警告が出ます。

プラグインは処理スケルトンのほかに、ノードとファイル形式の宣言も提供できます。ファイル形式は、モジュールに `rdetoolkit.plugin.FormatHandler` のタプル `FORMAT_HANDLERS` を置いて宣言し、`rdetoolkit formats list` で確認します。

```python title="rdetoolkit_demo/__init__.py(抜粋)"
from rdetoolkit.plugin import FormatHandler

FORMAT_HANDLERS = (
    FormatHandler(name="Demo CSV", extensions=(".csv",), target="rdetoolkit_demo:DemoTemplate"),
)
```

```bash
rdetoolkit formats list
```

```text
Demo CSV (.csv) -> rdetoolkit_demo:DemoTemplate [demo]
```

`FORMAT_HANDLERS` は宣言だけです。Runner はこれを呼ばず、`formats list` が表示に使うだけです。

プラグインを配布するときは、次の点に気をつけてください。

- プラグインは Runner のライフサイクルに処理を差し込めません。プラグインを読み込むのは `nodes list --plugin`、`skeletons list`、`skeletons show`、`new processing`、`formats list` のコマンドだけで、Runner は読み込みません。プラグインのノードと処理スケルトンは、プロジェクトで書いたものと同じ仕組みで動き、特別な権限を持ちません。
- ノード ID にはパッケージ名を接頭辞として付けてください(例: `rdetoolkit_demo.count_lines`)。ほかのパッケージと同じ ID を登録すると、import 時に [E2001](/rdetoolkit/reference/error-catalog#e2001)(`DuplicateNodeId`)になります。
- プラグインが登録したノードは `rdetoolkit nodes list --plugin` で確認できます。Python からは `rdetoolkit.plugin.discover_plugins()` が、見つけたプラグインごとに `DiscoveredPlugin`(`name`、`node_ids`、`template_ids`、`format_handlers`)を返します。
- 配布する前に、CI で `rdetoolkit nodes lint --module rdetoolkit_demo` を実行してください。型注釈のない引数や不安定なノード ID など、登録の誤りを実行前に見つけられます。

## 次のステップ

- [処理スケルトンと段階的な書き方](/rdetoolkit/concepts/templates): 処理スケルトンの設計上の位置づけを説明します。
- [CLI について](/rdetoolkit/usage/cli): `skeletons`、`new`、`nodes`、`run` の使い方を説明します。
- [実行結果を確認・再現する](/rdetoolkit/usage/run-reports): 実行記録の読み方を説明します。
