---
title: Drawing with the graph engine
slug: usage/structured_process/graph_engine
sidebar:
  label: Graph engine (render_graph)
---

This page explains how to use the graph engine in `rdetoolkit.graph` directly through `render_graph`. Read it when the settings of `csv2graph` or `rdetoolkit plot` are not enough, when you want to read files in your own format, or when you want to replace the drawing library.

## Choosing an entry point

There are three entry points for drawing graphs. All of them run on the same graph engine.

| Entry point | Best for |
|---|---|
| Built-in nodes `plot_lines` / `plot_scatter` | Making one image from a DataFrame inside a flow. The call is recorded in the run record. See [Built-in nodes](/rdetoolkit/en/usage/builtin-nodes#plotting-graphs) |
| The `csv2graph` function and the `rdetoolkit plot` command | Making an overlay figure and per-series figures together from a CSV file. Takes the same arguments as in v1. See [csv2graph](/rdetoolkit/en/usage/structured_process/csv2graph) |
| `render_graph` | Describing what to draw with spec objects and getting back a list of the files it made (the manifest). You can replace both reading and drawing |

You can import every name on this page with `from rdetoolkit.graph import ...`.

## Drawing your first graph

Pass `render_graph` the data to draw, a `GraphSpec` that describes what to draw, and an `OutputSpec` that describes where to write. The following flow makes voltage and current graphs from the input CSV.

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

If the input is a CSV with the three columns `time (s),voltage (V),current (A)`, you get the following four files.

```text
main_image iv_v.png
main_image iv_a.png
individual iv_voltage_(v).png
individual iv_current_(a).png
```

`OutputContextSink(out)` writes overlay figures to `main_image/` and per-series figures to `other_image/`. `unit_policy="split"` makes a separate overlay figure for each unit (`V` and `A`). If you omit it, series with different units would be overlaid on one axis, so the call fails before drawing (see [How units are handled](#how-units-are-handled) below).

`render_graph` is not a `@node`, so its call is not recorded in the run record. To record it, add `@node` to the function that calls `render_graph`.

## What happens in one call

1. Loading: A DataFrame, a list of DataFrames, or a `TableData` is used as is. If you pass a file path, the file is loaded by a table reader (described below).
2. Planning: `build_plot_plan` applies the `GraphSpec` to the table and decides the columns, the x-to-y mapping, the labels, the units, the figure layout, and the file names. An invalid request raises `PlotRequestError`. `PlotRequestError` is a kind of `ValueError`, and its `reason` attribute tells you the cause.
3. Artifact planning: The engine assigns a renderer to each format and figure kind, checks that the optional libraries are installed, checks the output destination, and reserves the file names.
4. Drawing and writing: Nothing touches the file system until step 3 is done. Nothing is written until every figure is drawn.

So if the request has an error, the call fails without creating a single file.

## GraphSpec and OutputSpec fields

| Field | Meaning |
|---|---|
| `GraphSpec.x`, `GraphSpec.series` | The x column, and one `SeriesSpec` per y column. Specify a column by its 0-based position or by its name. If `series` is empty, every column other than x is drawn |
| `GraphSpec.layout` | `"auto"` (default; the overlay figure, plus per-series figures when there are two or more series), `"overlay"`, `"individual"`, `"both"` |
| `GraphSpec.mark` | `"line"` (default) or `"scatter"` |
| `GraphSpec.title` | The figure title. The default is `None` (the overlay figure has no title) |
| `GraphSpec.x_axis`, `GraphSpec.y_axis` | `AxisSpec`: `label`, `scale` (`"linear"` / `"log"`), `limits`, `grid`, `invert`, `tick_format` (`"auto"` / `"plain"` / `"sci"` / `"eng"`) |
| `GraphSpec.legend` | `LegendSpec`: the maximum number of legend entries (`max_items`, default 20) and the placement policy (`policy`) |
| `GraphSpec.unit_policy` | `"error"` (default), `"split"`, `"warn"`, `"allow"`. See [How units are handled](#how-units-are-handled) |
| `GraphSpec.style` | `StyleSpec`: `figure_size` and Matplotlib `rc_params`. Applies only to the figures of that call |
| `OutputSpec.sink` | The output destination. `DirectorySink` or `OutputContextSink` |
| `OutputSpec.formats` | A tuple of formats. The default is `("png",)`. Examples: `("png", "svg")`, `("png", "html")` |
| `OutputSpec.base_name` | The first part of the file names. The default is `"plot"` |
| `OutputSpec.on_existing` | What to do when a file already exists. `"overwrite"` (default; each artifact records that it overwrote a file) or `"error"` |
| `OutputSpec.dpi` | The resolution of raster images. The default is 300 |

### You can set an axis range on one side only

`AxisSpec.limits` accepts a range with only one side set. `(0, None)` fixes only the lower limit at 0 and leaves the upper limit automatic. A reversed range (`(100, 0)`) inverts the axis. Non-finite values, a range whose lower and upper limits are equal, and values of 0 or less on a log axis raise `PlotRequestError` (`reason="invalid_axis_limits"`). `plot_lines`, `csv2graph`, and `rdetoolkit plot` apply the same validation.

### Getting figures without writing files

If you omit `output=`, `render_graph` writes no files. It returns the figure objects in `Artifact.figure`. The figures belong to the caller, so close them yourself when you are done.

## Output destinations

| Destination | Overlay images | Per-series images | HTML |
|---|---|---|---|
| `DirectorySink(output_dir, main_image_dir=None, html_dir=None)` | `main_image_dir` (`output_dir` if not set) | `output_dir` | `html_dir` (`output_dir` if not set) |
| `OutputContextSink(out)` | `main_image/` | `other_image/` | `structured/` |

`OutputContextSink` writes through the flow's `OutputContext`, so graph files follow the same file naming rules as the built-in nodes. The destination is checked both by name and by its real path (including symbolic link targets), and a destination that points outside the directory raises `OutputPathError`. With `on_existing="error"`, a file with the same name raises `ArtifactCollisionError` before drawing.

## Formats and renderers

| Format | Overlay | Per-series figures | Built-in renderer |
|---|---|---|---|
| `png`, `svg`, `pdf` | Yes | Yes | Matplotlib |
| `html` | Yes | No | Plotly (optional dependency) |

Any other combination raises `UnsupportedFormatError` before anything is written. If you request HTML in an environment without Plotly, `RendererUnavailableError` is raised, also before anything is written. It is a kind of `ImportError` and points you to `pip install "rdetoolkit[plotly]"`.

The graph engine does not change the process-wide Matplotlib `rcParams`, and it closes the figures it draws. If you need the earlier global style, call `apply_matplotlib_config()` yourself.

## Table readers and format detection

When you pass a file path, a table reader (`TableReader`) turns the file into a table. With `reader="auto"` (the default of `render_graph`), the reader is chosen in the following order.

1. A reader that claims the file's extension (`TableReader.extensions`). The engine searches the registry you passed with `readers=`, then the built-in readers, then the installed entry points. If two readers claim the extension, the engine does not guess and raises `AmbiguousFormatError`.
2. If no reader claims it, the format is detected from the content (`detect_table_format`). The engine inspects up to the first 64 KiB and 50 rows read-only, chooses from the built-in `standard`, `transpose`, `noheader`, and `meta_block`, and also detects the encoding and the delimiter. If no candidate is certain enough, `AmbiguousFormatError` shows the candidates, the evidence for each, and what to do. An empty file raises `InvalidCSVFormatError`.

You can also name a reader by ID, as in `reader="standard"`, or pass a `TableReader` instance. The detection result is stored in `GraphResult.detection` (`DetectionDecision`). `explain()` gives a readable summary.

On the command line, `rdetoolkit plot data.csv --detect` shows the detection result without drawing, and `--csv-format auto` draws using that detection.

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

The default format of `csv2graph` and `rdetoolkit plot` is still `standard`.

### Distributing a reader as a plugin

A package can publish readers through the entry point group `rdetoolkit.graph.readers`. The entry point name becomes the reader ID. The value is a `TableReader` instance, or something that returns one when called with no arguments (including a reader class). If creating the class fails or it needs arguments, `ReaderPluginError` is raised with the entry point name.

```toml title="pyproject.toml"
[project.entry-points."rdetoolkit.graph.readers"]
"vendor.instrument" = "vendor_pkg.readers:READER"
```

Entry points are listed only when readers are looked up (`discover_readers()`). Importing `rdetoolkit` alone does not load them. If an ID collides with a built-in reader, with `"auto"`, or with another entry point, neither is chosen and `DuplicateReaderError` is raised. A registry you pass with `readers=` always takes precedence.

## Example: reading a file in your own format

The following script defines a reader for a fictional `.instrument` format, registers it in a `ReaderRegistry`, and draws the file with `render_graph`. Under `reader="auto"`, this reader is chosen because it claims the `.instrument` extension.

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

## Example: replacing the renderer

The following script defines a renderer that writes a small SVG for each figure without Matplotlib, and plugs it in with a `RendererRegistry`. Each artifact goes to the first renderer that declares its format and figure kind in `RendererCapabilities`. A format that no renderer declares raises `UnsupportedFormatError`.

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

The rdetoolkit tests run both scripts, so the code shown here works with the current API.

## How units are handled

Units are read from column names such as `voltage (V)` and compared as strings. They are not converted. `mV` and `V` are different units, and a column without a unit can be overlaid with any unit.

| `unit_policy` | When overlaying series with different units |
|---|---|
| `"error"` (default of `render_graph`) | `PlotRequestError` (`reason="unit_mismatch"`) before drawing |
| `"split"` | One overlay figure per unit (file names such as `plot_v` and `plot_a`) |
| `"warn"` | Overlays them in one figure and lists every unit in the y-axis label (`V (V) / I (A)`). Issues a `GraphUserWarning` |
| `"allow"` | Overlays them in one figure and lists every unit in the y-axis label. Issues no warning |

With `"split"`, `"warn"`, and `"allow"`, the unit mismatch is kept as a `unit_mismatch` diagnostic in the plan and the manifest.

`csv2graph`, `plot_from_dataframe`, and `rdetoolkit plot` still overlay the series in one figure, issue a warning, and list every unit in the y-axis label.

### Dual-axis graphs are not supported

Graphs with a second y axis (dual axis) are not supported. `mode="dual_axis"` raises `PlotRequestError` (`reason="invalid_mode"`), and drawing a configuration that contains `PlotMode.DUAL_AXIS` or `y2_axis` raises `PlotRequestError` (`reason="dual_axis_unsupported"`). To show series with different units, use `unit_policy="split"`, per-series figures (`layout="individual"`), or build the figure yourself with Matplotlib's `Axes.twinx()` and save it with the built-in node `save_figure`.

## How file names are chosen

File names for per-series figures are reserved for every series before the first figure is drawn. Two series that differ only in case, whitespace, or Unicode normalization both get a series ID (`plot_voltage_s000.png`, `plot_voltage_s001.png`), and a `filename_collision` diagnostic is kept. `/`, `\`, and `..` in column names are replaced with `_`. Within one call, artifacts never overwrite each other.

## Manifest

`GraphResult.artifacts` lists one `Artifact` for each file written (or each in-memory figure), in plan order. Each has the figure ID, kind, role, format, renderer, series IDs, labels, path, and `replaced_existing` (whether it overwrote an existing file).

`GraphResult.manifest()` and `manifest_json()` return the same information as a versioned document. Paths are file names only, the key order is fixed, and the detection result is a structured object. So for the same request, the manifest is the same even if the output directory differs. The engine itself does not write the manifest to a file. If you need it, save the result of `manifest_json()` yourself.

## Next steps

- [csv2graph](/rdetoolkit/en/usage/structured_process/csv2graph): make graphs from a CSV in one call
- [csv2graph sample gallery](/rdetoolkit/en/usage/structured_process/csv2graph_samples): output examples for each option
- [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes): `plot_lines`, `save_figure`, `save_html_figure`
