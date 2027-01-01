---
title: XRD データの構造化処理を作る
slug: tutorials/examples/xrd
sidebar:
  label: XRD
---

このページでは、リガクの X 線回折装置(XRD)が出力する RAS ファイルを RDE に登録する構造化処理を、1 から作ります。実際の測定ファイルを使い、入力ファイルの読み込み、メタデータの抽出、CSV とグラフの作成を順に実装します。

[v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow) で `@flow` と `@node` の書き方を一通り見ておくと、読みやすくなります。所要時間は 30 分ほどです。このページに載せた出力は rdetoolkit 2.0.1 のものです。実行 ID・時刻・処理時間は実行ごとに変わります。

始める前に `pip install rdetoolkit` で rdetoolkit を入れておいてください。詳しくは [インストール](/rdetoolkit/installation) を参照してください。

## 使うデータ

### データ利用に関する謝辞

このページで使うサンプルデータは、国立研究開発法人物質・材料研究機構(NIMS)の「NIMS Materials Data Conversion Tools (M-DaC)」プロジェクトが公開しているものです。

- データ提供: 国立研究開発法人物質・材料研究機構(NIMS)
- プロジェクト: NIMS Materials Data Conversion Tools (M-DaC) for XRD
- リポジトリ: [nims-mdpf/M-DaC_XRD](https://github.com/nims-mdpf/M-DaC_XRD)
- ライセンス: ソースコードは MIT License です。サンプルデータの利用条件は、リポジトリの「Terms of Use and License」に従ってください。
- 引用: H. Nagao, S. Matsunami, M. Suzuki, and H. Yoshikawa: "NIMS Materials Data Conversion Tools (M-DaC) ver 1.1"

このページでは、コミット `1a5c1ef1ddd6947530c9a624562d90464e2a325d` の `source/XRD_RIGAKU.ras` を使います。

### RAS ファイルの構成

RAS ファイルは、リガクの X 線回折装置 SmartLab などが出力するテキストファイルです。`XRD_RIGAKU.ras` は次の 2 つの部分からできています。

- ヘッダー: `*RAS_HEADER_START` から `*RAS_HEADER_END` までです。1 行に 1 項目、`*項目名 "値"` の形で測定条件、装置、試料の情報が書かれています。このファイルには 466 項目あります。
- 測定データ: `*RAS_INT_START` から `*RAS_INT_END` までです。1 行が 1 点で、空白で区切った 3 列(角度 2θ、カウント数、減衰補正係数)が並びます。このファイルには 25° から 60° まで 0.01° 刻みで 3501 点あります。

ファイルの先頭と末尾は次のとおりです。行末は CRLF です。

```text
*RAS_DATA_START
*RAS_HEADER_START
*DISP_LINE_COLOR "4294901760"
*FILE_COMMENT "XRD example"
*FILE_MD5 ""
*FILE_MEMO "Rigaku XRD memo"
*FILE_OPERATOR "English"
...
*MEAS_SCAN_UNIT_X "deg"
*MEAS_SCAN_UNIT_Y "counts"
*RAS_HEADER_END
*RAS_INT_START
25.0000 13.0000 1.0000
25.0100 7.0000 1.0000
25.0200 12.0000 1.0000
...
60.0000 2.0000 1.0000
*RAS_INT_END
*RAS_DATA_END
*DSC_DATA_END
```

## 作るものと流れ

作る構造化処理は、RAS ファイルを 1 つ受け取り、次のファイルを書き出します。

| 出力 | 内容 | 使うノード |
|---|---|---|
| `meta/metadata.json` | ヘッダーから取り出したメタデータ | `build_meta`、`save_meta`(組込) |
| `structured/XRD_RIGAKU.csv` | 角度と強度の 2 列の CSV(ヘッダー 1 行) | `save_csv`(組込) |
| `main_image/XRD_RIGAKU.png` | 横軸 2θ、縦軸強度のグラフ | `plot_lines`(組込) |

RAS ファイルを読む部品は rdetoolkit にないので、ヘッダーと測定データに分けるノード `parse_ras` だけを自分で書きます。ほかは組込ノードを呼ぶだけです。組込ノードの一覧は [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes) にあります。

このページでは次の順に進めます。

1. 抽出するメタデータと送り状の項目を決める
2. プロジェクトを作り、ファイルを置く
3. 入力ファイルを読む
4. メタデータを抽出する
5. CSV を作る
6. グラフを作る
7. すべてをつなぐ
8. 点検・実行して出力を確かめる
9. 送り状に測定日を書き込む(発展)

## 1. 抽出するメタデータと送り状の項目を決める

構造化処理を書く前に、データセットテンプレートの 2 つのファイルを決めます。

- `metadata-def.json`: 入力ファイルから取り出して `metadata.json` に書くメタデータの定義です。
- `invoice.schema.json`: データを登録するときに入力する送り状(invoice)の項目です。登録画面の入力欄になります。

ここでは、このチュートリアル用にあらかじめ選んだ項目を使います。自分の装置でテンプレートを作るときは、残したい情報に合わせて選んでください。書式の詳細は [スキーマファイル](/rdetoolkit/usage/metadata_definition_file) にあります。

### metadata-def.json

RAS ファイルのヘッダー 466 項目から、次の 3 つの観点で 19 項目を選びました。

| 観点 | 項目 |
|---|---|
| 測定条件 | 管電圧、管電流、X 線源のターゲット、波長 Kα1・Kα2、測定開始・終了角度、ステップ、測定速度、測定モード |
| 試料の情報 | 試料名、コメント、メモ、測定者、ユーザーグループ |
| 時刻とトレーサビリティ | 測定開始・終了時刻、データ点数、ファイルバージョン |

{/* test: metadata-def */}
```json title="metadata-def.json"
{
    "meas_cond_xg_voltage": {
        "name": {"ja": "管電圧", "en": "Tube voltage"},
        "schema": {"type": "number"},
        "unit": "$HW_XG_VOLTAGE_UNIT",
        "order": 1,
        "originalName": "MEAS_COND_XG_VOLTAGE"
    },
    "meas_cond_xg_current": {
        "name": {"ja": "管電流", "en": "Tube current"},
        "schema": {"type": "number"},
        "unit": "$HW_XG_CURRENT_UNIT",
        "order": 2,
        "originalName": "MEAS_COND_XG_CURRENT"
    },
    "hw_xg_target_name": {
        "name": {"ja": "X 線源のターゲット", "en": "X-ray target"},
        "schema": {"type": "string"},
        "order": 3,
        "originalName": "HW_XG_TARGET_NAME"
    },
    "hw_xg_wave_length_alpha1": {
        "name": {"ja": "波長 Kα1", "en": "Wavelength Kalpha1"},
        "schema": {"type": "number"},
        "unit": "$HW_XG_WAVE_LENGTH_UNIT",
        "order": 4,
        "originalName": "HW_XG_WAVE_LENGTH_ALPHA1"
    },
    "hw_xg_wave_length_alpha2": {
        "name": {"ja": "波長 Kα2", "en": "Wavelength Kalpha2"},
        "schema": {"type": "number"},
        "unit": "$HW_XG_WAVE_LENGTH_UNIT",
        "order": 5,
        "originalName": "HW_XG_WAVE_LENGTH_ALPHA2"
    },
    "meas_scan_start": {
        "name": {"ja": "測定開始角度", "en": "Scan start"},
        "schema": {"type": "number"},
        "unit": "$MEAS_SCAN_UNIT_X",
        "order": 6,
        "originalName": "MEAS_SCAN_START"
    },
    "meas_scan_stop": {
        "name": {"ja": "測定終了角度", "en": "Scan stop"},
        "schema": {"type": "number"},
        "unit": "$MEAS_SCAN_UNIT_X",
        "order": 7,
        "originalName": "MEAS_SCAN_STOP"
    },
    "meas_scan_step": {
        "name": {"ja": "測定ステップ", "en": "Scan step"},
        "schema": {"type": "number"},
        "unit": "$MEAS_SCAN_UNIT_X",
        "order": 8,
        "originalName": "MEAS_SCAN_STEP"
    },
    "meas_scan_speed": {
        "name": {"ja": "測定速度", "en": "Scan speed"},
        "schema": {"type": "number"},
        "unit": "$MEAS_SCAN_SPEED_UNIT",
        "order": 9,
        "originalName": "MEAS_SCAN_SPEED"
    },
    "meas_scan_mode": {
        "name": {"ja": "測定モード", "en": "Scan mode"},
        "schema": {"type": "string"},
        "order": 10,
        "originalName": "MEAS_SCAN_MODE"
    },
    "file_sample": {
        "name": {"ja": "試料名", "en": "Sample name"},
        "schema": {"type": "string"},
        "order": 11,
        "originalName": "FILE_SAMPLE"
    },
    "file_comment": {
        "name": {"ja": "コメント", "en": "Comment"},
        "schema": {"type": "string"},
        "order": 12,
        "originalName": "FILE_COMMENT"
    },
    "file_memo": {
        "name": {"ja": "メモ", "en": "Memo"},
        "schema": {"type": "string"},
        "order": 13,
        "originalName": "FILE_MEMO"
    },
    "file_operator": {
        "name": {"ja": "測定者", "en": "Operator"},
        "schema": {"type": "string"},
        "order": 14,
        "originalName": "FILE_OPERATOR"
    },
    "file_usergroup": {
        "name": {"ja": "ユーザーグループ", "en": "User group"},
        "schema": {"type": "string"},
        "order": 15,
        "originalName": "FILE_USERGROUP"
    },
    "meas_scan_start_time": {
        "name": {"ja": "測定開始時刻", "en": "Scan start time"},
        "schema": {"type": "string", "format": "date-time"},
        "order": 16,
        "originalName": "MEAS_SCAN_START_TIME"
    },
    "meas_scan_end_time": {
        "name": {"ja": "測定終了時刻", "en": "Scan end time"},
        "schema": {"type": "string", "format": "date-time"},
        "order": 17,
        "originalName": "MEAS_SCAN_END_TIME"
    },
    "meas_data_count": {
        "name": {"ja": "データ点数", "en": "Data count"},
        "schema": {"type": "integer"},
        "order": 18,
        "originalName": "MEAS_DATA_COUNT"
    },
    "file_version": {
        "name": {"ja": "ファイルバージョン", "en": "File version"},
        "schema": {"type": "string"},
        "order": 19,
        "originalName": "FILE_VERSION"
    }
}
```

この定義には、後の手順で使う 2 つの工夫があります。

- `originalName`: 入力ファイルでの項目名です。RAS ファイルのヘッダー名(`MEAS_COND_XG_VOLTAGE` など)を書いておくと、ヘッダーをそのまま辞書にして渡すだけで、組込ノード `build_meta` が定義のキーに対応付けます。名前を付け替えるコードは要りません。
- `"unit": "$HW_XG_VOLTAGE_UNIT"`: `$` で始まる単位は、渡した値の中の別の項目を単位として使うという意味です。RAS ファイルは管電圧の単位を `HW_XG_VOLTAGE_UNIT "kV"` のようにヘッダーに持っているので、単位もファイルから取ります。

### invoice.schema.json

送り状には、ファイルに入っていない情報を登録者が入力する項目を置きます。ここでは固有情報(`custom`)に測定温度と測定日の 2 項目を用意します。測定日は、最後の発展の手順で RAS ファイルから自動で埋めます。試料情報(`sample`)の `generalAttributes` には、RDE が用意している試料の一般項目を用語 ID(`termId`)で並べています。

{/* test: invoice-schema */}
```json title="invoice.schema.json"
{
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "myproject/XRD/project",
    "description": "固有情報と試料情報のスキーマ",
    "type": "object",
    "required": ["custom", "sample"],
    "properties": {
        "custom": {
            "type": "object",
            "label": {"ja": "固有情報", "en": "Specific Information"},
            "required": [],
            "properties": {
                "measurement_temperature": {
                    "type": "number",
                    "label": {"ja": "測定温度", "en": "Measurement Temperature"},
                    "options": {"unit": "C"}
                },
                "measurement_date": {
                    "type": "string",
                    "format": "date",
                    "label": {"ja": "測定日", "en": "Measurement Date"}
                }
            }
        },
        "sample": {
            "type": "object",
            "label": {"ja": "試料情報", "en": "Sample Information"},
            "required": ["names"],
            "properties": {
                "generalAttributes": {
                    "type": "array",
                    "items": [
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "3adf9874-7bcb-e5f8-99cb-3d6fd9d7b55e"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "e2d20d02-2e38-2cd3-b1b3-66fdb8a11057"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "efcf34e7-4308-c195-6691-6f4d28ffc9bb"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "7cc57dfb-8b70-4b3a-5315-fbce4cbf73d0"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "1e70d11d-cbdd-bfd1-9301-9612c29b4060"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "5e166ac4-bfcd-457a-84bc-8626abe9188f"}}},
                        {"type": "object", "required": ["termId"], "properties": {"termId": {"const": "0d0417a3-3c3b-496a-b0fb-5a26f8a74166"}}}
                    ]
                }
            }
        }
    }
}
```

カスタマイズした入力欄を手元で確かめたいときは、[template_viewer](https://github.com/nims-mdpf/RDE_datasettemplate-schemafile-make-tool/tree/main/template_viewer) を使えます。

## 2. プロジェクトを作り、ファイルを置く

### プロジェクトを作る

作業用のディレクトリで `rdetoolkit init` を実行します。

{/* test: init */}
```bash
mkdir xrd-tutorial
cd xrd-tutorial
rdetoolkit init
```

`container/` に構造化処理のコードを、`container/data/` に手元で実行するときの入出力を置きます。作られるファイルの一覧と役割は [v2 で構造化処理を 1 から作る](/rdetoolkit/tutorials/first-flow) を参照してください。

### 入力ファイルを置く

`XRD_RIGAKU.ras` を `container/data/inputdata/` にダウンロードします。ブラウザーで [M-DaC_XRD のページ](https://github.com/nims-mdpf/M-DaC_XRD/blob/1a5c1ef1ddd6947530c9a624562d90464e2a325d/source/XRD_RIGAKU.ras) から保存してもかまいません。

{/* no-test: ネットワークからファイルを取得する。テストでは同じファイルを手元から置く */}
```bash
curl -L -o container/data/inputdata/XRD_RIGAKU.ras https://raw.githubusercontent.com/nims-mdpf/M-DaC_XRD/1a5c1ef1ddd6947530c9a624562d90464e2a325d/source/XRD_RIGAKU.ras
```

### テンプレートのファイルを置く

手順 1 の 2 つのファイルを `container/data/tasksupport/` に置きます。`init` が作った同じ名前のファイルは、手順 1 の内容で上書きします。

次に、送り状の実体 `container/data/invoice/invoice.json` を次の内容で上書きします。RDE で登録するときは、登録画面で入力した内容からこのファイルが作られます。手元で動かすときは、自分で書いたものを使います。測定日(`measurement_date`)はまだ空(`null`)にしておきます。

{/* test: invoice */}
```json title="container/data/invoice/invoice.json"
{
    "datasetId": "",
    "basic": {
        "dateSubmitted": "",
        "dataOwnerId": "00000000000000000000000000000000000000000000000000000000",
        "dataName": "XRD_RIGAKU",
        "instrumentId": null,
        "experimentId": null,
        "description": null
    },
    "custom": {
        "measurement_temperature": 25.0,
        "measurement_date": null
    },
    "sample": {
        "sampleId": "",
        "names": ["Test Sample"],
        "composition": null,
        "referenceUrl": null,
        "description": null,
        "generalAttributes": [],
        "specificAttributes": [],
        "ownerId": "00000000000000000000000000000000000000000000000000000000"
    }
}
```

RDE に登録するテンプレート(`template/`)と、`input/` にも同じファイルを写しておきます。

{/* test: copy-templates */}
```bash
cp container/data/tasksupport/metadata-def.json container/data/tasksupport/invoice.schema.json template/tasksupport/
cp container/data/invoice/invoice.json input/invoice/
```

ここまでのファイルを `rdetoolkit validate all` で検証します。プロジェクトのルート(`xrd-tutorial/`)で実行します。

{/* test: validate-all */}
```bash
rdetoolkit validate all
```

```text
✓ VALID: /path/to/xrd-tutorial/container/data/tasksupport/invoice.schema.json

✓ VALID: /path/to/xrd-tutorial/container/data/tasksupport/metadata-def.json

✓ VALID: /path/to/xrd-tutorial/template/tasksupport/invoice.schema.json

✓ VALID: /path/to/xrd-tutorial/template/tasksupport/metadata-def.json

✓ VALID: /path/to/xrd-tutorial/input/invoice/invoice.json
```

実際の出力では `/path/to` の部分に作業ディレクトリの絶対パスが入ります。

### 設定ファイルを作る

`container/` に移り、`rdetoolkit new config` で設定ファイル `rdeconfig.yaml` を `data/tasksupport/` に作ります。

{/* test: new-config */}
```bash
cd container
rdetoolkit new config -o data/tasksupport
```

```text
Generated rdeconfig.yaml at /path/to/xrd-tutorial/container/data/tasksupport/rdeconfig.yaml
```

作られる内容は次のとおりです。

```yaml title="container/data/tasksupport/rdeconfig.yaml"
system:
  save_raw: false
  save_nonshared_raw: true
  magic_variable: false
  save_thumbnail_image: true
  save_invoice_to_structured: false
  extended_mode: null

traceback: # custom traceback settings
  enabled: false
```

このチュートリアルに関係するのは次の 2 つです。このまま使います。

- `save_nonshared_raw: true`: 入力ファイルを `nonshared_raw/` にコピーします。
- `save_thumbnail_image: true`: flow が成功した後に、`main_image/` の画像からサムネイル画像を `thumbnail/` に作ります。サムネイルを作るコードは書かなくてかまいません。

ほかのキーの意味は [設定ファイル](/rdetoolkit/user-guide/config) を参照してください。

## 3. 入力ファイルを読む

RAS ファイルを、ヘッダーの辞書と測定データの表に分けるノードを書きます。`container/modules/ras.py` を次の内容で作ります。

{/* test: ras-module */}
```python title="container/modules/ras.py"
import pandas as pd

from rdetoolkit import node

ANGLE = "2theta (deg)"
INTENSITY = "intensity (counts)"


@node
def parse_ras(lines: list[str]) -> tuple[dict[str, str], pd.DataFrame]:
    """RAS ファイルの行を、ヘッダーの辞書と測定データの表に分ける。"""
    header: dict[str, str] = {}
    rows: list[tuple[float, float]] = []
    in_data = False
    for line in lines:
        if line == "*RAS_INT_START":
            in_data = True
        elif line == "*RAS_INT_END":
            break
        elif in_data:
            angle, counts, factor = (float(value) for value in line.split())
            rows.append((angle, counts * factor))
        elif line.startswith("*") and " " in line:
            key, value = line[1:].split(" ", 1)
            header[key] = value.strip('"')
    return header, pd.DataFrame(rows, columns=[ANGLE, INTENSITY])
```

`parse_ras` はファイルではなく、行のリストを受け取ります。ファイルを開いて行に分けるのは組込ノード `read_lines` に任せます。`read_lines` は文字コードを判定し、CRLF の改行も取り除いて返します。ファイルの読み込みと中身の解釈を分けておくと、`parse_ras` を短い行のリストでテストできます。

ヘッダーは `*項目名 "値"` の行を、項目名をキー、引用符を外した値を値にした辞書にします。`*RAS_HEADER_START` のように値のない行は飛ばします。測定データは、カウント数に減衰補正係数を掛けた値を強度にします。列名に単位を入れておくと、そのまま CSV の見出しになります。

`@node` を付けた関数は、普通の関数として直接呼べます。flow に組み込む前に、実際のファイルで動きを確かめておきます。`container/check_ras.py` を作ります。

{/* test: check-ras-script */}
```python title="container/check_ras.py"
from rdetoolkit.nodes import read_lines

from modules.ras import parse_ras

header, df = parse_ras(read_lines("data/inputdata/XRD_RIGAKU.ras"))
print(len(header), "header items")
print(header["FILE_SAMPLE"], header["MEAS_COND_XG_VOLTAGE"], header["MEAS_SCAN_START_TIME"])
print(df.head())
print(len(df), "rows")
```

`container/` で実行します。

{/* test: check-ras */}
```bash
python check_ras.py
```

```text
466 header items
Test Sample 40 11/21/2017 08:32:31
   2theta (deg)  intensity (counts)
0         25.00                13.0
1         25.01                 7.0
2         25.02                12.0
3         25.03                 6.0
4         25.04                 3.0
3501 rows
```

ヘッダーが 466 項目、測定データが 3501 点読めました。ヘッダーの値はすべて文字列のままです。数値や日時への変換は次の手順で `build_meta` が行います。`check_ras.py` は確認用なので、この後は使いません。

### parse_ras をテストする

`parse_ras` は行のリストを受け取るので、短い行のリストを渡すだけで pytest のテストを書けます。`container/tests/test_ras.py` を作ります。pytest が入っていなければ、`pip install "rdetoolkit[testing]"` で入れてください。

{/* test: test-ras */}
```python title="container/tests/test_ras.py"
from modules.ras import ANGLE, INTENSITY, parse_ras


def test_parse_ras_splits_header_and_data():
    lines = [
        "*RAS_HEADER_START",
        '*FILE_SAMPLE "Test Sample"',
        "*RAS_HEADER_END",
        "*RAS_INT_START",
        "25.00 13 1.0",
        "25.01 7 2.0",
        "*RAS_INT_END",
    ]

    header, df = parse_ras(lines)

    assert header == {"FILE_SAMPLE": "Test Sample"}
    assert df[ANGLE].tolist() == [25.0, 25.01]
    assert df[INTENSITY].tolist() == [13.0, 14.0]
```

値のない `*RAS_HEADER_START` の行が飛ばされることと、強度にカウント数と減衰補正係数の積が入ることを確かめています。`container/` で実行します。

{/* test: pytest-ras */}
```bash
python -m pytest tests -q
```

```text
.                                                                        [100%]
1 passed in 0.05s
```

flow 全体を Runner で動かすテストの書き方は、[flow とノードをテストする](/rdetoolkit/tutorials/testing) で温度の CSV を題材に説明しています。

## 4. メタデータを抽出する

ここからは、flow の本体 `container/main.py` に書く行を 1 つずつ説明します。ファイル全体は手順 7 で示します。

メタデータは、`parse_ras` が返したヘッダーの辞書を組込ノード `build_meta` に渡して組み立て、`save_meta` で `meta/metadata.json` に保存します。

{/* test: fragment-meta */}
```python title="container/main.py(抜粋)"
metadata = build_meta(header, paths.tasksupport / "metadata-def.json")
save_meta(metadata, out)
```

`build_meta` は、`metadata-def.json` に定義した 19 項目だけをヘッダーから取り出します。手順 1 で書いた `originalName` で RAS の項目名と対応付け、`schema` の型に従って値を変換します。`"40"` は数値の `40` に、`"11/21/2017 08:32:31"` は ISO 8601 形式の `2017-11-21T08:32:31` になります。`$` で始まる単位は、ヘッダーの同じ名前の項目から取ります。

`paths` と `out` は、flow の引数で受け取る入力パスと出力先です。`paths.tasksupport` は `data/tasksupport/`、`out` は `meta/` や `structured/` などの出力先ディレクトリの組です。詳しくは [予約型と依存性注入](/rdetoolkit/concepts/reserved-types) を参照してください。

## 5. CSV を作る

測定データの表を、1 行目に列名を書いた CSV として `structured/` に保存します。ファイル名は入力ファイルの名前に合わせます。

{/* test: fragment-csv */}
```python title="container/main.py(抜粋)"
save_csv(df, out, f"{source.stem}.csv")
```

`save_csv` は既定で 1 行目に列名を書き、表の行番号(index)は書きません。列名は `parse_ras` で付けた `2theta (deg)` と `intensity (counts)` です。小数の書式や文字コードを変える引数は [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes#構造化データを保存する) にあります。

## 6. グラフを作る

横軸に 2θ、縦軸に強度をとった折れ線グラフを、組込ノード `plot_lines` で `main_image/` に保存します。

{/* test: fragment-plot */}
```python title="container/main.py(抜粋)"
plot_lines(
    df, out, f"{source.stem}.png",
    x=ANGLE, y=INTENSITY,
    title=header["FILE_SAMPLE"], xlabel="2θ (deg)", ylabel="Intensity (counts)",
    legend=False,
)
```

`x` と `y` には列名を渡します。系列が 1 本なので凡例は消し、タイトルにはヘッダーの試料名を使います。`main_image/` の画像は、RDE のデータ詳細画面で代表画像として表示されます。対数軸や軸の範囲などの引数は [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes#グラフを描く) にあります。

## 7. すべてをつなぐ

ここまでの部品を flow にまとめます。`container/main.py` を次の内容に置き換えます。`init` が作った `main.py` は使いません。

{/* test: main-basic */}
```python title="container/main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import build_meta, plot_lines, read_lines, save_csv, save_meta
from rdetoolkit.types import InputPaths, OutputContext

from modules.ras import ANGLE, INTENSITY, parse_ras


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    source = paths.rawfiles[0]
    header, df = parse_ras(read_lines(source))

    metadata = build_meta(header, paths.tasksupport / "metadata-def.json")
    save_meta(metadata, out)

    save_csv(df, out, f"{source.stem}.csv")

    plot_lines(
        df, out, f"{source.stem}.png",
        x=ANGLE, y=INTENSITY,
        title=header["FILE_SAMPLE"], xlabel="2θ (deg)", ylabel="Intensity (counts)",
        legend=False,
    )


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

`paths.rawfiles` には、このデータタイル(flow を 1 回呼ぶ単位)の入力ファイルが入っています。今回は RAS ファイル 1 つなので、先頭の 1 つを使います。`inputdata/` を自分で探す必要はありません。

flow の中身は上から順に実行される普通の Python です。最後の `workflows.run(...)` は、`python main.py` で実行したときの入口です。

## 8. 点検・実行して出力を確かめる

### 実行する前に点検する

`container/` で `rdetoolkit doctor` を実行します。`--ref main:pipeline` を付けると、入力ファイル、設定、送り状に加えて、`main.py` の `pipeline` を import できるか、すべての引数に値を渡せるかも確かめます。

{/* test: doctor */}
```bash
rdetoolkit doctor --ref main:pipeline
echo $?
```

```text
doctor: passed (data root: data, mode: invoice)
Static preflight only: the flow was not executed, so a passing doctor does not prove that processing succeeds.
0
```

`inputdata/` に RAS ファイルを置き忘れていると、ここで `warning: inputs.files` が出ます。`doctor` は flow を実行しないので、合格しても処理が最後まで成功するとは限りません。

### 実行する

`rdetoolkit run` に flow を渡して実行します。

{/* test: run-main */}
```bash
rdetoolkit run main:pipeline
echo $?
```

```text
{
  "schema_version": "2",
  "run_id": "6994caddbbb945c9b9dd4645cc1dbf65",
  "status": "success",
  "flow_id": "main.pipeline",
  "mode": "invoice",
  "started_at": "2026-12-19T15:36:15",
  "duration_ms": 82.24105834960938,
  "config_digest": "sha256:c6def27a7dc7a5ede0fd9f7f884e43c965303e2bcc4301dc463a7ad5447e21aa",
  "iterations": [
    {
      "index": 0,
      "datatile_id": "XRD_RIGAKU",
      "status": "completed",
      "node_calls": [
        {
          "call_id": "rdetoolkit.nodes.io.read_lines#1",
          "node_id": "rdetoolkit.nodes.io.read_lines",
          "seq": 1,
          "status": "completed",
          "duration_ms": 2.2882920020492747
        },
        {
          "call_id": "modules.ras.parse_ras#2",
          "node_id": "modules.ras.parse_ras",
          "seq": 2,
          "status": "completed",
          "duration_ms": 2.2336249967338517
        },
        {
          "call_id": "rdetoolkit.nodes.meta.build_meta#3",
          "node_id": "rdetoolkit.nodes.meta.build_meta",
          "seq": 3,
          "status": "completed",
          "duration_ms": 6.88724999781698
        },
        {
          "call_id": "rdetoolkit.nodes.meta.save_meta#4",
          "node_id": "rdetoolkit.nodes.meta.save_meta",
          "seq": 4,
          "status": "completed",
          "duration_ms": 0.2971659996546805
        },
        {
          "call_id": "rdetoolkit.nodes.structured.save_csv#5",
          "node_id": "rdetoolkit.nodes.structured.save_csv",
          "seq": 5,
          "status": "completed",
          "duration_ms": 4.229582991683856
        },
        {
          "call_id": "rdetoolkit.nodes.plot.plot_lines#6",
          "node_id": "rdetoolkit.nodes.plot.plot_lines",
          "seq": 6,
          "status": "completed",
          "duration_ms": 52.740708997589536
        }
      ],
      "error": null,
      "title": "XRD_RIGAKU",
      "target": "data/inputdata",
      "stacktrace": null
    }
  ],
  "warnings": [],
  "error": null
}
0
```

表示されるのは実行の結果をまとめた RunReport(実行レポート)で、同じ内容が `data/logs/run_report_<run_id>.json` に保存されます。`status` が `success`、終了コードが 0 なら成功です。`node_calls` には、flow の中で呼んだノードが呼んだ順に並びます。自分で書いた `parse_ras` は `modules.ras.parse_ras` という ID で記録されています。

### 出力を確かめる

`data/` の下に次のファイルができます(入力として置いたものを除きます)。

```text
data/
├── invoice/invoice.json
├── meta/metadata.json
├── structured/XRD_RIGAKU.csv
├── main_image/XRD_RIGAKU.png
├── thumbnail/XRD_RIGAKU.png
├── nonshared_raw/XRD_RIGAKU.ras
└── logs/
    ├── run_report_<run_id>.json
    ├── events_<run_id>.jsonl
    └── iterations/iteration_0.json
```

`thumbnail/XRD_RIGAKU.png` と `nonshared_raw/XRD_RIGAKU.ras` は flow ではなく Runner が書いたものです。手順 2 の設定に従って、サムネイル画像を作り、入力ファイルをコピーしています。`invoice/invoice.json` は、インボイスモードでは入力と出力が同じファイルです。このほか `raw/` や `other_image/` などの空のディレクトリも作られます。ディレクトリの役割は [ディレクトリ構成](/rdetoolkit/usage/structured_process/directory) にまとめています。

`meta/metadata.json` には、定義した 19 項目が型と単位付きで入ります。

```json title="data/meta/metadata.json"
{
    "constant": {
        "meas_cond_xg_voltage": {
            "value": 40,
            "unit": "kV"
        },
        "meas_cond_xg_current": {
            "value": 30,
            "unit": "mA"
        },
        "hw_xg_target_name": {
            "value": "Cu"
        },
        "hw_xg_wave_length_alpha1": {
            "value": 1.540593,
            "unit": "Angstrom"
        },
        "hw_xg_wave_length_alpha2": {
            "value": 1.544414,
            "unit": "Angstrom"
        },
        "meas_scan_start": {
            "value": 25.0,
            "unit": "deg"
        },
        "meas_scan_stop": {
            "value": 60.0,
            "unit": "deg"
        },
        "meas_scan_step": {
            "value": 0.01,
            "unit": "deg"
        },
        "meas_scan_speed": {
            "value": 8.0,
            "unit": "deg/min"
        },
        "meas_scan_mode": {
            "value": "CONTINUOUS"
        },
        "file_sample": {
            "value": "Test Sample"
        },
        "file_comment": {
            "value": "XRD example"
        },
        "file_memo": {
            "value": "Rigaku XRD memo"
        },
        "file_operator": {
            "value": "English"
        },
        "file_usergroup": {
            "value": "Academic"
        },
        "meas_scan_start_time": {
            "value": "2017-11-21T08:32:31"
        },
        "meas_scan_end_time": {
            "value": "2017-11-21T08:37:42"
        },
        "meas_data_count": {
            "value": 3501
        },
        "file_version": {
            "value": "1"
        }
    },
    "variable": []
}
```

CSV の先頭を見ます。

{/* test: csv-head */}
```bash
head -n 4 data/structured/XRD_RIGAKU.csv
```

```text
2theta (deg),intensity (counts)
25.0,13.0
25.01,7.0
25.02,12.0
```

1 行目が列名、2 行目からが測定データです。データ行は 3501 行あります。

`main_image/XRD_RIGAKU.png` は次のグラフです。

![XRD_RIGAKU.ras から作ったグラフ。横軸 2θ が 25° から 60°、縦軸が強度](/rdetoolkit/blume-assets/content/img/tutorial_xrd_rigaku.png)

### うまくいかないとき

flow の途中で例外が起きると、`rdetoolkit run` は終了コード 1 で終わり、`data/job.failed` にエラーコードとメッセージを書きます。たとえば RAS ファイルを置かずに実行すると、`paths.rawfiles[0]` で `tuple index out of range` になります。原因の調べ方は次のページを参照してください。

- [失敗した実行の原因を調べる](/rdetoolkit/tutorials/debugging): `job.failed`、`rdetoolkit report diagnose`、`rdetoolkit report explain` の順に原因の行までたどります。
- [flow とノードをテストする](/rdetoolkit/tutorials/testing): 温度の CSV を題材に、ノードと flow に pytest のテストを付けます。

`main.py` は普通の Python スクリプトなので、エディターのデバッガーで `container/` から `main.py` を実行すれば、flow やノードの中にブレークポイントを置いて止められます。

## 9. 送り状に測定日を書き込む(発展)

構造化処理は、出力ファイルを作るだけでなく、送り状の値を書き換えることもできます。ここでは、登録者が測定日を入力しなかったときに、RAS ファイルの測定開始時刻から送り状の `custom.measurement_date` を埋めます。

`container/main.py` を次の内容に置き換えます。手順 7 から変わるのは、import、`pipeline` の引数 `invoice`、最後の `if` の 3 か所です。

{/* test: main-invoice */}
```python title="container/main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.nodes import (
    build_meta,
    plot_lines,
    read_lines,
    save_csv,
    save_invoice,
    save_meta,
    set_custom_fields,
)
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext

from modules.ras import ANGLE, INTENSITY, parse_ras


@flow
def pipeline(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    source = paths.rawfiles[0]
    header, df = parse_ras(read_lines(source))

    metadata = build_meta(header, paths.tasksupport / "metadata-def.json")
    save_meta(metadata, out)

    save_csv(df, out, f"{source.stem}.csv")

    plot_lines(
        df, out, f"{source.stem}.png",
        x=ANGLE, y=INTENSITY,
        title=header["FILE_SAMPLE"], xlabel="2θ (deg)", ylabel="Intensity (counts)",
        legend=False,
    )

    if not invoice.raw["custom"].get("measurement_date"):
        updated = set_custom_fields(invoice, {"measurement_date": header["MEAS_SCAN_START_TIME"]})
        save_invoice(updated, out)


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

- 引数に `invoice: InvoiceData` を足すと、Runner がこのタイルの送り状を渡します。`invoice.raw` が `invoice.json` の中身の辞書です。
- `set_custom_fields` は、`custom` の値を `invoice.schema.json` の型と形式に合わせて変換し、新しい送り状を返します。`measurement_date` は `format: date` なので、`"11/21/2017 08:32:31"` は `2017-11-21` になります。元の `invoice` は変わりません。
- `save_invoice` は、このタイルの `invoice/invoice.json` に送り状を書きます。

実行して、送り状の `custom` を表示します。

{/* test: run-invoice */}
```bash
rdetoolkit run main:pipeline > /dev/null
python -c "import json; print(json.load(open('data/invoice/invoice.json'))['custom'])"
```

```text
{'measurement_temperature': 25.0, 'measurement_date': '2017-11-21'}
```

測定日が RAS ファイルから埋まりました。登録者が測定日を入力していたときは、その値をそのまま残します。

:::note[インボイスモードでは入力の invoice.json が書き換わります]
インボイスモードでは、`data/invoice/invoice.json` は入力であると同時に出力先です。一度実行すると測定日が入った状態になるので、もう一度この動きを試すときは `measurement_date` を `null` に戻してください。
:::

`set_custom_fields` の変換の規則と、`save_invoice` の詳しい使い方は [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes#送り状を書き換える) にあります。

## 次のステップ

- [flow とノードをテストする](/rdetoolkit/tutorials/testing): 温度の CSV を題材に、Runner を通した flow のテストまで書きます。
- [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes): このページで使わなかった読み込み・画像・グラフのノードを調べます。
- [RDE_XRD: 領域ごとの状態を値の受け渡しにする](/rdetoolkit/migration/cases/xrd): RAS 以外の形式(rasx、TXT、uxd)も扱う公開テンプレートを書き直した事例です。
- [コマンドラインツール](/rdetoolkit/usage/cli): できあがった構造化処理を `rdetoolkit package` で提出用の zip にまとめる方法を説明します。
