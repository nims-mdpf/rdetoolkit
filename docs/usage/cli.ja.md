# コマンドライン機能について

## 概要

RDEToolKitは、RDE構造化処理の開発ワークフロー全体を支援するコマンドラインインターフェースを提供します。プロジェクトの作成、設定ファイルやインボイスの生成、検証、構造化処理の実行、実行結果の確認、提出用アーカイブの作成までをサポートします。

コマンドは `rdetoolkit <名詞> <動詞>` の形式です(例: `rdetoolkit new config`、`rdetoolkit report show`)。典型的なプロジェクトでは `init` → `new config` → `validate all` → `run` → `package` の順に実行します。

!!! tip "各コマンドのヘルプ"
    すべてのコマンドの `--help` に、入力、出力と副作用、使用例、終了コードが記載されています。`rdetoolkit --help` でグループ化されたコマンド一覧を、`rdetoolkit <コマンド> --help`(例: `rdetoolkit new config --help`)で個々のコマンドの詳細を確認できます。このページは概要であり、インストールしているバージョンの正確な仕様は `--help` を参照してください。

## 前提条件

- Python 3.10以上
- rdetoolkitパッケージのインストール

## コマンド一覧

`rdetoolkit --help` はコマンドを次のパネルに分けて表示します。

| パネル | コマンド | 用途 |
| ------ | -------- | ---- |
| Scaffold | `init` | プロジェクトの雛形を作成 |
| Generate | `new config`、`new invoice`、`new excelinvoice`、`new processing`、`plot` | プロジェクトファイルやグラフを生成 |
| Validate | `validate invoice`、`validate invoice-schema`、`validate metadata`、`validate metadata-def`、`validate all`、`doctor` | RDEのスキーマとデータファイルを検証し、プロジェクトを実行できるか確認 |
| Run | `run`、`test` | 構造化処理を実行(v2 flow、または `--legacy` で v1 のデータセット関数)、プロジェクトの pytest テストを実行 |
| Inspect | `report show`、`report trace`、`report diagnose`、`report explain`、`nodes list/show/lint`、`flows list/show`、`skeletons list/show`、`formats list` | 実行レポートの確認と登録済みコンポーネントの一覧 |
| Package | `package`、`repro export`、`repro import`、`repro inspect`、`repro to-pytest` | 提出用アーカイブの作成、実行の書き出し・確認・再取り込み、記録した実行からの回帰テスト生成 |
| Migrate | `migrate check`、`migrate apply` | v2 移行が必要な v1 コードと CLI 呼び出しの検出・変換 |
| Info | `version` | インストール済みバージョンの表示 |
| Deprecated (removed in v2.1) | v1 のコマンド名 | 警告を表示する別名として残っています。[v2.0 でのコマンド名の変更](#renamed-commands)を参照してください |

## 利用可能なコマンド

### init: スタートアッププロジェクトの作成

カレントディレクトリにRDE構造化処理のスタートアッププロジェクトを作成します。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit init [PATHオプション]
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit init [PATHオプション]
    ```

以下のディレクトリとファイル群が生成されます。

```shell
container
├── data
│   ├── inputdata
│   ├── invoice
│   │   └── invoice.json
│   └── tasksupport
│       ├── invoice.schema.json
│       └── metadata-def.json
├── main.py
├── modules
├── requirements.txt
└── Dockerfile
```

`container/` と同じ階層に `input/`(`inputdata/`、`invoice/invoice.json`)と `template/tasksupport/` も作成されます。

各ファイルの説明は以下の通りです。

- **requirements.txt**: 構造化プログラム構築で使用したいPythonパッケージを追加してください。必要に応じて`pip install`を実行してください。
- **modules**: 構造化処理で使用したいプログラムを格納してください。
- **main.py**: 構造化プログラムの起動処理を定義
- **data/inputdata**: 構造化処理対象データファイルを配置してください。
- **data/invoice**: ローカル実行させるためには空ファイルでも必要になります。
- **data/tasksupport**: 構造化処理の補助するファイル群を配置してください。

!!! tip "ファイル上書きについて"
    すでに存在するファイルは残されます(`Skip: ... already exists.` と表示)。上書きはされません。

!!! note "スケルトンから処理コードを生成する"
    登録済みの処理スケルトンから `processing.py`、`main.py`、サンプルテストを生成するには [`new processing`](#new-processing) を使用します。

#### テンプレートを用いた初期化

`--template <path>` を付けると独自のスタータープロジェクトを流用できます。指定できるのは以下のいずれかです。

- `pyproject.toml` または `rdeconfig.yaml` / `rdeconfig.yml` そのもの
- 上記ファイルが格納されたディレクトリ（`--template .` ならカレントディレクトリ内の `pyproject.toml` を優先）

設定ファイルには `[tool.rdetoolkit.init]`（pyproject）または `init`（rdeconfig）セクションを追加し、コピー元を記述します。

```toml
[tool.rdetoolkit.init]
entry_point = "tpl/main.py"
modules = "tpl/modules"
tasksupport = "tpl/tasksupport"
inputdata = "tpl/inputdata"
```

キーの意味:

- `entry_point`: `container/main.py` としてコピーされるファイル。
- `modules`: `container/modules/` 配下に展開されるファイルまたはディレクトリ。
- `tasksupport`: `container/data/tasksupport/` と `template/tasksupport/` の両方へ複製されるファイル/ディレクトリ。
- `inputdata`: `container/data/inputdata/` と `input/inputdata/` に展開されるディレクトリ。

相対パスは設定ファイルが置かれたディレクトリから解決されるため、テンプレート用リポジトリを別環境でも共有できます。

#### PATHオプションで直接コピー元を指定する

設定ファイルにパスを書きたくない場合は、`--template` なしで次のPATHオプションを渡せます（複数併用可）。指定したパスは初期化に使われ、存在する `pyproject.toml` / `rdeconfig.yaml(yml)` があれば上書き追記されます（無ければ `pyproject.toml` を新規作成）。

| オプション        | 役割・コピー先                                                                              |
| ----------------- | ------------------------------------------------------------------------------------------- |
| `--entry-point`   | `container/main.py` としてコピー（ファイル限定）                                            |
| `--modules`       | `container/modules/` 以下にコピー（ファイル/ディレクトリ対応）                              |
| `--tasksupport`   | `container/data/tasksupport/` と `template/tasksupport/` の両方にコピー（ファイル/ディレクトリ対応） |
| `--inputdata`     | `container/data/inputdata/` と `input/inputdata/` にコピー（ディレクトリ推奨）              |
| `--other` (複数可) | `container/` 以下に任意のファイル/ディレクトリをコピー                                      |

相対パスはカレントディレクトリ基準で保存されます。CLIオプションで渡したパスが設定ファイルより優先されます。

##### CLI出力例（PATHオプション使用時）

以下のように `tpl/` 配下にテンプレートを置き、PATHオプションを付けて実行した場合の出力例です。

```shell
python3 -m rdetoolkit init \
  --entry-point tpl/custom_main.py \
  --modules tpl/modules \
  --tasksupport tpl/tasksupport \
  --inputdata tpl/inputdata \
  --other tpl/extra.txt --other tpl/extras
```

出力（パスは実行環境に依存します）:

```
Ready to develop a structured program for RDE.
Created from template: /private/tmp/rdt-init-check/container/main.py
Created: /private/tmp/rdt-init-check/container/requirements.txt
Created: /private/tmp/rdt-init-check/container/Dockerfile
Populated /private/tmp/rdt-init-check/container/modules from template directory: /private/tmp/rdt-init-check/tpl/modules
Created: /private/tmp/rdt-init-check/container/data/invoice/invoice.json
Populated /private/tmp/rdt-init-check/container/data/tasksupport from template directory: /private/tmp/rdt-init-check/tpl/tasksupport
Populated /private/tmp/rdt-init-check/template/tasksupport from template directory: /private/tmp/rdt-init-check/tpl/tasksupport
Populated /private/tmp/rdt-init-check/container/data/inputdata from template directory: /private/tmp/rdt-init-check/tpl/inputdata
Populated /private/tmp/rdt-init-check/input/inputdata from template directory: /private/tmp/rdt-init-check/tpl/inputdata
Copied template file /private/tmp/rdt-init-check/tpl/extra.txt into /private/tmp/rdt-init-check/container
Populated /private/tmp/rdt-init-check/container/extras from template directory: /private/tmp/rdt-init-check/tpl/extras
Created: /private/tmp/rdt-init-check/input/invoice/invoice.json
```

処理後、`pyproject.toml`（または既存の`rdeconfig.yaml`）に `[tool.rdetoolkit.init]` が追記され、渡したパスが相対パスで保存されます。

### new config: rdeconfig.yamlの生成 { #new-config }

用意されているプリセット、または対話形式の質問に基づいて`rdeconfig.yaml`を生成します。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit new config [-o <出力ディレクトリ>] [--preset <preset>] [--force] [--lang <en|ja>]
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit new config [-o <出力ディレクトリ>] [--preset <preset>] [--force] [--lang <en|ja>]
    ```

利用できるプリセットは以下の通りです。

- `minimal`（デフォルト）: システム設定とトレースバック設定のみを含む最小構成。
- `full`: `multidata_tile`設定を含む完全なテンプレート。
- `multitile`: `extended_mode: "MultiDataTile"`を有効化したテンプレート。
- `rdeformat`: `extended_mode: "rdeformat"`を有効化したテンプレート。
- `smarttable`: SmartTable設定を追加し、`save_table_file: false`を設定。
- `interactive`: 対話形式で各設定項目を確認。`--lang ja`で日本語プロンプトに切り替え可能。

#### オプション

| オプション       | 説明                                                                                                  | 必須 |
| ---------------- | ----------------------------------------------------------------------------------------------------- | ---- |
| -o(--output)     | `rdeconfig.yaml`を出力するディレクトリ。省略時はカレントディレクトリ。存在しなければ作成されます。    | -    |
| --preset         | プリセット名（`minimal`, `full`, `multitile`, `rdeformat`, `smarttable`, `interactive`）。デフォルト: `minimal` | -    |
| --force          | 既存の`rdeconfig.yaml`がある場合に確認なしで置き換えます。未指定なら既存時のみ確認を表示します。     | -    |
| --lang           | プロンプトの言語（`en` または `ja`）。`--preset interactive`選択時のみ利用できます。デフォルト: `en`  | -    |

#### 使用例

```bash title="カレントディレクトリにデフォルト(minimal)プリセットで生成"
python3 -m rdetoolkit new config
```

```bash title="MultiDataTileプリセットをtasksupportディレクトリに生成"
python3 -m rdetoolkit new config --preset multitile -o container/data/tasksupport
```

```bash title="日本語の対話形式で生成し、既存ファイルを置き換え"
python3 -m rdetoolkit new config --preset interactive --lang ja --force
```

!!! tip "インタラクティブモード"
    `--preset interactive`を指定すると、システム設定、MultiDataTile設定、SmartTable設定、トレースバック設定について
    対話形式で質問されます。回答は`rdeconfig.yaml`に反映され、プロジェクト開始時から整合した初期値を共有できます。

終了コード: `0` 成功、`1` 書き込みの失敗または上書きを拒否した場合、`2` コマンドラインが不正。

### new invoice: invoice.jsonの生成

`invoice.schema.json`から`invoice.json`を自動生成します。スキーマ定義に基づいてデフォルト値を設定し、生成後に自動検証を行います。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit new invoice <invoice.schema.json path> [OPTIONS]
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit new invoice <invoice.schema.json path> [OPTIONS]
    ```

#### オプション

| オプション | 説明 | 必須 |
| ---------- | ---- | ---- |
| -o(--output) | 出力ファイルパス。省略時はカレントディレクトリに`invoice.json`を作成。親ディレクトリは作成され、既存ファイルは上書きされます | - |
| --fill-defaults/--no-fill-defaults | デフォルト値を埋めるかどうか（デフォルト: 有効） | - |
| --required-only | 必須フィールドのみを含める | - |
| --format | 出力フォーマット（`pretty`または`compact`）。デフォルト: `pretty` | - |

#### 使用例

```bash title="基本的な使用"
python3 -m rdetoolkit new invoice tasksupport/invoice.schema.json
```

```bash title="出力先を指定"
python3 -m rdetoolkit new invoice tasksupport/invoice.schema.json -o container/data/invoice/invoice.json
```

```bash title="必須フィールドのみ、コンパクトフォーマット"
python3 -m rdetoolkit new invoice tasksupport/invoice.schema.json --required-only --format compact
```

#### デフォルト値の優先順位

1. スキーマの`default`フィールド
2. スキーマの`examples`配列の最初の値
3. 型ベースのデフォルト値: string→`""`、number→`0.0`、integer→`0`、boolean→`false`

!!! tip "詳細なAPIドキュメント"
    プログラムからの使用方法については、[Invoice Generator API](../rdetoolkit/cmd/gen_invoice.md)を参照してください。

終了コード: `0` 成功、`1` スキーマを読めない、またはインボイスを書き込めない場合、`2` コマンドラインが不正。

### new excelinvoice: ExcelInvoiceの生成

`invoice.schema.json`からExcelインボイス(`*_excel_invoice.xlsx`)を生成します。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit new excelinvoice <invoice.schema.json path> -o <save file path> -m <file or folder>
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit new excelinvoice <invoice.schema.json path> -o <save file path> -m <file or folder>
    ```

#### オプション

| オプション   | 説明                                                                                     | 必須 |
| ------------ | ---------------------------------------------------------------------------------------- | ---- |
| -o(--output) | 出力ファイルパス。ファイル名の末尾は`_excel_invoice.xlsx`にすること。既存ファイルは上書きされます。 | -    |
| -m(--mode)   | 登録モードの選択。ファイルモード`file`（デフォルト、1ファイル1行）かフォルダモード`folder`（1フォルダ1行）を選択可能。 | -    |

!!! tip "デフォルト出力"
    `-o`を指定しない場合は、`template_excel_invoice.xlsx`というファイル名で、実行ディレクトリ配下に作成されます。

終了コード: `0` 成功、`1` スキーマが不正、ファイル名が誤っている、または書き込みに失敗した場合、`2` コマンドラインが不正。

### new processing: スケルトンから処理コードを生成 { #new-processing }

登録済みの処理スケルトン(`ProcessingTemplate` のサブクラス)から `processing.py`、`main.py`、サンプルテスト(`tests/test_processing.py`)を生成します。生成された TODO slot を実装したら、[`run`](#run) で実行します。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit new processing <skeleton> [--module <module>] [-o <出力ディレクトリ>] [--force]
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit new processing <skeleton> [--module <module>] [-o <出力ディレクトリ>] [--force]
    ```

| オプション / 引数 | 説明 | 必須 |
| ----------------- | ---- | ---- |
| SKELETON | `rdetoolkit skeletons list` が表示するスケルトン id、または一意に決まるクラス名 | ○ |
| --module | 検索前にスケルトンを宣言したモジュールを import します(複数指定可)。省略時はカレントディレクトリの `*.py`、その `modules/` パッケージ、インストール済みプラグインから探します | - |
| -o(--output) | 生成ファイルの出力先ディレクトリ。デフォルト: カレントディレクトリ | - |
| --force | 既存の生成ファイルを上書きします。未指定でいずれかが存在する場合は拒否します(終了コード `3`) | - |

```bash title="modules/skeletons.py で宣言したスケルトンからコードを生成"
python3 -m rdetoolkit new processing XrdTemplate --module modules.skeletons
```

終了コード: `0` 成功、`2` コマンドラインが不正、`3` 未知のスケルトン、モジュールの import 失敗、または出力ファイルが既に存在する場合。

### validate: RDEファイルの検証

CI/CD統合のための標準化された終了コードを使用して、RDE関連ファイルを検証します。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit validate <サブコマンド> [OPTIONS]
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit validate <サブコマンド> [OPTIONS]
    ```

#### 利用可能なサブコマンド

| サブコマンド | 説明 |
|------------|-------------|
| `invoice-schema` | インボイススキーマJSONの構造を検証 |
| `metadata-def` | メタデータ定義JSONの構造を検証 |
| `invoice` | invoice.jsonをスキーマに対して検証 |
| `metadata` | metadata.jsonをmetadata-def.jsonに対して検証 |
| `all` | プロジェクト内のすべての標準RDEファイルを検出して検証 |

#### 終了コード

すべてのvalidateサブコマンドは標準化された終了コードを返します：

| 終了コード | ステータス | 説明 |
|-----------|--------|-------------|
| 0 | 成功 | すべてのバリデーションが成功 |
| 1 | バリデーション失敗 | データまたはスキーマのエラーが見つかった(`--strict` 指定時は警告も含む) |
| 2 | 使用エラー | 無効な引数またはファイル不足 |

#### 使用例

```bash title="インボイススキーマの検証"
python3 -m rdetoolkit validate invoice-schema tasksupport/invoice.schema.json
```

```bash title="プロジェクト内のすべてのファイルを検証"
python3 -m rdetoolkit validate all ./rde-project
```

```bash title="CI/CD統合の例"
python3 -m rdetoolkit validate all ./rde-project --strict --require-files
if [ $? -ne 0 ]; then
    echo "バリデーション失敗"
    exit 1
fi
```

既定では、標準ファイルが 1 つも見つからなくても終了コード `0` です。`--require-files` を付けると、これを検証失敗(終了コード `1`、エラー種別 `no_target_files`)として探索したディレクトリを表示するため、何も検証せずに CI が成功することはありません。`--strict` は警告を失敗扱いにします。CI では両方を指定してください。

!!! tip "詳細なドキュメント"
    CI/CD統合例を含む包括的なバリデーションドキュメントについては、[バリデーション機能](validation.ja.md)を参照してください。

### doctor: プロジェクトを実行できるかの確認

入力ファイル、設定、モード、invoice とメタデータの定義を、Runner 自身の validate-only の事前検証で確認します。事前検証は入力の一時コピーに対して実行します。`--ref pkg.mod:callable` を指定すると flow を import し、Runner が引数を注入できるかも確認します。`--module NAME`(複数指定可)を指定するとプロジェクトのモジュールを import し、`rdetoolkit nodes lint` の指摘(チェック `nodes.lint`。例: ノード ID 重複の E2001)を追加します。doctor は flow も `prepare=` フックも呼び出さず、プロジェクトには何も書き込みません。モジュールを import するのは `--ref` または `--module` で指定した場合だけです。

これは静的なチェックだけです。flow は実行しないため、doctor が合格しても処理が成功するとは限りません。テキスト出力では 2 行目にその旨を表示し、JSON には `"flow_executed": false` が含まれます。

```bash title="flow を含めてプロジェクトを事前確認し、JSON で出力"
python3 -m rdetoolkit doctor --format json --ref modules.processing:pipeline
```

```bash title="CI での形式: 警告も失敗扱いにし、プロジェクトのノードを lint する"
python3 -m rdetoolkit doctor --strict --module modules.processing
```

必須の入力(`inputdata/`、`invoice/invoice.json`、`tasksupport/invoice.schema.json`)が無い場合は常に失敗します。`inputdata/` にファイルが 1 つも無い場合は警告 `NoInputFiles`(チェック `inputs.files`)です。invoice だけの登録は有効ですが、処理される入力はありません。`--strict` を付けるとすべての警告が失敗になり、`validate all --strict --require-files` と同じ扱いになります。JSON には `"strict"` も出力されます。

終了コード: `0` 合格(`--strict` なしでは警告は可)、`1` 失敗したチェックあり、または `--strict` 指定時に警告あり、`2` コマンドラインが不正、`3` `PROJECT_DIR` がディレクトリでない、または `--format` が `text`/`json` 以外。JSON の形式と各チェックの内容は[診断コマンド (JSON)](diagnostics.ja.md)を参照してください。

### run: 構造化処理の実行 { #run }

プロジェクトのルートで構造化処理を実行します。Runner は `data/inputdata`、`data/invoice`、`data/tasksupport` を読み、`rdeconfig.yaml` を探して、すべてのタイルを処理します。

=== "Unix/macOS"

    ```shell
    # v2 flow(flow 関数または ProcessingTemplate のサブクラス)
    python3 -m rdetoolkit run <pkg.mod:callable> [--config <overrides.yaml>] [--validate-only]
    # v1 のデータセット関数 def f(srcpaths, resource_paths)
    python3 -m rdetoolkit run --legacy <module_or_file::attr>
    ```

=== "Windows"

    ```powershell
    # v2 flow(flow 関数または ProcessingTemplate のサブクラス)
    py -m rdetoolkit run <pkg.mod:callable> [--config <overrides.yaml>] [--validate-only]
    # v1 のデータセット関数 def f(srcpaths, resource_paths)
    py -m rdetoolkit run --legacy <module_or_file::attr>
    ```

| オプション / 引数 | 説明 |
| ----------------- | ---- |
| REF | v2 flow を指す `pkg.mod:callable`(カレントディレクトリは import 可能)、または `--legacy` 付きの `module_or_file::attr` |
| --legacy | v1 のデータセット関数(`workflows.run(custom_dataset_function=...)` に渡していた関数)を実行 |
| --config | 検出した `rdeconfig.yaml` に重ねる YAML の上書き設定(v2 flow のみ) |
| --validate-only | flow を呼ばずに設定、モード、インボイスだけを検証(v2 flow のみ)。ExcelInvoice / SmartTable モードでは行がインボイスを補うため、インボイスのファイルとスキーマだけを検証します。出力は書き込みません |
| --explain | `--validate-only` と併用。実行による検証の代わりに、現在の入力 snapshot を説明します。選択されたモードと理由、タイル計画、成果物 stage、設定の読み込み元、マジック変数プレビュー、グラフ入力プレビュー、警告を表示します。flow のモジュールは import せず、`prepare=` も flow も呼ばず、何も書き込みません |
| --format | `text`(既定)または `json`。`--explain` 指定時のみ。JSON はリポジトリに含まれるスキーマ `rdetoolkit/static/registration-explain.schema.json`(`schema_version` は `"1"`)に従い、キーをソートして出力するため、同じ入力なら繰り返し実行しても同一のバイト列になります。失敗時は stdout に `{"status": "failed", "error": ...}` を 1 つだけ出力し、終了コード 1 で終了します |

出力: `data/` 配下の RDE 出力ツリー(`structured/`、`meta/`、`raw/`、画像、`logs/`、失敗時は `job.failed`)。v2 の実行は実行レポートの JSON を表示し、`data/logs/run_report_<run_id>.json` として保存します。v1 の実行は従来のステータス JSON を表示します。

```bash title="v2 flow を実行"
python3 -m rdetoolkit run modules.processing:pipeline
```

```bash title="v1 のデータセット関数を実行"
python3 -m rdetoolkit run --legacy main.py::dataset
```

!!! note "--legacy なしの v1 形式"
    v2.0.x では、`--legacy` を付けない `module_or_file::attr` 形式の参照も v1 のデータセット関数として実行されます(出力を変えないため警告も出ません)。v2.1 からは `--legacy` が必須になるため、今のうちに付けてください。

| 終了コード | 説明 |
|-----------|------|
| 0 | すべてのタイルが成功(または `--validate-only` の検証が成功) |
| 1 | 実行が失敗(または検証が失敗) |
| 2 | 部分成功: 一部のタイルが失敗(未知のオプションなどパーサーのエラーでも使用) |
| 3 | REF が不正、flow を解決できない、`--config` を読めない、または `--legacy` に適用できないオプションを指定 |

```bash title="flow を実行せずに登録計画を JSON で説明する"
python3 -m rdetoolkit run modules.processing:pipeline --validate-only --explain --format json
```

`graph_preview` セクションは、各タイルの `.csv` と `.tsv` の入力ごとに、Graph Engine の組み込みの表形式判定がどう読むかを示します。`detected` は選ばれた reader(`standard`、`noheader`、`transpose`、`meta_block`)、`ambiguous` はすべての候補とその確信度・根拠(判定用のサンプルを解析できない場合、たとえば CR のみの改行では理由 `sample_not_parseable`)、`unreadable` は空または読めないファイルです。文字コード、区切り文字、列数、データ行数も示します。列名とセルの値は出力しません。実行時にだけ展開される archive 内の入力(SmartTable、ExcelInvoice、RDEFormat)は `skipped` となり、ほかに表形式の入力がなければセクションは `deferred` になります。reader プラグイン、flow 側のプロット設定、描画は確認しないため、`ambiguous` のファイルは `csv_format=<id>` または `--csv-format <id>` で reader を指定してください。

### test: プロジェクトの pytest テストの実行

`rdetoolkit test [PATH] [PYTEST_ARGS]...` は、同じインタプリタ・カレントディレクトリで `python -m pytest` を実行し、引数をすべてそのまま渡して、pytest の終了コードで終了します。`rde_runner` または `rde_run` フィクスチャを使ったテストが失敗すると、残された実行ごとのデータルート、実行レポート、診断ファイル、`job.failed` を示す `rdetoolkit: retained runs` セクションも表示します。`pytest` そのものと完全に等価で、CI では引き続き `pytest` の利用を推奨します。pytest は rdetoolkit と一緒にはインストールされません: `pip install "rdetoolkit[testing]"`。詳しくは[構造化処理のテスト](testing.ja.md#rdetoolkit-test)を参照してください。

```bash title="最初の失敗で止めてプロジェクトのテストを実行"
python3 -m rdetoolkit test tests/ -k xrd -x
```

rdetoolkit 自身が読むオプションを pytest に渡すには、先頭に `--` を置きます: `rdetoolkit test -- --help`。

終了コードは pytest のものです: `0` 収集したテストがすべて成功、`1` 失敗したテストあり、`2` pytest が未インストール(インストール方法を表示)または実行の中断、`3` pytest の内部エラー、`4` pytest がコマンドラインを拒否、`5` テストが 1 件も収集されなかった。

### report show / report trace / report diagnose / report explain: 実行レポートの確認

`rdetoolkit run` が `data/logs/` に書き出す実行レポート(`run_report_<run_id>.json`)を読みます。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit report show <run_report.json>
    python3 -m rdetoolkit report trace <run_report.json> [--format json|mermaid|html]
    python3 -m rdetoolkit report diagnose <run_report.json> [--json] [--fail-on-error]
    python3 -m rdetoolkit report explain <run_report.json> [--format text|json] [--iteration N] [--full-traceback]
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit report show <run_report.json>
    py -m rdetoolkit report trace <run_report.json> [--format json|mermaid|html]
    py -m rdetoolkit report diagnose <run_report.json> [--json] [--fail-on-error]
    py -m rdetoolkit report explain <run_report.json> [--format text|json] [--iteration N] [--full-traceback]
    ```

- `report show` は run id、ステータス、反復回数、失敗した node 呼び出しごとの `failed` 行、設定されていればエラーメッセージを表示します。
- `report trace` はレポートに記録された Call Sequence(実行順の node 呼び出し一覧。call id、親 flow、ステータス、引数のプレビュー)を描画します。これは呼び出しログであり、データの依存関係は描きません。`--format` で `json`(デフォルト)、`mermaid`(シーケンス図)、`html`(単体の HTML ページ)を選びます。結果は標準出力に出るので、ファイルに保存する場合はリダイレクトしてください。
- `report diagnose` は記録された失敗ごとに、反復番号、node id、call id、カタログのコード、対処方法を表示します。あわせて、レポートの隣にある `iterations/` の詳細ファイルとイベントログが同じ実行のものかを確認します。例外のメッセージや引数のプレビューは表示しません。`--json` を付けると[診断結果の JSON](diagnostics.ja.md)を出力します。レポートを診断できれば、実行が失敗していても終了コードは `0` です。`--fail-on-error` を付けると、失敗の記録がある場合に `1` で終了します。
- `report explain` は 1 回の実行が失敗した理由(フェーズ、タイル、node、例外、ソースの位置、対処方法)を示します。レポートの隣にある[失敗の診断ファイル](diagnostics.ja.md#failure-diagnostics-file) `diagnostics_<run_id>.json` を読み、それがない場合(古い実行、レポートだけをコピーした場合)はレポートだけから説明し、診断情報がないことを明示します。成功した実行には原因を付けません。`--iteration N` でタイル `N` だけを説明し、`--full-traceback` で記録されたすべてのフレーム(ファイル、行、関数)を追加します。テキスト出力には記録された例外メッセージが含まれます。`--format json` は[診断結果の JSON](diagnostics.ja.md#report-explain) を出力し、実行時の文字列はコピーしません。ファイルは何も書きません。

```bash title="Call Sequence を HTML ページとして保存"
python3 -m rdetoolkit report trace data/logs/run_report_<id>.json --format html > trace.html
```

```bash title="失敗した実行を JSON で説明"
python3 -m rdetoolkit report explain data/logs/run_report_<id>.json --format json
```

終了コード: `0` 成功(`report explain` では実行自体が失敗した場合も含む)、`1` `report diagnose --fail-on-error` で失敗の記録あり、`2` コマンドラインが不正、`3` レポートファイルが存在しないか不正(`report trace` と `report explain` では未知の `--format`、`report explain` ではレポートにない `--iteration` も含む)。

### plot: CSVからグラフを描画

CSVファイルからグラフ(PNG、必要に応じてインタラクティブな HTML)を描画します。オプションは Python の `csv2graph()` API と同じです。すべてのオプションは[csvをグラフ化する](structured_process/csv2graph.ja.md)と[サンプル集](structured_process/csv2graph_samples.ja.md)を参照してください。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit plot <csv path> [OPTIONS]
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit plot <csv path> [OPTIONS]
    ```

```bash title="重ね描きと系列ごとの PNG を data/other_image に出力"
python3 -m rdetoolkit plot sample.csv -o data/other_image --title 'XRD pattern'
```

v2 で追加されたオプション:

| オプション | 説明 |
| ---------- | ---- |
| `--csv-format auto` | ファイル先頭の標本(最大 64 KiB・50 行)を読み取り専用で調べ、形式・文字コード・区切り文字を判定します。判断できないファイルは推測せず、候補とその根拠を示すエラーになります。`--csv-format` には `meta_block` や、エントリーポイント `rdetoolkit.graph.readers` でインストールされた読み取りの ID も指定できます。既定は従来どおり `standard` です |
| `--detect` | `--csv-format auto` の判定結果(選ばれる読み取り、根拠、列名、行数)を表示し、描画せずに終了コード `0` で終了します |
| `--xmin`、`--xmax`、`--ymin`、`--ymax` | 軸範囲の片側だけを指定します。もう一方は自動のままです。同じ軸で `--xlim`/`--ylim` と併用した場合や、不正な値(有限でない値、等しい上下限、対数軸での `<= 0`)は使用法エラー(終了コード `2`)です |

受け付けられない依頼(不正な `--mode`、`--mode individual` と `--no-individual` の併用、不正な軸範囲)は、ファイルを書き込む前に失敗します。このコマンドの土台となる Python API は [Graph Engine](structured_process/graph_engine.ja.md) を参照してください。

終了コード: `0` 成功、`1` CSV を読めない、または描画できない場合、`2` コマンドラインが不正。

### nodes / flows / skeletons / formats: 登録済みコンポーネントの一覧

現在の環境に登録されているものを一覧・表示します。`--module <module>`(複数指定可)で先にプロジェクトのモジュールを import し、`--json` で機械可読な出力にできます。

| コマンド | 説明 |
| -------- | ---- |
| `rdetoolkit nodes list` | 登録済み node id の一覧(`--plugin` で検出したプラグインの node のみ) |
| `rdetoolkit nodes show <node id>` | 1 つの node の id、バージョン、タグ、入出力スキーマを表示 |
| `rdetoolkit nodes lint` | 実行や再現性を損なう問題(id の重複や不安定な id、型注釈の欠落など)を node と flow について検査 |
| `rdetoolkit flows list` | 登録済み flow id の一覧 |
| `rdetoolkit flows show <flow id>` | 1 つの flow の id、バージョン、シグネチャを表示 |
| `rdetoolkit skeletons list` | 登録済みの処理スケルトン(`ProcessingTemplate` のサブクラス)の一覧 |
| `rdetoolkit skeletons show <skeleton>` | 1 つのスケルトンの id、slot、slot のシグネチャを表示 |
| `rdetoolkit formats list` | インストール済みプラグインが宣言するファイル形式ハンドラーの一覧 |

```bash title="プロジェクトのモジュールに含まれる node を一覧"
python3 -m rdetoolkit nodes list --module modules.processing
```

`nodes lint --json` は、検出結果をテキストではなく[診断結果の JSON](diagnostics.ja.md)で出力します。終了コードは同じです。

終了コード: `0` 成功、`2` コマンドラインが不正、`3` 未知の id、import に失敗したモジュール、または(`nodes lint` で)違反の検出。

### package: RDE提出用アーカイブの作成

RDEに提出するためのアーカイブ（.zip）を作成します。指定したソースディレクトリを圧縮し、除外パターンに一致するディレクトリを除外します。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit package --source-dir <ソースディレクトリ> --output <出力アーカイブファイル> --exclude <除外パターン>
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit package --source-dir <ソースディレクトリ> --output <出力アーカイブファイル> --exclude <除外パターン>
    ```

#### オプション

| オプション           | 説明                                                                            | 必須 |
| -------------------- | ------------------------------------------------------------------------------- | ---- |
| -s(--source-dir)     | 圧縮・スキャン対象のソースディレクトリ(通常は `container/`)                    | ○    |
| -o(--output)         | 出力アーカイブファイル（例：rde_submission.zip）。名前は `.zip` で終わる必要があり、既存ファイルは置き換えられます | -    |
| -e(--exclude)        | ソースディレクトリからの相対パスに対して検索する正規表現(複数指定可)。`-e` を指定しない場合は、隠しエントリ(`.git`、`.env`、`.venv` など `.` で始まるパス要素)、`venv`、`site-packages` が除外されます。`-e` を指定するとこのデフォルトは置き換えられます。ソースディレクトリより上位のディレクトリは照合対象になりません | -    |

#### 実行レポート

アーカイブが作成されると、zip と同じ場所に同名の `.md` ファイルとして以下のような実行レポートが生成されます：

- Dockerfileやrequirements.txtの存在確認
- 含まれるディレクトリとファイルのリスト
- コードスキャン結果（セキュリティリスクの検出）
- 外部通信チェック結果

実行レポートのサンプル：

```markdown
# Execution Report

**Execution Date:** 2025-04-08 02:58:44

- **Dockerfile:** [Exists]: 🐳　container/Dockerfile
- **Requirements:** [Exists]: 🐍 container/requirements.txt

## Included Directories

- container/requirements.txt
- container/Dockerfile
- container/vuln.py
- container/external.py

## Code Scan Results

### container/vuln.py

**Description**: Usage of eval() poses the risk of arbitrary code execution.

```python
def insecure():
    value = eval("1+2")
    print(value)
```

## External Communication Check Results

### **container/external.py**

```python
1:
2: import requests
3: def fetch():
4:     response = requests.get("https://example.com")
5:     return response.text
```

!!! tip "オプション詳細"
    - `-o/--output`を指定しない場合、ソースディレクトリと同じ階層に `<YYYYMMDD>_<id>_rde_artifact.zip` という名前でアーカイブが作成されます。
    - `--exclude`オプションは複数回指定することができます（例：`--exclude venv --exclude .git`）。

終了コード: `0` 成功、`1` 出力名が `.zip` でない、またはアーカイブ作成やレポート作成に失敗した場合、`2` コマンドラインが不正。

### repro: 実行の書き出しと再実行

`repro export` は実行レポート、実行時の入力ディレクトリ(`data/inputdata`、`data/invoice`、`data/tasksupport`)、実際に使われた `rdeconfig.yaml` を 1 つの zip にまとめます。`repro import` はその zip を新規または空のディレクトリに展開し、`rdetoolkit run` を実行できる状態にします。`repro inspect` は、アーカイブが再現のために何を記録していて何を記録していないかを、展開せずに表示します。

アーカイブには 2 種類あります。

- **完全なアーカイブ**(既定): ローカルで再現するためのものです。すべての入力ファイル、invoice、実行レポートそのもの、実際に使われた設定を含むため、未公開の研究データ、個人情報、認証情報が入っている場合があります。`repro export` は書き出す前に、ディレクトリごとのファイル数とバイト数を警告とともに標準エラー出力に表示します。アップロードはしません。共有する前に中身を確認してください。外部のエージェントや issue に、確認なしで添付しないでください。`repro_manifest.json`(`schema_version` は `"3"`、`format: "rdetoolkit.repro-manifest"`、`archive_kind: "full"`、`replayable: true`)は、レポートと `rdeconfig.yaml` を含むすべてのメンバーを `files`(`path`、`byte_count`、`sha256`、パス順)に列挙します。各ダイジェストは zip に書き込んだバイト列そのものから計算します。
- **メタデータのみ**(`--manifest-only`): zip には `repro_manifest.json` が 1 つだけ入ります(`schema_version` は `"3"`、`archive_kind: "manifest-only"`、`replayable: false`)。内容は、ディレクトリごとのファイル数とバイト数、番号(`file_id`)で区別した各ファイルのサイズと SHA-256(ファイル名は含めません)、レポートの `config_digest`、後述の provenance、[`report diagnose` の出力](diagnostics.ja.md)です。入力ファイルの中身、invoice や設定の値、レポートの文面は含まず、`repro import` では読み込めません。同じファイルを持っている人にはダイジェストからファイルを特定されるため、匿名化にはなりません。

どちらのアーカイブにも、`repro export` を実行した時点の `provenance` を記録します。実行レポートはインタープリターの情報を記録しないため、これは実行したときではなく書き出したときの環境であり、両者が異なる場合があります。各項目には `status` があり、`known`、`unavailable`(理由 `reason` 付き)、`not_included` のいずれかです。

| 項目 | 記録する内容 |
| --- | --- |
| `rdetoolkit` | `version` |
| `python` | `implementation`、`version` |
| `platform` | `system`、`release`、`machine` |
| `git` | プロジェクトのディレクトリが git のチェックアウト内にある場合の `commit` と `dirty`(追跡対象のファイルがコミットと異なるか)。git はローカルで、プロンプト・任意のロック・`core.fsmonitor` を無効にして実行します。git がない、失敗した、時間内に終わらない場合は `unavailable` になり、書き出しは続行します。 |
| `lockfile` | プロジェクトのルートにある `uv.lock`、`poetry.lock`、`pdm.lock`、`Pipfile.lock`、`pylock.toml` のうち、最初に見つかった通常ファイルの `name` と `sha256`。ロックファイル自体はアーカイブしません。リンクは無視します。 |
| `source_code` | 常に `not_included`。repro は flow のソースコードをアーカイブしません。別途、記録されたコミットがあればそのコミットで取得してください。 |

ホスト名、ユーザー名、絶対パス、git のリモートやブランチ名は記録しません。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit repro export <run_report.json> -o <archive.zip> [--config <overrides.yaml>]
    python3 -m rdetoolkit repro export <run_report.json> -o <metadata.zip> --manifest-only
    python3 -m rdetoolkit repro inspect <archive.zip> [--format json]
    python3 -m rdetoolkit repro import <archive.zip> <展開先ディレクトリ>
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit repro export <run_report.json> -o <archive.zip> [--config <overrides.yaml>]
    py -m rdetoolkit repro export <run_report.json> -o <metadata.zip> --manifest-only
    py -m rdetoolkit repro inspect <archive.zip> [--format json]
    py -m rdetoolkit repro import <archive.zip> <展開先ディレクトリ>
    ```

- 実行時に `rdetoolkit run --config` を使った場合は `--config` が必須です。設定はレポートの `config_digest` を再現できる場合にだけアーカイブされます。このダイジェストは YAML ファイルではなく、実際に使われた設定をキー順に並べた JSON の SHA-256 です。そのため、アーカイブ内の `rdeconfig.yaml` は書き方が違っても一致します。
- `repro export` は既存の `-o` のファイルを置き換えません。シンボリックリンクや特殊ファイルの入力、読めないディレクトリは、たどったり飛ばしたりせずに拒否します(データはプロジェクト内にコピーしてください)。名前が `run_report_` で始まらないレポートは `data/logs/run_report_export.json` として格納します。
- `repro import` は上書きしません。空でない展開先と、シンボリックリンクの展開先は拒否されます。受け付けるのは書き出し時の構成(`data/{inputdata,invoice,tasksupport}/…`、1 つの `data/logs/run_report_*.json`、`rdeconfig.yaml`、`schema_version` が `"3"` または `"1"` の完全なアーカイブの `repro_manifest.json`)だけです。次のものは、何も展開する前に拒否します: 絶対パスや `..` を含むパス、空のパス要素、バックスラッシュ、制御文字(名前を途中で切る NUL を含む)、リンク・デバイスなどの特殊なエントリー、暗号化されたエントリー、無圧縮(stored)と deflate 以外の圧縮方式、大文字小文字や Unicode の正規化の違いだけの 2 つの名前、ディレクトリとして使われているファイル、100,000 を超えるエントリー、展開後 16 GiB を超える合計、1,024 文字または 64 階層を超えるパス、64 MiB を超える manifest、1,100 倍を超えて展開されるアーカイブ(deflate ではありえない比率なので、重なったエントリーや偽装されたエントリーだけが該当します)。Windows ではさらに `:`、`.` や空白で終わる名前、`CON` や `AUX` などのデバイス名も拒否します。書き出し時にも同じ制限を確認するため、インポートで拒否されるアーカイブを書き出すことはありません。
- manifest が `"3"` の場合、インポートはまず、ファイルのメンバーと manifest の `files` が同じファイルを同じサイズで挙げていることを確認し、続いて展開しながら各メンバーの SHA-256 を照合します。欠けている、列挙されていない、サイズが違う、内容が変わったメンバーは、展開先が作られる前にその名前を示して拒否します。
- アーカイブは展開先の隣にある隠しディレクトリにいったん展開し、格納された設定を読み直して、manifest とレポートと同じ `config_digest` になるかを確認します。一致した場合に限り、その一時ディレクトリを展開先の名前に変更します。失敗した場合は一時ディレクトリを削除し、展開先は元のままです。ダイジェストが一致しても、各部分の組み合わせが正しいことがわかるだけで、誰が作ったかや、データと設定が信頼できるかはわかりません。flow を実行する前に内容を確認してください。
- このバージョンより前に書き出したアーカイブ(`schema_version` が `"1"`)も引き続きインポートできます。ファイルごとのチェックサム(メンバーは zip の CRC でのみ確認します)も provenance もないため、インポート時に標準エラー出力へ `Provenance unavailable: …` と表示します。両方が必要な場合は、現在の rdetoolkit で書き出し直してください。
- `repro inspect` はインポートと同じメンバーの検査をしたうえで、`"3"` の完全なアーカイブの全メンバーを読み込み(ディスクには書きません)、manifest と照合します。表示は 3 つに分かれます: 照合済みの入力、記録されている provenance、不明または記録できなかった項目(`source_code` は常にここに入ります)。`--format json` では [診断の共通形式](diagnostics.ja.md) で、`command: "repro inspect"`、`archive`、`inputs`(`status` は `verified`、`mismatch`、`"1"` の場合の `unverifiable`、メタデータのみの場合の `not_included`)、`provenance`(`captured_at`、`known`、`unavailable`)を出力します。指摘の `code` は `null` で、`ReproChecksumMismatch`(error、メンバーごと)、`ReproProvenanceUnavailable`(warning、項目ごと)、`ReproInputsUnverifiable`(warning)、`ReproInputsNotIncluded` と `ReproSourceNotIncluded`(info)です。manifest から読んだ値は、期待する形式の短い表示可能な文字列である場合だけ表示し、それ以外は読めないものとして報告します。
- これらによって再実行の結果が決定的になるわけではありません。設定とファイルのダイジェストが一致すれば、入力と設定が同じであることはわかります。インタープリター、依存パッケージ、OS、flow のソースが違えば結果は変わりえます。provenance は、そのうちアーカイブが何を記録できたかを示すだけです。

終了コード: `0` 成功、`2` コマンドラインが不正、`3` レポートや zip を読めない、入力がないか安全でない、出力先が既にある、設定が digest を再現しない、展開先が空でない、manifest と異なるメンバーがある(import と inspect)、またはインポートで受け付けないメンバー・manifest・ダイジェストがある場合。`repro inspect` は provenance が記録されていないだけなら `0` で終了します。

#### repro to-pytest: 記録した実行を回帰テストにする

`repro to-pytest` は、アーカイブした実行を [`rde_case`](testing.ja.md#repro-アーカイブから) として宣言する、編集可能な pytest モジュールを書き出します。修正した失敗を、以後もテストで確認し続けるためのものです。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit repro to-pytest <archive.zip> --ref <pkg.mod:flow> -o <tests/test_x.py> --project <インポート先>
    python3 -m rdetoolkit repro to-pytest <archive.zip> --ref <pkg.mod:flow> -o <tests/test_x.py> --stage-inputs <新しいディレクトリ>
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit repro to-pytest <archive.zip> --ref <pkg.mod:flow> -o <tests\test_x.py> --project <インポート先>
    py -m rdetoolkit repro to-pytest <archive.zip> --ref <pkg.mod:flow> -o <tests\test_x.py> --stage-inputs <新しいディレクトリ>
    ```

- `--ref pkg.mod:callable` は必須です。アーカイブの `flow_id` から flow を推測することはありません。各部分は Python の識別子である必要があります。モジュールは `rdetoolkit run` と同じく作業ディレクトリから import するため、モジュールのトップレベルのコードは実行されます。flow 自体は呼び出さず、バイトコードのキャッシュも書きません。
- 受け付けるのは完全なアーカイブだけです。`repro inspect` と同じ検査を行い、安全でないメンバー名は拒否し、`repro_manifest.json` と異なるメンバーがあれば中止します。`--manifest-only` のアーカイブは、入力もレポートも含まないため拒否します。
- ケースの入力をどこから取るかを、どちらか一方だけ指定します。
    - `--project DIR`: 既存のプロジェクト(通常は `repro import` で作ったもの)。`data/{inputdata,invoice,tasksupport}` のファイルがアーカイブと同じ(名前と SHA-256 が一致)で、実際に使われる設定がアーカイブの `config_digest` を再現する必要があります。異なる場合は違いを列挙し、何も書き出しません。`schema_version` が `"3"` のアーカイブが必要です。
    - `--stage-inputs DIR`: `repro import` と同じ検査をしてアーカイブを新規または空の `DIR` に展開し、それを使います。研究データの生ファイル、invoice、設定が `DIR`(テストフォルダの中かもしれません)にコピーされるため、そこに置いてよいデータの場合にだけ使い、そうでなければバージョン管理の対象から外してください。`"1"` のアーカイブにも使えます(ファイルごとのチェックサムはなく、生成したファイルにその旨を書きます)。
- 生成したテストは、修正後の振る舞いである `"success"` を期待します。アーカイブの status はコメントに書きますが、結果を確認したうえで `--expect-status success|partial|failed` を指定しない限り、期待値にはなりません。`failed` か `partial` を指定すると、アーカイブのエラーコードを `expect_error_code` に追加します。したがって、修正前は生成したテストが失敗します。
- プロジェクトのパスは、生成したファイルからの相対パスで書きます。アーカイブから取り込むのは、run id(テスト名に使用)、status とエラーコード、`#` コメントとしての provenance だけです(rdetoolkit や Python のバージョンなど環境の違いは警告としても表示します)。レポートのメッセージ、`flow_id`、設定値、入力ファイル名はコピーしません。
- 既存の `-o` のファイルは `--force` を指定した場合にだけ(1 回の rename で)置き換えます。リンクやディレクトリは常に拒否し、ファイル名は `.py` で終わる必要があります。

終了コード: `0` 成功、`2` コマンドラインが不正(`--project` と `--stage-inputs` のどちらも、または両方を指定した場合や、未知の `--expect-status` を含む)、`3` 読めない・安全でない・メタデータのみ・変更されたアーカイブ、不正または import できない `--ref`、アーカイブと異なるプロジェクト、空でない `--stage-inputs` のディレクトリ、既に存在するか書き込めない出力。

### migrate: v1 コードの検出と変換

- `migrate check [PATH]` は v2 移行が必要な行を 1 行 1 件(`path:line: finding`)で報告し、ファイルは変更しません。Python ファイルでは `custom_dataset_function=` による入口呼び出し、`RdeOutputResourcePath` の参照、v1 のハンドラー形のクラス、v2.0 で名前が変わった CLI コマンドを検出します。シェル、CI、コンテナ関連のファイル(`*.sh`、`*.yml`、`*.yaml`、`*.toml`、`*.cfg`、`Makefile`、`Dockerfile`)では名前が変わった CLI コマンドだけを検出します。
- `migrate apply [PATH]` は v1 の `custom_dataset_function` コールバックを v2 flow に変換します。デフォルトはプレビュー(`--dry-run`)で、`--no-dry-run` を付けると変換結果を `-o/--output DIR`(デフォルト: 入力の隣の `<PATH>_migrated`)に書き出します。入力ファイルは変更しません。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit migrate check [PATH]
    python3 -m rdetoolkit migrate apply [PATH] [--no-dry-run] [-o <出力ディレクトリ>]
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit migrate check [PATH]
    py -m rdetoolkit migrate apply [PATH] [--no-dry-run] [-o <出力ディレクトリ>]
    ```

```bash title="container/ の変換結果を container_v2/ に書き出す"
python3 -m rdetoolkit migrate apply container --no-dry-run -o container_v2
```

終了コード: `0` 成功、`2` コマンドラインが不正(`migrate apply` では入力パスが存在しない場合も含む)、`3` パスが存在しない(`migrate check`)、または Python ファイルが見つからない、出力ディレクトリが既に存在するか入力の内側にある(`migrate apply`)。

移行手順は [v1 から v2 への移行](../migration_v1_to_v2.md) を参照してください。

### version: バージョン確認

rdetoolkitのバージョンを確認します。

=== "Unix/macOS"

    ```shell
    python3 -m rdetoolkit version
    ```

=== "Windows"

    ```powershell
    py -m rdetoolkit version
    ```

## v2.0 でのコマンド名の変更 { #renamed-commands }

v2.0 で CLI は `rdetoolkit <名詞> <動詞>` 形式に再編されました。v1 のコマンドは v2.0.x では警告を表示する非推奨の別名として動作し、v2.1 で削除されます。v2 のリリース候補版にだけ存在した名前は別名なしで削除されました。`rdetoolkit migrate check` は、スクリプト、CI、コンテナ関連ファイルに残っている旧コマンド名を報告します。

| 旧 | 新 | 由来 |
|---|---|---|
| `gen-config [OUTPUT_DIR] [--template X] [--overwrite]` | `new config [-o DIR] [--preset X] [--force]` | v1 — v2.0.x では非推奨の別名として残り、警告を表示、v2.1 で削除 |
| `gen-invoice` | `new invoice` | v1 — 非推奨の別名 |
| `make-excelinvoice` | `new excelinvoice` | v1 — 非推奨の別名 |
| `csv2graph` | `plot` | v1 — 非推奨の別名 |
| `artifact --output-archive` | `package -o/--output` | v1 — 非推奨の別名 |
| `run TARGET` (`module::attr`) | `run --legacy TARGET` | v1 — `--legacy` なしの `::` 形式も実行される(出力互換のため警告なし)。v2.1 で `--legacy` が必須 |
| `init --processing-template X` | `new processing X` | v2 rc のみ — 別名なしで削除 |
| `run --flow X` | `run X` | v2 rc のみ — 削除 |
| `graph REPORT` | `report trace REPORT` | v2 rc のみ — 削除 |
| `templates list/describe` | `skeletons list/show` | v2 rc のみ — 削除 |
| `nodes describe`, `flows describe` | `nodes show`, `flows show` | v2 rc のみ — 削除 |
| `migrate apply --out DIR` | `migrate apply -o/--output DIR` | v2 rc のみ — 削除 |

## シェル補完機能

コマンドやオプションの入力を補完するシェル補完機能を利用できます。Tabキーを押すことでコマンド名やオプション名の候補を表示できます。

### 対応シェル

- Bash
- Zsh
- Fish
- PowerShell

### インストール方法

`--install-completion` オプションを使用して、現在使用中のシェルに補完機能をインストールできます：

```bash
python -m rdetoolkit --install-completion
```

実行後、シェルを再起動することで補完機能が有効になります。

```bash
# シェルの再起動
exec $SHELL
```

### 手動インストール

補完スクリプトの内容を確認してから手動でインストールする場合は、`--show-completion` オプションを使用します：

```bash
python -m rdetoolkit --show-completion
```

表示されたスクリプトを、シェルの設定ファイルに追加してください。

#### Bashの場合

```bash
python -m rdetoolkit --show-completion >> ~/.bashrc
source ~/.bashrc
```

#### Zshの場合

```bash
python -m rdetoolkit --show-completion >> ~/.zshrc
source ~/.zshrc
```

### 使用例

補完機能をインストールした後、Tabキーを押すことで候補を表示できます。

```bash
# コマンド名の補完
python -m rdetoolkit <Tab>
# → init, new, plot, validate, run, report, package などが表示される

# サブコマンドの補完
python -m rdetoolkit new <Tab>
# → config, invoice, excelinvoice, processing が表示される

# オプション名の補完
python -m rdetoolkit new config --<Tab>
# → --output, --preset, --force, --lang などが表示される

# オプション値: --preset はプリセット名を受け取ります(候補は表示されません)
python -m rdetoolkit new config --preset <Tab>
# → minimal, full, multitile, rdeformat, smarttable, interactive のいずれかを入力
```

### アンインストール

補完機能を削除する場合は、シェルの設定ファイルから該当する行を削除してください。

Bashの場合は `~/.bashrc` から、Zshの場合は `~/.zshrc` から以下のような行を削除します：

```bash
eval "$(_RDETOOLKIT_COMPLETE=bash_source python -m rdetoolkit)"
```

削除後、シェルを再起動してください。

## 次のステップ

- [構造化処理の概念](../user-guide/structured-processing.ja.md)を理解する
- [設定ファイル](../user-guide/config.ja.md)の作成方法を学ぶ
- [APIリファレンス](../api/index.ja.md)で詳細な機能を確認する
