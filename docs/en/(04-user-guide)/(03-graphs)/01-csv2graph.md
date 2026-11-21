---
title: csv2graph user manual
slug: usage/structured_process/csv2graph
sidebar:
  hidden: true
  label: Visualizing CSV as graphs
---

## Overview

`csv2graph` is a Python module that automatically generates static graph images (PNG) and interactive HTML graphs (Plotly) from CSV files or pandas DataFrames. It supports visualizing experimental data such as battery cycle data, X-ray diffraction (XRD), and X-ray photoelectron spectroscopy (XPS).

For detailed examples, see the [csv2graph sample gallery](/usage/structured_process/csv2graph_samples).

## Key features

- **Multiple CSV formats**: Supports standard CSV, transposed CSV, and CSV without a header
- **Flexible plot modes**: Overlay plot (overlay) and individual plots (individual)
- **Direction feature**: Visualizes state changes such as Charge/Discharge/Rest in different colors
- **Display control**: Grid lines, axis inversion, axis ranges, log scale
- **Automatic header humanization**: Converts snake_case headers to Title Case automatically
- **Legend control**: Limit the number of legend entries, set the legend position, show extra information
- **Output formats**: PNG images (default), interactive HTML (optional)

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

`csv2graph` is not a node, so calling it directly from `@flow` leaves nothing in the run record (call log). To record it, wrap it in a function decorated with `@node`, as in the example above. If you only need to draw one line graph from a DataFrame, you can also use the built-in node `rdetoolkit.nodes.plot_lines`. `plot_lines` takes a DataFrame, an `OutputContext`, and a file name, and saves the image to `main_image`. In 2.0.0rc1, `plot_lines` plots every column against the index. Options for choosing columns, such as `x=` / `y=`, will be added in the release after 2.0.0rc1 (Unreleased in CHANGELOG_v2). If you need legend placement policies, coloring by Direction, individual plots, or HTML output, use `csv2graph`.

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

## Plot modes

### overlay (overlay plot)

Shows all series overlaid on one graph. This is the default mode.

- **Overlay image**: An image combining all series is always generated
- **Individual images**: Generated automatically only when several Y series are specified. For a single series they are not output by default (set `no_individual=False` explicitly to always generate them).

### individual (individual plots)

Generates a separate graph for each series. The overlay plot is skipped.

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

You can invert the X axis or the Y axis. This is useful for XPS spectra and similar data.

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
rdetoolkit csv2graph data.csv --y-tick-format eng
```

An axis label is built from the label derived from the CSV header plus its unit. The header `Voltage (V)` gives `Voltage (V)`, so the unit is never added twice. If you set an axis label with `x_label` / `y_label` of `plot_from_dataframe`, that string is shown as given. For how axis labels and units are derived from CSV headers, see the "Automatic Header Conversion" section below.

## Automatic header conversion

If a CSV header is in snake_case, it is converted to Title Case automatically in axis labels and legends.

| Original header | Converted |
|----------|--------|
| `battery_voltage` | `Battery Voltage` |
| `current_density` | `Current Density` |
| `cycle_number` | `Cycle Number` |
| `discharge_capacity` | `Discharge Capacity` |

Unit notation is preserved:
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
To suppress individual plots even with several series:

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

### Basic usage

```bash
# The simplest run
python -m rdetoolkit.graph.api.csv2graph data.csv

# Specify the output directory
python -m rdetoolkit.graph.api.csv2graph experiment.csv --output_dir plots --logy --title "Experiment Summary"
```

### Column selection and individual plots

```bash
# Generate both the overlay plot and individual plots
python -m rdetoolkit.graph.api.csv2graph measurements.csv \
    --output_dir overlay_and_series \
    --mode overlay \
    --x_col time_s \
    --y_cols voltage_v current_ma \
    --legend_loc "upper right" \
    --max_legend_items 5

# Generate individual plots only
python -m rdetoolkit.graph.api.csv2graph multi_sensor.csv \
    --output_dir per_series \
    --mode individual \
    --x_col 0 \
    --y_cols 1 2 3 4 \
    --grid
```

### Using the direction feature

```bash
# Visualize battery cycle data
python -m rdetoolkit.graph.api.csv2graph battery_cycles.csv \
    --output_dir battery \
    --direction_cols direction \
    --direction_filter Charge Discharge \
    --legend_info "Cell: 18650\n25C" \
    --html

# Customizing Direction colors (supported only in Python scripts)
```

### Processing a transposed CSV

```bash
# Process a transposed CSV
python -m rdetoolkit.graph.api.csv2graph transposed_data.csv \
    --csv_format transpose \
    --output_dir plots \
    --mode overlay

# Process a CSV without a header
python -m rdetoolkit.graph.api.csv2graph no_header_data.csv \
    --csv_format noheader \
    --output_dir plots
```

### Controlling output directories

```bash
# Save the overlay plot and individual plots in separate directories
python -m rdetoolkit.graph.api.csv2graph series.csv \
    --output_dir other_images \
    --main_image_dir main_image \
    --html \
    --grid
```

### Visualizing an XPS spectrum

```bash
# Show an XPS spectrum with the X axis inverted
python -m rdetoolkit.graph.api.csv2graph xps_spectrum.csv \
    --output_dir xps_plots \
    --invert_x \
    --xlim 1200 0 \
    --grid
```

### Display control options

```bash
# Log scale and grid lines
python -m rdetoolkit.graph.api.csv2graph data.csv \
    --output_dir plots \
    --logy \
    --grid

# Axis ranges
python -m rdetoolkit.graph.api.csv2graph data.csv \
    --output_dir plots \
    --xlim 0 100 \
    --ylim 0 50

# Axis inversion
python -m rdetoolkit.graph.api.csv2graph data.csv \
    --output_dir plots \
    --invert_x \
    --invert_y
```

### Legend control

```bash
# Limit the number of legend entries
python -m rdetoolkit.graph.api.csv2graph multi_series_data.csv \
    --output_dir plots \
    --max_legend_items 10 \
    --legend_loc "upper right"

# Place the legend outside the plot automatically when there are many series
python -m rdetoolkit.graph.api.csv2graph multi_series_data.csv \
    --output_dir plots \
    --legend-policy auto \
    --legend-outside-threshold 8 \
    --legend-bottom-threshold 21 \
    --max-legend-items 30

# Force the legend below the graph in 3 columns
python -m rdetoolkit.graph.api.csv2graph multi_series_data.csv \
    --output_dir plots \
    --legend-policy outside_bottom \
    --legend-ncol 3

# Skip individual plots
python -m rdetoolkit.graph.api.csv2graph data.csv \
    --output_dir plots \
    --no_individual
```

## Output specification

### File naming rules

#### overlay mode

- **Overlay plot**: `{title}.png` or `{name}.png`
- **Individual plots**: `{title}_{series}.png` or `{name}_{series}.png`
- **HTML output**: `{title}.html` or `{name}.html` (when `html=True`)

#### individual mode

- **Individual plots**: `{title}_{series}.png` or `{name}_{series}.png`

### Directory structure

```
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

- **PNG images**: Static raster images rendered by Matplotlib
- **HTML**: Interactive graphs with Plotly (requires Plotly to be installed)

### Security

- Built-in validation that prevents path traversal attacks
- File names are sanitized automatically
- Directories are created automatically as needed

## Error handling

### Common errors

- **`ColumnNotFoundError`**: The specified column does not exist
- **`ValueError`**: The X and Y column settings are inconsistent
- **`ImportError`**: `html=True` is set, but Plotly is not installed
- **`PlotConfigError`**: dual_axis mode is used (currently disabled)

### Recommendations

- Make sure the output directory exists or can be created
- To use HTML output, install Plotly (`pip install plotly`)
