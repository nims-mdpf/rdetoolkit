---
title: migrate check で移行箇所を探す
slug: migration/migrate-command
sidebar:
  label: migrate check
---

`rdetoolkit migrate check` は、v1 の構造化処理のソースを調べて、v2 の flow に書き換えるときに手を入れる行を一覧にするコマンドです。読み取り専用で、ファイルは変更しません。このページでは check の使い方と報告の読み方、v1 の `templates/` ディレクトリを `template/` に改名する手順を説明します。

書き換えそのものは手で行います。書き方は [実装レシピ](/rdetoolkit/migration/recipes) と [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) を参照してください。AI コーディングエージェントに任せる場合は [AI エージェントで v1 の処理を v2 に置き換える](/rdetoolkit/ai/migrate-v1) の手順で進めます。

このページの出力は v2.0.1 で実行したときのものです(絶対パスは短くしています)。

## 例に使う v1 のコード

次の v1 形式のファイルを `legacy.py` とします。ハンドラークラスと、それを呼ぶコールバック、v1 の入口を 1 つのファイルに持っています。

{/* test: legacy-source */}
```python title="legacy.py"
import rdetoolkit.workflows as legacy_workflows


class TextHandler:
    def process(self, srcpaths, resource_paths):
        source = next(srcpaths.inputdata.glob("*.txt"))
        destination = resource_paths.struct / "structured.txt"
        destination.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")


def custom_dataset_function(srcpaths, resource_paths):
    TextHandler().process(srcpaths, resource_paths)


if __name__ == "__main__":
    legacy_workflows.run(custom_dataset_function=custom_dataset_function)
```

## legacy.py を調べる

{/* test: migrate-check */}
```bash
rdetoolkit migrate check legacy.py
```

```text
legacy.py:4: possible old handler class TextHandler
legacy.py:16: custom_dataset_function keyword
```

報告されるのは次の 5 種類です。

- `custom_dataset_function keyword`: `custom_dataset_function=` を渡している呼び出し。
- `possible old handler class <名前>`: `(self, 入力, resource_paths)` の形のメソッドを持つクラス。v1 にはハンドラーの共通基底クラスがないため、形からの推定です。
- `direct RdeOutputResourcePath reference`: `RdeOutputResourcePath` を名前で参照している箇所。
- `renamed CLI command '<旧>' -> use '<新>'`: v2.0 で名前が変わった `rdetoolkit` のコマンド。Python の文字列リテラルと、`*.sh`、`*.yml`、`*.yaml`、`*.toml`、`*.cfg`、`Makefile`、`Dockerfile` から探します。置き換え先は [CLI コマンド名の変更](/rdetoolkit/migration/cli-renames) にあります。
- `legacy templates/ directory; rename it to template/ (migrate apply does this)`: v1 のレイアウトの `templates/` ディレクトリ。下の [templates/ を template/ に改名する](#rename-templates) を参照してください。

引数を省略するとカレントディレクトリを、ディレクトリを渡すとその下を再帰的に調べます。見つかった箇所があってもなくても、終了コードは 0 です。指定したパスがない場合だけ 3 になります。

## 報告の読み方

報告は書き換えるときの目印で、v1 の処理が v2 で動かないという意味ではありません。公開されている v1 のテンプレートで試したところ、`direct RdeOutputResourcePath reference` や `possible old handler class` が報告されたテンプレートも、v1 の入口 `workflows.run(custom_dataset_function=...)` のままなら v2 で動きました。これらは、flow に書き換えるときに変える場所を示しています。v1 の入口のまま使い続けるかどうかは [v1 から v2 への移行](/rdetoolkit/migration) を見て決めてください。

報告された行の書き換え先は次のページにあります。

- `custom_dataset_function keyword` と `possible old handler class`: [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) の「入口とコールバック」と、[実装レシピ](/rdetoolkit/migration/recipes)。
- `direct RdeOutputResourcePath reference`: [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping) の「出力先」。
- `renamed CLI command`: [CLI コマンド名の変更](/rdetoolkit/migration/cli-renames)。

`migrate check` が報告しないものもあります。非推奨になったデコレータ `catch_exception_with_message` の使用は報告されません。置き換え方は [エラーコードの指定](/rdetoolkit/migration/api-mapping#error-codes) を参照してください。

## templates/ を template/ に改名する [#rename-templates]

GA(2.0.1)から、`rdetoolkit init` は `templates/tasksupport/` ではなく `template/tasksupport/` を作ります(#615)。作られるディレクトリ(`container/`、`input/`、`template/`)は、すべて単数形です。v1 で作ったプロジェクトには `templates/tasksupport/` が残っているので、次の手順で改名します。`rdetoolkit init` と `rdetoolkit validate` が表示する `Run 'rdetoolkit migrate apply' to rename templates/ to template/.` という案内も、この手順を指しています。

1. プロジェクトのルートに対して `rdetoolkit migrate check <project>` を実行します。`templates/` が残っていれば、`<project>/templates: legacy templates/ directory; ...` と報告されます。
2. `rdetoolkit migrate apply <project> --no-dry-run -o <出力先>` を実行します。プロジェクトを出力先に複製し、複製の中の `templates/` を `template/` に改名します。`Renamed templates/ to template/ in <出力先>` と表示され、入力のディレクトリは変わりません。

改名について、次の点に注意してください。

- 報告と改名の対象は、渡したディレクトリの直下に `templates/tasksupport/` がある場合だけです。`templates/<種類>/tasksupport/` のように、装置や形式ごとにディレクトリを分けた構成は報告されず、`migrate apply` も `templates/` を改名せずにそのまま複製します。この構成のディレクトリは手で整理してください。
- 出力先にはプロジェクト全体が複製されます。複製の中の Python ファイルは書き換えられることがあるので、改名だけを取り込むときは出力先の `template/` を使ってください。`templates/` を手で `template/` に改名してもかまいません。
- `templates/` と `template/` の両方がある場合、`migrate apply` は終了コード 3 で止まり、両者をマージしません。残したいファイルを `template/` へ移し、`templates/` を削除してから、もう一度実行してください。
- 出力先がすでにある場合や、出力先が入力のディレクトリの中にある場合も、何も書かずに終了コード 3 で止まります。
- 移行するまでの間、`rdetoolkit validate all` は、`template/tasksupport/` がなければ `templates/tasksupport/` を読み、`deprecated_layout` の警告を出します。この警告は終了コードを変えませんが、`--strict` を付けると失敗になります。
- `templates/tasksupport/` があるディレクトリで `rdetoolkit init` を実行すると、`template/` は作られず、`migrate apply` を案内する警告が表示されます。
- ファイルの中に書かれたパスは変わりません。`pyproject.toml` の `[tool.rdetoolkit.init]` や、スキーマを `templates/tasksupport/` へコピーする CI のスクリプトなど、ご自身で書いたパスは手で書き換えてください。
- スクリプトや CI の定義に書かれた古いコマンド名も書き換わりません。`migrate check` が報告した行を、[CLI コマンド名の変更](/rdetoolkit/migration/cli-renames) の表を見て直してください。

## 次のステップ

- [実装レシピ](/rdetoolkit/migration/recipes): よくある処理を v2 の flow で書いた、そのまま動く例です。
- [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping): 報告された行を書き換えるときの対応表です。
- [v1 と結果が変わるケース](/rdetoolkit/migration/differences): 書き換えた後に、出力やエラーコードが v1 と変わるケースを確認します。
- [CLI コマンド名の変更](/rdetoolkit/migration/cli-renames): `migrate check` が報告した古いコマンド名の置き換え先です。
- [AI エージェントで v1 の処理を v2 に置き換える](/rdetoolkit/ai/migrate-v1): check の一覧をもとに、エージェントと書き換えを進める手順です。
