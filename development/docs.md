---
title: ドキュメント作成方法
slug: development/docs
sidebar:
  label: ドキュメントへの貢献
---

## 目的

このガイドではRDEToolKitのドキュメントを作成・更新する方法を説明します。ドキュメントサイトは[Blume](https://useblume.dev)でビルドし、GitHub Pagesで公開しています。

## 前提条件

ドキュメントを書き始める前に、次を確認してください。

- 開発環境: [開発環境の構築](/rdetoolkit/development#開発環境の構築)が完了済み
- Node.js 22.19以降とuv: サイトのビルドとAPIリファレンスの生成に使います
- Markdown/MDXの知識: 基本的なMarkdownと、MDXでのコンポーネントの書き方
- 多言語対応: 日本語と英語での執筆能力

## 手順

### 1. ドキュメント構造を理解する

#### ディレクトリ構成

```text
docs/
├── blume.config.ts            # サイト設定（i18n、テーマ、公開先など）
├── package.json               # Blumeのバージョンとnpmスクリプト
├── index.mdx                  # トップページ（日本語）
├── (01-getting-started)/      # サイドバーのグループ（URLには現れない）
│   ├── meta.ts                # グループ名
│   └── 03-installation.mdx    # slug: installation
├── (02-concepts)/             # (03-tutorials)/ から (09-adr)/ まで同じ形
├── en/                        # 英語版。日本語版と同じ構成
│   ├── index.mdx
│   └── (01-getting-started)/...
├── img/                       # ページから相対パスで参照する画像
├── public/                    # URLで直接配信するファイル（ロゴ、検索インデックスなど）
└── _api/                      # 生成物（APIリファレンス）。コミットしない
```

#### ファイルとURLの規則

- 日本語版（既定の言語）は`docs/`直下、英語版は`docs/en/`の同じ相対パスに置きます。英語版が無いページは、英語のURLでも日本語版が表示されます。
- `(01-getting-started)`のような括弧付きのフォルダはサイドバーのグループで、URLには含まれません。表示名は同じフォルダの`meta.ts`で、英語の表示名は`en/`側の`meta.ts`で指定します。
- ファイル名の先頭の番号（`03-`）で、サイドバーでの並び順が決まります。
- 各ページのURLはフロントマターの`slug`で決まります。外部からのリンクが切れないように、既存ページの`slug`は変更しないでください。

### 2. ページタイプを決定する

#### 4つのページタイプ

| タイプ | 目的 | 命名例 | 構成要素 |
|--------|------|--------|----------|
| チュートリアル | 体験学習 | `(01-getting-started)/04-quick-start.mdx` | ステップ、期待結果、達成感 |
| ハウツーガイド | 問題解決 | `(01-getting-started)/03-installation.mdx` | 前提条件、手順、確認方法 |
| 概念解説 | 理解促進 | `(02-concepts)/01-eager-execution.mdx` | 背景、主要概念、まとめ |
| 技術リファレンス | 仕様提供 | `(06-reference)/(06-api-core)/05-workflows.mdx` | パラメータ、返り値、例 |

#### ページタイプの選択基準

```mermaid
graph TD
    A[新しいページ] --> B{ユーザーの目的は？}
    B -->|学習したい| C[チュートリアル]
    B -->|問題を解決したい| D[ハウツーガイド]
    B -->|理解を深めたい| E[概念解説]
    B -->|仕様を確認したい| F[技術リファレンス]
```

### 3. 日本語版を作成する

#### 基本テンプレート

ページのタイトルはフロントマターの`title`に書きます。本文はH2（`##`）から始めます。

````mdx title="template.mdx"
---
title: 動詞形のタイトル
slug: user-guide/example
---

## 目的

このページの目的と読者が得られる価値を明確に記述します。

## 前提条件

必要な知識や環境、解決すべき課題を説明します。

## 手順

### サブセクション1

```python title="example.py"
# 重要な行にはコメントを追加
def example_function():
    return "Hello, RDE!"
```

### サブセクション2

:::tip[ヒント]
読者に役立つ追加情報を提供します。
:::

## 次のステップ

- [開発者ガイド](/development) - 開発環境の構築
````

#### 執筆ガイドライン

**構造化された執筆**:
- 箇条書きとテーブルを積極的に使用
- 長い文章を避け、読みやすさを重視
- セクションごとに明確な目的を設定

**`.md`と`.mdx`の使い分け**:
- コールアウト（`:::note`）、タブ、Mermaid、コンポーネントを使うページは`.mdx`にします。
- `.mdx`では`{`と`<`がJSXとして解釈されます。文中で使う場合は`` `{key}` ``のようにコードにするか、`\{`のようにエスケープします。

**コールアウトの書き方**:

```mdx
:::note[補足情報]
追加の説明や背景情報を提供します。
:::

:::tip[実践的なヒント]
効率的な使用方法や便利な機能を紹介します。
:::

:::warning[重要な注意事項]
エラーを避けるための警告や制限事項を説明します。
:::
```

### 4. 英語版を翻訳する

#### 翻訳の原則

- 自然な技術英語: 直訳を避け、英語として自然な表現を使用
- 用語の統一: 専門用語の一貫した翻訳
- 文化的適応: 英語圏の読者に適した説明方法

#### 用語対照表

| 日本語 | 英語 | 備考 |
|--------|------|------|
| 構造化処理 | Structuring process | 中核概念 |
| 設定ファイル | Configuration File | 一般的な用語 |
| 前提条件 | Prerequisites | 標準的な表現 |
| 手順 | Steps / Instructions | 文脈に応じて選択 |
| 確認 | Verification | 結果確認の意味 |

#### 翻訳例

**日本語**:
````markdown
## 手順

### 1. 環境を準備する

以下のコマンドを実行して、必要な依存関係をインストールします：

```bash
pip install rdetoolkit
```
````

**英語**:
````markdown
## Steps

### 1. Prepare Environment

Execute the following command to install required dependencies:

```bash
pip install rdetoolkit
```
````

### 5. 内部リンクを設定する

ページへのリンクは`slug`（URL）で書きます。英語版のページでも同じパスを書けば、Blumeが英語のURLに変換します。

```mdx
<!-- ページへのリンク -->
[設定ファイル](/user-guide/config)

<!-- ページ内の見出しへのリンク -->
[手順](#手順)

<!-- 外部リンク -->
[GitHub Issues](https://github.com/nims-mdpf/rdetoolkit/issues)
```

APIリファレンスのページは`slug`が`rdetoolkit/`で始まり、サイトのベースパス`/rdetoolkit`と同じ文字列になります。そのため`/rdetoolkit/workflows`のように書くと、Blumeがベースパス付きのURLとみなし、公開後にリンクが切れます。APIリファレンスへはページのファイルへの相対リンクで書いてください。

```mdx
[workflows](<../(06-reference)/(06-api-core)/05-workflows.mdx>)
```

画像はページからの相対パスで参照します（例: `![図](../img/overview_workflow.svg)`）。

### 6. サイトをビルドして確認する

`docs/`で以下を実行します。`npm run dev`と`npm run build`はビルドの前にAPIリファレンスを生成して`docs/_api/`に書き出します。

```bash title="terminal"
cd docs
npm ci

# 開発サーバー（日本語版は /rdetoolkit/、英語版は /rdetoolkit/en/）
npm run dev

# 本番と同じビルドとリンクチェック
npm run build
npm run validate
```

## 結果の確認

### 品質チェックリスト

#### 内容の品質

- [ ] 目的が明確に記述されている
- [ ] 箇条書きや表を使い、長い文章を避けている
- [ ] コードブロックにタイトルが付いている
- [ ] 適切なコールアウトが使用されている
- [ ] 「次のステップ」の節がある

#### 多言語対応

- [ ] 日本語版と英語版が同じ相対パスにある
- [ ] 用語が統一されている
- [ ] 言語切り替えで対応するページが開く

#### 技術的品質

- [ ] `npm run build`が成功する
- [ ] `npm run validate`でリンク切れが無い
- [ ] 画像とMermaid図が正しく表示される

プルリクエストでは、CI（`.github/workflows/docs.yml`）が同じビルドとリンクチェックを実行します。日本語の文章はtextlintでも確認してください。

## トラブルシューティング

### よくある問題と解決方法

#### `BLUME_MDX_SYNTAX`でビルドが失敗する

`.mdx`ページの文中に`{`や`<`があります。コードにするか、`\{`、`&lt;`のようにエスケープしてください。

#### `BLUME_BROKEN_LINK`、`BLUME_BROKEN_ANCHOR`が出る

リンク先の`slug`や見出しを確認してください。見出しのIDを固定したいときは、見出しの末尾に`[#id]`を付けます。

#### 英語のサイドバーに日本語が表示される

英語版のページが無く、日本語版が代わりに表示されています。`docs/en/`の同じ相対パスに英語版を追加し、グループ名は`en/`側の`meta.ts`で指定してください。

## 関連情報

- [開発者ガイド](/rdetoolkit/development) - 開発環境の構築
- [コントリビューション](/rdetoolkit/development/contributing) - 貢献の方法
- [Blume公式ドキュメント](https://useblume.dev/docs) - 記法、ナビゲーション、設定の詳細

:::tip[継続的改善]
ドキュメントは継続的に改善していくものです。ユーザーフィードバックを積極的に収集し、定期的に見直しましょう。
:::
