---
title: RDEToolKit とは
slug: overview
---

このページでは、RDEToolKit が何をするライブラリで、どの順にマニュアルを読めばよいかを説明します。はじめて RDEToolKit を使う方と、v1 から乗り換える方の両方を対象にしています。

## 普通の Python で構造化処理を書くためのライブラリ

RDEToolKit は、ソフトウェア開発を専門としない研究者が、普通の Python 関数を書くだけで RDE の構造化処理を動かせるようにするライブラリです。利用者が書くのは「自分のデータをどう読み、何を保存するか」だけです。登録モードの判定、入出力ディレクトリの規約、送り状(invoice)の検証、`job.failed` の出力といった RDE の決まりごとは RDEToolKit が受け持ちます。

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    for src in paths.rawfiles:
        df = read_csv_with_header(src)
        if "intensity" in df.columns:
            df["intensity_norm"] = df["intensity"] / df["intensity"].max()
        save_csv(df, out, f"{src.stem}.csv")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

この関数はそのままの Python として実行されます。`if`、`for`、f-string、リテラル引数、デフォルト引数は、通常の Python と同じ意味で動きます。

## RDEToolKit を構成する 4 つの要素

### Runner: RDE の手順を受け持つ枠組み

Runner は構造化処理の決まった手順をすべて実行する枠組みです。利用者が書く flow 関数は、その中の 1 ステップとして、データタイル(flow を 1 回呼ぶ単位)ごとに呼ばれます。

```mermaid
graph LR
    A[設定の読み込み] --> P[入力の準備]
    P --> B[モードの判定]
    B --> C[事前検証]
    C --> D[データタイルごとに flow を実行]
    D --> E[事後検証]
    E --> F[RunReport と job.failed の出力]
```

`run(flow=...)`、`rdetoolkit run <モジュール>:<関数>`、v1 の `run(custom_dataset_function=...)` は、どれも同じ Runner を通ります。flow を直接呼び出したときは普通の関数呼び出しとして動き、引数への値の注入は Runner から実行したときだけ行われます。詳しくは[Runner と実行の流れ](/rdetoolkit/concepts/runner)で説明します。

### 組込ノード: 読み書きの部品

ファイルの読み込み、CSV や JSON の保存、メタデータの作成、画像の変換、グラフの描画は、`rdetoolkit.nodes` の組込ノードとして提供されます。一覧は `rdetoolkit nodes list` で確認できます。成果物の保存を組込ノードに任せると、何を保存したかが実行記録に残ります。詳しくは[組込ノード](/rdetoolkit/usage/builtin-nodes)で説明します。

### 実行記録: 何が起きたかの記録

`@node` を付けた関数を呼ぶたびに、どのノードをどの順で呼んだか、所要時間、成功したかどうかが記録されます。この記録をコールログと呼びます。実行後は `data/logs/run_report_<run_id>.json` に書き出され、`rdetoolkit report trace` で呼び出しの順序(Call Sequence)として表示できます。失敗した実行では、原因を調べるための診断ファイルも書かれ、`rdetoolkit report explain` で読めます。

記録するのは呼び出しの履歴です。値がどのノードからどのノードへ渡ったかという来歴は記録しません。詳しくは[実行記録](/rdetoolkit/concepts/run-records)で説明します。

### 処理スケルトン: 測定手法ごとの骨格

処理スケルトン(Python のクラス名は `ProcessingTemplate`)は、測定手法ごとの処理の骨格をドメインパッケージが持ち、利用者は決められた穴(`@slot`)だけを実装する仕組みです。中身はノードを呼ぶ順番まで書き上がった flow なので、Runner、実行記録、テストの仕組みは flow と共通です。

:::note[処理スケルトンの提供状況]
RDEToolKit 本体には処理スケルトンが同梱されていません。`rdetoolkit skeletons list` は、処理スケルトンを提供するパッケージを入れるか自分で定義するまで、何も表示しません。対応する処理スケルトンがない測定手法では、`@flow` 関数を 1 つ書く方法が最短です。
:::

## RDEToolKit がしないこと

RDEToolKit はワークフローエンジンではありません。次の機能は提供しません。

- スケジューリングや分散実行
- ノードの並列実行
- 途中からの再開
- 結果のキャッシュ

RDE の構造化処理は、1 回のデータ登録ごとに 1 台のマシンで数秒から数分で終わる変換が中心です。途中で止まった処理は最初から再実行します。

## レベルごとに知っておく概念

必要になるまで、上の段階の概念を知る必要はありません。

| レベル | 対象 | 書くもの | 知っておく概念 |
|---|---|---|---|
| 0 | v1 の既存ユーザー | `run(custom_dataset_function=fn)` | v1 と同じ |
| 1 | 処理スケルトンがある測定手法の研究者 | 処理スケルトンの継承と 2〜3 個の slot | 処理スケルトン、予約型 |
| 2 | 処理スケルトンがない処理を書く研究者 | `@flow` 関数 1 つと型注釈 | 5 つの予約型 |
| 3 | 処理を部品に分けたい利用者 | `@node` での分割と組込ノードの組み合わせ | `@node`、`nodes list` |
| 4 | 拡張を作る開発者 | 処理スケルトンやプラグインの開発 | `ProcessingTemplate`、entry points |

予約型は、flow の引数に型注釈を付けると Runner が値を渡す 5 つの型(`InputPaths`、`OutputContext`、`RdeConfig`、`InvoiceData`、`IterationInfo`)です。詳しくは[予約型と依存性注入](/rdetoolkit/concepts/reserved-types)で説明します。

## マニュアルの読み方

サイドバーの順に、次のように読み進めてください。

1. はじめに: [インストール](/rdetoolkit/installation)と[クイックスタート](/rdetoolkit/quick-start)で、最初の構造化処理を動かします。v1 との違いは[v2 の新機能](/rdetoolkit/whats-new)にまとめています。その下のページでは、[v2 の設計思想と eager 実行](/rdetoolkit/concepts/eager-execution)から読み始め、[`@node` と `@flow`](/rdetoolkit/concepts/node-and-flow)、[予約型](/rdetoolkit/concepts/reserved-types)、[Runner](/rdetoolkit/concepts/runner)、[登録モード](/rdetoolkit/concepts/registration-modes)、[エラーコード](/rdetoolkit/concepts/error-codes)、[実行記録](/rdetoolkit/concepts/run-records)の順に、v2 の仕組みを説明しています。
2. チュートリアル: [構造化処理を 1 から作り](/rdetoolkit/tutorials/first-flow)、[テストを書き](/rdetoolkit/tutorials/testing)、[失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging)手順を体験します。
3. ユーザーガイド: [設定ファイル](/rdetoolkit/user-guide/config)、[組込ノード](/rdetoolkit/usage/builtin-nodes)、[データ登録モード](/rdetoolkit/usage/mode/mode)、[CLI](/rdetoolkit/usage/cli)、[診断](/rdetoolkit/usage/diagnostics)など、個別の機能を必要に応じて調べます。
4. リファレンス: コマンド、設定、エラーコードの一覧と API の仕様を[リファレンス](/rdetoolkit/reference/cli)で調べます。
5. 移行ガイド: v1 の構造化処理を持っている方は、[v1 から v2 への移行](/rdetoolkit/migration)を読みます。v1 のコードは書き換えなくても v2 で動きます。
6. AI エージェントとの連携: [Agent Skills](/rdetoolkit/usage/agent_skills)を導入し、[AI エージェントで構造化処理を 1 から作る](/rdetoolkit/ai/build-from-scratch)方法と、[v1 の処理を v2 に置き換える](/rdetoolkit/ai/migrate-v1)方法を学びます。
