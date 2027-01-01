---
title: RDEToolKit
---

[![PyPI](https://img.shields.io/pypi/v/rdetoolkit)](https://pypi.org/project/rdetoolkit/)
[![python.org](https://img.shields.io/badge/Python-3.10%7C3.11%7C3.12%7C3.13%7C3.14-%233776AB?logo=python)](https://www.python.org/downloads/)
[![MIT License](https://img.shields.io/badge/license-MIT-green)](https://github.com/nims-mdpf/rdetoolkit/blob/main/LICENSE)
[![Issue](https://img.shields.io/badge/issue_tracking-github-orange)](https://github.com/nims-mdpf/rdetoolkit/issues)
![workflow](https://github.com/nims-mdpf/rdetoolkit/actions/workflows/main.yml/badge.svg)

RDEToolKit は RDE(Research Data Express)へ研究データを登録するための構造化処理を Python で作るパッケージです。構造化処理とは、装置が出力したファイルを読み、RDE が決めた場所と形式で構造化データ、メタデータ、画像を書き出す処理のことです。

v2 ではデータをどう読み、何を保存するかを普通の Python 関数として書きます。設定の読み込み、データ登録モードの判定、送り状(invoice)の検証、実行記録や `job.failed` の出力は RDEToolKit が受け持ちます。

<br />

![overview_workflow](/rdetoolkit/blume-assets/content/img/overview_workflow.svg)

## 最小の例

v2 の構造化処理は `@flow` を付けた関数 1 つから始められます。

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

`rdetoolkit init` で作ったプロジェクトの `container/main.py` をこの内容に書き換え、`container/data/inputdata/` に `intensity` 列のある CSV を置いて `python main.py` を実行すると、正規化した列を加えた CSV が `container/data/structured/` に出力されます。RDEToolKit が引数の型注釈 `InputPaths` と `OutputContext` を見て、入力ファイルの一覧と出力先を渡します。手順は[クイックスタート](/rdetoolkit/quick-start)で説明します。

v1 の `workflows.run(custom_dataset_function=...)` で書いた構造化処理も、書き換えずにそのまま動きます。

## このマニュアルの構成

はじめて使う方は「はじめに」と「チュートリアル」を順に読んでください。ほかの章は、必要になったときに開けば足ります。

1. [はじめに](/rdetoolkit/overview): RDEToolKit が何をするライブラリかを知り、[インストール](/rdetoolkit/installation)と[クイックスタート](/rdetoolkit/quick-start)で最初の構造化処理を動かします。[v2 の新機能](/rdetoolkit/whats-new)には、v1 からの変更点と、flow とノード、予約型、Runner、[登録モード](/rdetoolkit/concepts/registration-modes)、[エラーコード](/rdetoolkit/concepts/error-codes)、実行記録の考え方をまとめています。
2. [チュートリアル](/rdetoolkit/tutorials/first-flow): 構造化処理を 1 から作り、[テストを書き](/rdetoolkit/tutorials/testing)、[失敗の原因を調べる](/rdetoolkit/tutorials/debugging)までを一通り体験します。[実装事例](/rdetoolkit/tutorials/examples/xrd)では、XRD の測定データを登録する構造化処理を 1 から作ります。
3. [ユーザーガイド](/rdetoolkit/user-guide): 設定、組込ノード、グラフ、送り状とメタデータ、データ登録モード、実行と確認の方法を調べます。
4. [リファレンス](/rdetoolkit/reference/config): 設定ファイル、CLI、エラーコード、実行記録のスキーマ、API の正確な仕様を調べます。
5. [移行ガイド](/rdetoolkit/migration): v1 で書いた構造化処理を v2 に移すときに読みます。
6. [AI エージェントとの連携](/rdetoolkit/usage/agent_skills): Claude Code や Codex に Agent Skills を入れて、構造化処理を作ったり v1 から移行したりします。

## このマニュアルが対象とするバージョン

このマニュアルは rdetoolkit 2.0.1 を説明しています。2.0.0rc1 からの変更は[リリースノート](/rdetoolkit/releases)にあります。

v1 系のマニュアルはサイトのバージョン切り替えで v1 を選ぶと表示されます。

変更を加える場合は、[CONTRIBUTING.md](https://github.com/nims-mdpf/rdetoolkit/blob/main/CONTRIBUTING.md)を一読してください。
