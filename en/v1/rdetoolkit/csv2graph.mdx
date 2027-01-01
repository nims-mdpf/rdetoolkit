---
title: CSV to Graph API
slug: rdetoolkit/csv2graph
---

## Overview

The `rdetoolkit.graph.csv2graph` module turns CSV or Pandas data into static Matplotlib images and optional interactive Plotly visuals. The API handles column selection, direction-aware styling, legend management, and on-disk artifact management so that callers can focus on configuring plots rather than reproducing plotting boilerplate.

## Supported CSV Formats

`csv2graph()` reads files through `ParserFactory` and accepts:
- `standard`: CSV with a header row (default).
- `transpose`: Row-oriented CSV that is transposed during parsing.
- `noheader`: Headerless CSV; columns are auto-renamed to `Column_0`, `Column_1`, ....

Pass the desired format with `csv_format="standard" | "transpose" | "noheader"`. Automatic detection is not triggered by default.

## Plotting Behaviour

- **Overlay mode (`mode="overlay"`)** plots every series on one Matplotlib figure. When multiple Y-series exist, individual plots are generated; single-series overlays skip them unless you explicitly pass `no_individual=False` (CLI: `--individual`).
- **Individual mode (`mode="individual"`)** skips the combined plot and writes one PNG per series. The `html` flag is ignored in this mode because HTML output is only generated when an overlay figure exists.

Series naming follows the sanitised `title`/`name` parameter; individual plots append the series identifier derived from the column header.

## Output Artifacts

- Matplotlib renders PNG files by default. Additional formats can be supplied through the builder pipeline, but the public API currently emits PNG.
- When `html=True` (and overlay plots are enabled), a Plotly figure is produced. `csv2graph()` saves `{base}.html` next to the source CSV even if `output_dir` points elsewhere; override with `html_output_dir`/`--html-output-dir`. `plot_from_dataframe()` defaults the HTML destination to `output_dir` unless `html_output_dir` is provided.
- Set `main_image_dir` to move non-HTML overlay outputs (for example the representative PNG) into a separate directory. Individual PNGs always live under `output_dir`.
- Directories are created on demand, and filenames are validated to prevent path traversal.
- If `return_fig=True` (available in `plot_from_dataframe()`), no files are written; instead a list of `MatplotlibArtifact` items is returned for the non-HTML artifacts.

## Column Selection

`validate_column_specs()` normalises column specifications before plotting:
- `x_col` and `y_cols` accept integers, column names, lists, or a mixture.
- With `x_col=None`, the first column is used. With `y_cols=None`, every column except the selected x column becomes a y series.
- Direction columns are optional. Provide a single column to reuse it for all series or a list to map per series. Missing entries are padded with `None` so direction filtering can be disabled selectively.

Invalid indices or names raise `ColumnNotFoundError`; mismatched x/y configurations raise `ValueError`.

## Direction-aware Plotting

Direction metadata can split each series into coloured segments:
- `direction_cols`: column(s) containing values such as `Charge`, `Discharge`, or custom labels.
- `direction_filter`: a string or sequence restricting which direction values appear.
- `direction_colors`: mapping from direction values (string or `Direction` enum) to explicit colours. Omitted entries fall back to the Matplotlib tab10 palette.

Both the Matplotlib and Plotly renderers honour these settings. In Matplotlib, the legend lists series names; Plotly groups traces by legendgroup so a single click hides every segment belonging to a series.

## Axis, Legend, and Title Controls

- Axis labels inherit from parsed headers (`parse_header`) and are humanised when headers use snake_case or include units; override with `x_label` / `y_label`.
- `logx`, `logy`, `invert_x`, `invert_y`, `xlim`, `ylim`, and `grid` map directly onto Matplotlib axis configuration. Limits are applied only when both bounds are provided.
- Legends honour `legend_loc` and `max_legend_items`. When the visible series count exceeds `max_legend_items`, the legend is suppressed to keep plots readable.
- `legend_policy` controls where the legend is placed: `"legacy"` (default) preserves the behavior above; `"auto"` picks placement based on item count, `legend_outside_threshold` (above it: outside right), and `legend_bottom_threshold` (at or above it: outside bottom; `None` disables the bottom switch); `"inside"`, `"outside_right"`, and `"outside_bottom"` force a specific placement; `"hide"` suppresses the legend entirely. Use `legend_ncol` to control the number of columns for `"outside_bottom"`.
- With the outside placements the figure canvas is enlarged to make room for the legend, so the plot area keeps its size even when the legend is large.
- The Plotly HTML output honors `legend_policy` as well: `hide` disables the legend and the concrete placements map to the corresponding Plotly legend positions, while `legacy` keeps Plotly's default placement. Unsupported `legend_policy` values raise `ValueError` at configuration time.
- Provide `legend_info` with newline placeholders (`\n`) to render supplemental text near the legend (Matplotlib) or as a Plotly annotation.
- `title` sets the overlay title; individual plots append ` - {series}`. If omitted in `csv2graph()`, the CSV stem becomes the title. `plot_from_dataframe()` also accepts `name` to override the base filename independently of the display title.

## API Reference

## `csv2graph` [#rdetoolkit.graph.csv2graph]

### `MatplotlibArtifact` *dataclass* [#rdetoolkit.graph.csv2graph.MatplotlibArtifact]

```python
class MatplotlibArtifact(
    filename: str,
    figure: Any,
    metadata: dict[str, Any] | None = ...,
)
```

#### `figure` [#rdetoolkit.graph.csv2graph.MatplotlibArtifact.figure]

```python
figure: Any
```

#### `filename` [#rdetoolkit.graph.csv2graph.MatplotlibArtifact.filename]

```python
filename: str
```

#### `metadata` [#rdetoolkit.graph.csv2graph.MatplotlibArtifact.metadata]

```python
metadata: dict[str, Any] | None = ...
```

### `csv2graph` [#rdetoolkit.graph.csv2graph.csv2graph]

```python
def csv2graph(
    csv_path: str | Path,
    output_dir: str | Path | None = None,
    main_image_dir: str | Path | None = None,
    html_output_dir: str | Path | None = None,
    csv_format: Literal['standard', 'transpose', 'noheader'] = 'standard',
    logy: bool = False,
    logx: bool = False,
    html: bool = False,
    mode: Literal['overlay', 'individual'] = 'overlay',
    x_col: int | str | list[int | str] | None = None,
    y_cols: int | str | list[int | str] | None = None,
    direction_cols: int | str | list[int | str] | None = None,
    direction_filter: list[str] | None = None,
    direction_colors: dict[str, str] | None = None,
    title: str | None = None,
    legend_info: str | None = None,
    legend_loc: str | int | None = None,
    xlim: tuple[float | None, float | None] | None = None,
    ylim: tuple[float | None, float | None] | None = None,
    grid: bool = False,
    invert_x: bool = False,
    invert_y: bool = False,
    no_individual: bool | None = None,
    max_legend_items: int | None = None,
    legend_policy: Literal['legacy', 'auto', 'inside', 'outside_right', 'outside_bottom', 'hide'] = 'legacy',
    legend_outside_threshold: int = 8,
    legend_bottom_threshold: int | None = 21,
    legend_ncol: int | None = None,
    *,
    x_tick_format: Literal['auto', 'plain', 'sci', 'eng'] = 'auto',
    y_tick_format: Literal['auto', 'plain', 'sci', 'eng'] = 'auto',
) -> None
```

Generate graph from CSV file.

Main user-facing API for CSV to graph conversion.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `csv_path` | `str \| Path` | Path to CSV file | *required* |
| `output_dir` | `str \| Path \| None` | Output directory for plots (default: same as CSV) | `None` |
| `main_image_dir` | `str \| Path \| None` | Directory for combined plot outputs (overrides output_dir for non-HTML overlay artifacts) | `None` |
| `html_output_dir` | `str \| Path \| None` | Directory for HTML outputs (default: CSV directory) | `None` |
| `csv_format` | `Literal['standard', 'transpose', 'noheader']` | CSV format type ("standard", "transpose", "noheader") | `'standard'` |
| `logy` | `bool` | Use log scale for y-axis | `False` |
| `logx` | `bool` | Use log scale for x-axis | `False` |
| `html` | `bool` | Generate interactive HTML output with Plotly | `False` |
| `mode` | `Literal['overlay', 'individual']` | Plotting mode ("overlay" or "individual") | `'overlay'` |
| `x_col` | `int \| str \| list[int \| str] \| None` | X-axis column specification | `None` |
| `y_cols` | `int \| str \| list[int \| str] \| None` | Y-axis column(s) specification | `None` |
| `direction_cols` | `int \| str \| list[int \| str] \| None` | Direction column(s) for filtering/coloring | `None` |
| `direction_filter` | `list[str] \| None` | List of directions to include | `None` |
| `direction_colors` | `dict[str, str] \| None` | Color mapping for directions | `None` |
| `title` | `str \| None` | Plot title | `None` |
| `legend_info` | `str \| None` | Additional legend information | `None` |
| `legend_loc` | `str \| int \| None` | Legend location (str or int) | `None` |
| `xlim` | `tuple[float \| None, float \| None] \| None` | X-axis limits (min, max) | `None` |
| `ylim` | `tuple[float \| None, float \| None] \| None` | Y-axis limits (min, max) | `None` |
| `grid` | `bool` | Show grid | `False` |
| `invert_x` | `bool` | Invert x-axis | `False` |
| `invert_y` | `bool` | Invert y-axis | `False` |
| `no_individual` | `bool \| None` | Skip individual plots; None enables auto-detection (overlay) | `None` |
| `max_legend_items` | `int \| None` | Maximum legend items to display | `None` |
| `legend_policy` | `Literal['legacy', 'auto', 'inside', 'outside_right', 'outside_bottom', 'hide']` | Legend placement policy. "legacy" (default) preserves existing behavior. "auto" chooses placement based on item count. "inside"/"outside_right"/"outside_bottom" force a placement. "hide" suppresses the legend. | `'legacy'` |
| `legend_outside_threshold` | `int` | Item-count threshold used by "auto" to switch from inside to outside-right placement (default: 8). | `8` |
| `legend_bottom_threshold` | `int \| None` | Item count at or above which "auto" switches to outside-bottom placement (default: 21). None disables the automatic switch to bottom placement. | `21` |
| `legend_ncol` | `int \| None` | Number of legend columns for "outside_bottom" placement (defaults to 3 when None). | `None` |
| `x_tick_format` | `Literal['auto', 'plain', 'sci', 'eng']` | X-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |
| `y_tick_format` | `Literal['auto', 'plain', 'sci', 'eng']` | Y-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |

**Example:**

\>\>\> csv2graph(
...     "data.csv",
...     output_dir="plots",
...     mode="overlay",
...     logy=True,
...     grid=True,
... )

### `plot_from_dataframe` [#rdetoolkit.graph.csv2graph.plot_from_dataframe]

```python
def plot_from_dataframe(
    df: pd.DataFrame,
    output_dir: str | Path,
    main_image_dir: str | Path | None = None,
    html_output_dir: str | Path | None = None,
    logy: bool = False,
    logx: bool = False,
    html: bool = False,
    mode: Literal['overlay', 'individual'] = 'overlay',
    x_col: int | str | list[int | str] | None = None,
    y_cols: int | str | list[int | str] | None = None,
    direction_cols: int | str | list[int | str] | None = None,
    direction_filter: list[str] | None = None,
    direction_colors: dict[str, str] | None = None,
    title: str | None = None,
    name: str | None = None,
    x_label: str | None = None,
    y_label: str | None = None,
    legend_info: str | None = None,
    legend_loc: str | int | None = None,
    xlim: tuple[float | None, float | None] | None = None,
    ylim: tuple[float | None, float | None] | None = None,
    grid: bool = False,
    invert_x: bool = False,
    invert_y: bool = False,
    no_individual: bool | None = None,
    max_legend_items: int | None = None,
    return_fig: bool = False,
    *,
    legend_policy: Literal['legacy', 'auto', 'inside', 'outside_right', 'outside_bottom', 'hide'] = 'legacy',
    legend_outside_threshold: int = 8,
    legend_bottom_threshold: int | None = 21,
    legend_ncol: int | None = None,
    x_tick_format: Literal['auto', 'plain', 'sci', 'eng'] = 'auto',
    y_tick_format: Literal['auto', 'plain', 'sci', 'eng'] = 'auto',
) -> list[Any] | None
```

Generate graph from pandas DataFrame.

Generic API for plotting from any DataFrame.
Maintains backward compatibility with existing code.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `df` | `pd.DataFrame` | Input DataFrame | *required* |
| `output_dir` | `str \| Path` | Output directory for plots | *required* |
| `main_image_dir` | `str \| Path \| None` | Directory where main rendered images are stored | `None` |
| `html_output_dir` | `str \| Path \| None` | Directory for HTML artifacts (defaults to output_dir) | `None` |
| `logy` | `bool` | Use log scale for y-axis | `False` |
| `logx` | `bool` | Use log scale for x-axis | `False` |
| `html` | `bool` | Generate interactive HTML output with Plotly | `False` |
| `mode` | `Literal['overlay', 'individual']` | Plotting mode ("overlay" or "individual") | `'overlay'` |
| `x_col` | `int \| str \| list[int \| str] \| None` | X-axis column specification | `None` |
| `y_cols` | `int \| str \| list[int \| str] \| None` | Y-axis column(s) specification | `None` |
| `direction_cols` | `int \| str \| list[int \| str] \| None` | Direction column(s) for filtering/coloring | `None` |
| `direction_filter` | `list[str] \| None` | List of directions to include | `None` |
| `direction_colors` | `dict[str, str] \| None` | Color mapping for directions | `None` |
| `title` | `str \| None` | Plot title (also used for filename if name not specified) | `None` |
| `name` | `str \| None` | Base filename for output (if specified, takes precedence over title for filenames) | `None` |
| `x_label` | `str \| None` | X-axis label | `None` |
| `y_label` | `str \| None` | Y-axis label | `None` |
| `legend_info` | `str \| None` | Additional legend information | `None` |
| `legend_loc` | `str \| int \| None` | Legend location (str or int) | `None` |
| `xlim` | `tuple[float \| None, float \| None] \| None` | X-axis limits (min, max) | `None` |
| `ylim` | `tuple[float \| None, float \| None] \| None` | Y-axis limits (min, max) | `None` |
| `grid` | `bool` | Show grid | `False` |
| `invert_x` | `bool` | Invert x-axis | `False` |
| `invert_y` | `bool` | Invert y-axis | `False` |
| `no_individual` | `bool \| None` | Skip individual plots; None enables auto-detection (overlay) | `None` |
| `max_legend_items` | `int \| None` | Maximum legend items to display | `None` |
| `return_fig` | `bool` | Return figure objects instead of saving | `False` |
| `legend_policy` | `Literal['legacy', 'auto', 'inside', 'outside_right', 'outside_bottom', 'hide']` | Legend placement policy. "legacy" (default) preserves existing behavior. "auto" chooses placement based on item count. "inside"/"outside_right"/"outside_bottom" force a placement. "hide" suppresses the legend. | `'legacy'` |
| `legend_outside_threshold` | `int` | Item-count threshold used by "auto" to switch from inside to outside-right placement (default: 8). | `8` |
| `legend_bottom_threshold` | `int \| None` | Item count at or above which "auto" switches to outside-bottom placement (default: 21). None disables the automatic switch to bottom placement. | `21` |
| `legend_ncol` | `int \| None` | Number of legend columns for "outside_bottom" placement (defaults to 3 when None). | `None` |
| `x_tick_format` | `Literal['auto', 'plain', 'sci', 'eng']` | X-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |
| `y_tick_format` | `Literal['auto', 'plain', 'sci', 'eng']` | Y-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |

**Returns:**

| Type | Description |
| --- | --- |
| `list[Any] \| None` | List of figure objects if return_fig=True, otherwise None |

**Example:**

\>\>\> import pandas as pd
\>\>\> df = pd.DataFrame(\{"x": [1, 2, 3], "y": [1, 4, 9]\})
\>\>\> plot_from_dataframe(
...     df,
...     output_dir="plots",
...     x_col="x",
...     y_cols="y",
...     mode="overlay",
... )

---

## `plot_from_dataframe` [#rdetoolkit.graph.plot_from_dataframe]

```python
def plot_from_dataframe(
    df: pd.DataFrame,
    output_dir: str | Path,
    main_image_dir: str | Path | None = None,
    html_output_dir: str | Path | None = None,
    logy: bool = False,
    logx: bool = False,
    html: bool = False,
    mode: Literal['overlay', 'individual'] = 'overlay',
    x_col: int | str | list[int | str] | None = None,
    y_cols: int | str | list[int | str] | None = None,
    direction_cols: int | str | list[int | str] | None = None,
    direction_filter: list[str] | None = None,
    direction_colors: dict[str, str] | None = None,
    title: str | None = None,
    name: str | None = None,
    x_label: str | None = None,
    y_label: str | None = None,
    legend_info: str | None = None,
    legend_loc: str | int | None = None,
    xlim: tuple[float | None, float | None] | None = None,
    ylim: tuple[float | None, float | None] | None = None,
    grid: bool = False,
    invert_x: bool = False,
    invert_y: bool = False,
    no_individual: bool | None = None,
    max_legend_items: int | None = None,
    return_fig: bool = False,
    *,
    legend_policy: Literal['legacy', 'auto', 'inside', 'outside_right', 'outside_bottom', 'hide'] = 'legacy',
    legend_outside_threshold: int = 8,
    legend_bottom_threshold: int | None = 21,
    legend_ncol: int | None = None,
    x_tick_format: Literal['auto', 'plain', 'sci', 'eng'] = 'auto',
    y_tick_format: Literal['auto', 'plain', 'sci', 'eng'] = 'auto',
) -> list[Any] | None
```

Generate graph from pandas DataFrame.

Generic API for plotting from any DataFrame.
Maintains backward compatibility with existing code.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `df` | `pd.DataFrame` | Input DataFrame | *required* |
| `output_dir` | `str \| Path` | Output directory for plots | *required* |
| `main_image_dir` | `str \| Path \| None` | Directory where main rendered images are stored | `None` |
| `html_output_dir` | `str \| Path \| None` | Directory for HTML artifacts (defaults to output_dir) | `None` |
| `logy` | `bool` | Use log scale for y-axis | `False` |
| `logx` | `bool` | Use log scale for x-axis | `False` |
| `html` | `bool` | Generate interactive HTML output with Plotly | `False` |
| `mode` | `Literal['overlay', 'individual']` | Plotting mode ("overlay" or "individual") | `'overlay'` |
| `x_col` | `int \| str \| list[int \| str] \| None` | X-axis column specification | `None` |
| `y_cols` | `int \| str \| list[int \| str] \| None` | Y-axis column(s) specification | `None` |
| `direction_cols` | `int \| str \| list[int \| str] \| None` | Direction column(s) for filtering/coloring | `None` |
| `direction_filter` | `list[str] \| None` | List of directions to include | `None` |
| `direction_colors` | `dict[str, str] \| None` | Color mapping for directions | `None` |
| `title` | `str \| None` | Plot title (also used for filename if name not specified) | `None` |
| `name` | `str \| None` | Base filename for output (if specified, takes precedence over title for filenames) | `None` |
| `x_label` | `str \| None` | X-axis label | `None` |
| `y_label` | `str \| None` | Y-axis label | `None` |
| `legend_info` | `str \| None` | Additional legend information | `None` |
| `legend_loc` | `str \| int \| None` | Legend location (str or int) | `None` |
| `xlim` | `tuple[float \| None, float \| None] \| None` | X-axis limits (min, max) | `None` |
| `ylim` | `tuple[float \| None, float \| None] \| None` | Y-axis limits (min, max) | `None` |
| `grid` | `bool` | Show grid | `False` |
| `invert_x` | `bool` | Invert x-axis | `False` |
| `invert_y` | `bool` | Invert y-axis | `False` |
| `no_individual` | `bool \| None` | Skip individual plots; None enables auto-detection (overlay) | `None` |
| `max_legend_items` | `int \| None` | Maximum legend items to display | `None` |
| `return_fig` | `bool` | Return figure objects instead of saving | `False` |
| `legend_policy` | `Literal['legacy', 'auto', 'inside', 'outside_right', 'outside_bottom', 'hide']` | Legend placement policy. "legacy" (default) preserves existing behavior. "auto" chooses placement based on item count. "inside"/"outside_right"/"outside_bottom" force a placement. "hide" suppresses the legend. | `'legacy'` |
| `legend_outside_threshold` | `int` | Item-count threshold used by "auto" to switch from inside to outside-right placement (default: 8). | `8` |
| `legend_bottom_threshold` | `int \| None` | Item count at or above which "auto" switches to outside-bottom placement (default: 21). None disables the automatic switch to bottom placement. | `21` |
| `legend_ncol` | `int \| None` | Number of legend columns for "outside_bottom" placement (defaults to 3 when None). | `None` |
| `x_tick_format` | `Literal['auto', 'plain', 'sci', 'eng']` | X-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |
| `y_tick_format` | `Literal['auto', 'plain', 'sci', 'eng']` | Y-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |

**Returns:**

| Type | Description |
| --- | --- |
| `list[Any] \| None` | List of figure objects if return_fig=True, otherwise None |

**Example:**

\>\>\> import pandas as pd
\>\>\> df = pd.DataFrame(\{"x": [1, 2, 3], "y": [1, 4, 9]\})
\>\>\> plot_from_dataframe(
...     df,
...     output_dir="plots",
...     x_col="x",
...     y_cols="y",
...     mode="overlay",
... )

---

## Usage Examples

### Basic CSV conversion

```python title="basic_csv2graph.py"
from rdetoolkit.graph import csv2graph

csv2graph("data.csv")  # output next to the CSV

csv2graph(
    "experiment.csv",
    output_dir="plots",
    logy=True,
    title="Experiment Summary",
)
```

### Selecting columns and enabling individual plots

```python title="column_selection.py"
from rdetoolkit.graph import csv2graph

csv2graph(
    "measurements.csv",
    output_dir="overlay_and_series",
    mode="overlay",
    x_col="time_s",
    y_cols=["voltage_v", "current_ma"],
    legend_loc="upper right",
    max_legend_items=5,
)

csv2graph(
    "multi_sensor.csv",
    output_dir="per_series",
    mode="individual",  # only individual PNGs are created
    x_col=0,
    y_cols=[1, 2, 3, 4],
    grid=True,
)
```

### Working with direction metadata

```python title="direction_filtering.py"
from rdetoolkit.graph import csv2graph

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
    html=True,  # saves battery.html next to the CSV by default
)
```

### Parsing alternate CSV layouts

```python title="transpose_format.py"
from rdetoolkit.graph import csv2graph

csv2graph(
    "transposed_data.csv",
    csv_format="transpose",
    output_dir="plots",
    mode="overlay",
)

csv2graph(
    "no_header_data.csv",
    csv_format="noheader",
    output_dir="plots",
)
```

### Controlling output locations

```python title="main_image_dir.py"
from rdetoolkit.graph import csv2graph

csv2graph(
    "series.csv",
    output_dir="other_images",
    main_image_dir="main_image",  # overlay PNG saved here
    html=True,
    grid=True,
)
```

- Use `html_output_dir` (CLI: `--html-output-dir`) to move the HTML output away from the CSV directory when needed (for example, keep it under `data/structured` while PNGs live in `data/other_image`).

### Plotting from a DataFrame

```python title="dataframe_plotting.py"
import pandas as pd
from rdetoolkit.graph import plot_from_dataframe

frame = pd.read_csv("processed.csv")
frame["normalized"] = frame["value"] / frame["value"].max()

artifacts = plot_from_dataframe(
    df=frame,
    output_dir="analysis",
    name="processed",
    title="Processed Output",
    x_col="time",
    y_cols=["value", "normalized"],
    return_fig=True,
)

for artifact in artifacts:
    artifact.figure.savefig(f"custom_{artifact.filename}", dpi=300)
```

## Error Handling

Common failure modes include:
- `ColumnNotFoundError` when a requested column is missing.
- `ValueError` for inconsistent x/y/direction mappings or when the DataFrame lacks y columns.
- `ImportError` from Plotly when `html=True` but Plotly is not installed.
- `PlotConfigError` if dual-axis mode is ever surfaced; the strategy currently raises because the feature is disabled.

Ensure output directories exist or are creatable and that Plotly is installed when HTML output is desired.
