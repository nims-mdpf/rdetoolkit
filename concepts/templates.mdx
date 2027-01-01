---
title: 処理スケルトンと段階的な書き方
slug: concepts/templates
sidebar:
  label: 処理スケルトン
---

v2 では、必要になるまで上の段階の概念を知らなくても使えるように、使い方を 5 つのレベルに分けています。処理スケルトンはそのうちレベル 1 とレベル 4 を支える仕組みです。このページでは、各レベルで書くものと、処理スケルトンの考え方を説明します。

処理スケルトンは、Python ではクラス `ProcessingTemplate` とデコレータ `@slot` で書き、コマンドでは `rdetoolkit skeletons` と `rdetoolkit new processing` で扱います。このマニュアルでは、仕組みを「処理スケルトン」、Python のクラスを `ProcessingTemplate` と呼びます。

## 5 つのレベル

| レベル | 対象 | 書くもの | 知っておく概念 |
|--------|------|----------|----------------|
| 0 | v1 の既存ユーザー | `run(custom_dataset_function=fn)` | v1 と同じ |
| 1 | 対応する処理スケルトンがある手法の研究者 | 処理スケルトンを継承し、slot を 2〜3 個実装 | 処理スケルトン、引数で受ける予約型 |
| 2 | 対応する処理スケルトンがない手法の研究者 | `@flow` の関数 1 つと型注釈 | 予約型 5 つ |
| 3 | 処理を分けて再利用したい人 | `@node` で分割し、組込ノードと組み合わせる | ノード、`nodes list` |
| 4 | 処理スケルトンやプラグインの作者 | 処理スケルトンの骨格、プラグイン | `ProcessingTemplate` の基盤、entry_points |

レベル 1 は、対応する処理スケルトンを提供するドメインのパッケージがあることが前提です。処理スケルトンがない手法では、レベル 2 の `@flow` が最短の書き方です。どのレベルでも、同じ Runner、同じコールログ、同じテストの仕組みを使います。

:::note[現在提供されている処理スケルトン]
rdetoolkit 本体には処理スケルトンが含まれていません。何も定義していないディレクトリで `rdetoolkit skeletons list` を実行しても、何も表示されません。XRD などのドメインの処理スケルトンは、本体とは別のパッケージとして提供する計画です。現時点で処理スケルトンを使うのは、自分で作る場合(レベル 4)です。
:::

## 処理スケルトンとは

処理スケルトンは「配線済みの flow と、利用者が埋める穴(slot)」の組です。処理の骨格(どの順で読み、変換し、保存するか)は処理スケルトンの作者が持ち、利用者は slot のメソッドだけを書きます。

処理スケルトンの作者は `ProcessingTemplate` を直接継承した骨格クラスを書きます。

```python title="instrument_template.py"
from typing import final

from rdetoolkit.templates import ProcessingTemplate, slot
from rdetoolkit.types import InputPaths, OutputContext


class InstrumentTemplate(ProcessingTemplate):
    @slot
    def read(self, paths: InputPaths) -> int: ...          # 必須の slot

    def transform(self, n: int) -> int:                     # 任意の hook(既定の実装あり)
        return n

    @final
    def __flow__(self, paths: InputPaths, out: OutputContext) -> None:   # 骨格
        n = self.read(paths)
        n = self.transform(n)
        out.write_bytes("struct", "n.txt", str(n).encode())
```

- `@slot` を付けたメソッドが必須の slot です。利用者が実装しなければなりません。
- `@slot` を付けない公開メソッドは任意の hook です。既定の実装があり、利用者は必要なときだけ上書きします。
- `__flow__` が骨格です。Runner はこれを flow として呼びます。

利用者は骨格クラスを 1 回だけ継承し、slot を実装します。

```python title="modules/my_instrument.py"
from rdetoolkit.types import InputPaths

from instrument_template import InstrumentTemplate


class MyInstrument(InstrumentTemplate):
    def read(self, paths: InputPaths) -> int:
        return len(paths.rawfiles)
```

## 継承を安全にする制約

処理スケルトンは継承を使いますが、継承によくある問題(基底クラスの変更で動かなくなる、`self` に状態が溜まる)を避けるため、次の制約があります。1 から 5 はクラスを定義した時点(モジュールの import 時)に検査され、違反するとその場でエラーになります。実行して初めて `AttributeError` で失敗する、ということはありません。

1. 利用者のクラスが `__flow__` を定義すると [E2103](/rdetoolkit/reference/error-catalog#e2103)(`TemplateFinalOverride`)です。骨格は上書きできません。
2. 利用者のクラスをさらに継承すると [E2104](/rdetoolkit/reference/error-catalog#e2104)(`TemplateDeepInheritance`)です。継承は「`ProcessingTemplate` → 骨格 → 利用者のクラス」の 2 段までです。
3. 必須の slot を実装していないと [E2101](/rdetoolkit/reference/error-catalog#e2101)(`TemplateSlotMissing`)です。
4. slot のシグネチャが宣言と違うと [E2102](/rdetoolkit/reference/error-catalog#e2102)(`TemplateSlotSignatureMismatch`)です。引数の数・名前・種類、型注釈、戻り値の型注釈を比べます。エラーメッセージには、期待するシグネチャと実際のシグネチャが出ます。
5. 利用者のクラスを引数なしで作れないと [E2105](/rdetoolkit/reference/error-catalog#e2105)(`TemplateCtorNotDefault`)です。Runner は `MyInstrument()` のように引数なしでインスタンスを作ります。パラメータは `config.custom` から受け取ってください。

もう 1 つ、slot の間で `self` を通して値を受け渡さない、という規約があります。骨格が `n = self.read(paths)` のように値を明示的に渡し、slot は引数と戻り値だけでやり取りします。slot や hook が `__init__` で設定していない `self` の属性を使っていると、`rdetoolkit nodes lint` が W1101(`TemplateSelfStateUsage`)として報告します。これは警告で、`nodes lint` は終了コード 3 で終わりますが、Runner での実行は止まりません。

この規約を守ると、slot は実質的にただの関数になり、`MyInstrument().read(paths)` のように pytest から直接テストできます。

## 処理スケルトンは flow の別の書き方

処理スケルトンは別の実行モデルを持ちません。Runner から見ると flow の一種です。

- `run(flow=MyInstrument)` または `rdetoolkit run modules.my_instrument:MyInstrument` で、クラスをそのまま渡して実行します。
- Runner はクラスのインスタンスを作り、`__flow__` を flow として呼びます。予約型の注入は `__flow__` のシグネチャに対して、普通の flow と同じ規則で行われます。
- slot と hook は利用者のクラスを定義した時点でノードとして登録されます。ノード id は `モジュール名.クラス名.メソッド名`(例: `modules.my_instrument.MyInstrument.read`)で、`template` タグが付きます。コールログにも普通のノードと同じ形で記録されます。
- RunReport の `flow_id` は `モジュール名.クラス名` です。

## 処理スケルトンを探し、雛形を作る

登録されている処理スケルトンは `rdetoolkit skeletons list` で一覧できます。カレントディレクトリの `*.py`、`modules/` パッケージ、インストールしたプラグインから探し、`--module` で import するモジュールを指定することもできます。上の `instrument_template.py` を置いたディレクトリでは、次のように表示されます。

```bash
rdetoolkit skeletons list
```

```text title="出力"
instrument_template.InstrumentTemplate
```

`rdetoolkit skeletons show <名前>` は、必須の slot と任意の hook の名前と型を表示します。名前には id か、曖昧でなければクラス名を指定します。`--json` を付けると JSON で出力します。

```bash
rdetoolkit skeletons show InstrumentTemplate
```

```text title="出力"
id: instrument_template.InstrumentTemplate
name: InstrumentTemplate
slots: ({'name': 'read', 'parameters': ({'name': 'paths', 'type_name': 'rdetoolkit.types.InputPaths', 'kind': 'positional_or_keyword', 'default': None, 'default_literal': False},), 'return_type': 'int', 'docstring': ''},)
hooks: ({'name': 'transform', 'parameters': ({'name': 'n', 'type_name': 'int', 'kind': 'positional_or_keyword', 'default': None, 'default_literal': False},), 'return_type': 'int', 'docstring': ''},)
domain_types: ()
```

`rdetoolkit new processing <名前>` は、slot が TODO になった利用者のクラスの雛形 `processing.py`、それを実行する `main.py`、サンプルのテスト `tests/test_processing.py` を生成します。出力先は既定でカレントディレクトリで、`-o` で変えられます。既にファイルがあれば、`--force` を付けない限り何も書かずに終了コード 3 で止まります。

```bash
rdetoolkit new processing InstrumentTemplate
```

```text title="出力"
Generated /home/user/my-project/processing.py
Generated /home/user/my-project/tests/test_processing.py
Generated /home/user/my-project/main.py
```

```python title="生成された processing.py"
"""Generated ProcessingTemplate implementation."""

from __future__ import annotations

from instrument_template import InstrumentTemplate
from rdetoolkit.types import InputPaths


class InstrumentProcessing(InstrumentTemplate):
    """TODO: implement each required domain slot."""

    def read(self, paths: InputPaths) -> int:
        # TODO: implement the read template slot.
        raise NotImplementedError
```

生成された `main.py` は `workflows.run(flow=InstrumentProcessing)` を呼び、RunReport の `exit_code` で終了します。`raise NotImplementedError` の行を slot の実装に置き換えたら、`python main.py` か `rdetoolkit run processing:InstrumentProcessing` で実行し、`rdetoolkit test` で生成されたテストを実行します。

`rdetoolkit init` は処理スケルトンを使わず、v1 形式の `main.py` を生成します。処理スケルトンの作り方と使い方の手順は [処理スケルトンの使い方](/rdetoolkit/usage/processing-templates) を参照してください。

## 次に読むページ

- [処理スケルトンの使い方](/rdetoolkit/usage/processing-templates)
- [`@node` と `@flow`](/rdetoolkit/concepts/node-and-flow)
- [v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow)
