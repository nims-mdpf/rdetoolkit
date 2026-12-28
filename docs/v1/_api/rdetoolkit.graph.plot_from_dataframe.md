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
