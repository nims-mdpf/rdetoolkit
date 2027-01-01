---
title: 構造化処理とは
slug: user-guide/structured-processing
sidebar:
  label: 構造化処理とは
---

このページでは、RDEToolKit の中核である構造化処理が何をするものかと、v2 でどう書くかを説明します。前半で考え方と全体の流れを、後半で X 線回折(XRD)の RAS ファイルを例に、構造化処理を 1 から作って RDE に提出するまでを扱います。

## 構造化処理がすること

RDE(Research Data Express)は、研究データを決まった形式で登録し、共有するためのプラットフォームです。装置が出力するファイルの形式は装置ごとに違うため、RDE に登録するには、ファイルを読んで決まった形に整える処理が必要です。この処理を構造化処理と呼びます。

構造化処理は 1 回の登録で次のことを行います。

- 入力されたファイル(`data/inputdata/`)と送り状(invoice。登録フォームに入力された情報、`data/invoice/invoice.json`)を読む
- 計測データを CSV などの構造化データに変換して `structured/` に保存する
- 装置のファイルからメタデータ(測定条件など)を取り出して `meta/metadata.json` に保存する
- 代表画像やグラフを `main_image/` などに保存する
- 入力ファイルの写しを `raw/` や `nonshared_raw/` に残す

```mermaid
graph LR
    A[入力ファイルと送り状] --> B[構造化処理]
    B --> C[structured/ の構造化データ]
    B --> D[meta/metadata.json]
    B --> E[main_image/ などの画像]
    B --> F[raw/ の入力の写し]
```

RDEToolKit はこの構造化処理を Python で書くためのライブラリです。

## v2 では Runner と flow で役割を分ける

v2 では、RDE の決まった手順を Runner が受け持ち、利用者はデータに固有の処理だけを `@flow` を付けた関数に書きます。flow は 1 つのデータタイル(RDE に登録されるデータの単位。以下、タイル)を処理する普通の Python 関数です。`if`、`for`、f-string は普通の Python と同じように使えます。

Runner は 1 回の実行で次の順に処理します。

1. 設定ファイルを読み込みます。
2. `@flow(prepare=...)` で前処理の関数を指定していれば、それを呼びます。
3. 入力ファイルと設定から、データ登録モード(後述)とタイルの分け方を決めます。
4. `invoice.json` を `invoice.schema.json` で検証します。違反があれば flow は呼ばれません。
5. タイルごとに、次の処理を繰り返します。
   1. 出力ディレクトリを作り、設定に従って入力ファイルを `raw/` や `nonshared_raw/` にコピーします。
   2. flow を 1 回呼びます。flow の中の `@node` の呼び出しは実行記録(コールログ)に残ります。
   3. flow が成功したタイルについて、サムネイル画像の作成、マジック変数の置換、説明欄への転記などを設定に従って行います。
6. 各タイルの `invoice.json` と `metadata.json` を検証します。
7. 実行結果を `data/logs/run_report_<run_id>.json` に書き出します。失敗した場合は、`data/job.failed` と、原因を調べるための `data/logs/diagnostics_<run_id>.json` も書き出します。

```mermaid
flowchart TD
    A[設定の読み込み] --> P[前処理 prepare]
    P --> B[モードの決定]
    B --> C[invoice.json の事前検証]
    C --> D[タイルごとの繰り返し]
    D --> D1[ディレクトリ作成・raw コピー]
    D1 --> D2[flow の実行]
    D2 --> D3[サムネイル・マジック変数・説明欄]
    D3 --> D
    D --> E[成果物の事後検証]
    E --> F[RunReport と job.failed の出力]
```

各段階は[Runner と実行の流れ](/rdetoolkit/concepts/runner)で詳しく説明しています。

### flow の基本形

flow は受け取りたい値を型注釈で宣言した関数です。Runner は型注釈を見て、タイルごとの入力パス(`InputPaths`)や出力先(`OutputContext`)などを引数に渡します。

```python title="modules/process.py"
from rdetoolkit import flow
from rdetoolkit.nodes import read_csv_with_header, save_csv
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    df = read_csv_with_header(paths.rawfiles[0])
    save_csv(df, out, "data.csv")
```

型注釈で受け取れる型(予約型)は、`InputPaths`、`OutputContext`、`RdeConfig`、`InvoiceData`、`IterationInfo` の 5 つです。引数名は自由ですが、それぞれ `paths`、`out`、`config`、`invoice`、`iteration` を推奨しています。詳しくは[予約型と依存性注入](/rdetoolkit/concepts/reserved-types)を参照してください。

### flow を実行する方法

書いた flow は次のどちらかで Runner に渡します。

| 方法 | 書き方 | 使う場面 |
|---|---|---|
| `main.py` から呼ぶ | `workflows.run(flow=pipeline, exit_on_failure=True)` | RDE に提出する構造化処理の入口 |
| コマンドで呼ぶ | `rdetoolkit run modules.process:pipeline` | ローカルでの確認。RunReport が JSON で表示される |

v1 で書いた `workflows.run(custom_dataset_function=...)` の処理も v2 でそのまま動きます。どちらで書くかは[登録モードの考え方](/rdetoolkit/concepts/registration-modes)を参照してください。

## データ登録モード

RDEToolKit は入力の形に応じて 5 つのデータ登録モードを持ちます。モードは 1 回の登録で何個のタイルを作り、各タイルにどの入力ファイルを割り当てるかを決めます。

| モード | 選ばれる条件 | 1 つのタイル |
|---|---|---|
| invoice | 既定 | 入力ファイル全部で 1 タイル |
| ExcelInvoice | 入力に `*_excel_invoice.xlsx`(または `.xls`)がある | Excel の送り状の 1 行 |
| SmartTableInvoice | 入力に `smarttable_*.xlsx`、`.csv`、`.tsv` がある | 表の 1 行 |
| MultiDataTile | 設定で `extended_mode: MultiDataTile` | 入力ファイル 1 つ |
| RDEFormat | 設定で `extended_mode: rdeformat` | RDE 形式に整理済みの ZIP の中のフォルダ 1 つ |

`extended_mode` を書かなければ、入力ファイルからモードを選びます。flow の入口では、書いたモードと入力ファイルが食い違うとエラーになります(v1 の入口では入力ファイルの判定が優先され、警告 W1001 が出ます)。どのモードでも、flow はタイルごとに 1 回呼ばれます。各モードの詳細は[データ登録モード](/rdetoolkit/usage/mode/mode)を、設定の書き方は[設定ファイル](/rdetoolkit/user-guide/config#extended_mode)を参照してください。

## ディレクトリ構造

構造化処理は決まったディレクトリ構成を前提にしています。

```text
data/
├── inputdata/      # 入力データ(登録時にアップロードされたファイル)
├── invoice/        # 送り状(invoice.json)
├── tasksupport/    # スキーマファイルと設定ファイル
├── raw/            # 共有する入力ファイルの写し
├── nonshared_raw/  # 共有しない入力ファイルの写し
├── structured/     # 構造化データ
├── meta/           # metadata.json
├── main_image/     # 代表画像
├── other_image/    # その他の画像
├── thumbnail/      # サムネイル画像
├── logs/           # 実行記録とログ
└── temp/           # 一時ファイル
```

2 つ目以降のタイルは `data/divided/0001/` のような番号付きのディレクトリに出力されます。命名規則は[対応ディレクトリ](/rdetoolkit/usage/structured_process/directory)を参照してください。

## 実際のデータを用いた構造化処理の実装方法

ここからは、Rigaku の X 線回折装置(XRD)が出力する RAS ファイルを処理し、RDE に登録する構造化処理を作ります。

### データ利用に関する謝辞

このページで使用するサンプルデータおよび関連する技術情報は、国立研究開発法人物質・材料研究機構（NIMS）の「NIMS Materials Data Conversion Tools (M-DaC)」プロジェクトから提供されています。

謝辞：

- データ提供: 国立研究開発法人物質・材料研究機構（NIMS）
- プロジェクト: NIMS Materials Data Conversion Tools (M-DaC) for XRD
- ライセンス: MIT License
- 引用: H. Nagao, S. Matsunami, M. Suzuki, and H. Yoshikawa: "NIMS Materials Data Conversion Tools (M-DaC) ver 1.1"

### RASファイル

#### データ形式の特徴

RASファイルはRigaku社のX線回折装置SmartLabなどから出力される標準的なデータ形式で、以下の特徴があります。

- ASCII形式: テキストベースのファイル形式で、人間が読める形式
- 構造化されたメタデータ: 測定条件、装置設定、サンプル情報などが体系的に記録
- 3列データ: 角度、強度、減衰補正係数の3列で構成される測定データ
- 区切り文字: アスタリスク（*）で始まる行がメタデータとコメントを示す

#### ファイル構造

```plaintext
*RAS_DATA_START
*FILE_DATETIME 2023-01-15 10:30:00
*SAMPLE_NAME Al2O3_sample
*TARGET_NAME Cu
*TUBE_VOLTAGE 40.0
*TUBE_CURRENT 30.0
*SCAN_MODE continuous
*SCAN_SPEED 2.0
*SCAN_STEP 0.02
*START_ANGLE 10.0
*STOP_ANGLE 90.0
*RAS_HEADER_START
... (詳細なメタデータ)
*RAS_HEADER_END
*RAS_INT_START
10.0000 1200.0000 1.0000
10.0200 1205.0000 1.0000
10.0400 1198.0000 1.0000
... (測定データ)
*RAS_INT_END
*RAS_DATA_END
```

## RDEToolKit で構造化処理を作る

### 開発の流れ

ここで示す手順は一例です。必要に応じて調整してください。

```mermaid
flowchart TD
    A[抽出するメタデータを選ぶ] --> B[環境を準備する]
    B --> C[テンプレートファイルを用意する]
    C --> D[flow を書く]
    D --> E[動作を確認する]
```

### 事前に定義するファイル

RDE にデータを登録するには、次の 2 つのファイルが必要です。

- `invoice.schema.json`: 試料情報(合成条件など)や計測条件など、実験ごとに決まって記録する情報の入力フォームを定義します。
- `metadata-def.json`: 計測装置が出力したファイルから自動で抽出するメタデータを定義します。

これらのファイルは NIMS が提供するツールで作成できます。ローカルで構造化処理を開発するための `invoice.json` も同じツールで作成できます。

- [nims-mdpf/RDE_datasettemplate-schemafile-make-tool - GitHub](https://github.com/nims-mdpf/RDE_datasettemplate-schemafile-make-tool)

各ファイルの書式は[スキーマファイル](/rdetoolkit/usage/metadata_definition_file)を参照してください。

### 事前定義ファイルを用意する

#### 抽出するメタデータを選択する(metadata-def.json)

入力データから抽出するメタデータを事前に決めておきます。利用者やプロジェクトによって、事前に定義するメタデータの数は異なります。

ここでは、測定条件・試料情報・時間・トレーサビリティの観点から、次のメタデータを抽出します。

**A. 測定条件**（Measurement Conditions）

```plaintext
*MEAS_COND_XG_VOLTAGE "40"           # 管電圧（kV）
*MEAS_COND_XG_CURRENT "30"           # 管電流（mA）
*HW_XG_TARGET_NAME "Cu"              # X線源（Cu）
*HW_XG_WAVE_LENGTH_ALPHA1 "1.540593" # 波長α1（Å）
*HW_XG_WAVE_LENGTH_ALPHA2 "1.544414" # 波長α2（Å）
*MEAS_SCAN_START "25.0000"           # 測定開始角度
*MEAS_SCAN_STOP "60.0000"            # 測定終了角度
*MEAS_SCAN_STEP "0.0100"             # 測定ステップ
*MEAS_SCAN_SPEED "8.0000"            # 測定速度（deg/min）
*MEAS_SCAN_MODE "CONTINUOUS"         # 測定モード
```

**B. 試料情報**（Sample Information）

```plaintext
*FILE_SAMPLE "Test Sample"           # 試料名
*FILE_COMMENT "XRD example"          # コメント
*FILE_MEMO "Rigaku XRD memo"         # メモ
*FILE_OPERATOR "English"             # 操作者
*FILE_USERGROUP "Academic"           # ユーザーグループ
```

**C. 時間・トレーサビリティ**（Temporal & Traceability）

```plaintext
*MEAS_SCAN_START_TIME "11/21/2017 08:32:31" # 測定開始時刻
*MEAS_SCAN_END_TIME "11/21/2017 08:37:42"   # 測定終了時刻
*MEAS_DATA_COUNT "3501"                     # データ点数
*FILE_VERSION "1"                           # ファイルバージョン
```

これらの情報をもとに、`metadata-def.json`に以下のように定義します。

> 長いため、先頭の 2 項目だけを抜粋して表示しています。

```json
{
    "file_sample": {
        "name": {
            "ja": "試料名",
            "en": "Sample Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_comment": {
        "name": {
            "ja": "ファイルコメント",
            "en": "File Comment"
        },
        "schema": {
            "type": "string"
        }
    },
    ...
}
```

<details>
<summary>Click to view the full `metadata-def.json`</summary>

```json
{
    "file_sample": {
        "name": {
            "ja": "試料名",
            "en": "Sample Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_comment": {
        "name": {
            "ja": "ファイルコメント",
            "en": "File Comment"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_memo": {
        "name": {
            "ja": "ファイルメモ",
            "en": "File Memo"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_operator": {
        "name": {
            "ja": "操作者",
            "en": "Operator"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_usergroup": {
        "name": {
            "ja": "ユーザーグループ",
            "en": "User Group"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_version": {
        "name": {
            "ja": "ファイルバージョン",
            "en": "File Version"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_xg_target_name": {
        "name": {
            "ja": "X線ターゲット名",
            "en": "X-ray Target Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_xg_target_atomic_number": {
        "name": {
            "ja": "ターゲット原子番号",
            "en": "Target Atomic Number"
        },
        "schema": {
            "type": "integer"
        }
    },
    "hw_xg_wave_length_alpha1": {
        "name": {
            "ja": "波長α1",
            "en": "Wavelength Alpha1"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_xg_wave_length_alpha2": {
        "name": {
            "ja": "波長α2",
            "en": "Wavelength Alpha2"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_xg_wave_length_beta": {
        "name": {
            "ja": "波長β",
            "en": "Wavelength Beta"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_xg_wave_length_unit": {
        "name": {
            "ja": "波長単位",
            "en": "Wavelength Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_xg_focus": {
        "name": {
            "ja": "X線フォーカス",
            "en": "X-ray Focus"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_xg_focus_type": {
        "name": {
            "ja": "フォーカスタイプ",
            "en": "Focus Type"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_xg_voltage": {
        "name": {
            "ja": "管電圧",
            "en": "Tube Voltage"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_xg_current": {
        "name": {
            "ja": "管電流",
            "en": "Tube Current"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_xg_voltage_unit": {
        "name": {
            "ja": "電圧単位",
            "en": "Voltage Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_xg_current_unit": {
        "name": {
            "ja": "電流単位",
            "en": "Current Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_start": {
        "name": {
            "ja": "測定開始角度",
            "en": "Scan Start Angle"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_scan_stop": {
        "name": {
            "ja": "測定終了角度",
            "en": "Scan Stop Angle"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_scan_step": {
        "name": {
            "ja": "測定ステップ",
            "en": "Scan Step"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_scan_speed": {
        "name": {
            "ja": "測定速度",
            "en": "Scan Speed"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_scan_speed_unit": {
        "name": {
            "ja": "測定速度単位",
            "en": "Scan Speed Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_mode": {
        "name": {
            "ja": "測定モード",
            "en": "Scan Mode"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_unit_x": {
        "name": {
            "ja": "X軸単位",
            "en": "X-axis Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_unit_y": {
        "name": {
            "ja": "Y軸単位",
            "en": "Y-axis Unit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_axis_x": {
        "name": {
            "ja": "測定軸X",
            "en": "Scan Axis X"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_resolution_x": {
        "name": {
            "ja": "X軸分解能",
            "en": "X-axis Resolution"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_data_count": {
        "name": {
            "ja": "データ点数",
            "en": "Data Count"
        },
        "schema": {
            "type": "integer"
        }
    },
    "meas_scan_start_time": {
        "name": {
            "ja": "測定開始時刻",
            "en": "Scan Start Time"
        },
        "schema": {
            "type": "string",
            "format": "date-time"
        }
    },
    "meas_scan_end_time": {
        "name": {
            "ja": "測定終了時刻",
            "en": "Scan End Time"
        },
        "schema": {
            "type": "string",
            "format": "date-time"
        }
    },
    "hw_goniometer_name": {
        "name": {
            "ja": "ゴニオメータ名",
            "en": "Goniometer Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_goniometer_id": {
        "name": {
            "ja": "ゴニオメータID",
            "en": "Goniometer ID"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_counter_select_name": {
        "name": {
            "ja": "検出器名",
            "en": "Detector Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_counter_pixel_size": {
        "name": {
            "ja": "検出器ピクセルサイズ",
            "en": "Detector Pixel Size"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_attachment_name": {
        "name": {
            "ja": "アタッチメント名",
            "en": "Attachment Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_attachment_id": {
        "name": {
            "ja": "アタッチメントID",
            "en": "Attachment ID"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_sample_holder_name": {
        "name": {
            "ja": "試料ホルダー名",
            "en": "Sample Holder Name"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_sample_holder_id": {
        "name": {
            "ja": "試料ホルダーID",
            "en": "Sample Holder ID"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_incident_slit": {
        "name": {
            "ja": "入射スリット",
            "en": "Incident Slit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_divergence_slit": {
        "name": {
            "ja": "発散スリット",
            "en": "Divergence Slit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_receiving_slit": {
        "name": {
            "ja": "受光スリット",
            "en": "Receiving Slit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_soller_slit_incident": {
        "name": {
            "ja": "入射側ソーラースリット",
            "en": "Incident Soller Slit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_soller_slit_receiving": {
        "name": {
            "ja": "受光側ソーラースリット",
            "en": "Receiving Soller Slit"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_monochromator": {
        "name": {
            "ja": "モノクロメータ",
            "en": "Monochromator"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_attenuator": {
        "name": {
            "ja": "アッテネータ",
            "en": "Attenuator"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_pha": {
        "name": {
            "ja": "波高分析器",
            "en": "Pulse Height Analyzer"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_offset_theta_s": {
        "name": {
            "ja": "θ試料オフセット",
            "en": "Theta Sample Offset"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_offset_theta_d": {
        "name": {
            "ja": "θ検出器オフセット",
            "en": "Theta Detector Offset"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_offset_two_theta": {
        "name": {
            "ja": "2θオフセット",
            "en": "Two Theta Offset"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_offset_omega": {
        "name": {
            "ja": "ωオフセット",
            "en": "Omega Offset"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_position_z": {
        "name": {
            "ja": "Z位置",
            "en": "Z Position"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_position_zs": {
        "name": {
            "ja": "試料Z位置",
            "en": "Sample Z Position"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_position_zr": {
        "name": {
            "ja": "受光Z位置",
            "en": "Receiving Z Position"
        },
        "schema": {
            "type": "number"
        }
    },
    "meas_cond_axis_position_primary_geometry": {
        "name": {
            "ja": "一次光学系幾何",
            "en": "Primary Geometry"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_incident_primary": {
        "name": {
            "ja": "入射光学系",
            "en": "Incident Primary"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_axis_position_receiving_optics": {
        "name": {
            "ja": "受光光学系",
            "en": "Receiving Optics"
        },
        "schema": {
            "type": "string"
        }
    },
    "hw_goniometer_radius_0": {
        "name": {
            "ja": "ゴニオ半径0",
            "en": "Goniometer Radius 0"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_goniometer_radius_1": {
        "name": {
            "ja": "ゴニオ半径1",
            "en": "Goniometer Radius 1"
        },
        "schema": {
            "type": "number"
        }
    },
    "hw_goniometer_radius_2": {
        "name": {
            "ja": "ゴニオ半径2",
            "en": "Goniometer Radius 2"
        },
        "schema": {
            "type": "number"
        }
    },
    "disp_line_color": {
        "name": {
            "ja": "表示線色",
            "en": "Display Line Color"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_type": {
        "name": {
            "ja": "ファイルタイプ",
            "en": "File Type"
        },
        "schema": {
            "type": "string"
        }
    },
    "file_part_id": {
        "name": {
            "ja": "ファイル部品ID",
            "en": "File Part ID"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_cond_wave_type": {
        "name": {
            "ja": "X線波長タイプ",
            "en": "X-ray Wave Type"
        },
        "schema": {
            "type": "string"
        }
    },
    "meas_scan_unequaly_spaced": {
        "name": {
            "ja": "不等間隔スキャン",
            "en": "Unequally Spaced Scan"
        },
        "schema": {
            "type": "boolean"
        }
    }
}
```

</details>

#### 登録フォームをカスタマイズする(invoice.schema.json)

invoice.schema.jsonを変更することで、登録フォームをカスタマイズできます。今回は測定温度をデータ登録時に手入力で登録できるようにカスタマイズします。以下は`invoice.schema.json`の一部の例です。

もしローカル環境で、カスタマイズした入力フォームを確認したい場合、以下のドキュメントを参照してください。

- [template_viewer - nims-mdpf/RDE_datasettemplate-schemafile-make-tool](https://github.com/nims-mdpf/RDE_datasettemplate-schemafile-make-tool/tree/main/template_viewer)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "myproject/XRD/project",
  "description": "固有情報と試料情報のスキーマ",
  "type": "object",
  "required": [
      "custom",
      "sample"
  ],
  "properties": {
      "custom": {
        "type": "object",
        "label": {
          "ja": "固有情報",
          "en": "Specific Information"
        },
        "required": [],
        "properties": {
          "measurement_temperature": {
              "type": "number",
              "label": {
                "ja": "測定温度",
                "en": "Measurement Temperature"
              },
              "options": {
                "unit": "C"
              }
          }
        }
      },
      "sample": {
        "type": "object",
        "label": {
          "ja": "試料情報",
          "en": "Sample Information"
        },
        "required": [
          "names"
        ],
        "properties": {
          "generalAttributes": {
              "type": "array",
              "items": [
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "e2d20d02-2e38-2cd3-b1b3-66fdb8a11057"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "efcf34e7-4308-c195-6691-6f4d28ffc9bb"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "7cc57dfb-8b70-4b3a-5315-fbce4cbf73d0"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "1e70d11d-cbdd-bfd1-9301-9612c29b4060"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "5e166ac4-bfcd-457a-84bc-8626abe9188f"
                      }
                  }
                },
                {
                  "type": "object",
                  "required": [
                      "termId"
                  ],
                  "properties": {
                      "termId": {
                        "const": "0d0417a3-3c3b-496a-b0fb-5a26f8a74166"
                      }
                  }
                }
              ]
          }
        }
      }
  }
}
```

### 環境を準備する

#### プロジェクトを作る

uv を使う場合は、次のようにプロジェクトを作ります。

```bash
uv init rde-struct-project
cd rde-struct-project
uv add rdetoolkit
```

pip を使う場合は、仮想環境を作ってからインストールします。

```bash
mkdir rde-struct-project
cd rde-struct-project
python3 -m venv .venv
source .venv/bin/activate
pip install rdetoolkit
```

インストールの詳細と対応する Python のバージョンは[インストール](/rdetoolkit/installation)を参照してください。RDEToolKit をインストールすると、`pandas`、`numpy`、`matplotlib` など、データ処理と可視化に使うライブラリも一緒にインストールされます。

#### 構造化処理の雛形を作る

`rdetoolkit init` で、構造化処理の雛形を作ります。

```bash
# pip
python3 -m rdetoolkit init
# uv
uv run python -m rdetoolkit init
```

次のディレクトリとファイルが作られます。

```text
rde-struct-project/
├── container
│   ├── data
│   │   ├── inputdata
│   │   ├── invoice
│   │   │   └── invoice.json
│   │   └── tasksupport
│   │       ├── invoice.schema.json
│   │       └── metadata-def.json
│   ├── modules
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── input
│   ├── inputdata
│   └── invoice
│       └── invoice.json
└── template
    └── tasksupport
        ├── invoice.schema.json
        └── metadata-def.json
```

| ディレクトリ | 用途 |
|---|---|
| `container/` | 構造化処理の本体。ローカルではここで `main.py` を実行します |
| `container/data/` | 構造化処理が読み書きするデータ |
| `container/modules/` | 自分で書く処理のモジュール |
| `input/` | 入力データの置き場。ローカルでの開発には必須ではありません |
| `template/` | RDE に登録するテンプレートファイル。ローカルでの開発には必須ではありません |

作成した `metadata-def.json` と `invoice.schema.json`、ツールで作成した `invoice.json` を配置します。

```bash
cp metadata-def.json invoice.schema.json container/data/tasksupport/
cp invoice.json container/data/invoice/
cp metadata-def.json invoice.schema.json template/tasksupport/
```

入力データ [XRD_RIGAKU.ras](https://github.com/nims-mdpf/M-DaC_XRD/blob/master/source/XRD_RIGAKU.ras) をダウンロードし、`container/data/inputdata/` に置きます。

```bash
cp XRD_RIGAKU.ras container/data/inputdata/
```

#### 設定ファイルを追加する

`container/data/tasksupport/rdeconfig.yml` を作り、入力ファイルを `raw/` にコピーすることと、代表画像からサムネイルを作ることを指定します。

```yaml title="container/data/tasksupport/rdeconfig.yml"
system:
  save_raw: true
  save_nonshared_raw: false
  magic_variable: false
  save_thumbnail_image: true
```

設定項目と、設定ファイルを置く場所の違いは[設定ファイル](/rdetoolkit/user-guide/config)を参照してください。

### 推奨するファイル構成

自分で書く処理は `modules/` に置き、`main.py` からはそれを呼ぶだけにします。

```bash
container
├── data
│   ├── inputdata
│   │   └── XRD_RIGAKU.ras
│   ├── invoice
│   │   └── invoice.json
│   └── tasksupport
│       ├── invoice.schema.json
│       ├── metadata-def.json
│       └── rdeconfig.yml
├── Dockerfile
├── main.py
├── modules
│   ├── __init__.py
│   └── xrd.py
└── requirements.txt
```

| ファイル | 説明 |
|---|---|
| `main.py` | 構造化処理の入口。`modules` の flow を `workflows.run()` に渡します |
| `modules/` | flow とノードを置くパッケージ。空の `__init__.py` を置きます |
| `requirements.txt` | 構造化処理に必要な Python パッケージ |
| `data/` | 構造化処理が読み書きするデータ |

### main.py を書き換える

:::warning[init が作る main.py は v1 形式です]
`rdetoolkit init` が作る `main.py` は、引数なしで `rdetoolkit.workflows.run()` を呼ぶ v1 形式のままです。v2 の flow を使うには、`main.py` を手で次の内容に書き換えてください。
:::

```python title="container/main.py"
from rdetoolkit import workflows

from modules.xrd import xrd_pipeline

if __name__ == "__main__":
    workflows.run(flow=xrd_pipeline, exit_on_failure=True)
```

`exit_on_failure=True` を付けると、失敗時は終了コード 1、一部のタイルだけ失敗したときは終了コード 2 でプロセスが終わります。RDE やコンテナで失敗を検知するために、本番の `main.py` では付けてください。

### flow を書く

`container/modules/xrd.py` に、RAS ファイルを処理する flow を書きます。多くの構造化処理は次の 4 つの処理でできています。

| 処理 | 内容 | 使うもの |
|---|---|---|
| 入力データを読み込む | RAS ファイルを読み、測定データとメタデータに分ける | `read_text` と自作ノード `parse_ras` |
| メタデータを保存する | `metadata-def.json` に従って `metadata.json` を書く | `build_meta`、`save_meta` |
| 構造化ファイルを作る | 測定データを CSV で保存する | `save_csv` |
| グラフを作る | RDE で表示する XRD パターンの画像を作る | `plot_lines` |

`read_text` や `save_csv` は、RDEToolKit が `rdetoolkit.nodes` で提供する組込ノードです。組込ノードの一覧は[組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes)を参照してください。

#### Step1: 入力データを読み込む

RAS ファイルのテキストを、メタデータの辞書と測定データの DataFrame に分ける関数を `@node` で定義します。`@node` を付けた関数は、呼び出しが実行記録に残る点を除けば、普通の Python 関数です。pytest から直接呼んでテストできます。

```python title="container/modules/xrd.py"
import re

import pandas as pd

from rdetoolkit import flow, node
from rdetoolkit.nodes import read_text
from rdetoolkit.types import InputPaths, OutputContext


@node
def parse_ras(text: str) -> tuple[dict[str, str], pd.DataFrame]:
    """RAS のテキストをメタデータと測定データに分ける。"""
    metadata: dict[str, str] = {}
    rows: list[list[float]] = []
    in_data = False
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("*"):
            if line == "*RAS_INT_START":
                in_data = True
            elif line == "*RAS_INT_END":
                break
            elif not in_data:
                parts = line[1:].split(" ", 1)
                if len(parts) == 2 and parts[1].strip():
                    key = re.sub(r"[^a-zA-Z0-9]+", "_", parts[0].lower()).strip("_")
                    metadata[key] = parts[1].strip().strip('"')
        elif in_data:
            parts = line.split()
            if len(parts) == 3:
                angle, intensity, factor = (float(p) for p in parts)
                rows.append([angle, intensity * factor])
    return metadata, pd.DataFrame(rows, columns=["two_theta", "intensity"])


@flow
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadata, df = parse_ras(read_text(paths.rawfiles[0]))
```

入力ファイルは `paths.rawfiles` から取り出します。`rawfiles` には、現在のデータタイルで処理するファイルだけが入っています。invoice モードでは、`inputdata` に置いたファイルがすべて 1 つのタイルに入ります。この例は RAS ファイルを 1 つだけ置く前提なので、先頭の要素を使います。2 つ以上置いても構造化されるのは先頭の 1 つだけなので、Step5 で件数を確かめます。ファイルごとに別のデータタイルとして登録するときは、[MultiDataTile モード](/rdetoolkit/usage/mode/mode_multidatatile)を使います。`read_text` は文字コードを判定してからファイルを読みます。

#### Step2: メタデータを保存する

`build_meta` は抽出した値を `metadata-def.json` の定義に照らし、定義にあるキーだけを型変換して取り出します。`save_meta` はその結果を `meta/metadata.json` に書きます。

```python title="container/modules/xrd.py(flow の部分)"
from rdetoolkit.nodes import build_meta, read_text, save_meta


@flow
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadata, df = parse_ras(read_text(paths.rawfiles[0]))

    meta = build_meta(metadata, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)
```

`metadata-def.json` で `"type": "number"` と定義したキーは数値に、`"format": "date-time"` と定義したキーは日時の文字列に変換されます。定義にないキーは `metadata.json` に書かれません。

#### Step3: 構造化ファイルを作る

測定データを `structured/measurement.csv` に保存します。

```python title="container/modules/xrd.py(flow の部分)"
from rdetoolkit.nodes import build_meta, read_text, save_csv, save_meta


@flow
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadata, df = parse_ras(read_text(paths.rawfiles[0]))

    meta = build_meta(metadata, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)

    save_csv(df, out, "measurement.csv")
```

#### Step4: グラフを作る

`plot_lines` で XRD パターンを描き、`main_image/xrd_graph.png` に保存します。

```python title="container/modules/xrd.py(flow の部分)"
from rdetoolkit.nodes import build_meta, plot_lines, read_text, save_csv, save_meta


@flow
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    metadata, df = parse_ras(read_text(paths.rawfiles[0]))

    meta = build_meta(metadata, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)

    save_csv(df, out, "measurement.csv")
    plot_lines(
        df, out, "xrd_graph.png",
        x="two_theta", y="intensity",
        title="XRD Pattern", xlabel="2Theta (degrees)", ylabel="Intensity",
        grid=True,
    )
```

設定ファイルで `save_thumbnail_image: true` を指定しているので、flow が終わった後に Runner が `main_image/` の画像からサムネイルを作ります。

#### Step5: エラーコードを決める

flow の中で例外が起きると、Runner はそのタイルを失敗として記録し、`data/job.failed` にエラーコードとメッセージを書きます。`@flow` に `error_code` と `error_message` を指定すると、flow の中で起きた例外を、指定したコードとメッセージにまとめられます。`{error}` には元の例外のメッセージが入ります。

```python title="container/modules/xrd.py(flow の部分)"
@flow(error_code=50, error_message="XRD の処理に失敗しました: {error}")
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    ...
```

たとえば測定データの行に数値でない値があると、`job.failed` は次のようになります。

```text title="container/data/job.failed"
ErrorCode=50
ErrorMessage=XRD の処理に失敗しました: could not convert string to float: 'abc'
```

入力ファイルが 1 つでないときは、`StructuredError` を送出して処理を止めます。flow の中で `StructuredError` を送出した場合は、`error_code` の指定にかかわらず、そのエラーコードとメッセージがそのまま `job.failed` に書かれます。エラーコードの規則と終了コードは[エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)を参照してください。

ここまでの `container/modules/xrd.py` の全体は次のとおりです。

```python title="container/modules/xrd.py"
import re

import pandas as pd

from rdetoolkit import flow, node
from rdetoolkit.exceptions import StructuredError
from rdetoolkit.nodes import build_meta, plot_lines, read_text, save_csv, save_meta
from rdetoolkit.types import InputPaths, OutputContext


@node
def parse_ras(text: str) -> tuple[dict[str, str], pd.DataFrame]:
    """RAS のテキストをメタデータと測定データに分ける。"""
    metadata: dict[str, str] = {}
    rows: list[list[float]] = []
    in_data = False
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("*"):
            if line == "*RAS_INT_START":
                in_data = True
            elif line == "*RAS_INT_END":
                break
            elif not in_data:
                parts = line[1:].split(" ", 1)
                if len(parts) == 2 and parts[1].strip():
                    key = re.sub(r"[^a-zA-Z0-9]+", "_", parts[0].lower()).strip("_")
                    metadata[key] = parts[1].strip().strip('"')
        elif in_data:
            parts = line.split()
            if len(parts) == 3:
                angle, intensity, factor = (float(p) for p in parts)
                rows.append([angle, intensity * factor])
    return metadata, pd.DataFrame(rows, columns=["two_theta", "intensity"])


@flow(error_code=50, error_message="XRD の処理に失敗しました: {error}")
def xrd_pipeline(paths: InputPaths, out: OutputContext) -> None:
    if len(paths.rawfiles) != 1:
        raise StructuredError(f"RAS ファイルを 1 つだけ置いてください(置かれたファイル: {len(paths.rawfiles)} 個)", ecode=51)
    metadata, df = parse_ras(read_text(paths.rawfiles[0]))

    meta = build_meta(metadata, paths.tasksupport / "metadata-def.json")
    save_meta(meta, out)

    save_csv(df, out, "measurement.csv")
    plot_lines(
        df, out, "xrd_graph.png",
        x="two_theta", y="intensity",
        title="XRD Pattern", xlabel="2Theta (degrees)", ylabel="Intensity",
        grid=True,
    )
```

#### Step6: 動作を確認する

`container/` で `main.py` を実行します。

```bash
cd container
python3 main.py
echo $?
```

成功すると終了コードは 0 になり、次のファイルができます(空のディレクトリは省略しています)。

```bash
container/data
├── inputdata
│   └── XRD_RIGAKU.ras
├── invoice
│   └── invoice.json
├── logs
│   ├── events_<run_id>.jsonl
│   ├── iterations
│   │   └── iteration_0.json
│   └── run_report_<run_id>.json
├── main_image
│   └── xrd_graph.png
├── meta
│   └── metadata.json
├── raw
│   └── XRD_RIGAKU.ras
├── structured
│   └── measurement.csv
├── tasksupport
│   ├── invoice.schema.json
│   ├── metadata-def.json
│   └── rdeconfig.yml
└── thumbnail
    └── xrd_graph.png
```

`main.py` の代わりに、コマンドで flow を指定して実行することもできます。この場合、結果の RunReport が JSON で標準出力に表示されます。

```bash
cd container
rdetoolkit run modules.xrd:xrd_pipeline
```

`rdetoolkit run` はカレントディレクトリを import できる場所に加えてから `modules.xrd` を読み込みます。

### エラーが発生したときは

失敗した実行では、`container/data/job.failed` にエラーコードとメッセージが書かれます。`container/data/logs/run_report_<run_id>.json` には、タイルごとの成否、各ノードの呼び出し順と所要時間、エラーの内容が記録されます。失敗した実行では、どの段階のどの行で失敗したかを記録した `container/data/logs/diagnostics_<run_id>.json` も書かれます。

原因を調べるには、次のコマンドが使えます。

```bash
rdetoolkit report explain data/logs/run_report_<run_id>.json
rdetoolkit report diagnose data/logs/run_report_<run_id>.json
```

読み方は[実行結果を確認・再現する](/rdetoolkit/usage/run-reports)と[失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging)を参照してください。

## RDE に構造化処理を提出する

動作に問題がなければ、構造化処理を RDE に提出します。プロジェクトのディレクトリで次のコマンドを実行すると、`container/` の中身をまとめた zip ファイルと、点検結果の Markdown ファイル(同じ名前で拡張子が `.md`)ができます。この zip ファイルを RDE に提出します。

```bash
rdetoolkit package -s container -o rde_submit_files.zip
```

zip には、`.` で始まる名前のファイルとディレクトリ(`.git`、`.env`、`.venv` など)、`venv`、`site-packages` は入りません。ほかに含めたくないものは `-e` で指定します。値は正規表現で、ソースディレクトリからの相対パスのどこかに当たると除外します。

:::warning[`-e` を指定すると既定の除外は使われません]
`-e` を 1 つでも指定すると、既定の除外(`.` で始まる名前、`venv`、`site-packages`)は使われず、指定した値だけで除外します。たとえば `-e '^tests'` だけを指定すると、`.env` や `.git` も zip に入ります。隠しファイルも除外したいときは `-e '(^|[\\/])\.'` も指定してください。できた zip の中身は `unzip -l` などで確かめてください。
:::

## 次のステップ

- [flow とノードをテストする](/rdetoolkit/tutorials/testing)
- [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes)
- [データ登録モード](/rdetoolkit/usage/mode/mode)
- [設定ファイル](/rdetoolkit/user-guide/config)
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)
- [CLIについて](/rdetoolkit/usage/cli)
