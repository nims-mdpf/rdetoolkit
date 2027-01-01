---
title: Agent Skills を導入する
slug: usage/agent_skills
sidebar:
  label: Agent Skills を導入する
---

このページでは、Claude Code や Codex などの AI コーディングエージェントに RDEToolKit の書き方を教える「Agent Skills パック」を、自分のプロジェクトに入れる方法を説明します。エージェントと一緒に構造化処理を作る人、v1 の処理をエージェントに移行させたい人が対象です。

## Agent Skills とは

Skill(スキル)は、エージェントが作業に応じて読み込む手順書です。1 つの Skill は 1 つのディレクトリで、`SKILL.md` と、そこから参照される `references/`(詳しい手順や実行例)、`scripts/`(補助スクリプト)、`examples/`(見本のコード)でできています。`SKILL.md` の先頭には `name` と `description` だけが書かれていて、エージェントは `description` を見て、いまの作業に合う Skill を自分で選びます。

rdetoolkit の Skills パックには、次の 5 つの Skill が入っています。

| Skill | 使う場面 | エージェントに教えること |
|---|---|---|
| `rdetoolkit-flow-authoring` | 新しい構造化処理を書く | API を推測する前に `nodes list` / `flows list` / `skeletons list` で既存のノード・フロー・処理スケルトンを探す。処理は普通の Python として動く `@flow` と、再利用する `@node` で書く。予約型は `rdetoolkit.types` から import し、注入は flow の引数だけで受ける。初回実行の前に `doctor` で確認する |
| `rdetoolkit-metadata` | メタデータと送り状(invoice)を扱う | `metadata-def.json` と invoice のスキーマを読み、`build_meta` / `save_meta` で書き出す。単位を推測しない。空の繰り返しセルを、測っていない値で埋めない |
| `rdetoolkit-testing` | テストを書く | `rdetoolkit.testing` の `make_input_paths` / `make_invoice` / `run_flow` で独立したテスト用データを作り、実際の Runner で実行する。出力ファイルの中身、単位、`job.failed`、異常系まで確かめる。`nodes lint --json` も回帰テストに含める |
| `rdetoolkit-debugging` | 失敗した実行を調べて直す | 入力のコピーを取ってから再現する。run report と `job.failed` を読み、`report diagnose` / `report show` で失敗したノードを特定する。`run_id` で対応を確かめ、最新のファイル名を根拠にしない。データや stack trace を外に出さない |
| `rdetoolkit-v1-migration` | v1 の処理を v2 に移行する | v1 の結果を記録してから `migrate check` → プレビュー → 書き出しの順に進め、成果物を比較して一致したときだけ採用する。新しい処理の手本には使わない |

新しい処理を書くための 4 つの Skill は、v1 の書き方(`custom_dataset_function=`、v1 のパス型など)を勧めません。v1 の API に触れるのは移行用の Skill だけです。

## Skills が Python パッケージに入っていない理由

Skills パックは `pip install rdetoolkit` で入る wheel や sdist には含まれません。Skills はエージェント向けの文書で、実行時のコードではないからです。CLI にも Skills を入れたり表示したりするコマンドはありません。

その代わり、Skills パックは rdetoolkit と同じバージョン番号で作られ、そのバージョンの GitHub Release に添付されます。

- `rdetoolkit-skills-<version>.zip`: Skills 本体、インストーラ `install_skills.py`、各ファイルの SHA-256 を記録した `manifest.json`
- `rdetoolkit-skills-<version>.zip.sha256`: ZIP のチェックサム

インストーラは、インストール済みの rdetoolkit とパックのバージョンが完全に一致することを求めます。`a` / `b` / `rc` などの接尾辞も含めて一致しないと、インストールを拒否します。こうして、エージェントが手元の rdetoolkit にない API を使う指示を読まないようにしています。

## プロジェクトに導入する

構造化処理のプロジェクトのルートで、rdetoolkit を入れた Python 環境を有効にしてから作業します。インストーラは実行した Python に入っている rdetoolkit のバージョンを読みます。

### 1. rdetoolkit のバージョンを確かめる

```bash
rdetoolkit version
```

表示されたバージョン(例: `2.0.1`)と同じバージョンのパックを使います。以下の例では、この値を `VERSION` に入れておきます。

```bash
VERSION=$(rdetoolkit version)
```

### 2. パックをダウンロードする

GitHub の [Releases](https://github.com/nims-mdpf/rdetoolkit/releases) で、タグ `v<version>` のリリースから `rdetoolkit-skills-<version>.zip` と `.zip.sha256` の 2 つを取得します。GitHub CLI を使う場合は次のとおりです。

```bash
gh release download "v$VERSION" --repo nims-mdpf/rdetoolkit --pattern "rdetoolkit-skills-$VERSION.zip*"
```

### 3. チェックサムを確かめる

ZIP が壊れていないことを確かめます。2 つのファイルを置いたディレクトリで実行し、`OK` と表示されれば問題ありません。

```bash
shasum -a 256 -c "rdetoolkit-skills-$VERSION.zip.sha256"    # macOS
sha256sum -c "rdetoolkit-skills-$VERSION.zip.sha256"        # Linux
```

```text
rdetoolkit-skills-2.0.1.zip: OK
```

Windows では PowerShell の `Get-FileHash` で ZIP の SHA-256 を計算し、`.sha256` ファイルに書かれた値と比べます。チェックサムが検出するのはファイルの破損だけで、発行者が本物であることは証明しません。ZIP と `.sha256` は、どちらも信頼できる GitHub Release から取得してください。

### 4. インストーラを取り出してプロジェクトに入れる

ZIP を展開すると、同梱のインストーラ `install_skills.py` が取り出せます。展開には Python 標準の `zipfile` を使えます。

```bash
python -m zipfile -e "rdetoolkit-skills-$VERSION.zip" skills-pack
```

使うエージェントに合わせて `--agent` を指定し、プロジェクトに入れます。`--project` はプロジェクトのルートです。

```bash
# Claude Code に入れる(.claude/skills/ に配置)
python skills-pack/install_skills.py install --pack "rdetoolkit-skills-$VERSION.zip" --project . --agent claude

# Codex に入れる(.agents/skills/ に配置)
python skills-pack/install_skills.py install --pack "rdetoolkit-skills-$VERSION.zip" --project . --agent codex
```

成功すると何も表示せずに終了コード 0 で終わります。両方のエージェントを使う場合は、両方のコマンドを実行します。インストーラはファイルをコピーするだけで、ネットワークには接続せず、エージェントも起動しません。ZIP を保存しておけば、オフラインでも入れ直せます。

### 5. エージェントで認識を確かめる

インストール後、プロジェクトのルートでエージェントを起動し直します。Claude Code では `/rdetoolkit-flow-authoring` のようなプロジェクトのスラッシュコマンドとして、Codex では Skills の一覧に、5 つの名前が出ることを確かめてから使います。

## 何がどこに入るか

`--agent claude` の場合、プロジェクトには次のファイルができます。`--agent codex` では `.claude/skills/` の代わりに `.agents/skills/` になります。

```text
your-project/
└── .claude/
    └── skills/
        ├── .rdetoolkit-skills.json        # 導入記録(版と各ファイルの SHA-256)
        ├── rdetoolkit-debugging/
        ├── rdetoolkit-flow-authoring/
        ├── rdetoolkit-metadata/
        ├── rdetoolkit-testing/
        └── rdetoolkit-v1-migration/
```

`.rdetoolkit-skills.json` は、入れたパックのバージョンと各ファイルの SHA-256 を記録した導入記録で、アンインストール時の照合に使われます。各 Skill は手順の最初に、この記録のバージョンと `rdetoolkit version` の出力が一致するかをエージェントに確かめさせます。

| エージェント | `--agent` | 配置先 | 確認済みの範囲 |
|---|---|---|---|
| Claude Code | `claude` | `.claude/skills/<name>/` | 5 つの Skill がプロジェクトの Skill として認識されること |
| Codex | `codex` | `.agents/skills/<name>/` | 5 つの Skill がリポジトリの Skill として認識されること |

確かめているのは、エージェントが Skill を見つけるところまでです。モデルが実際にどの Skill を選んで使うかまでは検証していません。GitHub Copilot、Cursor、Gemini CLI などその他のエージェントは未検証で、インストーラも対応していません。使う場合は、それぞれの仕様に合わせて Skill のディレクトリをコピーしてください。インストーラは、配置先やその親ディレクトリがシンボリックリンクだと書き込みを拒否します。

## バージョンが合わないとき

パックとインストール済みの rdetoolkit のバージョンが違うと、次のエラーで終了コード 1 になり、何もコピーされません。

```text
ERROR: Skills pack version must exactly match the installed runtime version
```

rdetoolkit のバージョンを確かめ、同じバージョンのパックを入手し直してください。インストーラはバージョンをパッケージのメタデータから読みます。別の方法でバージョンを確認済みなら、`--version <version>` で明示することもできます。

## 更新とアンインストール

インストーラは既存のファイルを上書きしません。配置先に同じ名前の Skill か導入記録があると、コピーを始める前に終了コード 1 で止まります。

```text
ERROR: destination exists: .../.claude/skills/rdetoolkit-flow-authoring; uninstall the previous pack or preserve your Skill first
```

rdetoolkit を新しいバージョンに上げたら、古いパックをアンインストールしてから、新しいバージョンと一致するパックを入れます。新しいパックは手順 2〜4 と同じように入手・確認・展開します。

```bash
# 1) 古いパックを外す
python skills-pack/install_skills.py uninstall --project . --agent claude

# 2) rdetoolkit を上げたあと、新しい版のパックを入れる
VERSION=$(rdetoolkit version)
python -m zipfile -e "rdetoolkit-skills-$VERSION.zip" skills-pack-new
python skills-pack-new/install_skills.py install --pack "rdetoolkit-skills-$VERSION.zip" --project . --agent claude
```

アンインストールは、導入記録の SHA-256 と配置されたファイルを照合します。Skill のファイルが編集・追加・削除されていると、何も消さずに終了コード 1 で止まります。手元の変更を失わないための動作です。

```text
ERROR: modified installed Skill: rdetoolkit-metadata/SKILL.md; preserve changes before uninstalling
```

この場合は、変更を別の場所に退避し、Skill を導入時の状態に戻してからアンインストールし直してください。同じ理由で、プロジェクト独自のルールは Skill のファイルを直接編集せず、プロジェクトの `CLAUDE.md` や `AGENTS.md` に書くことを勧めます。アンインストールは 5 つの Skill と導入記録だけを消し、ほかの Skill はそのまま残します。

## 研究データの扱い

Skills を入れるだけで、研究データや診断内容がクラウドのモデルに送られることはありません。ただし、エージェントがコマンドの出力を読めば、その出力はエージェントが使うモデルに渡ります。Skills はエージェントに次のように指示しています。

- invoice の値、生データ、ファイル名、stack trace、環境変数の値、run report、再現用アーカイブは手元に置く。外部に共有するのは、利用者が明示的に許可し、内容を確認したあとに限る。
- エラーメッセージや値を含まないのは、`report diagnose --json`、`doctor --format json`、`nodes lint --json` の標準出力の JSON だけ。その JSON に含まれる ID やダイジェスト、標準エラー出力は、外に出す前に利用者が確認する。

`report show` や `report explain` のテキスト出力、`job.failed` には、例外のメッセージと入力の値がそのまま入ります。外部のモデルにデータを渡したくない場合は、エージェントの設定と依頼の仕方で、これらを読ませないようにしてください。

## 廃止された Agent Guide

2.0.0rc1 まであった、パッケージ同梱のエージェント向けガイドは削除されました。具体的には、CLI の `agent-guide` コマンド、`rdetoolkit.get_agent_guide()` 関数、パッケージ内の `.agents/` ディレクトリです。パッケージ内に代わりの API はありません。代わりにこのページの Skills パックと、`rdetoolkit nodes list --json` などの探索コマンドを使ってください。

## ドキュメントサイトを AI に読ませる

このドキュメントサイトは、AI ツール向けに次のファイルを公開しています。rdetoolkit は MCP サーバーを提供していません。

- `https://nims-mdpf.github.io/rdetoolkit/llms.txt`: ページの一覧
- `https://nims-mdpf.github.io/rdetoolkit/llms-full.txt`: 全ページの本文
- 各ページの URL の末尾に `.md` を付けた URL: そのページの Markdown

## 次に読むページ

- [AI エージェントで構造化処理を 1 から作る](/rdetoolkit/ai/build-from-scratch): Skills を入れたあと、エージェントと処理を作る流れ
- [AI エージェントで v1 の処理を v2 に置き換える](/rdetoolkit/ai/migrate-v1): 移行用の Skill の使い方
- [v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow): エージェントを使わずに手で作る場合
