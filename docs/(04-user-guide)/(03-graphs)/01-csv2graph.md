---
title: CSV をグラフにする(csv2graph と rdetoolkit plot)
slug: usage/structured_process/csv2graph
sidebar:
  label: CSV をグラフにする
---

## 概要

このページでは、CSV ファイルや pandas の DataFrame から、グラフの画像(PNG)と操作できる HTML のグラフ(Plotly)を作る方法を説明します。Python からは関数 `csv2graph` と `plot_from_dataframe` を、コマンドラインからは `rdetoolkit plot` を使います。バッテリーのサイクルデータ、X 線回折(XRD)、X 線光電子分光(XPS)などの実験データを想定しています。

コマンド名は `rdetoolkit plot` です。以前の `csv2graph` というコマンド名は非推奨の別名として残っていますが、実行すると警告が出て、v2.1 で削除されます。Python の関数名 `csv2graph` は変わりません。

| 以前のコマンド | 現在のコマンド |
|---|---|
| `rdetoolkit csv2graph data.csv` | `rdetoolkit plot data.csv` |

詳細な実行例は[csv2graph サンプル集](/usage/structured_process/csv2graph_samples)を参照してください。`csv2graph` の土台になっている仕様起点の API(`render_graph`、`GraphSpec`、独自の表の読み取りと描画エンジン、`OutputContextSink`、成果物のマニフェスト)は[グラフエンジンで描く](/usage/structured_process/graph_engine)を参照してください。

> 2.0.0rc1 では、コマンド名は `csv2graph` のままです。`rdetoolkit plot`、`--csv-format auto`、`--detect`、`--xmin` などの片側の範囲指定は、2.0.0rc1 の次のリリースで入ります(CHANGELOG_v2.md の Unreleased)。

## 主な機能

- **多様なCSVフォーマット対応**: 標準CSV、転置CSV、ヘッダー無しCSV、メタデータ行付きCSVに対応し、形式の自動判定もできる
- **柔軟なプロットモード**: 統合プロット（overlay）と個別プロット（individual）
- **Direction機能**: Charge/Discharge/Restなどの状態変化を色分けして可視化
- **表示制御**: グリッド表示、軸反転、軸範囲指定、ログスケール
- **ヘッダ名の自動humanize**: snake_caseのヘッダを自動的にTitle Caseに変換
- **凡例制御**: 凡例項目数制限、凡例位置指定、追加情報表示
- **出力形式**: PNG画像（デフォルト）、インタラクティブHTML（オプション）

## 構造化処理への組み込み

```python
from rdetoolkit.graph import csv2graph

# 作成したcsvをグラフ化
csv2graph(
    "data.csv",
    main_image_dir="main_image",
    output_dir="other_image",
)
```

`@flow` の中では、出力先に `OutputContext` のパスを渡します。

```python title="main.py"
from pathlib import Path

from rdetoolkit import flow, node
from rdetoolkit.graph import csv2graph
from rdetoolkit.types import InputPaths, OutputContext


@node
def plot_csv(csv_path: Path, out: OutputContext) -> None:
    csv2graph(
        csv_path,
        main_image_dir=out.main_image,
        output_dir=out.other_image,
    )


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    plot_csv(paths.rawfiles[0], out)
```

`csv2graph` はノードではないため、`@flow` から直接呼ぶと実行記録（コールログ）に残りません。記録に残したい場合は、上の例のように `@node` を付けた関数で包みます。DataFrame から折れ線グラフを1枚描くだけなら、組み込みノード `rdetoolkit.nodes.plot_lines` も使えます。`plot_lines` は DataFrame と `OutputContext` とファイル名を受け取り、`main_image` に画像を保存します([組込ノード](/usage/builtin-nodes#グラフを描く)を参照)。2.0.0rc1 の `plot_lines` はすべての列をインデックスに対して描きます。列を選ぶ `x=` / `y=` などのオプションは、2.0.0rc1 の次のリリースで追加されます（CHANGELOG_v2 の Unreleased）。凡例の配置ポリシー、Direction による色分け、個別プロット、HTML 出力が必要な場合は `csv2graph` を使ってください。

## CSVフォーマット対応

### standard（標準CSV）

ヘッダー行を持つ標準的なCSV形式です。デフォルトで使用されます。

```csv
X,Y1,Y2
1,10,20
2,15,25
3,20,30
```

### transpose（転置CSV）

行指向のCSVデータを転置して読み込みます。

```csv
X,1,2,3
Y1,10,15,20
Y2,20,25,30
```

### noheader（ヘッダー無しCSV）

ヘッダー行が無いCSVファイルです。列は自動的に`Column_0`, `Column_1`のように命名されます。

```csv
1,10,20
2,15,25
3,20,30
```

### meta_block・auto・インストール済みの読み取り

- `csv_format="meta_block"` は、先頭に `#` で始まるメタデータ行があり、その後にヘッダー行が続くファイルを読みます。組込ノード `save_csv` の `preamble=` で書いたファイルがこの形です。
- `csv_format="auto"`(CLI では `--csv-format auto`)は、ファイルの先頭(最大 64 KiB・50 行)を読み取り専用で調べ、形式・文字コード・区切り文字を判定します。確信が持てないファイルは推測せずに `AmbiguousFormatError` になり、メッセージに候補とその根拠、対処方法(形式を明示する)が示されます。空のファイルは `InvalidCSVFormatError` です。
- `csv_format` には、エントリーポイント `rdetoolkit.graph.readers` でインストールされた読み取りの ID も指定できます([グラフエンジンで描く](/usage/structured_process/graph_engine)を参照)。
- `rdetoolkit plot data.csv --detect` は、`auto` の判定結果(選ばれる読み取り、根拠、列名、行数)を表示し、描画せずに終了します。

既定は従来どおり `standard` です。

```bash
rdetoolkit plot data.csv --detect
rdetoolkit plot data.csv --csv-format auto
```

## プロットモード

### overlay（統合プロット）

すべての系列を1つのグラフに重ね合わせて表示します。デフォルトモードです。

- **代表画像**: 全系列を統合した画像を常に生成
- **個別画像**: 複数のY系列が指定されている場合のみ自動生成。単一系列ではデフォルトで出力されません（`no_individual=False` を明示すると常に生成）。

### individual（個別プロット）

各系列を個別のグラフとして生成します。統合プロットはスキップされます。`mode="individual"` と `no_individual=True` は同時に指定できません(`PlotRequestError`)。

### 単位の異なる系列

統合プロットで単位が混在し(たとえば `voltage (V)` と `current (A)`)、`y_label` を指定していない場合も統合プロットは作成されますが、`GraphUserWarning` が出て、y 軸ラベルにすべての単位が並びます(`Voltage (V) / Current (A)`)。個別プロットはそれぞれの列に合わせたラベルになります。単位は文字列として比較し、換算はしません。`render_graph` は既定ではこのような統合プロットを拒否し、`GraphSpec(unit_policy="split")` で単位ごとに 1 枚ずつ作れます。

### 2 軸プロットには対応していません

第 2 の y 軸を持つプロット(2 軸プロット)には対応していません。`mode` に指定できるのは `"overlay"` と `"individual"` だけです。`mode="dual_axis"` は `PlotRequestError`(`reason="invalid_mode"`)になり、`rdetoolkit plot --mode dual_axis` は終了コード 2 で終わります。互換性のため `PlotMode.DUAL_AXIS`、`PlotConfigBuilder.set_y2_axis`、`PlotConfig.y2_axis` は引き続き import できますが、これらを使った設定を描画すると、何かを描画・出力する前に `PlotRequestError`(`reason="dual_axis_unsupported"`)になります。

単位の異なる系列を表示するには、次のどれかを使ってください。

- `render_graph` に `GraphSpec(unit_policy="split")` を渡す: 単位ごとに統合プロットを作成
- `mode="individual"`: 系列ごとに 1 枚、それぞれの単位をラベルに表示
- `Axes.twinx()` で Matplotlib の図を自分で作成し、組込ノード `save_figure` で保存する

## Direction機能

Direction機能を使用すると、Charge/Discharge/Restなどの状態変化を異なる色で可視化できます。

### Direction列の指定

```python
csv2graph(
    "battery_data.csv",
    direction_cols="direction",  # direction列を指定
)
```

### Directionフィルタリング

特定のdirection値のみを表示できます。

```python
csv2graph(
    "battery_data.csv",
    direction_cols="direction",
    direction_filter=["Charge", "Discharge"],  # ChargeとDischargeのみ表示
)
```

### Direction色のカスタマイズ

各direction値に対して色を指定できます。

```python
csv2graph(
    "battery_data.csv",
    direction_cols="direction",
    direction_colors={
        "Charge": "#FF6B6B",
        "Discharge": "#4ECDC4",
        "Rest": "#95E1D3",
    }
)
```

## 表示制御オプション

### グリッド表示

```python
csv2graph("data.csv", grid=True)
```

### 軸反転

X軸やY軸を反転できます。XPSスペクトルなどで有用です。HTML出力の軸も同じく反転します。

```python
csv2graph(
    "xps_data.csv",
    invert_x=True,  # X軸を反転
    invert_y=False,
)
```

### 軸範囲指定

表示する軸の範囲を指定できます。

```python
csv2graph(
    "data.csv",
    xlim=(0, 100),    # X軸範囲: 0-100
    ylim=(0, 50),     # Y軸範囲: 0-50
)
```

片側だけの指定もできます。`xlim=(0, None)` は下限だけを固定し、上限は自動のままです(`ylim=(None, 10)` は上限だけを固定します)。CLI では `--xmin`、`--xmax`、`--ymin`、`--ymax` でそれぞれ片側だけを指定できます。同じ軸で `--xlim` / `--ylim` と併用すると使い方の誤り(終了コード 2)です。逆順の範囲(`min > max`)は軸を反転します。有限でない値、等しい上下限、対数軸での 0 以下の値は、何かを書き込む前に `PlotRequestError`(`reason="invalid_axis_limits"`)になります。HTML 出力にも同じ範囲が適用されます。

```python
csv2graph("data.csv", xlim=(0, None))   # X軸は 0 から、上限は自動
```

```bash
rdetoolkit plot data.csv --xmin 0
```

### ログスケール

X軸やY軸をログスケールで表示できます。

```python
csv2graph(
    "data.csv",
    logx=False,  # X軸: リニアスケール
    logy=True,   # Y軸: ログスケール
)
```

## 目盛りラベルの表記形式

プロットする値が桁数の大きく異なる範囲にまたがると、matplotlibのデフォルト目盛りは軸の上端付近に小さなオフセット表記（例: `x10^-5`）を表示することがあり、見た目上誤解を招く場合があります。csv2graphでは、明示的に設定されていない軸に対して、読みやすい目盛りフォーマット（主目盛りを最大6本に制限し、オフセット表記のフォントサイズを目盛りラベルと揃える）を自動的に適用します。

より細かく制御したい場合は`x_tick_format` / `y_tick_format`を指定します。

- `auto`（デフォルト）: 値が10のべき乗で`-3`〜`4`の範囲を超えた場合のみ、自動的に`x10^n`表記に切り替えます。
- `plain`: 常にプレーン表記（非科学的記数法）の数値を表示します。
- `sci`: 常に科学的記数法（`x10^n`）で表示します。
- `eng`: SI接頭辞のようなサフィックスを付けた工学表記（例: `3.6 M`）で表示します。

```python
csv2graph(
    "data.csv",
    y_tick_format="eng",
)
```

```bash
rdetoolkit plot data.csv --y-tick-format eng
```

軸ラベルは、CSVヘッダから求めたラベルに単位を付けて作られます。ヘッダ `Voltage (V)` からは `Voltage (V)` が作られ、単位が二重に付くことはありません。`plot_from_dataframe` の `x_label` / `y_label` で軸ラベルを指定した場合は、その文字列がそのまま表示されます。CSVヘッダから軸ラベルや単位がどのように導出されるかについては、後述の「ヘッダ名の自動変換」セクションを参照してください。

## ヘッダ名の自動変換

CSVヘッダがsnake_case形式の場合、軸ラベルや凡例では自動的にTitle Caseに変換されます。

| 元のヘッダ | 変換後 |
|----------|--------|
| `battery_voltage` | `Battery Voltage` |
| `current_density` | `Current Density` |
| `cycle_number` | `Cycle Number` |
| `discharge_capacity` | `Discharge Capacity` |

単位表記も保持されます：
- `battery_voltage (V)` → `Battery Voltage (V)`

## 列指定

### X列とY列の指定

列は整数インデックス、列名、またはそれらのリストで指定できます。

```python
# インデックスで指定
csv2graph("data.csv", x_col=0, y_cols=[1, 2, 3])

# 列名で指定
csv2graph("data.csv", x_col="time", y_cols=["voltage", "current"])

# 混在も可能
csv2graph("data.csv", x_col=0, y_cols=["voltage", 2])
```

### デフォルト動作

- `x_col=None`: 最初の列がX軸に使用されます
- `y_cols=None`: X列以外のすべての列がY軸に使用されます

## 出力制御

### 出力ディレクトリ

```python
csv2graph(
    "data.csv",
    output_dir="plots",           # 基本出力ディレクトリ
    main_image_dir="main_plots",  # 統合プロット用ディレクトリ
)
```

- `output_dir`: PNG（個別 / 統合）の出力先（`main_image_dir` がない場合）
- `html_output_dir`: HTML出力の保存先。`csv2graph()` は `output_dir` を変えてもデフォルトでCSVと同じディレクトリにHTMLを保存します。必要に応じてこのオプション（CLI: `--html-output-dir`）で変更してください。
- `main_image_dir`: 統合プロット（PNG）の保存先（指定時のみ）

### 個別プロットのスキップ

単一系列のCSVでは、デフォルトで統合プロットのみが生成されます。
複数系列でも個別プロットを抑止したい場合：

```python
csv2graph("data.csv", no_individual=True)
```

### HTML出力

インタラクティブなPlotlyグラフを生成します。

```python
csv2graph("data.csv", html=True)
```

デフォルトではHTMLはCSVと同じ場所に書き出されます。別の場所に保存したい場合は `html_output_dir`（CLI: `--html-output-dir`）を指定してください。

**注意**: Plotlyライブラリのインストールが必要です。

### 凡例制御

```python
csv2graph(
    "data.csv",
    legend_loc="upper right",     # 凡例位置
    legend_info="Cell: 18650\n25C",  # 追加情報
    max_legend_items=10,           # 最大項目数
)
```

凡例項目数が`max_legend_items`を超えると、凡例は自動的に非表示になります。

#### 凡例配置ポリシー

複数系列をオーバーレイ表示すると、凡例がプロット領域と重なることがあります。
`legend_policy` で凡例の配置を制御できます。

| policy           | 動作                                                                     |
| ---------------- | ------------------------------------------------------------------------ |
| `legacy`（デフォルト） | `legend_loc` と `max_legend_items` による既存動作を維持する              |
| `auto`           | 凡例項目数に応じて配置を自動的に選択する                                   |
| `inside`         | `legend_loc` を用いてプロット領域内に表示する                              |
| `outside_right`  | プロット領域の外側・右側に配置する                                        |
| `outside_bottom` | プロット領域の外側・下側に配置する                                        |
| `hide`           | 凡例を表示しない                                                          |

`auto` は項目数に応じて次のように配置を切り替えます。

| 条件（デフォルト値の場合） | 配置 |
| -------------------------- | ---- |
| 1〜8項目（`legend_outside_threshold` 以下） | `inside` |
| 9〜20項目 | `outside_right` |
| 21項目以上（`legend_bottom_threshold` 以上） | `outside_bottom` |
| `max_legend_items` 超過 | `hide` |

```python
# 系列数が多い場合に凡例を自動でプロット外へ配置
csv2graph(
    "data.csv",
    legend_policy="auto",
    legend_outside_threshold=8,   # 8項目を超えると右外側配置に切り替え
    legend_bottom_threshold=21,   # 21項目以上で下側配置に切り替え（Noneで無効化）
    max_legend_items=30,
)

# 凡例を強制的にプロット右外側に配置
csv2graph(
    "data.csv",
    legend_policy="outside_right",
)

# 凡例を強制的にグラフ下側に3列で配置
csv2graph(
    "data.csv",
    legend_policy="outside_bottom",
    legend_ncol=3,
)

# 30項目程度の凡例を10列（約3段）でグラフ下側に配置
csv2graph(
    "data.csv",
    legend_policy="outside_bottom",
    legend_ncol=10,
)
```

`outside_right` / `outside_bottom` では、プロット領域を縮小して凡例スペースを作るのではなく、
凡例のサイズに応じてFigure（キャンバス）側を拡張します。系列数が多くてもグラフ本体の描画サイズは維持されます。

`legend_policy` は Plotly HTML 出力（`--html`）にも反映されます。`hide` は凡例を非表示にし、`inside` / `outside_right` / `outside_bottom` は対応する Plotly の凡例位置にマッピングされます（`legacy` は従来どおり Plotly のデフォルト位置に表示）。

`legend_policy` に未対応の値を渡すと `ValueError` が送出されます。

`legend_policy` のデフォルトは `"legacy"` のため、明示的に指定しない限り既存コードの動作に影響はない。

## Python実行例

### 基本的なCSV変換

```python
from rdetoolkit.graph import csv2graph

# 最もシンプルな使用方法
csv2graph("data.csv")

# 出力先を指定
csv2graph(
    "experiment.csv",
    output_dir="plots",
    logy=True,
    title="Experiment Summary",
)
```

### 列選択と個別プロット生成

```python
from rdetoolkit.graph import csv2graph

# 統合プロットと個別プロットの両方を生成
csv2graph(
    "measurements.csv",
    output_dir="overlay_and_series",
    mode="overlay",
    x_col="time_s",
    y_cols=["voltage_v", "current_ma"],
    legend_loc="upper right",
    max_legend_items=5,
)

# 個別プロットのみを生成
csv2graph(
    "multi_sensor.csv",
    output_dir="per_series",
    mode="individual",
    x_col=0,
    y_cols=[1, 2, 3, 4],
    grid=True,
)
```

### Direction機能の使用

```python
from rdetoolkit.graph import csv2graph

# バッテリーサイクルデータの可視化
csv2graph(
    "battery_cycles.csv",
    output_dir="battery",
    direction_cols="direction",
    direction_filter=["Charge", "Discharge"],
    direction_colors={
        "Charge": "#FF6B6B",
        "Discharge": "#4ECDC4",
    },
    legend_info="Cell: 18650\n25C",
    html=True,
)
```

### 転置CSVの処理

```python
from rdetoolkit.graph import csv2graph

# 転置形式のCSVを処理
csv2graph(
    "transposed_data.csv",
    csv_format="transpose",
    output_dir="plots",
    mode="overlay",
)

# ヘッダー無しCSVを処理
csv2graph(
    "no_header_data.csv",
    csv_format="noheader",
    output_dir="plots",
)
```

### 出力ディレクトリの制御

```python
from rdetoolkit.graph import csv2graph

# 統合プロットと個別プロットを別ディレクトリに保存
csv2graph(
    "series.csv",
    output_dir="other_images",      # 個別プロット用
    main_image_dir="main_image",    # 統合プロット用
    html=True,
    grid=True,
)
```

### DataFrameからのプロット

```python
import pandas as pd
from rdetoolkit.graph import plot_from_dataframe

# DataFrameを読み込み
frame = pd.read_csv("processed.csv")
frame["normalized"] = frame["value"] / frame["value"].max()

# Figureオブジェクトを取得
artifacts = plot_from_dataframe(
    df=frame,
    output_dir="analysis",
    name="processed",
    title="Processed Output",
    x_col="time",
    y_cols=["value", "normalized"],
    return_fig=True,
)

# カスタム保存処理
for artifact in artifacts:
    artifact.figure.savefig(f"custom_{artifact.filename}", dpi=300)
```

### XPSスペクトルの可視化

```python
from rdetoolkit.graph import csv2graph

# X軸反転でXPSスペクトルを表示
csv2graph(
    "xps_spectrum.csv",
    output_dir="xps_plots",
    invert_x=True,
    xlim=(1200, 0),
    grid=True,
)
```

### 凡例項目数の制限

```python
from rdetoolkit.graph import csv2graph

# 多数の系列を持つデータで凡例を制限
csv2graph(
    "multi_series_data.csv",
    output_dir="plots",
    max_legend_items=10,  # 10項目を超えたら凡例を非表示
    title="Multi-Series Analysis",
)
```

## CLI実行例

コマンドラインでは `rdetoolkit plot CSV_PATH` を使います。オプションの名前は Python の引数名の `_` を `-` にしたものです(`output_dir` は `--output-dir`、`x_col` は `--x-col`)。列や値を複数指定するオプション(`--y-cols`、`--direction-filter` など)は、値ごとにオプションを繰り返します。すべてのオプションは `rdetoolkit plot --help` で確認できます。

### 基本的な使用方法

```bash
# 最もシンプルな実行
rdetoolkit plot data.csv

# 出力先を指定
rdetoolkit plot experiment.csv --output-dir plots --logy --title "Experiment Summary"
```

### 列選択と個別プロット

```bash
# 統合プロットと個別プロットの両方を生成
rdetoolkit plot measurements.csv \
    --output-dir overlay_and_series \
    --mode overlay \
    --x-col time_s \
    --y-cols voltage_v --y-cols current_ma \
    --legend-loc "upper right" \
    --max-legend-items 5

# 個別プロットのみを生成
rdetoolkit plot multi_sensor.csv \
    --output-dir per_series \
    --mode individual \
    --x-col 0 \
    --y-cols 1 --y-cols 2 --y-cols 3 --y-cols 4 \
    --grid
```

### Direction機能の使用

```bash
# バッテリーサイクルデータの可視化
rdetoolkit plot battery_cycles.csv \
    --output-dir battery \
    --direction-cols direction \
    --direction-filter Charge --direction-filter Discharge \
    --legend-info "Cell: 18650" \
    --html
```

Direction の色は `--direction-colors Charge=red` のように `値=色` の形で指定します。

### 形式を指定する・判定させる

```bash
# 転置形式のCSVを処理
rdetoolkit plot transposed_data.csv \
    --csv-format transpose \
    --output-dir plots

# ヘッダー無しCSVを処理
rdetoolkit plot no_header_data.csv \
    --csv-format noheader \
    --output-dir plots

# 形式を自動で判定する(判定結果だけを見るなら --detect)
rdetoolkit plot unknown.csv --csv-format auto --output-dir plots
```

### 出力ディレクトリの制御

```bash
# 統合プロットと個別プロットを別ディレクトリに保存
rdetoolkit plot series.csv \
    --output-dir other_images \
    --main-image-dir main_image \
    --html \
    --html-output-dir html \
    --grid
```

### XPSスペクトルの可視化

```bash
# X軸反転でXPSスペクトルを表示
rdetoolkit plot xps_spectrum.csv \
    --output-dir xps_plots \
    --invert-x \
    --xlim 1200 0 \
    --grid
```

### 表示制御オプション

```bash
# ログスケールとグリッド表示
rdetoolkit plot data.csv \
    --output-dir plots \
    --logy \
    --grid

# 軸範囲指定
rdetoolkit plot data.csv \
    --output-dir plots \
    --xlim 0 100 \
    --ylim 0 50

# 片側だけの軸範囲(Y軸の下限だけを 0 にする)
rdetoolkit plot data.csv \
    --output-dir plots \
    --ymin 0

# 軸反転
rdetoolkit plot data.csv \
    --output-dir plots \
    --invert-x \
    --invert-y
```

### 凡例制御

```bash
# 凡例項目数を制限
rdetoolkit plot multi_series_data.csv \
    --output-dir plots \
    --max-legend-items 10 \
    --legend-loc "upper right"

# 系列数が多い場合に凡例を自動でプロット外へ配置
rdetoolkit plot multi_series_data.csv \
    --output-dir plots \
    --legend-policy auto \
    --legend-outside-threshold 8 \
    --legend-bottom-threshold 21 \
    --max-legend-items 30

# 凡例を強制的にグラフ下側に3列で配置
rdetoolkit plot multi_series_data.csv \
    --output-dir plots \
    --legend-policy outside_bottom \
    --legend-ncol 3

# 個別プロットをスキップ
rdetoolkit plot data.csv \
    --output-dir plots \
    --no-individual
```

### 終了コード

| 終了コード | 意味 |
|---|---|
| 0 | 成功(`--detect` で判定結果を表示したときを含む) |
| 1 | CSV を読めなかった、または描けなかった |
| 2 | コマンドラインの誤り(不明なオプション、引数の不足、`--mode dual_axis` のような受け付けない値) |

## 出力仕様

### ファイル命名規則

#### overlay モード

- **統合プロット**: `{title}.png` または `{name}.png`
- **個別プロット**: `{title}_{series}.png` または `{name}_{series}.png`
- **HTML出力**: `{title}.html` または `{name}.html`（`html=True`の場合）

#### individual モード

- **個別プロット**: `{title}_{series}.png` または `{name}_{series}.png`

### ディレクトリ構造

```text
output_dir/
├── plot.png              # 統合プロット（overlayモード）
├── plot_series1.png      # 個別プロット
├── plot_series2.png      # 個別プロット
main_image_dir/           # main_image_dir指定時のみ
└── plot.png              # 統合プロット（PNG）

html_output_dir/          # csv2graph() ではデフォルトでCSVと同じ場所
└── plot.html             # HTML出力（html=Trueの場合）
```

### 出力形式

- **PNG画像**: Matplotlib による静的なラスター画像
- **HTML**: Plotly によるインタラクティブグラフ（要Plotlyインストール）

### セキュリティ

- パストラバーサル攻撃を防止する検証機能を内蔵
- ファイル名は自動的にサニタイズされます
- ディレクトリは必要に応じて自動作成されます

## エラーハンドリング

### よくあるエラー

- **`ColumnNotFoundError`**: 指定された列が存在しない
- **`ValueError`**: X列とY列の設定が不整合
- **`ImportError`**: `html=True`だがPlotlyがインストールされていない
- **`PlotRequestError`**（`reason="invalid_mode"`）: `mode` が `"overlay"` / `"individual"` 以外（`"dual_axis"` を含む）
- **`PlotRequestError`**（`reason="dual_axis_unsupported"`）: `PlotMode.DUAL_AXIS` または `y2_axis` を含む `PlotConfig` を描画した（2軸プロットは非対応）
- **`PlotRequestError`**（`reason="contradictory_switches"`）: `mode="individual"` と `no_individual=True` を同時に指定した
- **`PlotRequestError`**（`reason="invalid_axis_limits"`）: 有限でない値、等しい上下限、対数軸での 0 以下の値
- **`AmbiguousFormatError`**（`InvalidCSVFormatError` かつ `ValueError`）: `csv_format="auto"` で形式を決められなかった。メッセージに候補とその根拠が示されます

`PlotRequestError` は `PlotConfigError` であり、同時に `ValueError` でもあります。これらのエラーはすべて、ファイルやディレクトリを作る前に発生します。

個別プロットのファイル名は、最初の図を描く前に全系列分が確保されます。大文字小文字・空白・Unicode 正規化の違いしかない 2 つの系列には、どちらにも系列 ID が付き(`plot_voltage_s000.png`、`plot_voltage_s001.png`)、`GraphUserWarning` が出るため、1 回の実行の中で図が互いを上書きすることはありません。

### 推奨事項

- 出力ディレクトリが存在するか、作成可能であることを確認してください
- HTML出力を使用する場合は、Plotlyをインストールしてください（`pip install "rdetoolkit[plotly]"`）。Plotly がないと、何かを描く前に `RendererUnavailableError`(`ImportError` の一種)になります
