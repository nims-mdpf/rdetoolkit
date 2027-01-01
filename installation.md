---
title: インストール
slug: installation
search:
  keywords: ["pip install", "uv add", "アップグレード", "extras", "requirements.txt"]
---

このページでは、RDEToolKit をインストールする方法と、追加機能(extras)の入れ方を説明します。

## 前提条件

- Python 3.10 から 3.14 まで
- pip

対応 OS は Linux、Windows、macOS です。PyPI のビルド済み wheel を使う場合、Rust などのコンパイラは不要です。

## インストールする

仮想環境を作ってからインストールすることを勧めます。

```bash title="macOS / Linux"
python3 -m venv .venv
source .venv/bin/activate
pip install rdetoolkit
```

```powershell title="Windows"
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install rdetoolkit
```

uv でプロジェクトを管理している場合は、`uv add rdetoolkit` で追加します。

バージョンの範囲を決めておく場合は、次のように指定します。

```bash
pip install "rdetoolkit>=2.0.1,<3"
```

構造化処理の `requirements.txt` にも同じ指定を書けます。`rdetoolkit init` が生成する `requirements.txt` には、実行した RDEToolKit のバージョン(`rdetoolkit==2.0.1` など)が書き込まれます。

## 追加機能を含めてインストールする

一部の機能は追加の依存パッケージ(extras)を入れたときだけ使えます。使う機能の名前を角括弧で指定します。

| extra | 入るもの | 使う機能 |
|---|---|---|
| `minio` | `minio` | オブジェクトストレージ(MinIO)との連携([説明](/rdetoolkit/usage/object_storage)) |
| `plotly` | `plotly` | Plotly による対話的な HTML グラフ(`rdetoolkit plot --html`、組込ノード `save_html_figure` など) |
| `render` | `pypdfium2`、`cairosvg` | 組込ノード `render_png` による PDF・SVG から PNG への変換 |
| `testing` | `pytest` | `rdetoolkit test` とテストキット `rdetoolkit.testing`([説明](/rdetoolkit/usage/testing)) |

```bash
pip install "rdetoolkit[testing]"
pip install "rdetoolkit[minio,plotly]"
```

## AI エージェント用の Agent Skills は別に入手する

Claude Code や Codex などのコーディングエージェントに v2 の書き方を教える Agent Skills は、pip でインストールするパッケージには含まれません。リリースごとに `rdetoolkit-skills-<version>.zip` として GitHub Release に添付され、インストールした RDEToolKit と同じバージョンのパックだけを使えます。入手と導入の手順は[Agent Skills を導入する](/rdetoolkit/usage/agent_skills)で説明します。

## インストールを確認する

`rdetoolkit version` でバージョンを表示します。`2.0.1` 以降が表示されれば、v2 が入っています。

```bash
rdetoolkit version
```

```text title="出力"
2.0.1
```

Python から v2 の API を読み込めることも確認できます。

```bash
python -c "from rdetoolkit import flow, node; import rdetoolkit; print(rdetoolkit.__version__)"
```

## 開発版をインストールする

まだリリースされていない変更を試すときや、RDEToolKit の開発に参加するときは、GitHub から開発版をインストールします。

```bash
pip install "git+https://github.com/nims-mdpf/rdetoolkit.git@develop/v2"
```

RDEToolKit は Rust の拡張モジュールを含むため、ソースからインストールするには Rust のツールチェーン(`cargo`)が必要です。開発版は変更が入る途中の状態なので、本番の構造化処理ではリリース版を使ってください。

開発版に extras を付けるときは、`pip install "rdetoolkit[testing] @ git+https://github.com/nims-mdpf/rdetoolkit.git@develop/v2"` のように指定します。

## v1 に戻す

v2 で問題が出た場合は、v1 系の最新版に固定します。

```bash
pip install "rdetoolkit==1.7.1"
```

`requirements.txt` には `rdetoolkit==1.7.1` と書きます。v1 の旧実行経路を残した開発版は PyPI にはなく、git タグ `v2.0.0a1` からソースでインストールする場合だけ使えます。このタグは問題の切り分け用で、`__version__` は `2.0.0` と表示されます。

## 32 ビット x86 Linux の場合

v2 では manylinux の i686 向け wheel を作っていません。32 ビット x86 の Linux では、musllinux の i686 向け wheel かソース配布物(sdist)を使います。ほかの wheel の対象は v1 と変わりません。

## 依存関係が競合する場合

既存の環境で pip が依存関係の競合を報告した場合は、新しい仮想環境を作ってインストールし直してください。

```bash
python3 -m venv clean_env
source clean_env/bin/activate
pip install rdetoolkit
```

## 次のステップ

- [クイックスタート](/rdetoolkit/quick-start)
- [v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow)
- [v2 の新機能](/rdetoolkit/whats-new)
