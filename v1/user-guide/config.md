---
title: 設定ファイル
slug: user-guide/config
sidebar:
  label: 設定ファイル
---

## 目的

このガイドでは、RDEToolKitの動作を制御する設定ファイルの作成と使用方法を説明します。設定ファイルを適切に構成することで、処理モードの選択、ファイル保存の制御、カスタム設定の定義が可能になります。基本設定から高度な設定まで、段階的に学べます。

## 前提条件

設定ファイルを使用する前に、以下を確認してください：

- RDEToolKitがインストール済みであること
- プロジェクトディレクトリが作成済みであること
- 基本的なYAMLまたはTOML形式の知識
- RDEToolKitの基本的な使用方法の理解
- 構造化処理のディレクトリ構造の理解

## 手順

### 1. 設定ファイルを作成する

RDEToolKitは、以下の場所とファイル名で設定ファイルを自動検索します：

#### サポートされるファイル名と場所

| ファイル名 | 配置場所 | 形式 |
|------------|----------|------|
| `rdeconfig.yaml` | `tasksupport/` または プロジェクト直下 | YAML |
| `rdeconfig.yml` | `tasksupport/` または プロジェクト直下 | YAML |
| `pyproject.toml` | プロジェクト直下 | TOML |

:::tip[推奨配置]
プロジェクト固有の設定は `tasksupport/rdeconfig.yaml` に、開発環境全体の設定は `pyproject.toml` に配置することを推奨します。
:::

YAML形式の設定ファイルは、`data/tasksupport/`ディレクトリ内に配置します：

```shell title="設定ファイルの配置場所"
data/
└── tasksupport/
    └── rdeconfig.yaml  # ここに配置
```

### 2. 基本設定を定義する

最小限の設定ファイルを作成します：

```yaml title="基本的なrdeconfig.yaml"
system:
  save_raw: true
  magic_variable: false
  save_thumbnail_image: true
  extended_mode: null
```

#### 処理モードの設定

```yaml title="YAML形式"
system:
  # 拡張モードの指定
  extended_mode: 'MultiDataTile'  # または 'rdeformat'

  # ファイル保存設定
  save_raw: true
  save_nonshared_raw: true

  # 機能の有効/無効
  magic_variable: true
  save_thumbnail_image: true
  save_invoice_to_structured: false
```

```toml title="TOML形式"
[tool.rdetoolkit.system]
extended_mode = 'MultiDataTile'
save_raw = true
save_nonshared_raw = true
magic_variable = true
save_thumbnail_image = true
save_invoice_to_structured = false
```

#### 設定項目の詳細

| 設定項目 | 型 | デフォルト値 | 説明 |
|----------|----|-----------|----|
| `extended_mode` | string | なし | 拡張モード（'MultiDataTile' または 'rdeformat'） |
| `save_raw` | boolean | false | `raw`ディレクトリへの入力ファイル保存 |
| `save_nonshared_raw` | boolean | true | `nonshared_raw`ディレクトリへの入力ファイル保存 |
| `magic_variable` | boolean | false | Magic Variable機能の有効化 |
| `save_thumbnail_image` | boolean | false | サムネイル画像の自動生成 |
| `save_invoice_to_structured` | boolean | false | `structured`ディレクトリへ`invoice.json`を保存 |

#### save_raw設定

- 入力データを`raw`ディレクトリにコピーするかを制御します：
- type: `bool`
- デフォルト: `false`

```yaml title="save_raw設定"
system:
  save_raw: true   # 入力データをrawディレクトリにコピー
  save_raw: false  # 入力データをコピーしない
```

:::tip[Save Raw Data]
save_rawの設定をtrueにした場合、下記のsave_nonshared_rawの設定はfalseにしてください。両方trueにすると、save_rawディレクトリと, nonshared_rawディレクトリにコピーされます。
:::

#### save_nonshared_raw設定

- 入力データを`save_nonshared_raw`ディレクトリにコピーするかを制御します：
- type: `bool`
- デフォルト: `true`

```yaml title="save_raw設定"
system:
  save_nonshared_raw: true   # 入力データをsave_nonshared_rawディレクトリにコピー（推奨）
  save_nonshared_raw: false  # 入力データをコピーしない
```

:::tip[Save Raw Data]
save_nonshared_rawの設定をtrueにした場合、上記のsave_rawの設定はfalseにしてください。両方trueにすると、save_rawディレクトリと, nonshared_rawディレクトリにコピーされます。
:::

#### magic_variable設定

ファイル名の動的置換機能を制御します。この機能を有効化すると `${filename}` のほか、`invoice_org` の `basic/custom/sample.names` や `metadata.json` (`${metadata:constant:<field>}`) の値を組み合わせてデータタイル名を生成できます。

- type: `bool`
- デフォルト: `false`

```yaml title="magic_variable設定"
system:
  magic_variable: true   # ${filename}などの置換を有効化
  magic_variable: false  # 置換機能を無効化（デフォルト）
```

設定を有効化し、送り状から``${filename}``などのマジック変数を使用することで、データタイル名が自動で置換されます。例えば、以下のような送り状と`20250101_sample_data.dat`というデータを登録したとします。

登録時の送り状:

```json
{
  "datasetId": "e66233bf-821a-404c-a584-083ff36bb825",
  "basic": {
    "dateSubmitted": "2025-01-01",
    "dataOwnerId": "010z27x4095x7fx10x5614428108ce53e5628a0b3830987098664533",
    "experimentId": "EXP-42",
    "dataName": "${invoice:basic:experimentId}_${metadata:constant:project_code}_${invoice:sample:names}_${filename}"
  },
  "custom": {
    "project_code": "PRJ01",
    "batch": "B-9"
  },
  "sample": {
    "names": ["alpha", "", "beta"]
  }
}
```

構造化処理後

```json
{
  "datasetId": "e66233bf-821a-404c-a584-083ff36bb825",
  "basic": {
    "dateSubmitted": "2025-01-01",
    "dataOwnerId": "010z27x4095x7fx10x5614428108ce53e5628a0b3830987098664533",
    "experimentId": "EXP-42",
    "dataName": "EXP-42_PRJ01_alpha_beta_20250101_sample_data.dat"
  },
  "custom": {
    "project_code": "PRJ01",
    "batch": "B-9"
  }
}
```

`magic_variable` を有効にすると、`${filename}` や `${invoice:basic:<field>}`, `${metadata:constant:<field>}` などの変数を送り状・メタデータ内で実際の値に置き換えられます。詳しい使い方は[マジック変数ガイド](/rdetoolkit/v1/usage/config/magic_variable)を参照してください。

#### save_thumbnail_image設定

- メイン画像(main_imageディレクトリ)からサムネイル画像の自動生成を制御します
- type: `bool`
- デフォルト: `false`

```yaml title="save_thumbnail_image設定"
system:
  save_thumbnail_image: true   # サムネイル自動生成（推奨）
  save_thumbnail_image: false  # サムネイル生成を無効化
```

#### extended_mode設定

- データ登録モードの拡張を指定します。
- type: `str` | `null`
- デフォルト: `null`
- 選択可能なモード:
  - `null`: 標準モード
  - `rdeformat`: RDEフォーマットモード
  - `MultiDataTile`: マルチデータタイルモード

```yaml title="extended_mode設定"
system:
  extended_mode: null           # 標準モード
  extended_mode: "rdeformat"    # RDEフォーマットモード
  extended_mode: "MultiDataTile" # マルチデータタイルモード
```

ワークフローに応じて `extended_mode` を選択してください。各モードの前提条件や振る舞いは[データ登録モード](/rdetoolkit/v1/usage/mode/mode)で詳しく解説しています。

### 3. 処理モード別の設定

#### invoiceモード（デフォルト）

```yaml title="tasksupport/rdeconfig.yaml"
system:
  magic_variable: true
  save_thumbnail_image: true
```

#### マルチデータタイルモード

```yaml title="tasksupport/rdeconfig.yaml"
system:
  extended_mode: 'MultiDataTile'
  
multidata_tile:
  ignore_errors: true  # エラー時の処理継続
```

`ignore_errors`は、MultiDataTileが有効の場合に機能します。

- マルチデータタイルモードで、エラーが発生しても処理を継続します。エラーが発生したデータタイルは登録されません。
- type: `bool`
- デフォルト: `false`

#### RDEフォーマットモード

```yaml title="tasksupport/rdeconfig.yaml"
system:
  extended_mode: 'rdeformat'
  save_raw: false
  save_nonshared_raw: false
```

#### SmartTable設定

> SmartTableが有効の場合、この設定は機能します。

- この設定を有効化すると、データ投入したテーブルデータファイルをデータタイルとして保存します。
- type: `bool`
- デフォルト: `false`

```yaml title="SmartTable設定"
smarttable:
  save_table_file: true
```

:::note
v1.7.0時点で、`rdetoolkit gen-config smarttable`が生成するテンプレートも
このデフォルトに合わせて`save_table_file: false`となっています。
`true`に設定した場合の登録先変更（`divided/0001`）については
[SmartTableInvoiceモード](/rdetoolkit/v1/usage/mode/mode_smarttableinvoice)の
「テーブルデータファイルをRDEに登録する場合」の節を参照してください。
:::

### 4. カスタム設定を追加する

独自の設定値を定義して、構造化処理内で参照できます：

```yaml title="YAML形式"
custom:
  # 画像処理設定
  thumbnail_image_name: "inputdata/sample_image.png"
  image_quality: 85
  max_image_size: 1920

  # データ処理設定
  analysis_parameters:
    threshold: 0.5
    iterations: 100

  # 出力設定
  output_format: "csv"
  include_metadata: true
```

```toml title="TOML形式"
[tool.rdetoolkit.custom]
thumbnail_image_name = "inputdata/sample_image.png"
image_quality = 85
max_image_size = 1920
output_format = "csv"
include_metadata = true

[tool.rdetoolkit.custom.analysis_parameters]
threshold = 0.5
iterations = 100
```

### 5. 構造化処理内で設定を参照する

作成した設定値を構造化処理関数内で使用する方法：

```python title="modules/process.py"
from rdetoolkit.models.rde2types import RdeInputDirPaths, RdeOutputResourcePath

def dataset(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath):
    # システム設定の参照
    extended_mode = srcpaths.config.system.extended_mode
    save_raw = srcpaths.config.system.save_raw
    magic_variable = srcpaths.config.system.magic_variable
    
    print(f"処理モード: {extended_mode}")
    print(f"Raw保存: {save_raw}")
    print(f"Magic Variable: {magic_variable}")
    
    # カスタム設定の参照
    if hasattr(srcpaths.config, 'custom'):
        custom_config = srcpaths.config.custom
        
        # 画像設定の取得
        thumbnail_name = custom_config.get('thumbnail_image_name')
        image_quality = custom_config.get('image_quality', 75)
        
        # 解析パラメータの取得
        analysis_params = custom_config.get('analysis_parameters', {})
        threshold = analysis_params.get('threshold', 0.5)
        
        print(f"サムネイル画像: {thumbnail_name}")
        print(f"画像品質: {image_quality}")
        print(f"閾値: {threshold}")
```

### 6. ログやスタックトレースに関する設定を追加する

#### Traceback設定

- LLM/AIフレンドリーなスタックトレース機能の設定
- type: `bool`
- デフォルト: `false`

```yaml title="Traceback設定"
traceback:
  enabled: true                # トレースバック機能の有効/無効
```

**各設定項目の詳細:**

上記の設定で、`enabled`を`true`にすると、以下の詳細設定が可能になります：

- `format`: 出力形式を指定します
  - type: `str`
  - デフォルト: `"duplex"`
  - 選択可能な値: `"compact"`, `"python"`, `"duplex"`
  - `compact`: LLM向けの機械可読形式
  - `python`: 従来のPython標準のスタックトレース形式
  - `duplex`: 両方の形式を同時出力
- `include_context`: ソースコード行の表示を制御します
  - type: `bool`
  - デフォルト: `true`
- `include_locals`: ローカル変数の表示を制御します（セキュリティリスク）
  - type: `bool`
  - デフォルト: `false`
- `include_env`: 環境情報の表示を制御します
  - type: `bool`
  - デフォルト: `true`
- `max_locals_size`: 変数出力のサイズ制限を指定します
  - type: `int`
  - デフォルト: `512`
- `sensitive_patterns`: カスタム機密パターンを指定します
  - type: `list[str]`
  - デフォルト: `[]` (空のリスト)

```yaml title="Traceback設定"
traceback:
  enabled: true
  format: "duplex"             # 出力形式：compact, python, duplex
  include_context: true        # ソースコード行の表示
  include_locals: false        # ローカル変数の表示（セキュリティリスク）
  include_env: true            # 環境情報の表示
  max_locals_size: 512         # 変数出力のサイズ制限
  sensitive_patterns:          # カスタム機密パターン
    - "database_url"
    - "private_key"
    - "connection_string"
```

## 設定例集

以下の`rdeconfig.yml`の設定例を参考に、適宜カスタマイズしてください。

### 標準的な設定(送り状登録モード)

```yaml
system:
  save_raw: true
  magic_variable: false
  save_thumbnail_image: true
```

### 登録データ(生データ)を非公開ディレクトリに登録する

```yaml
system:
  save_nonshared_raw: true
  magic_variable: false
  save_thumbnail_image: true
```

### 複数データ登録モードの設定(MultiDataTile)

```yaml
system:
  save_raw: true
  magic_variable: true
  save_thumbnail_image: true
  extended_mode: "MultiDataTile"
```

### システム間の連系(RDEFormatモード)

```yaml
system:
  extended_mode: "rdeformat"
```

### AIエージェント連携

```yaml title="AIエージェント設定例"
system:
  save_raw: true
  magic_variable: false
  save_thumbnail_image: true

traceback:
  enabled: true
  format: "compact"            # 機械可読のみ
  include_context: true        # AI解析用ソースコード
  include_locals: false        # セキュリティ重視
  include_env: false           # 最小限の情報
  max_locals_size: 0           # 本番環境では変数なし
  sensitive_patterns:
    - "database_url"
    - "private_key"
    - "connection_string"
    - "encryption_key"
```

## 結果の確認

### 設定ファイルの読み込み確認

設定が正しく読み込まれているかを確認する方法：

```python title="test_config.py"
from rdetoolkit.config import parse_config_file

# 設定ファイルの読み込みテスト
config = parse_config_file()

print("=== 設定確認 ===")
print(f"拡張モード: {config.system.extended_mode}")
print(f"Raw保存: {config.system.save_raw}")
print(f"Magic Variable: {config.system.magic_variable}")

if hasattr(config, 'custom'):
    print(f"カスタム設定: {config.custom}")
```

### 設定の優先順位

複数の設定ファイルが存在する場合の優先順位：

1. `tasksupport/rdeconfig.yaml`
2. `tasksupport/rdeconfig.yml`
3. `./rdeconfig.yaml`
4. `./rdeconfig.yml`
5. `./pyproject.toml`

:::warning[設定の競合]
同じ設定項目が複数のファイルに定義されている場合、優先順位の高いファイルの設定が使用されます。
:::

## トラブルシューティング

### よくある問題と解決方法

#### YAML構文エラー

```
ERROR: YAML parsing failed
```

**解決方法**: YAML構文を確認する
```yaml
# 正しい例
system:
  extended_mode: 'MultiDataTile'
  save_raw: true

# 間違った例（インデントエラー）
system:
extended_mode: 'MultiDataTile'
save_raw: true
```

#### 設定値が反映されない

**確認事項**:
1. ファイル名のスペルミス
2. ファイルの配置場所
3. YAML/TOMLの構文エラー
4. 設定項目名の間違い

#### カスタム設定にアクセスできない

```python title="safe_config_access.py"
def safe_get_custom_config(config, key, default=None):
    """安全にカスタム設定を取得する"""
    if hasattr(config, 'custom') and key in config.custom:
        return config.custom[key]
    return default

# 使用例
thumbnail_name = safe_get_custom_config(
    srcpaths.config, 
    'thumbnail_image_name', 
    'default_thumbnail.png'
)
```

## 関連情報

設定ファイルについてさらに学ぶには、以下のドキュメントを参照してください：

- [処理モード](/rdetoolkit/v1/usage/mode/mode)で各extended_modeの詳細を確認する
- [Magic Variable機能](/rdetoolkit/v1/usage/config/magic_variable)で動的置換機能を学ぶ
- [構造化処理とは](/rdetoolkit/v1/user-guide/structured-processing)で設定が影響する処理フローを理解する
- [LLM/AI向けトレースバック設定](/rdetoolkit/v1/usage/structured_process/traceback)でスタックトレース機能を学ぶ
- [API リファレンス](/rdetoolkit/v1/api)で設定関連のAPI仕様を確認する
