---
title: rdetoolkit.graph (csv2graph)
slug: rdetoolkit/csv2graph
---

`csv2graph` and `plot_from_dataframe` create graph images from a CSV file or a DataFrame. Both can be imported from `rdetoolkit.graph`, as in `from rdetoolkit.graph import csv2graph`. The CLI command `rdetoolkit plot` calls `csv2graph` ([CLI reference](</rdetoolkit/en/reference/cli>)).

Both functions keep their v1 signatures and run on top of the [graph engine](</rdetoolkit/en/rdetoolkit/graph>). They do not support drawing with two y-axes (dual-axis). `mode` accepts only `"overlay"` and `"individual"`; `"dual_axis"` raises `PlotRequestError` before drawing. To compare series with different units, pass `GraphSpec(unit_policy="split")` to `render_graph`.

These two are not built-in nodes. Called inside a flow, they run as ordinary function calls and are not recorded in the call log.

---

## `csv2graph` [#src.rdetoolkit.graph.api.csv2graph]

### `csv2graph` [#src.rdetoolkit.graph.api.csv2graph.csv2graph]

```python
def csv2graph(
    csv_path: str | Path,
    output_dir: str | Path | None = None,
    main_image_dir: str | Path | None = None,
    html_output_dir: str | Path | None = None,
    csv_format: Literal['standard', 'transpose', 'noheader'] | str = 'standard',
    logy: bool = False,
    logx: bool = False,
    html: bool = False,
    mode: Literal['overlay', 'individual'] = 'overlay',
    x_col: _ColumnSpec = None,
    y_cols: _ColumnSpec = None,
    direction_cols: _ColumnSpec = None,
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
    legend_policy: _LegendPolicy = 'legacy',
    legend_outside_threshold: int = 8,
    legend_bottom_threshold: int | None = 21,
    legend_ncol: int | None = None,
    *,
    x_tick_format: _TickFormat = 'auto',
    y_tick_format: _TickFormat = 'auto',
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
| `csv_format` | `Literal['standard', 'transpose', 'noheader'] \| str` | Reader id: "standard", "transpose", "noheader", "meta_block", "auto", or the id of a registered ``rdetoolkit.graph.readers`` entry point | `'standard'` |
| `logy` | `bool` | Use log scale for y-axis | `False` |
| `logx` | `bool` | Use log scale for x-axis | `False` |
| `html` | `bool` | Generate interactive HTML output with Plotly (needs the plotly extra; a missing Plotly raises RendererUnavailableError, an ImportError, before anything is drawn or written) | `False` |
| `mode` | `Literal['overlay', 'individual']` | Plotting mode ("overlay" or "individual") | `'overlay'` |
| `x_col` | `_ColumnSpec` | X-axis column specification | `None` |
| `y_cols` | `_ColumnSpec` | Y-axis column(s) specification | `None` |
| `direction_cols` | `_ColumnSpec` | Direction column(s) for filtering/coloring | `None` |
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
| `legend_policy` | `_LegendPolicy` | Legend placement policy. "legacy" (default) preserves existing behavior. "auto" chooses placement based on item count. "inside"/"outside_right"/"outside_bottom" force a placement. "hide" suppresses the legend. | `'legacy'` |
| `legend_outside_threshold` | `int` | Item-count threshold used by "auto" to switch from inside to outside-right placement (default: 8). | `8` |
| `legend_bottom_threshold` | `int \| None` | Item count at or above which "auto" switches to outside-bottom placement (default: 21). None disables the automatic switch to bottom placement. | `21` |
| `legend_ncol` | `int \| None` | Number of legend columns for "outside_bottom" placement (defaults to 3 when None). | `None` |
| `x_tick_format` | `_TickFormat` | X-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |
| `y_tick_format` | `_TickFormat` | Y-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |

**Example:**

\>\>\> csv2graph(
...     "data.csv",
...     output_dir="plots",
...     mode="overlay",
...     logy=True,
...     grid=True,
... )

### `plot_from_dataframe` [#src.rdetoolkit.graph.api.csv2graph.plot_from_dataframe]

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
    x_col: _ColumnSpec = None,
    y_cols: _ColumnSpec = None,
    direction_cols: _ColumnSpec = None,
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
    legend_policy: _LegendPolicy = 'legacy',
    legend_outside_threshold: int = 8,
    legend_bottom_threshold: int | None = 21,
    legend_ncol: int | None = None,
    x_tick_format: _TickFormat = 'auto',
    y_tick_format: _TickFormat = 'auto',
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
| `html` | `bool` | Generate interactive HTML output with Plotly (needs the plotly extra; a missing Plotly raises RendererUnavailableError, an ImportError, before anything is drawn or written) | `False` |
| `mode` | `Literal['overlay', 'individual']` | Plotting mode ("overlay" or "individual") | `'overlay'` |
| `x_col` | `_ColumnSpec` | X-axis column specification | `None` |
| `y_cols` | `_ColumnSpec` | Y-axis column(s) specification | `None` |
| `direction_cols` | `_ColumnSpec` | Direction column(s) for filtering/coloring | `None` |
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
| `legend_policy` | `_LegendPolicy` | Legend placement policy. "legacy" (default) preserves existing behavior. "auto" chooses placement based on item count. "inside"/"outside_right"/"outside_bottom" force a placement. "hide" suppresses the legend. | `'legacy'` |
| `legend_outside_threshold` | `int` | Item-count threshold used by "auto" to switch from inside to outside-right placement (default: 8). | `8` |
| `legend_bottom_threshold` | `int \| None` | Item count at or above which "auto" switches to outside-bottom placement (default: 21). None disables the automatic switch to bottom placement. | `21` |
| `legend_ncol` | `int \| None` | Number of legend columns for "outside_bottom" placement (defaults to 3 when None). | `None` |
| `x_tick_format` | `_TickFormat` | X-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |
| `y_tick_format` | `_TickFormat` | Y-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |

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

## `plot_from_dataframe` [#src.rdetoolkit.graph.api.plot_from_dataframe]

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
    x_col: _ColumnSpec = None,
    y_cols: _ColumnSpec = None,
    direction_cols: _ColumnSpec = None,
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
    legend_policy: _LegendPolicy = 'legacy',
    legend_outside_threshold: int = 8,
    legend_bottom_threshold: int | None = 21,
    legend_ncol: int | None = None,
    x_tick_format: _TickFormat = 'auto',
    y_tick_format: _TickFormat = 'auto',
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
| `html` | `bool` | Generate interactive HTML output with Plotly (needs the plotly extra; a missing Plotly raises RendererUnavailableError, an ImportError, before anything is drawn or written) | `False` |
| `mode` | `Literal['overlay', 'individual']` | Plotting mode ("overlay" or "individual") | `'overlay'` |
| `x_col` | `_ColumnSpec` | X-axis column specification | `None` |
| `y_cols` | `_ColumnSpec` | Y-axis column(s) specification | `None` |
| `direction_cols` | `_ColumnSpec` | Direction column(s) for filtering/coloring | `None` |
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
| `legend_policy` | `_LegendPolicy` | Legend placement policy. "legacy" (default) preserves existing behavior. "auto" chooses placement based on item count. "inside"/"outside_right"/"outside_bottom" force a placement. "hide" suppresses the legend. | `'legacy'` |
| `legend_outside_threshold` | `int` | Item-count threshold used by "auto" to switch from inside to outside-right placement (default: 8). | `8` |
| `legend_bottom_threshold` | `int \| None` | Item count at or above which "auto" switches to outside-bottom placement (default: 21). None disables the automatic switch to bottom placement. | `21` |
| `legend_ncol` | `int \| None` | Number of legend columns for "outside_bottom" placement (defaults to 3 when None). | `None` |
| `x_tick_format` | `_TickFormat` | X-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |
| `y_tick_format` | `_TickFormat` | Y-axis tick label formatter ("auto", "plain", "sci", or "eng") | `'auto'` |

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
