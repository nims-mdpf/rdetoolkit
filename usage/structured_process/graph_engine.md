---
title: グラフエンジンで描く
slug: usage/structured_process/graph_engine
sidebar:
  label: グラフエンジン(render_graph)
---

このページでは、`rdetoolkit.graph` のグラフエンジンを `render_graph` から直接使う方法を説明します。`csv2graph` や `rdetoolkit plot` の設定では足りない場合、独自形式のファイルを読みたい場合、描画ライブラリを差し替えたい場合に読んでください。

## どの入口を使うか

グラフを描く入口は 3 つあります。どれも同じグラフエンジンの上で動きます。

| 入口 | 向いている場面 |
|---|---|
| 組込ノード `plot_lines` / `plot_scatter` | flow の中で DataFrame から 1 枚の画像を作る。呼び出しが実行記録に残る。[組込ノード](/rdetoolkit/usage/builtin-nodes#グラフを描く)を参照 |
| `csv2graph` 関数と `rdetoolkit plot` コマンド | CSV ファイルから、重ね描きの図と系列ごとの図をまとめて作る。v1 と同じ引数で使える。[csv2graph](/rdetoolkit/usage/structured_process/csv2graph)を参照 |
| `render_graph` | 何を描くかを仕様オブジェクトで指定し、作ったファイルの一覧(マニフェスト)を受け取る。読み取りと描画を差し替えられる |

このページに出てくる名前は、すべて `from rdetoolkit.graph import ...` で読み込めます。

## まず 1 枚描いてみる

`render_graph` には、描くデータ、何を描くかを表す `GraphSpec`、どこに書き出すかを表す `OutputSpec` を渡します。次の flow は入力の CSV から電圧と電流のグラフを作ります。

```python title="modules/graph.py"
from rdetoolkit import flow
from rdetoolkit.graph import AxisSpec, GraphSpec, OutputContextSink, OutputSpec, render_graph
from rdetoolkit.nodes import read_csv_with_header
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    frame = read_csv_with_header(paths.rawfiles[0])
    spec = GraphSpec(x="time (s)", x_axis=AxisSpec(limits=(0, None)), unit_policy="split")
    result = render_graph(frame, spec, output=OutputSpec(OutputContextSink(out), base_name="iv"))
    for artifact in result.artifacts:
        print(artifact.role, artifact.path.name)
```

入力が `time (s),voltage (V),current (A)` の 3 列の CSV なら、次の 4 つのファイルができます。

```text
main_image iv_v.png
main_image iv_a.png
individual iv_voltage_(v).png
individual iv_current_(a).png
```

`OutputContextSink(out)` は、重ね描きの図を `main_image/` に、系列ごとの図を `other_image/` に書きます。`unit_policy="split"` は、単位(`V` と `A`)ごとに重ね描きの図を分ける指定です。これを省くと、単位の違う系列を 1 つの軸に重ねることになるため、描く前にエラーになります(後述の[単位の扱い](#単位の扱い))。

`render_graph` は `@node` ではないので、呼び出しは実行記録に残りません。記録に残したいときは、`render_graph` を呼ぶ関数に `@node` を付けてください。

## 1 回の呼び出しで起きること

1. 読み込み: DataFrame、DataFrame のリスト、`TableData` はそのまま使います。ファイルのパスを渡すと、表の読み取り(後述)で読み込みます。
2. 計画: `build_plot_plan` が `GraphSpec` を表に当てはめ、列、x と y の対応、ラベル、単位、図の構成、ファイル名を決めます。不正な依頼は `PlotRequestError` になります。`PlotRequestError` は `ValueError` の一種で、属性 `reason` で原因を区別できます。
3. 成果物の計画: 形式と図の種類ごとに描画エンジンを割り当て、任意依存のライブラリがあるかを確かめ、出力先を検査し、ファイル名を確保します。
4. 描画と書き込み: 手順 3 が終わるまでファイルシステムには触れません。すべての図を描き終えるまで何も書き込みません。

このため、依頼に誤りがあると、ファイルが 1 つもできないまま失敗します。

## GraphSpec と OutputSpec の項目

| 項目 | 意味 |
|---|---|
| `GraphSpec.x`、`GraphSpec.series` | x の列と、y の列ごとの `SeriesSpec`。列は 0 始まりの位置か列名で指定する。`series` が空なら、x 以外のすべての列を描く |
| `GraphSpec.layout` | `"auto"`(既定。重ね描きに加え、系列が 2 つ以上なら系列ごとの図)、`"overlay"`、`"individual"`、`"both"` |
| `GraphSpec.mark` | `"line"`(既定)または `"scatter"` |
| `GraphSpec.title` | 図のタイトル。既定は `None`(重ね描きにタイトルを付けない) |
| `GraphSpec.x_axis`、`GraphSpec.y_axis` | `AxisSpec`: `label`、`scale`(`"linear"` / `"log"`)、`limits`、`grid`、`invert`、`tick_format`(`"auto"` / `"plain"` / `"sci"` / `"eng"`) |
| `GraphSpec.legend` | `LegendSpec`: 凡例の項目数の上限(`max_items`、既定 20)と配置方針(`policy`) |
| `GraphSpec.unit_policy` | `"error"`(既定)、`"split"`、`"warn"`、`"allow"`。[単位の扱い](#単位の扱い)を参照 |
| `GraphSpec.style` | `StyleSpec`: `figure_size` と Matplotlib の `rc_params`。その呼び出しの図にだけ効く |
| `OutputSpec.sink` | 出力先。`DirectorySink` または `OutputContextSink` |
| `OutputSpec.formats` | 形式の組。既定は `("png",)`。例: `("png", "svg")`、`("png", "html")` |
| `OutputSpec.base_name` | ファイル名の先頭部分。既定は `"plot"` |
| `OutputSpec.on_existing` | 既存のファイルがあるとき。`"overwrite"`(既定。上書きしたことを成果物ごとに記録する)または `"error"` |
| `OutputSpec.dpi` | ラスター画像の解像度。既定は 300 |

### 軸の範囲は片側だけでも指定できる

`AxisSpec.limits` は片側だけの指定を受け付けます。`(0, None)` は下限だけを 0 に固定し、上限は自動のままにします。逆順の範囲(`(100, 0)`)は軸を反転します。有限でない値、上下限が等しい範囲、対数軸での 0 以下の値は、`PlotRequestError`(`reason="invalid_axis_limits"`)になります。この検証は `plot_lines`、`csv2graph`、`rdetoolkit plot` でも同じです。

### 書き出さずに図だけ受け取る

`output=` を省略すると、`render_graph` はファイルを書きません。図のオブジェクトを `Artifact.figure` に入れて返します。図は呼び出し側のものなので、使い終わったら自分で閉じてください。

## 出力先

| 出力先 | 重ね描きの画像 | 系列ごとの画像 | HTML |
|---|---|---|---|
| `DirectorySink(output_dir, main_image_dir=None, html_dir=None)` | `main_image_dir`(未指定なら `output_dir`) | `output_dir` | `html_dir`(未指定なら `output_dir`) |
| `OutputContextSink(out)` | `main_image/` | `other_image/` | `structured/` |

`OutputContextSink` は flow の `OutputContext` を通して書くので、グラフのファイルにも組込ノードと同じファイル名の規則が当てはまります。出力先は名前と実際のパス(シンボリックリンクの先を含む)の両方で検査し、ディレクトリの外を指すものは `OutputPathError` になります。`on_existing="error"` では、同じ名前のファイルがあると描画の前に `ArtifactCollisionError` になります。

## 形式と描画エンジン

| 形式 | 重ね描き | 系列ごとの図 | 組み込みの描画エンジン |
|---|---|---|---|
| `png`、`svg`、`pdf` | 可 | 可 | Matplotlib |
| `html` | 可 | 不可 | Plotly(任意依存) |

これ以外の組み合わせは何かを書き込む前に `UnsupportedFormatError` になります。Plotly がない環境で HTML を頼むと、やはり書き込む前に `RendererUnavailableError` になります。これは `ImportError` の一種で、`pip install "rdetoolkit[plotly]"` を案内します。

グラフエンジンはプロセス全体の Matplotlib の `rcParams` を変えず、描いた図は閉じます。以前の全体スタイルが必要なら、`apply_matplotlib_config()` を自分で呼んでください。

## 表の読み取りと形式の自動判定

ファイルのパスを渡したときは、表の読み取り(`TableReader`)がファイルを表に変えます。`reader="auto"`(`render_graph` の既定)では、次の順に読み取り方を選びます。

1. ファイルの拡張子を名乗る読み取り(`TableReader.extensions`)。`readers=` で渡したレジストリ、組み込みの読み取り、インストール済みのエントリーポイントの順に探します。名乗るものが 2 つあると、推測せずに `AmbiguousFormatError` になります。
2. 名乗るものがなければ、内容から判定します(`detect_table_format`)。先頭の最大 64 KiB・50 行を読み取り専用で調べ、組み込みの `standard`、`transpose`、`noheader`、`meta_block` から選び、文字コードと区切り文字も判定します。確信の持てる候補がなければ、`AmbiguousFormatError` が候補とその根拠、対処方法を示します。空のファイルは `InvalidCSVFormatError` です。

`reader="standard"` のように ID で読み取り方を明示することも、`TableReader` のインスタンスを渡すこともできます。判定の結果は `GraphResult.detection`(`DetectionDecision`)に入ります。`explain()` で読みやすい要約が得られます。

コマンドラインでは、`rdetoolkit plot data.csv --detect` が描画せずに判定結果を表示し、`--csv-format auto` がその判定で描画します。

```bash
rdetoolkit plot sample1/data.csv --detect
```

```text
selected: standard (auto)
encoding: utf-8
delimiter: ','
sampled: 44132 bytes, 50 rows (complete)
columns: 2theta (deg), Intensity (counts)
data rows: 3001
candidate standard (0.95)
  - row 1 is all text and later rows contain numbers: a header row
  - delimiter ',' gives 2 fields on every sampled line
```

`csv2graph` と `rdetoolkit plot` の既定の形式は従来どおり `standard` です。

### 読み取りをプラグインとして配布する

パッケージはエントリーポイントのグループ `rdetoolkit.graph.readers` で読み取りを公開できます。エントリーポイントの名前が読み取りの ID になります。値は `TableReader` のインスタンスか、引数なしで呼ぶとそれを返すもの(読み取りのクラスを含む)です。クラスの生成が失敗するときや引数が必要なときは、エントリーポイント名を含む `ReaderPluginError` になります。

```toml title="pyproject.toml"
[project.entry-points."rdetoolkit.graph.readers"]
"vendor.instrument" = "vendor_pkg.readers:READER"
```

エントリーポイントは読み取りを探すとき(`discover_readers()`)にだけ列挙します。`rdetoolkit` を import しただけでは読み込みません。組み込みの読み取り、`"auto"`、ほかのエントリーポイントと ID が重なると、どちらも選ばずに `DuplicateReaderError` になります。`readers=` で渡したレジストリは常に優先されます。

## 例: 独自形式のファイルを読む

次のスクリプトは架空の `.instrument` 形式の読み取りを定義し、`ReaderRegistry` に登録して、`render_graph` でファイルを描きます。`reader="auto"` のもとでは、拡張子 `.instrument` を名乗るこの読み取りが選ばれます。

```py title="docs/usage/structured_process/graph_engine_samples/custom_reader.py"
"""Plot a vendor file format with a custom ``TableReader``.

The fictional ``.instrument`` format starts with ``! key = value`` metadata lines,
followed by a tab-separated header row and numeric data rows. The reader below
implements the three members of the ``TableReader`` protocol (``reader_id``,
``extensions`` and ``read``), is registered in a caller-owned ``ReaderRegistry`` and
is selected by ``render_graph`` from the file suffix. rdetoolkit itself is not
modified, and only the public ``rdetoolkit.graph`` API is imported.

Run it with ``python custom_reader.py <output directory>``.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

from rdetoolkit.graph import (
    ColumnProvenance,
    DirectorySink,
    GraphResult,
    GraphSpec,
    OutputSpec,
    ReaderRegistry,
    TableData,
    render_graph,
)

SAMPLE = """\
! title = Sample run
! instrument = vendor X-1
time (s)\tsignal (mV)
0\t1.5
1\t2.5
2\t4.0
"""


class InstrumentReader:
    """Read the fictional ``.instrument`` format into a ``TableData``."""

    @property
    def reader_id(self) -> str:
        """Stable id used by ``reader=`` and recorded in ``TableData.reader_id``."""
        return "vendor.instrument"

    @property
    def extensions(self) -> tuple[str, ...]:
        """File suffixes this reader claims under ``reader="auto"``."""
        return (".instrument",)

    def read(self, path: Path) -> TableData:
        """Parse the metadata lines, the header row and the data rows.

        Args:
            path: The ``.instrument`` file.

        Returns:
            The table, one provenance record per column and the metadata block.
        """
        metadata: dict[str, str] = {}
        rows: list[list[str]] = []
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("!"):
                key, _, value = line[1:].partition("=")
                metadata[key.strip()] = value.strip()
            elif line.strip():
                rows.append(line.split("\t"))
        header, body = rows[0], rows[1:]
        frame = pd.DataFrame([[float(cell) for cell in row] for row in body], columns=header)
        columns = tuple(
            ColumnProvenance(name=name, source="header", source_index=index) for index, name in enumerate(header)
        )
        return TableData(frame=frame, reader_id=self.reader_id, columns=columns, metadata=metadata)


def main(output_dir: Path) -> GraphResult:
    """Write a sample file, then plot it through the custom reader.

    Args:
        output_dir: Directory receiving the sample input and the graphs.

    Returns:
        The graph result; its manifest lists every written file.
    """
    source = output_dir / "sample.instrument"
    output_dir.mkdir(parents=True, exist_ok=True)
    source.write_text(SAMPLE, encoding="utf-8")
    readers = ReaderRegistry([InstrumentReader()])
    return render_graph(
        source,
        GraphSpec(title="Sample run", layout="overlay"),
        output=OutputSpec(sink=DirectorySink(output_dir / "graphs"), formats=("png",), base_name="instrument"),
        readers=readers,
    )


if __name__ == "__main__":
    result = main(Path(sys.argv[1] if len(sys.argv) > 1 else "graph_engine_output"))
    print(result.manifest_json())  # noqa: T201 - command-line demo output
```

## 例: 描画エンジンを差し替える

次のスクリプトは Matplotlib を使わずに図ごとに小さな SVG を書く描画エンジンを定義し、`RendererRegistry` で差し込みます。成果物はその形式と図の種類を `RendererCapabilities` で宣言している最初の描画エンジンに渡ります。どの描画エンジンも宣言していない形式は `UnsupportedFormatError` になります。

```py title="docs/usage/structured_process/graph_engine_samples/custom_renderer.py"
"""Draw graphs with a custom ``GraphRenderer``.

The renderer below writes a minimal SVG (one polyline per series) without Matplotlib.
It implements the four members of the ``GraphRenderer`` protocol
(``capabilities``, ``render``, ``export`` and ``close``) and is injected through a
caller-owned ``RendererRegistry``: ``render_graph`` sends every artifact to the first
registered renderer whose capabilities declare its format and figure kind. rdetoolkit
itself is not modified, and only the public ``rdetoolkit.graph`` API is imported.

Run it with ``python custom_renderer.py <output directory>``.
"""

from __future__ import annotations

import sys
from html import escape
from pathlib import Path
from typing import Any

import pandas as pd

from rdetoolkit.graph import (
    DirectorySink,
    FigurePlan,
    GraphResult,
    GraphSpec,
    OutputSpec,
    PlotData,
    PlotPlan,
    RendererCapabilities,
    RendererRegistry,
    render_graph,
)

WIDTH = 400
HEIGHT = 300


def _points(x_values: Any, y_values: Any, bounds: tuple[float, float, float, float]) -> str:
    """Scale one series into the SVG viewport (y grows downwards in SVG)."""
    x_min, x_max, y_min, y_max = bounds
    x_span = (x_max - x_min) or 1.0
    y_span = (y_max - y_min) or 1.0
    pairs = zip(x_values, y_values, strict=True)
    return " ".join(
        f"{(x - x_min) / x_span * WIDTH:.1f},{HEIGHT - (y - y_min) / y_span * HEIGHT:.1f}" for x, y in pairs
    )


class SvgSketchRenderer:
    """A dependency-free renderer producing one small SVG per figure."""

    @property
    def capabilities(self) -> RendererCapabilities:
        """Declare the formats and figure kinds this renderer can draw."""
        return RendererCapabilities(
            renderer_id="svg-sketch",
            formats=frozenset({"svg"}),
            figure_kinds=frozenset({"overlay", "individual"}),
        )

    def render(self, plan: PlotPlan, figure: FigurePlan, data: PlotData) -> dict[str, Any]:
        """Collect the series of one figure from the resolved plan.

        Args:
            plan: The resolved plot plan (labels, columns, axes).
            figure: The figure to draw; ``figure.series_ids`` selects its series.
            data: The frames the plan was built from.

        Returns:
            A handle with the title and ``(label, x, y)`` per series.
        """
        series = []
        for entry in plan.series:
            if entry.series_id in figure.series_ids:
                for _direction, x_values, y_values in data.segments(entry):
                    series.append((entry.label, list(x_values), list(y_values)))
        return {"title": figure.title or figure.figure_id, "series": series}

    def export(self, handle: dict[str, Any], fmt: str, *, dpi: int) -> bytes:
        """Serialize the handle as SVG bytes (``dpi`` does not apply to SVG text)."""
        del fmt, dpi
        xs = [x for _label, x_values, _y in handle["series"] for x in x_values]
        ys = [y for _label, _x, y_values in handle["series"] for y in y_values]
        bounds = (min(xs), max(xs), min(ys), max(ys))
        lines = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}">',
            f"<title>{escape(handle['title'])}</title>",
        ]
        for label, x_values, y_values in handle["series"]:
            points = _points(x_values, y_values, bounds)
            lines.append(f'<polyline fill="none" stroke="black" points="{points}"><title>{escape(label)}</title></polyline>')
        lines.append("</svg>")
        return ("\n".join(lines) + "\n").encode("utf-8")

    def close(self, handle: dict[str, Any]) -> None:
        """Release the handle; a plain dict holds no resources."""
        handle.clear()


def main(output_dir: Path) -> GraphResult:
    """Plot two series as one overlay and two individual SVGs.

    Args:
        output_dir: Directory receiving the SVG files.

    Returns:
        The graph result; its manifest lists every written file.
    """
    frame = pd.DataFrame({"time (s)": [0, 1, 2, 3], "signal (mV)": [1.0, 2.5, 2.0, 4.0], "noise (mV)": [0.5, 0.25, 0.75, 0.5]})
    return render_graph(
        frame,
        GraphSpec(title="Sketch", layout="both"),
        output=OutputSpec(sink=DirectorySink(output_dir), formats=("svg",), base_name="sketch"),
        renderers=RendererRegistry([SvgSketchRenderer()]),
    )


if __name__ == "__main__":
    result = main(Path(sys.argv[1] if len(sys.argv) > 1 else "graph_engine_output"))
    print(result.manifest_json())  # noqa: T201 - command-line demo output
```

2 つのスクリプトは rdetoolkit のテストで実行しているので、ここに載っているコードは現在の API で動きます。

## 単位の扱い

単位は `voltage (V)` のような列名から読み取り、文字列として比べます。換算はしません。`mV` と `V` は別の単位で、単位のない列はどの単位とも重ねられるものとして扱います。

| `unit_policy` | 単位の違う系列を重ね描きするとき |
|---|---|
| `"error"`(`render_graph` の既定) | 描く前に `PlotRequestError`(`reason="unit_mismatch"`) |
| `"split"` | 単位ごとに 1 枚の重ね描き(ファイル名は `plot_v`、`plot_a` のようになる) |
| `"warn"` | 1 枚に重ね、y 軸のラベルにすべての単位を並べる(`V (V) / I (A)`)。`GraphUserWarning` を出す |
| `"allow"` | 1 枚に重ね、y 軸のラベルにすべての単位を並べる。警告は出さない |

`"split"`、`"warn"`、`"allow"` では、単位の不一致を `unit_mismatch` の診断として計画とマニフェストに残します。

`csv2graph`、`plot_from_dataframe`、`rdetoolkit plot` は従来どおり 1 枚に重ね、警告を出して、y 軸のラベルにすべての単位を並べます。

### 2 軸のグラフには対応していません

第 2 の y 軸を持つグラフ(dual axis)には対応していません。`mode="dual_axis"` は `PlotRequestError`(`reason="invalid_mode"`)になり、`PlotMode.DUAL_AXIS` や `y2_axis` を含む設定を描こうとすると `PlotRequestError`(`reason="dual_axis_unsupported"`)になります。単位の違う系列を見せたいときは、`unit_policy="split"`、系列ごとの図(`layout="individual"`)、または Matplotlib の `Axes.twinx()` で自分で図を作って組込ノード `save_figure` で保存する方法を使ってください。

## ファイル名の決まり方

系列ごとの図のファイル名は最初の図を描く前に全系列の分を確保します。大文字と小文字、空白、Unicode の正規化の違いしかない 2 つの系列には、どちらにも系列 ID を付け(`plot_voltage_s000.png`、`plot_voltage_s001.png`)、`filename_collision` の診断を残します。列名の `/`、`\`、`..` は `_` に置き換えます。1 回の呼び出しの中で、成果物どうしが上書きし合うことはありません。

## マニフェスト

`GraphResult.artifacts` は、書いたファイル(またはメモリ上の図)ごとの `Artifact` を計画の順に並べたものです。図の ID、種類、役割、形式、描画エンジン、系列 ID、ラベル、パス、`replaced_existing`(既存のファイルを上書きしたか)を持ちます。

`GraphResult.manifest()` と `manifest_json()` は同じ情報をバージョン付きの文書として返します。パスはファイル名だけ、キーの順序は固定で、判定の結果は構造化したオブジェクトになります。そのため、同じ依頼なら出力先のディレクトリが違ってもマニフェストは同じになります。エンジン自身はマニフェストをファイルに書きません。必要なら `manifest_json()` の結果を自分で保存してください。

## 次のステップ

- [csv2graph](/rdetoolkit/usage/structured_process/csv2graph): CSV からまとめてグラフを作る
- [csv2graph サンプル集](/rdetoolkit/usage/structured_process/csv2graph_samples): オプションごとの出力例
- [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes): `plot_lines`、`save_figure`、`save_html_figure`
