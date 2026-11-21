---
title: Plotting CSV files (csv2graph and rdetoolkit plot)
slug: usage/structured_process/csv2graph
sidebar:
  label: Plotting CSV files
---

## Overview

This page explains how to make graph images (PNG) and interactive HTML graphs (Plotly) from CSV files or pandas DataFrames. From Python, you use the functions `csv2graph` and `plot_from_dataframe`. From the command line, you use `rdetoolkit plot`. The page assumes experimental data such as battery cycle data, X-ray diffraction (XRD), and X-ray photoelectron spectroscopy (XPS).

The command name is `rdetoolkit plot`. The former command name `csv2graph` remains as a deprecated alias, but running it shows a warning, and it will be removed in v2.1. The Python function name `csv2graph` does not change.

| Former command | Current command |
|---|---|
| `rdetoolkit csv2graph data.csv` | `rdetoolkit plot data.csv` |

For detailed examples, see the [csv2graph sample gallery](/usage/structured_process/csv2graph_samples). For the API that `csv2graph` uses internally, where you describe what to draw with spec objects (`render_graph`, `GraphSpec`, custom table readers and renderers, `OutputContextSink`, and the artifact manifest), see [Drawing with the graph engine](/usage/structured_process/graph_engine).

> In 2.0.0rc1, the command name is still `csv2graph`. `rdetoolkit plot`, `--csv-format auto`, `--detect`, and one-sided range options such as `--xmin` arrive in the release after 2.0.0rc1 (Unreleased in CHANGELOG_v2.md).

## Key features

- Multiple CSV formats: Supports standard CSV, transposed CSV, CSV without a header, and CSV with metadata rows, and can also detect the format automatically
- Flexible plot modes: Overlay plot (overlay) and individual plots (individual)
- Direction feature: Visualizes state changes such as Charge/Discharge/Rest in different colors
- Display control: Grid lines, axis inversion, axis ranges, log scale
- Automatic header humanization: Converts snake_case headers to Title Case automatically
- Legend control: Limit the number of legend entries, set the legend position, show extra information
- Output formats: PNG images (default), interactive HTML (optional)

## Using it in structuring processing

```python
from rdetoolkit.graph import csv2graph

# Graph the CSV you created
csv2graph(
    "data.csv",
    main_image_dir="main_image",
    output_dir="other_image",
)
```

Inside `@flow`, pass the paths from `OutputContext` as the output destinations.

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

`csv2graph` is not a node, so calling it directly from `@flow` leaves nothing in the run record (call log). To record it, wrap it in a function decorated with `@node`, as in the example above. If you only need to draw one line graph from a DataFrame, you can also use the built-in node `rdetoolkit.nodes.plot_lines`. `plot_lines` takes a DataFrame, an `OutputContext`, and a file name, and saves the image to `main_image` (see [Built-in nodes](/usage/builtin-nodes#plotting-graphs)). In 2.0.0rc1, `plot_lines` plots every column against the index. Options for choosing columns, such as `x=` / `y=`, will be added in the release after 2.0.0rc1 (Unreleased in CHANGELOG_v2). If you need legend placement policies, coloring by Direction, individual plots, or HTML output, use `csv2graph`.

## Supported CSV formats

### standard (standard CSV)

A standard CSV with a header row. This is the default.

```csv
X,Y1,Y2
1,10,20
2,15,25
3,20,30
```

### transpose (transposed CSV)

Reads row-oriented CSV data by transposing it.

```csv
X,1,2,3
Y1,10,15,20
Y2,20,25,30
```

### noheader (CSV without a header)

A CSV file with no header row. Columns are named automatically, such as `Column_0`, `Column_1`.

```csv
1,10,20
2,15,25
3,20,30
```

### meta_block, auto, and installed readers

- `csv_format="meta_block"` reads a file that starts with metadata rows beginning with `#`, followed by a header row. A file written with `preamble=` of the built-in node `save_csv` has this shape.
- `csv_format="auto"` (`--csv-format auto` on the CLI) inspects the start of the file (up to 64 KiB and 50 rows) read-only and detects the format, encoding, and delimiter. For a file it cannot detect with confidence, it does not guess: it raises `AmbiguousFormatError`, and the message shows the candidates, the evidence for each, and what to do (specify the format explicitly). An empty file raises `InvalidCSVFormatError`.
- `csv_format` also accepts the ID of a reader installed through the entry point `rdetoolkit.graph.readers` (see [Drawing with the graph engine](/usage/structured_process/graph_engine)).
- `rdetoolkit plot data.csv --detect` shows the result of `auto` detection (the selected reader, the evidence, the column names, and the row count) and exits without drawing.

The default is still `standard`.

```bash
rdetoolkit plot data.csv --detect
rdetoolkit plot data.csv --csv-format auto
```

## Plot modes

### overlay (overlay plot)

Shows all series overlaid on one graph. This is the default mode.

- Overlay image: An image combining all series is always generated
- Individual images: Generated automatically only when several Y series are specified. For a single series they are not output by default (set `no_individual=False` explicitly to always generate them).

### individual (individual plots)

Generates a separate graph for each series. The overlay plot is skipped. You cannot set `mode="individual"` and `no_individual=True` together (`PlotRequestError`).

### Series with different units

If the overlay plot mixes units (for example, `voltage (V)` and `current (A)`) and you do not set `y_label`, the overlay plot is still created, but a `GraphUserWarning` is issued and the y-axis label lists every unit (`Voltage (V) / Current (A)`). Each individual plot gets a label that matches its own column. Units are compared as strings and are not converted. By default, `render_graph` rejects such an overlay plot, and `GraphSpec(unit_policy="split")` makes one plot per unit.

### Dual-axis plots are not supported

Plots with a second y axis (dual-axis plots) are not supported. `mode` accepts only `"overlay"` and `"individual"`. `mode="dual_axis"` raises `PlotRequestError` (`reason="invalid_mode"`), and `rdetoolkit plot --mode dual_axis` ends with exit code 2. For compatibility, you can still import `PlotMode.DUAL_AXIS`, `PlotConfigBuilder.set_y2_axis`, and `PlotConfig.y2_axis`, but drawing a configuration that uses them raises `PlotRequestError` (`reason="dual_axis_unsupported"`) before anything is drawn or written.

To show series with different units, use one of the following.

- Pass `GraphSpec(unit_policy="split")` to `render_graph`: creates one overlay plot per unit
- `mode="individual"`: one plot per series, each labeled with its own unit
- Build a Matplotlib figure yourself with `Axes.twinx()` and save it with the built-in node `save_figure`

## Direction feature

With the Direction feature, you can visualize state changes such as Charge/Discharge/Rest in different colors.

### Specifying the direction column

```python
csv2graph(
    "battery_data.csv",
    direction_cols="direction",  # specify the direction column
)
```

### Direction filtering

You can show only specific direction values.

```python
csv2graph(
    "battery_data.csv",
    direction_cols="direction",
    direction_filter=["Charge", "Discharge"],  # show only Charge and Discharge
)
```

### Customizing direction colors

You can set a color for each direction value.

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

## Display control options

### Grid lines

```python
csv2graph("data.csv", grid=True)
```

### Axis inversion

You can invert the X axis or the Y axis. This is useful for XPS spectra and similar data. HTML output inverts the axes in the same way.

```python
csv2graph(
    "xps_data.csv",
    invert_x=True,  # invert the X axis
    invert_y=False,
)
```

### Axis ranges

You can set the range of each axis to display.

```python
csv2graph(
    "data.csv",
    xlim=(0, 100),    # X-axis range: 0-100
    ylim=(0, 50),     # Y-axis range: 0-50
)
```

You can also set only one side. `xlim=(0, None)` fixes only the lower limit and leaves the upper limit automatic (`ylim=(None, 10)` fixes only the upper limit). On the CLI, `--xmin`, `--xmax`, `--ymin`, and `--ymax` each set one side. Combining them with `--xlim` / `--ylim` on the same axis is a usage error (exit code 2). A reversed range (`min > max`) inverts the axis. Non-finite values, equal lower and upper limits, and values of 0 or less on a log axis raise `PlotRequestError` (`reason="invalid_axis_limits"`) before anything is written. HTML output uses the same ranges.

```python
csv2graph("data.csv", xlim=(0, None))   # X axis from 0, upper limit automatic
```

```bash
rdetoolkit plot data.csv --xmin 0
```

### Log scale

You can show the X axis or the Y axis on a log scale.

```python
csv2graph(
    "data.csv",
    logx=False,  # X axis: linear scale
    logy=True,   # Y axis: log scale
)
```

## Tick label format

When the plotted values span ranges of very different magnitudes, matplotlib's default ticks may show a small offset notation (for example, `x10^-5`) near the top of the axis, which can be misleading. For axes you have not configured explicitly, csv2graph automatically applies a readable tick format (at most 6 major ticks, and an offset notation in the same font size as the tick labels).

For finer control, set `x_tick_format` / `y_tick_format`.

- `auto` (default): Switches to `x10^n` notation automatically only when the values go beyond powers of ten from `-3` to `4`.
- `plain`: Always shows numbers in plain notation (not scientific notation).
- `sci`: Always uses scientific notation (`x10^n`).
- `eng`: Uses engineering notation with SI-prefix-like suffixes (for example, `3.6 M`).

```python
csv2graph(
    "data.csv",
    y_tick_format="eng",
)
```

```bash
rdetoolkit plot data.csv --y-tick-format eng
```

An axis label is built from the label derived from the CSV header plus its unit. The header `Voltage (V)` gives `Voltage (V)`, so the unit is never added twice. If you set an axis label with `x_label` / `y_label` of `plot_from_dataframe`, that string is shown as given. For how axis labels and units are derived from CSV headers, see the "Automatic header conversion" section below.

## Automatic header conversion

If a CSV header is in snake_case, it is converted to Title Case automatically in axis labels and legends.

| Original header | Converted |
|----------|--------|
| `battery_voltage` | `Battery Voltage` |
| `current_density` | `Current Density` |
| `cycle_number` | `Cycle Number` |
| `discharge_capacity` | `Discharge Capacity` |

Unit notation is preserved.
- `battery_voltage (V)` → `Battery Voltage (V)`

## Column selection

### Specifying X and Y columns

You can specify columns by integer index, by column name, or by a list of either.

```python
# By index
csv2graph("data.csv", x_col=0, y_cols=[1, 2, 3])

# By column name
csv2graph("data.csv", x_col="time", y_cols=["voltage", "current"])

# Mixing both is allowed
csv2graph("data.csv", x_col=0, y_cols=["voltage", 2])
```

### Default behavior

- `x_col=None`: The first column is used for the X axis
- `y_cols=None`: All columns other than the X column are used for the Y axis

## Output control

### Output directories

```python
csv2graph(
    "data.csv",
    output_dir="plots",           # base output directory
    main_image_dir="main_plots",  # directory for the overlay plot
)
```

- `output_dir`: Where PNG files (individual / overlay) are written (when `main_image_dir` is not set)
- `html_output_dir`: Where HTML output is saved. Even if you change `output_dir`, `csv2graph()` saves HTML to the same directory as the CSV by default. Change it with this option (CLI: `--html-output-dir`) if needed.
- `main_image_dir`: Where the overlay plot (PNG) is saved (only when specified)

### Skipping individual plots

For a single-series CSV, only the overlay plot is generated by default.
To suppress individual plots even with several series, do the following.

```python
csv2graph("data.csv", no_individual=True)
```

### HTML output

Generates interactive Plotly graphs.

```python
csv2graph("data.csv", html=True)
```

By default, the HTML is written to the same location as the CSV. To save it elsewhere, set `html_output_dir` (CLI: `--html-output-dir`).

**Note**: The Plotly library must be installed.

### Legend control

```python
csv2graph(
    "data.csv",
    legend_loc="upper right",     # legend position
    legend_info="Cell: 18650\n25C",  # extra information
    max_legend_items=10,           # maximum number of entries
)
```

If the number of legend entries exceeds `max_legend_items`, the legend is hidden automatically.

#### Legend placement policy

When several series are overlaid, the legend can overlap the plot area.
You can control legend placement with `legend_policy`.

| policy           | Behavior                                                                 |
| ---------------- | ------------------------------------------------------------------------ |
| `legacy` (default) | Keeps the existing behavior driven by `legend_loc` and `max_legend_items` |
| `auto`           | Chooses the placement automatically by the number of legend entries      |
| `inside`         | Shows the legend inside the plot area, using `legend_loc`                |
| `outside_right`  | Places the legend outside the plot area, on the right                   |
| `outside_bottom` | Places the legend outside the plot area, at the bottom                  |
| `hide`           | Does not show the legend                                                 |

`auto` switches the placement by the number of entries as follows.

| Condition (with default values) | Placement |
| -------------------------- | ---- |
| 1 to 8 entries (at or below `legend_outside_threshold`) | `inside` |
| 9 to 20 entries | `outside_right` |
| 21 or more entries (at or above `legend_bottom_threshold`) | `outside_bottom` |
| Exceeds `max_legend_items` | `hide` |

```python
# Place the legend outside the plot automatically when there are many series
csv2graph(
    "data.csv",
    legend_policy="auto",
    legend_outside_threshold=8,   # switch to outside right above 8 entries
    legend_bottom_threshold=21,   # switch to the bottom at 21 entries or more (None disables it)
    max_legend_items=30,
)

# Force the legend outside the plot on the right
csv2graph(
    "data.csv",
    legend_policy="outside_right",
)

# Force the legend below the graph in 3 columns
csv2graph(
    "data.csv",
    legend_policy="outside_bottom",
    legend_ncol=3,
)

# Place a legend of about 30 entries below the graph in 10 columns (about 3 rows)
csv2graph(
    "data.csv",
    legend_policy="outside_bottom",
    legend_ncol=10,
)
```

With `outside_right` / `outside_bottom`, the plot area is not shrunk to make room for the legend.
Instead, the Figure (canvas) grows to fit the legend. The graph itself keeps its drawing size even with many series.

`legend_policy` also applies to Plotly HTML output (`--html`). `hide` hides the legend, and `inside` / `outside_right` / `outside_bottom` map to the matching Plotly legend positions (`legacy` shows the legend at Plotly's default position, as before).

Passing an unsupported value to `legend_policy` raises `ValueError`.

The default of `legend_policy` is `"legacy"`, so existing code behaves the same unless you set it explicitly.

## Python examples

### Basic CSV conversion

```python
from rdetoolkit.graph import csv2graph

# The simplest usage
csv2graph("data.csv")

# Specify the output directory
csv2graph(
    "experiment.csv",
    output_dir="plots",
    logy=True,
    title="Experiment Summary",
)
```

### Column selection and individual plots

```python
from rdetoolkit.graph import csv2graph

# Generate both the overlay plot and individual plots
csv2graph(
    "measurements.csv",
    output_dir="overlay_and_series",
    mode="overlay",
    x_col="time_s",
    y_cols=["voltage_v", "current_ma"],
    legend_loc="upper right",
    max_legend_items=5,
)

# Generate individual plots only
csv2graph(
    "multi_sensor.csv",
    output_dir="per_series",
    mode="individual",
    x_col=0,
    y_cols=[1, 2, 3, 4],
    grid=True,
)
```

### Using the direction feature

```python
from rdetoolkit.graph import csv2graph

# Visualize battery cycle data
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

### Processing a transposed CSV

```python
from rdetoolkit.graph import csv2graph

# Process a transposed CSV
csv2graph(
    "transposed_data.csv",
    csv_format="transpose",
    output_dir="plots",
    mode="overlay",
)

# Process a CSV without a header
csv2graph(
    "no_header_data.csv",
    csv_format="noheader",
    output_dir="plots",
)
```

### Controlling output directories

```python
from rdetoolkit.graph import csv2graph

# Save the overlay plot and individual plots in separate directories
csv2graph(
    "series.csv",
    output_dir="other_images",      # for individual plots
    main_image_dir="main_image",    # for the overlay plot
    html=True,
    grid=True,
)
```

### Plotting from a DataFrame

```python
import pandas as pd
from rdetoolkit.graph import plot_from_dataframe

# Load a DataFrame
frame = pd.read_csv("processed.csv")
frame["normalized"] = frame["value"] / frame["value"].max()

# Get the Figure objects
artifacts = plot_from_dataframe(
    df=frame,
    output_dir="analysis",
    name="processed",
    title="Processed Output",
    x_col="time",
    y_cols=["value", "normalized"],
    return_fig=True,
)

# Custom save logic
for artifact in artifacts:
    artifact.figure.savefig(f"custom_{artifact.filename}", dpi=300)
```

### Visualizing an XPS spectrum

```python
from rdetoolkit.graph import csv2graph

# Show an XPS spectrum with the X axis inverted
csv2graph(
    "xps_spectrum.csv",
    output_dir="xps_plots",
    invert_x=True,
    xlim=(1200, 0),
    grid=True,
)
```

### Limiting legend entries

```python
from rdetoolkit.graph import csv2graph

# Limit the legend for data with many series
csv2graph(
    "multi_series_data.csv",
    output_dir="plots",
    max_legend_items=10,  # hide the legend above 10 entries
    title="Multi-Series Analysis",
)
```

## CLI examples

On the command line, use `rdetoolkit plot CSV_PATH`. Option names are the Python argument names with `_` replaced by `-` (`output_dir` becomes `--output-dir`, and `x_col` becomes `--x-col`). For options that take several columns or values (such as `--y-cols` and `--direction-filter`), repeat the option for each value. Run `rdetoolkit plot --help` to see every option.

### Basic usage

```bash
# The simplest run
rdetoolkit plot data.csv

# Specify the output directory
rdetoolkit plot experiment.csv --output-dir plots --logy --title "Experiment Summary"
```

### Column selection and individual plots

```bash
# Generate both the overlay plot and individual plots
rdetoolkit plot measurements.csv \
    --output-dir overlay_and_series \
    --mode overlay \
    --x-col time_s \
    --y-cols voltage_v --y-cols current_ma \
    --legend-loc "upper right" \
    --max-legend-items 5

# Generate individual plots only
rdetoolkit plot multi_sensor.csv \
    --output-dir per_series \
    --mode individual \
    --x-col 0 \
    --y-cols 1 --y-cols 2 --y-cols 3 --y-cols 4 \
    --grid
```

### Using the direction feature

```bash
# Visualize battery cycle data
rdetoolkit plot battery_cycles.csv \
    --output-dir battery \
    --direction-cols direction \
    --direction-filter Charge --direction-filter Discharge \
    --legend-info "Cell: 18650" \
    --html
```

Set Direction colors in the form `value=color`, as in `--direction-colors Charge=red`.

### Specifying or detecting the format

```bash
# Process a transposed CSV
rdetoolkit plot transposed_data.csv \
    --csv-format transpose \
    --output-dir plots

# Process a CSV without a header
rdetoolkit plot no_header_data.csv \
    --csv-format noheader \
    --output-dir plots

# Detect the format automatically (use --detect to see only the detection result)
rdetoolkit plot unknown.csv --csv-format auto --output-dir plots
```

### Controlling output directories

```bash
# Save the overlay plot and individual plots in separate directories
rdetoolkit plot series.csv \
    --output-dir other_images \
    --main-image-dir main_image \
    --html \
    --html-output-dir html \
    --grid
```

### Visualizing an XPS spectrum

```bash
# Show an XPS spectrum with the X axis inverted
rdetoolkit plot xps_spectrum.csv \
    --output-dir xps_plots \
    --invert-x \
    --xlim 1200 0 \
    --grid
```

### Display control options

```bash
# Log scale and grid lines
rdetoolkit plot data.csv \
    --output-dir plots \
    --logy \
    --grid

# Axis ranges
rdetoolkit plot data.csv \
    --output-dir plots \
    --xlim 0 100 \
    --ylim 0 50

# One-sided axis range (set only the Y-axis lower limit to 0)
rdetoolkit plot data.csv \
    --output-dir plots \
    --ymin 0

# Axis inversion
rdetoolkit plot data.csv \
    --output-dir plots \
    --invert-x \
    --invert-y
```

### Legend control

```bash
# Limit the number of legend entries
rdetoolkit plot multi_series_data.csv \
    --output-dir plots \
    --max-legend-items 10 \
    --legend-loc "upper right"

# Place the legend outside the plot automatically when there are many series
rdetoolkit plot multi_series_data.csv \
    --output-dir plots \
    --legend-policy auto \
    --legend-outside-threshold 8 \
    --legend-bottom-threshold 21 \
    --max-legend-items 30

# Force the legend below the graph in 3 columns
rdetoolkit plot multi_series_data.csv \
    --output-dir plots \
    --legend-policy outside_bottom \
    --legend-ncol 3

# Skip individual plots
rdetoolkit plot data.csv \
    --output-dir plots \
    --no-individual
```

### Exit codes

| Exit code | Meaning |
|---|---|
| 0 | Success (including when `--detect` shows the detection result) |
| 1 | The CSV could not be read or could not be drawn |
| 2 | A command-line error (an unknown option, a missing argument, or a value that is not accepted, such as `--mode dual_axis`) |

## Output specification

### File naming rules

#### overlay mode

- Overlay plot: `{title}.png` or `{name}.png`
- Individual plots: `{title}_{series}.png` or `{name}_{series}.png`
- HTML output: `{title}.html` or `{name}.html` (when `html=True`)

#### individual mode

- Individual plots: `{title}_{series}.png` or `{name}_{series}.png`

### Directory structure

```text
output_dir/
├── plot.png              # overlay plot (overlay mode)
├── plot_series1.png      # individual plot
├── plot_series2.png      # individual plot
main_image_dir/           # only when main_image_dir is specified
└── plot.png              # overlay plot (PNG)

html_output_dir/          # csv2graph() defaults to the same location as the CSV
└── plot.html             # HTML output (when html=True)
```

### Output formats

- PNG images: Static raster images rendered by Matplotlib
- HTML: Interactive graphs with Plotly (requires Plotly to be installed)

### Security

- Built-in validation that prevents path traversal attacks
- File names are sanitized automatically
- Directories are created automatically as needed

## Error handling

### Common errors

- `ColumnNotFoundError`: The specified column does not exist
- `ValueError`: The X and Y column settings are inconsistent
- `ImportError`: `html=True` is set, but Plotly is not installed
- `PlotRequestError` (`reason="invalid_mode"`): `mode` is not `"overlay"` / `"individual"` (including `"dual_axis"`)
- `PlotRequestError` (`reason="dual_axis_unsupported"`): you drew a `PlotConfig` that contains `PlotMode.DUAL_AXIS` or `y2_axis` (dual-axis plots are not supported)
- `PlotRequestError` (`reason="contradictory_switches"`): you set `mode="individual"` and `no_individual=True` together
- `PlotRequestError` (`reason="invalid_axis_limits"`): a non-finite value, equal lower and upper limits, or a value of 0 or less on a log axis
- `AmbiguousFormatError` (both an `InvalidCSVFormatError` and a `ValueError`): `csv_format="auto"` could not determine the format. The message shows the candidates and the evidence for each

`PlotRequestError` is a `PlotConfigError` and also a `ValueError`. All of these errors occur before any file or directory is created.

File names for individual plots are reserved for every series before the first figure is drawn. Two series whose names differ only in case, whitespace, or Unicode normalization would get the same file name. In that case both get a series ID (`plot_voltage_s000.png`, `plot_voltage_s001.png`), so figures never overwrite each other within one run. A `GraphUserWarning` is issued when series IDs are added.

### Recommendations

- Make sure the output directory exists or can be created
- To use HTML output, install Plotly (`pip install "rdetoolkit[plotly]"`). Without Plotly, `RendererUnavailableError` (a kind of `ImportError`) is raised before anything is drawn
