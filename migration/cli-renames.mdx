---
title: CLI コマンド名の変更
slug: migration/cli-renames
---

このページは v2.0 で名前が変わった `rdetoolkit` のコマンドと、その置き換え先の一覧です。スクリプト、CI の定義、Dockerfile、README に v1 や 2.0.0rc1 のコマンドを書いている方が対象です。

v2.0 では、CLI が `rdetoolkit <名詞> <動詞>` の形に整理されました(#616)。名前が変わったコマンドは、由来によって扱いが 2 通りに分かれます。

- v1 のリリースにあったコマンドは、v2.0.x では非推奨の別名として動きます。実行すると警告を表示してから、新しいコマンドと同じ処理をします。別名は v2.1 で削除されます。
- v2 のリリース候補版(2.0.0rc1 など)にだけあったコマンドは、別名を残さずに削除しました。古い名前で実行すると、コマンドやオプションがないというエラーになります。

どちらの場合も、早めに新しい名前へ書き換えてください。`rdetoolkit migrate check` を使うと、書き換えが必要な箇所を探せます([古いコマンド名を探す](#find-old-names))。

## 旧名と新名の対応表

| 旧 | 新 | 由来と旧名の扱い |
|---|---|---|
| `gen-config [OUTPUT_DIR] [--template X] [--overwrite]` | `new config [-o DIR] [--preset X] [--force]` | v1。非推奨の別名として動き、v2.1 で削除 |
| `gen-invoice` | `new invoice` | v1。非推奨の別名 |
| `make-excelinvoice` | `new excelinvoice` | v1。非推奨の別名 |
| `csv2graph` | `plot` | v1。非推奨の別名 |
| `artifact --output-archive` | `package -o`(`--output`) | v1。非推奨の別名 |
| `run TARGET`(`module::attr` の形) | `run --legacy TARGET` | v1。`--legacy` なしの `::` の形も実行でき、出力を変えないため警告も出ない。v2.1 で `--legacy` が必須になる |
| `init --processing-template X` | `new processing X` | v2 のリリース候補版のみ。別名なしで削除 |
| `run --flow X` | `run X` | v2 のリリース候補版のみ。削除 |
| `graph REPORT` | `report trace REPORT` | v2 のリリース候補版のみ。削除 |
| `templates list` / `templates describe` | `skeletons list` / `skeletons show` | v2 のリリース候補版のみ。削除 |
| `nodes describe` | `nodes show` | v2 のリリース候補版のみ。削除 |
| `flows describe` | `flows show` | v2 のリリース候補版のみ。削除 |
| `migrate apply --out DIR` | `migrate apply -o DIR`(`--output`) | v2 のリリース候補版のみ。削除 |

`gen-config` は、オプションの名前も変わります。出力先は位置引数ではなく `-o` で、雛形の種類は `--template` ではなく `--preset` で、上書きの許可は `--overwrite` ではなく `--force` で指定します。

v1.6.0 で追加された `agent-guide` コマンドは、名前を変えずに削除しました。代わりのコマンドはありません。AI エージェント向けの手引きは別配布の [Agent Skills](/rdetoolkit/usage/agent_skills) で提供します。

`rdetoolkit init` と `rdetoolkit validate` は名前もオプションも変わりません。

## 非推奨の別名を実行したときの表示

v1 の名前で実行すると、処理の前に標準エラー出力へ 2 行が出ます。1 行目は `Warning: '<旧コマンド>' is deprecated and will be removed in rdetoolkit v2.1.` という警告です。2 行目は `Remediation: use '<新コマンド>' instead ...` で、置き換え先を示します。処理の内容と終了コードは新しいコマンドと同じです。

CI のログにこの警告が出ていたら、そのジョブの定義を書き換える合図です。

## 古いコマンド名を探す [#find-old-names]

`rdetoolkit migrate check` は、v1 のコールバックやハンドラークラスに加えて、名前が変わったコマンドの呼び出しも報告します。探す場所は次のとおりです。

- Python ファイルの文字列リテラル(`subprocess.run(["rdetoolkit", ...])` のような引数のリストを含む)
- `*.sh`、`*.yml`、`*.yaml`、`*.toml`、`*.cfg`、`Makefile`、`Dockerfile`

プロジェクトのルートを渡すと、その下をまとめて調べます。

{/* no-test: the output depends on the reader's own project files */}
```bash
rdetoolkit migrate check .
```

見つかった箇所は 1 か所につき 1 行で `<ファイル>:<行>: renamed CLI command '<旧>' -> use '<新>'` の形で表示されます。v1 の `templates/` ディレクトリが残っている場合も、`<ディレクトリ>/templates: legacy templates/ directory; rename it to template/ (migrate apply does this)` と報告します。何も見つからなくても、見つかっても、終了コードは 0 です。

`migrate check` は報告するだけで、ファイルを書き換えません。見つかった行は上の対応表を見ながら手で直してください。`migrate check` の使い方は [migrate check で移行箇所を探す](/rdetoolkit/migration/migrate-command) にあります。

## 次のステップ

- [コマンドライン](/rdetoolkit/usage/cli): 新しいコマンドの使い方を、作業の流れに沿って説明します。
- [CLI リファレンス](/rdetoolkit/reference/cli): 各コマンドのオプションと終了コードの一覧です。
- [v1 から v2 への移行](/rdetoolkit/migration): コマンド以外に変わったものと、移行の進め方です。
