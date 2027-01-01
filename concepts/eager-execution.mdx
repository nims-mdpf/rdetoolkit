---
title: v2 の設計思想と eager 実行
slug: concepts/eager-execution
sidebar:
  label: 設計思想と eager 実行
---

このページでは、v2 が何を目指して作られたか、そしてなぜ `@flow` を「書いたとおりにその場で実行する」(eager 実行)設計にしたかを説明します。v2 の仕組みを理解したい方が最初に読むページです。使い方だけを知りたい方は[クイックスタート](/rdetoolkit/quick-start)から始めてください。

## v2 が目指すこと

v2 の目標は、ソフトウェア開発を専門としない研究者が、普通の Python を書くだけで RDE の構造化処理を完成できるようにすることです。モードの判定、パスの規約、検証、送り状(invoice)、`job.failed`、`divided/` の構造といった RDE の決まりごとは RDEToolKit が引き受け、研究者は「自分のデータをどう読んで何を保存するか」だけを書きます。

v1 には、この目標を妨げる問題が 3 つありました。

- 設計の負担が利用者にかかっていました。v1 の公式テンプレートは、ファイルの読み込み、メタデータの解析、グラフの作成といった役割ごとのクラスのインターフェースだけを示し、組み立ては利用者に任せていました。v2 では、骨格を RDEToolKit が持ち、利用者は穴だけを埋める形にしました。
- 便利な関数が知られず、同じ処理が何度も書き直されていました。v2 では読み書きの部品を組込ノードにまとめ、`rdetoolkit nodes list` で探せるようにしました。
- 何が実行されたかを説明できませんでした。v2 では関数の呼び出しを記録したコールログと RunReport を、実行の一次記録にしました。

## `@flow` は普通の Python として動く

次の flow は入力ファイルごとに CSV を読み、設定に応じて正規化し、結果を保存します。

```python title="main.py"
import pandas as pd

from rdetoolkit import flow, node
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext, RdeConfig


@node
def normalize(df: pd.DataFrame, column: str) -> pd.DataFrame:
    result = df.copy()
    result[column] = result[column] / result[column].abs().max()
    return result


@flow
def pipeline(paths: InputPaths, out: OutputContext, config: RdeConfig) -> None:
    for path in paths.rawfiles:                        # 普通の for 文
        df = read_csv_with_header(path)
        if config.custom.get("normalize", True):       # 普通の if 文
            df = normalize(df, column=df.columns[1])   # リテラル引数もそのまま渡る
        save_csv(df, out, f"{path.stem}.csv")          # f-string もそのまま動く
```

`if`、`for`、f-string、リテラル引数、デフォルト引数は、すべて Python の規則どおりに評価されます。実行の前にコードを解析したり、処理の流れを組み立てたりする段階はありません。Runner が `pipeline` を呼ぶと、1 行目から順に普通の関数として実行されます。

## 事前にグラフを組み立てない理由

`@flow` 関数を代理の値で一度実行して(Trace)、処理の流れを静的なグラフ(DAG)として組み立ててから実行する方式もあります。しかしこの方式は、研究者が自然に書くコードと相性がよくありません。`if result == 3:` のような分岐、f-string、リテラル引数、`for` ループ、リストや辞書での受け渡しが、エラーにならないまま誤ったグラフに変換されることがあるためです。

個々のパターンに対処しても別のパターンが残り、「書いてはいけない書き方」の一覧を仕様として完備することもできません。そのため v2 は事前にグラフを組み立てず、eager 実行を採用しています。TensorFlow が 1.x から 2.x で eager 実行に移ったこと、Prefect が 1.x から 2.x で静的 DAG をやめたことも、同じ方向の例です。

## グラフは「観測される」もの

v2 では、利用者は普通の Python を書きます。`@node` を付けた関数が呼ばれるたびに、その呼び出しが実行記録(コールログ)に 1 件ずつ追加されます。実行の説明はこの記録から事後に作られます。

```mermaid
sequenceDiagram
    participant R as Runner(タイルごと)
    participant C as CallLogRecorder
    participant F as @flow 関数
    participant N as @node 関数
    R->>R: 予約型の引数を型注釈から決める
    R->>C: 記録を開始する
    R->>F: flow を呼ぶ
    F->>N: 普通の関数呼び出し
    N->>C: 呼び出しを 1 件記録する
    N-->>F: 戻り値
    F-->>R: flow が戻る
    R->>R: コールログを RunReport とイベントログに書く
```

記録されるのは、どのノードが、どの順で、何ミリ秒かかって呼ばれ、成功したか失敗したか、引数と戻り値が何型だったか、までです。値そのものの追跡はしません。あるノードの戻り値が別のノードの引数になったか、といったデータの流れは記録されません。

このため、同じ flow でも実行ごとに記録の中身が変わります。上の例を `rdetoolkit run main:pipeline` で実行したときの、1 タイル目の呼び出し記録(`call_id`)は次のとおりです。`config.custom` の `normalize` を `false` にすると、`normalize` の呼び出しは記録に現れません。

```text
normalize: true
  rdetoolkit.nodes.io.read_csv_with_header#1
  main.normalize#2
  rdetoolkit.nodes.structured.save_csv#3

normalize: false
  rdetoolkit.nodes.io.read_csv_with_header#1
  rdetoolkit.nodes.structured.save_csv#2
```

`rdetoolkit report trace <run_report.json>` は、この記録を「Call Sequence」(呼び出しの順序)として表示します。出力はデータフローのグラフではありません。記録の詳細は[実行記録](/rdetoolkit/concepts/run-records)を参照してください。

## 実行前の確認に使う手段

静的な組み立てをやめたので、「実行せずに処理の流れをすべて検証する」ことはできません。代わりに次の手段があり、それぞれ確かめられる範囲が決まっています。

| 手段 | コマンド | 確かめられること |
|------|----------|------------------|
| プロジェクトの点検 | `rdetoolkit doctor --ref <モジュール>:<関数>` | 入力と設定の読み込み、モード、送り状とメタデータの定義、flow の import と引数の注入。flow は呼びません |
| 登録モードとタイルの説明 | `rdetoolkit run <モジュール>:<関数> --validate-only --explain` | 選ばれるモードとその理由、タイルごとの入力ファイル。何も書かず、利用者のモジュールも import しません |
| 入力の検証 | `rdetoolkit run <モジュール>:<関数> --validate-only` | 設定の読み込み、モードの決定、送り状の事前検証。flow は呼びません |
| 登録の検査 | `rdetoolkit nodes lint --module <モジュール>` | ノード id の重複([E2001](/rdetoolkit/reference/error-catalog#e2001))、型注釈の欠落、不安定なノード id([E2005](/rdetoolkit/reference/error-catalog#e2005))、予約型注釈の重複([E2006](/rdetoolkit/reference/error-catalog#e2006))、処理スケルトンの隠れ状態(W1101) |
| 処理スケルトンの検査 | クラスの定義時(import 時)に自動 | slot の未実装やシグネチャ不一致など([E2101](/rdetoolkit/reference/error-catalog#e2101)〜[E2105](/rdetoolkit/reference/error-catalog#e2105)) |
| 実行後の確認 | `rdetoolkit report trace <run_report.json>` | 前回の実行で、どのノードがどの順に呼ばれたか |

`nodes lint` は違反がなければ `0 violations` と表示し、違反があると終了コード 3 で終わります。`--validate-only` は `job.failed` を書きません。ただし `@flow(prepare=...)` で入力の前処理を宣言している場合、前処理は `--validate-only` でも実行されます。

これらの使い分けは[診断](/rdetoolkit/usage/diagnostics)で詳しく説明します。実行前に処理全体の計画を出すコマンドはありません。v2 では「これから何が起きるか」ではなく「何が起きたか」を一次情報として扱います。

## v2 が提供しないもの

v2 はワークフローエンジンではありません。RDE の構造化処理は、1 タイルあたり数秒から数分の変換を、データ登録ごとに 1 回、1 台のマシンで実行するのが普通です。この規模に対してワークフローエンジンの機能は過剰なので、v2 は次の機能を提供しません。

- スケジューリングと分散実行
- ノードの並列実行
- 途中からの再開
- キャッシュやメモ化
- 永続的な状態ストア

タイルは順番に 1 つずつ処理されます。途中から再開したい場合は、もう一度実行してください。実行前のグラフの組み立てと値の追跡も、今後提供する予定はありません。

## 次に読むページ

- [`@node` と `@flow`](/rdetoolkit/concepts/node-and-flow)
- [Runner と実行の流れ](/rdetoolkit/concepts/runner)
- [実行記録](/rdetoolkit/concepts/run-records)
