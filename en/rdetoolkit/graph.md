---
title: rdetoolkit.graph
slug: rdetoolkit/graph
search:
  boost: 0.5
---

`rdetoolkit.graph` is the graph engine that creates graph images from tabular data. Specify what to draw with `GraphSpec` and where to write with `OutputSpec`, then call `render_graph()`. The engine makes a drawing plan (`PlotPlan`), draws every figure, and returns the outputs it created as a `GraphResult`. `csv2graph`, `plot_from_dataframe`, and `rdetoolkit plot` also run on this engine. For usage, see [Draw with the graph engine](/rdetoolkit/en/usage/structured_process/graph_engine).

Every name on this page can be imported from `rdetoolkit.graph`, as in `from rdetoolkit.graph import render_graph`. `csv2graph` and `plot_from_dataframe`, carried over from v1, are in [rdetoolkit.graph (csv2graph)](</rdetoolkit/en/rdetoolkit/csv2graph>).

## Names by category

| Purpose | Names |
| --- | --- |
| Drawing entry points | `render_graph`, `build_plot_plan` |
| What to draw | `GraphSpec`, `SeriesSpec`, `AxisSpec`, `LegendSpec`, `StyleSpec` |
| Where to write | `OutputSpec`, `DirectorySink`, `OutputContextSink`, `ArtifactSink` |
| Results and plans | `GraphResult`, `Artifact`, `PlotPlan`, `SeriesPlan`, `FigurePlan`, `GraphDiagnostic`, `PlotData` |
| Reading tables | `read_table`, `detect_table_format`, `DetectionDecision`, `FormatCandidate`, `TableReader`, `TableData`, `ColumnProvenance`, `ReaderRegistry`, `builtin_readers`, `discover_readers` |
| Renderers | `GraphRenderer`, `RendererCapabilities`, `RendererRegistry`, `builtin_renderers` |
| Exceptions and warnings | `PlotRequestError`, `GraphUserWarning`, `AmbiguousFormatError`, `UnknownReaderError`, `DuplicateReaderError`, `ReaderPluginError`, `RendererUnavailableError`, `UnsupportedFormatError`, `OutputPathError`, `ArtifactCollisionError` |

When you pass the flow's `OutputContext` to `OutputContextSink(out)`, overlay images are written to `main_image/`, per-series images to `other_image/`, and HTML to `structured/`. They are written under the same rules as the outputs of other nodes.

To add a reader for your own file format, publish a `TableReader` through the entry point `rdetoolkit.graph.readers`. `discover_readers()` loads it. HTML rendering needs plotly (`pip install "rdetoolkit[plotly]"`). Without it, rendering writes nothing and raises `RendererUnavailableError`.

For compatibility, `rdetoolkit.graph` also exposes the configuration types carried over from v1 (`PlotConfig`, `AxisConfig`, `PlotMode`, and so on) and helper functions (`PlotConfigBuilder`, `apply_matplotlib_config`, `parse_header`, and so on). In new code, use the names in the table above.

---

## `render_graph` [#src.rdetoolkit.graph.render_graph]

```python
def render_graph(
    source: pd.DataFrame | Sequence[pd.DataFrame] | TableData | str | Path,
    spec: GraphSpec | None = None,
    *,
    output: OutputSpec | None = None,
    reader: str | TableReader = AUTO,
    readers: ReaderRegistry | None = None,
    renderers: RendererRegistry | None = None,
) -> GraphResult
```

Plan and render a graph from a spec.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `source` | `pd.DataFrame \| Sequence[pd.DataFrame] \| TableData \| str \| Path` | One DataFrame or a sequence of DataFrames (planned frame-major), a ``TableData``, or a file path read by a table reader. | *required* |
| `spec` | `GraphSpec \| None` | What to plot; ``None`` uses ``GraphSpec()``. | `None` |
| `output` | `OutputSpec \| None` | Where to write; ``None`` returns caller-owned in-memory handles (``Artifact.format == "figure"``) from the first renderer drawing each figure kind. | `None` |
| `reader` | `str \| TableReader` | For path sources: a reader id, ``"auto"`` (the reader claiming the suffix) or a ``TableReader`` instance. | `AUTO` |
| `readers` | `ReaderRegistry \| None` | For path sources: a caller registry consulted before the builtin readers and the ``rdetoolkit.graph.readers`` entry points. | `None` |
| `renderers` | `RendererRegistry \| None` | The renderers to select from, in priority order; ``None`` uses a new ``builtin_renderers()`` registry (Matplotlib for images, Plotly for overlay HTML). | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `GraphResult` | The executed plan and one artifact per figure (and per format when written). |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If ``source`` is not a DataFrame, a sequence of DataFrames, a ``TableData`` or a path, or ``renderers`` is not a ``RendererRegistry``. |
| `PlotRequestError` | For an invalid spec or column reference, or (``reason="contradictory_switches"``) reader options with a non-path source. |
| `UnknownReaderError` | For a reader id registered nowhere. |
| `AmbiguousFormatError` | When several readers claim the path suffix under ``"auto"``. |
| `UnsupportedFormatError` | For a format, or a format and figure kind, no renderer supports, before rendering. |
| `RendererUnavailableError` | When a selected renderer's optional dependency is not installed, before rendering. |
| `OutputPathError` | For an unsafe destination, before rendering. |
| `ArtifactCollisionError` | For clashing destinations, or an existing file with ``on_existing="error"``, before rendering. |

---

## `build_plot_plan` [#src.rdetoolkit.graph.build_plot_plan]

```python
def build_plot_plan(
    frames: pd.DataFrame | Sequence[pd.DataFrame],
    spec: GraphSpec | None = None,
    *,
    base_name: str = 'plot',
) -> PlotPlan
```

Resolve a spec against one or more DataFrames into a plan.

Rules: columns are resolved by position (a label must match exactly one
column); several frames are planned frame-major with the same selections;
file stems are reserved for every figure before anything is rendered.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `frames` | `pd.DataFrame \| Sequence[pd.DataFrame]` | One DataFrame or a sequence of DataFrames. | *required* |
| `spec` | `GraphSpec \| None` | The graph spec; ``None`` uses ``GraphSpec()``. | `None` |
| `base_name` | `str` | Base file name of the overlay and prefix of individual stems. | `'plot'` |

**Returns:**

| Type | Description |
| --- | --- |
| `PlotPlan` | The resolved plan. |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If ``frames`` is not a DataFrame or a sequence of DataFrames. |
| `PlotRequestError` | ``reason="unknown_column"`` / ``"ambiguous_column"`` for a column reference that matches no / several columns; ``reason="invalid_axis_limits"`` for invalid ``AxisSpec.limits``; ``reason="invalid_figure_size"`` / ``"invalid_rc_param"`` for an invalid ``GraphSpec.style``; ``reason="unit_mismatch"`` when an overlay figure would combine different known units under ``unit_policy="error"``. |
| `ValueError` | If the request selects no series ("at least one y column"). |

[\<griffe._internal.docstrings.models.DocstringWarn object at 0x7ff12ae89010\>]

---

## `GraphSpec` *dataclass* [#src.rdetoolkit.graph.GraphSpec]

```python
class GraphSpec(
    version: int = SPEC_VERSION,
    x: ColumnRef | None = None,
    x_default: Literal['first_column', 'index'] = 'first_column',
    series: tuple[SeriesSpec, ...] = (),
    layout: Literal['auto', 'overlay', 'individual', 'both'] = 'auto',
    mark: Literal['line', 'scatter'] = 'line',
    title: str | None = None,
    x_axis: AxisSpec = AxisSpec(),
    y_axis: AxisSpec = AxisSpec(),
    legend: LegendSpec = LegendSpec(),
    direction_filter: tuple[str, ...] = (),
    direction_colors: Mapping[str, str] = dict(),
    label_style: Literal['humanized', 'header', 'raw'] = 'humanized',
    unit_policy: Literal['error', 'split', 'warn', 'allow'] = 'error',
    style: StyleSpec = StyleSpec(),
)
```

What to plot, independent of any backend or output format.

``layout`` replaces the legacy ``mode`` x ``no_individual`` pair so that a
combination producing no figure cannot be written: ``auto`` = overlay plus one
figure per series when there is more than one series; ``overlay`` = overlay
only; ``individual`` = one figure per series only; ``both`` = both.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `version` | `int` | Spec schema version; must equal ``SPEC_VERSION``. |
| `x` | `ColumnRef \| None` | Default x column for every series. |
| `x_default` | `Literal['first_column', 'index']` | Meaning of ``x=None``: the first column or the frame index. |
| `series` | `tuple[SeriesSpec, ...]` | Series to plot; ``()`` plots every column except the x column. |
| `layout` | `Literal['auto', 'overlay', 'individual', 'both']` | Which figures to produce. |
| `mark` | `Literal['line', 'scatter']` | ``"line"`` or ``"scatter"``. |
| `title` | `str \| None` | Figure title; ``None`` draws no overlay title. |
| `x_axis` | `AxisSpec` | X axis settings. |
| `y_axis` | `AxisSpec` | Y axis settings. |
| `legend` | `LegendSpec` | Legend settings. |
| `direction_filter` | `tuple[str, ...]` | Direction values to draw (``()`` = all). |
| `direction_colors` | `Mapping[str, str]` | Colour per direction value. |
| `label_style` | `Literal['humanized', 'header', 'raw']` | ``humanized`` (header humanized), ``header`` (header as written, unit stripped) or ``raw`` (``str(column)``). |
| `unit_policy` | `Literal['error', 'split', 'warn', 'allow']` | What to do with mixed units in one overlay. |
| `style` | `StyleSpec` | Figure size and rcParams overrides. |

### `direction_colors` [#src.rdetoolkit.graph.GraphSpec.direction_colors]

```python
direction_colors: Mapping[str, str] = field(default_factory=dict)
```

### `direction_filter` [#src.rdetoolkit.graph.GraphSpec.direction_filter]

```python
direction_filter: tuple[str, ...] = ()
```

### `label_style` [#src.rdetoolkit.graph.GraphSpec.label_style]

```python
label_style: Literal['humanized', 'header', 'raw'] = 'humanized'
```

### `layout` [#src.rdetoolkit.graph.GraphSpec.layout]

```python
layout: Literal['auto', 'overlay', 'individual', 'both'] = 'auto'
```

### `legend` [#src.rdetoolkit.graph.GraphSpec.legend]

```python
legend: LegendSpec = LegendSpec()
```

### `mark` [#src.rdetoolkit.graph.GraphSpec.mark]

```python
mark: Literal['line', 'scatter'] = 'line'
```

### `series` [#src.rdetoolkit.graph.GraphSpec.series]

```python
series: tuple[SeriesSpec, ...] = ()
```

### `style` [#src.rdetoolkit.graph.GraphSpec.style]

```python
style: StyleSpec = StyleSpec()
```

### `title` [#src.rdetoolkit.graph.GraphSpec.title]

```python
title: str | None = None
```

### `unit_policy` [#src.rdetoolkit.graph.GraphSpec.unit_policy]

```python
unit_policy: Literal['error', 'split', 'warn', 'allow'] = 'error'
```

### `version` [#src.rdetoolkit.graph.GraphSpec.version]

```python
version: int = SPEC_VERSION
```

### `x` [#src.rdetoolkit.graph.GraphSpec.x]

```python
x: ColumnRef | None = None
```

### `x_axis` [#src.rdetoolkit.graph.GraphSpec.x_axis]

```python
x_axis: AxisSpec = AxisSpec()
```

### `x_default` [#src.rdetoolkit.graph.GraphSpec.x_default]

```python
x_default: Literal['first_column', 'index'] = 'first_column'
```

### `y_axis` [#src.rdetoolkit.graph.GraphSpec.y_axis]

```python
y_axis: AxisSpec = AxisSpec()
```

### `__post_init__` [#src.rdetoolkit.graph.GraphSpec.__post_init__]

```python
def __post_init__(self) -> None
```

Validate the spec and freeze its containers.

**Raises:**

| Type | Description |
| --- | --- |
| `PlotRequestError` | ``reason="invalid_spec"`` for an unsupported version or choice value; ``reason="contradictory_switches"`` for an explicit ``x`` combined with ``x_default="index"``. |
| `TypeError` | If ``x`` or a series entry has the wrong type. |

---

## `SeriesSpec` *dataclass* [#src.rdetoolkit.graph.SeriesSpec]

```python
class SeriesSpec(
    y: ColumnRef,
    x: ColumnRef | None = None,
    direction: ColumnRef | None = None,
    label: str | None = None,
    unit: str | None = None,
)
```

One y series to plot.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `y` | `ColumnRef` | Column of the y values (0-based position or label). |
| `x` | `ColumnRef \| None` | Column of the x values; ``None`` uses ``GraphSpec.x``. |
| `direction` | `ColumnRef \| None` | Optional column whose values split the series into segments. |
| `label` | `str \| None` | Explicit legend label; ``None`` derives it from the header. |
| `unit` | `str \| None` | Explicit unit; overrides the unit parsed from the header. |

### `direction` [#src.rdetoolkit.graph.SeriesSpec.direction]

```python
direction: ColumnRef | None = None
```

### `label` [#src.rdetoolkit.graph.SeriesSpec.label]

```python
label: str | None = None
```

### `unit` [#src.rdetoolkit.graph.SeriesSpec.unit]

```python
unit: str | None = None
```

### `x` [#src.rdetoolkit.graph.SeriesSpec.x]

```python
x: ColumnRef | None = None
```

### `y` [#src.rdetoolkit.graph.SeriesSpec.y]

```python
y: ColumnRef
```

### `__post_init__` [#src.rdetoolkit.graph.SeriesSpec.__post_init__]

```python
def __post_init__(self) -> None
```

Validate the column references.

---

## `AxisSpec` *dataclass* [#src.rdetoolkit.graph.AxisSpec]

```python
class AxisSpec(
    label: str | None = None,
    scale: Literal['linear', 'log'] = 'linear',
    limits: AxisLimits | None = None,
    grid: bool = False,
    invert: bool = False,
    tick_format: Literal['auto', 'plain', 'sci', 'eng'] = 'auto',
)
```

Axis settings shared by every figure of a plan.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `label` | `str \| None` | Explicit axis label; ``None`` derives it from the header. |
| `scale` | `Literal['linear', 'log']` | ``"linear"`` or ``"log"``. |
| `limits` | `AxisLimits \| None` | ``(min, max)``; a ``None`` side stays automatic. |
| `grid` | `bool` | Whether grid lines are drawn for this axis. |
| `invert` | `bool` | Whether the axis direction is inverted. |
| `tick_format` | `Literal['auto', 'plain', 'sci', 'eng']` | Tick label formatter (``"auto"``, ``"plain"``, ``"sci"``, ``"eng"``). |

### `grid` [#src.rdetoolkit.graph.AxisSpec.grid]

```python
grid: bool = False
```

### `invert` [#src.rdetoolkit.graph.AxisSpec.invert]

```python
invert: bool = False
```

### `label` [#src.rdetoolkit.graph.AxisSpec.label]

```python
label: str | None = None
```

### `limits` [#src.rdetoolkit.graph.AxisSpec.limits]

```python
limits: AxisLimits | None = None
```

### `scale` [#src.rdetoolkit.graph.AxisSpec.scale]

```python
scale: Literal['linear', 'log'] = 'linear'
```

### `tick_format` [#src.rdetoolkit.graph.AxisSpec.tick_format]

```python
tick_format: Literal['auto', 'plain', 'sci', 'eng'] = 'auto'
```

### `__post_init__` [#src.rdetoolkit.graph.AxisSpec.__post_init__]

```python
def __post_init__(self) -> None
```

Validate the choice fields and normalize ``limits`` to a tuple.

---

## `LegendSpec` *dataclass* [#src.rdetoolkit.graph.LegendSpec]

```python
class LegendSpec(
    max_items: int | None = 20,
    info: str | None = None,
    loc: str | int | None = None,
    policy: Literal['legacy', 'auto', 'inside', 'outside_right', 'outside_bottom', 'hide'] = 'legacy',
    outside_threshold: int = 8,
    bottom_threshold: int | None = 21,
    ncol: int | None = None,
)
```

Legend settings; field names are identical to ``LegendConfig``.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `max_items` | `int \| None` | Hide the legend above this many entries (``None`` = no limit). |
| `info` | `str \| None` | Extra text drawn next to the legend. |
| `loc` | `str \| int \| None` | Matplotlib legend location. |
| `policy` | `Literal['legacy', 'auto', 'inside', 'outside_right', 'outside_bottom', 'hide']` | Placement policy (see ``LegendConfig.policy``). |
| `outside_threshold` | `int` | Entry count above which ``"auto"`` moves the legend outside. |
| `bottom_threshold` | `int \| None` | Entry count at which ``"auto"`` moves the legend below. |
| `ncol` | `int \| None` | Column count of an outside-bottom legend. |

### `bottom_threshold` [#src.rdetoolkit.graph.LegendSpec.bottom_threshold]

```python
bottom_threshold: int | None = 21
```

### `info` [#src.rdetoolkit.graph.LegendSpec.info]

```python
info: str | None = None
```

### `loc` [#src.rdetoolkit.graph.LegendSpec.loc]

```python
loc: str | int | None = None
```

### `max_items` [#src.rdetoolkit.graph.LegendSpec.max_items]

```python
max_items: int | None = 20
```

### `ncol` [#src.rdetoolkit.graph.LegendSpec.ncol]

```python
ncol: int | None = None
```

### `outside_threshold` [#src.rdetoolkit.graph.LegendSpec.outside_threshold]

```python
outside_threshold: int = 8
```

### `policy` [#src.rdetoolkit.graph.LegendSpec.policy]

```python
policy: Literal['legacy', 'auto', 'inside', 'outside_right', 'outside_bottom', 'hide'] = 'legacy'
```

### `__post_init__` [#src.rdetoolkit.graph.LegendSpec.__post_init__]

```python
def __post_init__(self) -> None
```

Validate the policy with the legacy message text.

---

## `StyleSpec` *dataclass* [#src.rdetoolkit.graph.StyleSpec]

```python
class StyleSpec(
    figure_size: tuple[float, float] | None = None,
    rc_params: Mapping[str, Any] = dict(),
)
```

Figure size and Matplotlib style overrides.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `figure_size` | `tuple[float, float] \| None` | ``(width, height)`` in inches; ``None`` uses the engine default. |
| `rc_params` | `Mapping[str, Any]` | Matplotlib rcParams applied over the engine defaults. |

### `figure_size` [#src.rdetoolkit.graph.StyleSpec.figure_size]

```python
figure_size: tuple[float, float] | None = None
```

### `rc_params` [#src.rdetoolkit.graph.StyleSpec.rc_params]

```python
rc_params: Mapping[str, Any] = field(default_factory=dict)
```

### `__post_init__` [#src.rdetoolkit.graph.StyleSpec.__post_init__]

```python
def __post_init__(self) -> None
```

Freeze ``rc_params`` and normalize ``figure_size`` to a tuple.

---

## `OutputSpec` *dataclass* [#src.rdetoolkit.graph.OutputSpec]

```python
class OutputSpec(
    sink: ArtifactSink,
    formats: tuple[str, ...] = ('png',),
    base_name: str = 'plot',
    on_existing: Literal['overwrite', 'error'] = 'overwrite',
    dpi: int = 300,
)
```

Where and how the artifacts of a plan are written.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `sink` | `ArtifactSink` | Destination of the artifact bytes (for example a ``DirectorySink``). |
| `formats` | `tuple[str, ...]` | File formats per figure, in output order (lower-cased, de-duplicated). |
| `base_name` | `str` | Base file name; the overlay stem and the prefix of every individual stem. |
| `on_existing` | `Literal['overwrite', 'error']` | ``"overwrite"`` (recorded in the result) or ``"error"`` (fail before anything is rendered when a destination already exists). |
| `dpi` | `int` | Raster resolution. |

### `base_name` [#src.rdetoolkit.graph.OutputSpec.base_name]

```python
base_name: str = 'plot'
```

### `dpi` [#src.rdetoolkit.graph.OutputSpec.dpi]

```python
dpi: int = 300
```

### `formats` [#src.rdetoolkit.graph.OutputSpec.formats]

```python
formats: tuple[str, ...] = ('png',)
```

### `on_existing` [#src.rdetoolkit.graph.OutputSpec.on_existing]

```python
on_existing: Literal['overwrite', 'error'] = 'overwrite'
```

### `sink` [#src.rdetoolkit.graph.OutputSpec.sink]

```python
sink: ArtifactSink
```

### `__post_init__` [#src.rdetoolkit.graph.OutputSpec.__post_init__]

```python
def __post_init__(self) -> None
```

Validate and normalize the output settings.

**Raises:**

| Type | Description |
| --- | --- |
| `PlotRequestError` | ``reason="invalid_spec"`` for no formats, a non-string format, an empty base name, a non-positive dpi or an unknown ``on_existing`` value. |

---

## `DirectorySink` *dataclass* [#src.rdetoolkit.graph.DirectorySink]

```python
class DirectorySink(
    output_dir: Path,
    main_image_dir: Path | None = None,
    html_dir: Path | None = None,
)
```

Write artifacts into plain directories, routed by role like the legacy facade.

Overlay images go to ``main_image_dir``, individual images to ``output_dir`` and
HTML to ``html_dir``; an unset directory falls back to ``output_dir``.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `output_dir` | `Path` | Default directory (individual figures). |
| `main_image_dir` | `Path \| None` | Directory of overlay images (``None`` = ``output_dir``). |
| `html_dir` | `Path \| None` | Directory of HTML artifacts (``None`` = ``output_dir``). |

### `html_dir` [#src.rdetoolkit.graph.DirectorySink.html_dir]

```python
html_dir: Path | None = None
```

### `main_image_dir` [#src.rdetoolkit.graph.DirectorySink.main_image_dir]

```python
main_image_dir: Path | None = None
```

### `output_dir` [#src.rdetoolkit.graph.DirectorySink.output_dir]

```python
output_dir: Path
```

### `__post_init__` [#src.rdetoolkit.graph.DirectorySink.__post_init__]

```python
def __post_init__(self) -> None
```

Accept ``str`` directories by converting them to ``Path``.

### `directory_for` [#src.rdetoolkit.graph.DirectorySink.directory_for]

```python
def directory_for(self, role: ArtifactRole) -> Path
```

Return the directory an artifact of ``role`` is written to.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `role` | `ArtifactRole` | Artifact role. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | The directory (not resolved, not created). |

### `resolve` [#src.rdetoolkit.graph.DirectorySink.resolve]

```python
def resolve(self, role: ArtifactRole, filename: str) -> Path
```

Return the destination of an artifact without creating anything.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `role` | `ArtifactRole` | Artifact role. | *required* |
| `filename` | `str` | File name without directory. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | The destination path inside the role's directory. |

**Raises:**

| Type | Description |
| --- | --- |
| `OutputPathError` | If the name is empty or contains a separator or ``..``, if the directory exists but is not a directory, or if the destination (for example through a symlink) leaves the directory. |

### `write` [#src.rdetoolkit.graph.DirectorySink.write]

```python
def write(self, role: ArtifactRole, filename: str, content: bytes) -> Path
```

Create the role's directory if needed and write the bytes.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `role` | `ArtifactRole` | Artifact role. | *required* |
| `filename` | `str` | File name without directory. | *required* |
| `content` | `bytes` | Artifact bytes. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | The written path. |

---

## `OutputContextSink` *dataclass* [#src.rdetoolkit.graph.OutputContextSink]

```python
class OutputContextSink(
    out: OutputContext,
    kinds: Mapping[ArtifactRole, OutputKind] = _default_kinds(),
)
```

Write artifacts into the directories of an RDE ``OutputContext``.

Writing goes through ``OutputContext.write_bytes``, so artifact ownership and its
basename rule are those of every other node output. The default routing puts
overlay images into ``main_image``, individual images into ``other_image`` and
HTML into ``struct`` (the legacy csv2graph destinations inside an RDE tree).

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `out` | `OutputContext` | The output context. |
| `kinds` | `Mapping[ArtifactRole, OutputKind]` | ``OutputContext`` kind per artifact role; must name exactly the roles ``main_image``, ``individual`` and ``html``. |

### `kinds` [#src.rdetoolkit.graph.OutputContextSink.kinds]

```python
kinds: Mapping[ArtifactRole, OutputKind] = field(default_factory=_default_kinds)
```

### `out` [#src.rdetoolkit.graph.OutputContextSink.out]

```python
out: OutputContext
```

### `__post_init__` [#src.rdetoolkit.graph.OutputContextSink.__post_init__]

```python
def __post_init__(self) -> None
```

Validate the context and freeze the role mapping.

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If ``out`` is not an ``OutputContext``. |
| `PlotRequestError` | ``reason="invalid_spec"`` if ``kinds`` is not a mapping, does not name exactly the three roles, or names an unknown kind. |

### `resolve` [#src.rdetoolkit.graph.OutputContextSink.resolve]

```python
def resolve(self, role: ArtifactRole, filename: str) -> Path
```

Return the destination of an artifact without creating anything.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `role` | `ArtifactRole` | Artifact role. | *required* |
| `filename` | `str` | File name without directory. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | The destination path inside the role's ``OutputContext`` directory. |

**Raises:**

| Type | Description |
| --- | --- |
| `OutputPathError` | If the name is empty or contains a separator or ``..``, if the directory exists but is not a directory, or if the destination (for example through a symlink) leaves the directory. |

### `write` [#src.rdetoolkit.graph.OutputContextSink.write]

```python
def write(self, role: ArtifactRole, filename: str, content: bytes) -> Path
```

Write the bytes through ``OutputContext.write_bytes``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `role` | `ArtifactRole` | Artifact role. | *required* |
| `filename` | `str` | File name without directory. | *required* |
| `content` | `bytes` | Artifact bytes. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | The written path. |

---

## `ArtifactSink` [#src.rdetoolkit.graph.ArtifactSink]

```python
class ArtifactSink()
```

Destination of rendered artifacts.

### `resolve` [#src.rdetoolkit.graph.ArtifactSink.resolve]

```python
def resolve(self, role: ArtifactRole, filename: str) -> Path
```

Return the destination of an artifact without touching the filesystem.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `role` | `ArtifactRole` | ``"main_image"``, ``"individual"`` or ``"html"``. | *required* |
| `filename` | `str` | File name without directory. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | The destination path. |

**Raises:**

| Type | Description |
| --- | --- |
| `OutputPathError` | If the destination is unsafe or unusable. |

### `write` [#src.rdetoolkit.graph.ArtifactSink.write]

```python
def write(self, role: ArtifactRole, filename: str, content: bytes) -> Path
```

Store the artifact bytes and return where they went.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `role` | `ArtifactRole` | ``"main_image"``, ``"individual"`` or ``"html"``. | *required* |
| `filename` | `str` | File name without directory. | *required* |
| `content` | `bytes` | Artifact bytes. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | The written path. |

---

## `GraphResult` *dataclass* [#src.rdetoolkit.graph.GraphResult]

```python
class GraphResult(
    plan: PlotPlan,
    artifacts: tuple[Artifact, ...],
    detection: DetectionDecision | None,
    diagnostics: tuple[GraphDiagnostic, ...],
)
```

Everything one ``render_graph`` call decided and produced.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `plan` | `PlotPlan` | The executed plan. |
| `artifacts` | `tuple[Artifact, ...]` | Outputs in plan figure order, then output format order. |
| `detection` | `DetectionDecision \| None` | Table-format detection decision; ``None`` for DataFrame sources. |
| `diagnostics` | `tuple[GraphDiagnostic, ...]` | Findings of the whole request. |

### `artifacts` [#src.rdetoolkit.graph.GraphResult.artifacts]

```python
artifacts: tuple[Artifact, ...]
```

### `detection` [#src.rdetoolkit.graph.GraphResult.detection]

```python
detection: DetectionDecision | None
```

### `diagnostics` [#src.rdetoolkit.graph.GraphResult.diagnostics]

```python
diagnostics: tuple[GraphDiagnostic, ...]
```

### `plan` [#src.rdetoolkit.graph.GraphResult.plan]

```python
plan: PlotPlan
```

### `manifest` [#src.rdetoolkit.graph.GraphResult.manifest]

```python
def manifest(self) -> dict[str, Any]
```

Return the versioned, machine-independent manifest of this result.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | ``{"schema_version", "artifacts", "diagnostics", "detection"}``; the |
| `dict[str, Any]` | detection is ``None`` or an object with every ``DetectionDecision`` field |
| `dict[str, Any]` | (candidates as objects, tuples as lists). |

### `manifest_json` [#src.rdetoolkit.graph.GraphResult.manifest_json]

```python
def manifest_json(self) -> str
```

Return the manifest as stable JSON text.

The engine never writes it; callers that want a file write this text.

**Returns:**

| Type | Description |
| --- | --- |
| `str` | JSON with sorted keys, two-space indentation and a trailing newline. |

---

## `Artifact` *dataclass* [#src.rdetoolkit.graph.Artifact]

```python
class Artifact(
    figure_id: str,
    kind: Literal['overlay', 'individual'],
    role: ArtifactRole,
    format: str,
    renderer: str,
    series_ids: tuple[str, ...],
    labels: tuple[str, ...],
    path: Path | None,
    figure: Any | None,
    replaced_existing: bool = False,
    diagnostics: tuple[GraphDiagnostic, ...] = (),
)
```

One produced output: a written file or a caller-owned in-memory figure.

Exactly one of ``path`` and ``figure`` is set.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `figure_id` | `str` | Id of the planned figure (``"overlay"`` or a series id). |
| `kind` | `Literal['overlay', 'individual']` | ``"overlay"`` or ``"individual"``. |
| `role` | `ArtifactRole` | ``"main_image"``, ``"individual"`` or ``"html"``. |
| `format` | `str` | ``"png"``, ``"svg"``, ``"pdf"``, ``"html"``, or ``"figure"`` for an in-memory handle. |
| `renderer` | `str` | Id of the renderer that produced it. |
| `series_ids` | `tuple[str, ...]` | Series drawn in the figure. |
| `labels` | `tuple[str, ...]` | Their legend labels, in the same order. |
| `path` | `Path \| None` | Written file, or ``None`` for an in-memory figure. |
| `figure` | `Any \| None` | In-memory figure owned by the caller, or ``None`` when written. |
| `replaced_existing` | `bool` | Whether writing replaced a file that already existed. |
| `diagnostics` | `tuple[GraphDiagnostic, ...]` | Findings that concern this figure. |

### `diagnostics` [#src.rdetoolkit.graph.Artifact.diagnostics]

```python
diagnostics: tuple[GraphDiagnostic, ...] = ()
```

### `figure` [#src.rdetoolkit.graph.Artifact.figure]

```python
figure: Any | None
```

### `figure_id` [#src.rdetoolkit.graph.Artifact.figure_id]

```python
figure_id: str
```

### `format` [#src.rdetoolkit.graph.Artifact.format]

```python
format: str
```

### `kind` [#src.rdetoolkit.graph.Artifact.kind]

```python
kind: Literal['overlay', 'individual']
```

### `labels` [#src.rdetoolkit.graph.Artifact.labels]

```python
labels: tuple[str, ...]
```

### `path` [#src.rdetoolkit.graph.Artifact.path]

```python
path: Path | None
```

### `renderer` [#src.rdetoolkit.graph.Artifact.renderer]

```python
renderer: str
```

### `replaced_existing` [#src.rdetoolkit.graph.Artifact.replaced_existing]

```python
replaced_existing: bool = False
```

### `role` [#src.rdetoolkit.graph.Artifact.role]

```python
role: ArtifactRole
```

### `series_ids` [#src.rdetoolkit.graph.Artifact.series_ids]

```python
series_ids: tuple[str, ...]
```

### `__post_init__` [#src.rdetoolkit.graph.Artifact.__post_init__]

```python
def __post_init__(self) -> None
```

Enforce the path-xor-figure invariant.

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If neither or both of ``path`` and ``figure`` are set. |

### `manifest_entry` [#src.rdetoolkit.graph.Artifact.manifest_entry]

```python
def manifest_entry(self) -> dict[str, Any]
```

Return the machine-independent manifest record of this artifact.

Only the file name is recorded, never the absolute path, so the entry is
byte-stable across machines.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | The JSON-safe record. |

---

## `PlotPlan` *dataclass* [#src.rdetoolkit.graph.PlotPlan]

```python
class PlotPlan(
    spec_version: int,
    mark: Literal['line', 'scatter'],
    series: tuple[SeriesPlan, ...],
    figures: tuple[FigurePlan, ...],
    x_axis: AxisSpec,
    y_axis: AxisSpec,
    legend: LegendSpec,
    direction_colors: Mapping[str, str],
    style: StyleSpec,
    unit_groups: tuple[tuple[str | None, tuple[str, ...]], ...],
    diagnostics: tuple[GraphDiagnostic, ...],
    origins: Mapping[str, Origin],
)
```

The complete, data-free decision record of one graph request.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `spec_version` | `int` | ``GraphSpec.version`` the plan was built from. |
| `mark` | `Literal['line', 'scatter']` | ``"line"`` or ``"scatter"``. |
| `series` | `tuple[SeriesPlan, ...]` | Every series, frame-major, in selection order. |
| `figures` | `tuple[FigurePlan, ...]` | Overlay figure first, then individual figures in series order. |
| `x_axis` | `AxisSpec` | X axis settings. |
| `y_axis` | `AxisSpec` | Y axis settings. |
| `legend` | `LegendSpec` | Legend settings. |
| `direction_colors` | `Mapping[str, str]` | Caller-supplied colour per direction value only. |
| `style` | `StyleSpec` | Resolved style (concrete figure size, rcParams over the defaults). |
| `unit_groups` | `tuple[tuple[str \| None, tuple[str, ...]], ...]` | ``(unit, series_ids)`` per unit group, first-appearance order. |
| `diagnostics` | `tuple[GraphDiagnostic, ...]` | Non-fatal findings made while planning. |
| `origins` | `Mapping[str, Origin]` | ``"explicit"``, ``"default"`` or ``"derived"`` per decision key (``"title"``, ``"x"``, ``"series"``, ``"x_axis.label"``, ``"series[s000].label"``, ``"style.figure_size"``, ...). |

### `diagnostics` [#src.rdetoolkit.graph.PlotPlan.diagnostics]

```python
diagnostics: tuple[GraphDiagnostic, ...]
```

### `direction_colors` [#src.rdetoolkit.graph.PlotPlan.direction_colors]

```python
direction_colors: Mapping[str, str]
```

### `figures` [#src.rdetoolkit.graph.PlotPlan.figures]

```python
figures: tuple[FigurePlan, ...]
```

### `legend` [#src.rdetoolkit.graph.PlotPlan.legend]

```python
legend: LegendSpec
```

### `mark` [#src.rdetoolkit.graph.PlotPlan.mark]

```python
mark: Literal['line', 'scatter']
```

### `origins` [#src.rdetoolkit.graph.PlotPlan.origins]

```python
origins: Mapping[str, Origin]
```

### `series` [#src.rdetoolkit.graph.PlotPlan.series]

```python
series: tuple[SeriesPlan, ...]
```

### `spec_version` [#src.rdetoolkit.graph.PlotPlan.spec_version]

```python
spec_version: int
```

### `style` [#src.rdetoolkit.graph.PlotPlan.style]

```python
style: StyleSpec
```

### `unit_groups` [#src.rdetoolkit.graph.PlotPlan.unit_groups]

```python
unit_groups: tuple[tuple[str | None, tuple[str, ...]], ...]
```

### `x_axis` [#src.rdetoolkit.graph.PlotPlan.x_axis]

```python
x_axis: AxisSpec
```

### `y_axis` [#src.rdetoolkit.graph.PlotPlan.y_axis]

```python
y_axis: AxisSpec
```

### `__post_init__` [#src.rdetoolkit.graph.PlotPlan.__post_init__]

```python
def __post_init__(self) -> None
```

Freeze the mapping fields so a plan cannot change after it was built.

### `to_dict` [#src.rdetoolkit.graph.PlotPlan.to_dict]

```python
def to_dict(self) -> dict[str, Any]
```

Return a deterministic, JSON-safe representation for snapshots.

Mapping keys are sorted at every level, tuples become lists and values
without a JSON form are rendered with ``str``.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | The plan as nested dicts and lists. |

### `with_labels` [#src.rdetoolkit.graph.PlotPlan.with_labels]

```python
def with_labels(self, labels: Sequence[str]) -> PlotPlan
```

Return a copy whose series carry the given legend labels.

Legend visibility and individual figure titles are recomputed; the
label origins become ``"explicit"``. File stems do not change.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `labels` | `Sequence[str]` | One label per series, in plan order. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `PlotPlan` | The relabelled plan. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If the number of labels differs from the number of series. |

---

## `read_table` [#src.rdetoolkit.graph.read_table]

```python
def read_table(
    path: str | Path,
    *,
    reader: str | TableReader = AUTO,
    readers: ReaderRegistry | None = None,
) -> TableData
```

Read one table file with a registered, named or automatically selected reader.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str \| Path` | The file. | *required* |
| `reader` | `str \| TableReader` | A reader id, ``"auto"`` (default) or a ``TableReader`` instance. | `AUTO` |
| `readers` | `ReaderRegistry \| None` | Caller registry, consulted before builtins and entry points. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `TableData` | The table. |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If ``path`` is not a ``str``/``Path``, ``reader`` is invalid, or the reader returns something other than ``TableData``. |
| `UnknownReaderError` | If the id is not registered anywhere. |
| `AmbiguousFormatError` | Under ``"auto"``, if several readers claim the suffix, or no reader claims it and content detection is not confident (``.decision`` says why). |
| `InvalidCSVFormatError` | Under ``"auto"``, if the file is empty or too large to sniff. |

---

## `detect_table_format` [#src.rdetoolkit.graph.detect_table_format]

```python
def detect_table_format(
    path: str | Path,
    *,
    max_bytes: int = DEFAULT_MAX_TABLE_BYTES,
) -> DetectionDecision
```

Detect the table format of ``path`` from a bounded, read-only sample.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str \| Path` | The file. | *required* |
| `max_bytes` | `int` | Files larger than this are rejected before anything is read. | `DEFAULT_MAX_TABLE_BYTES` |

**Returns:**

| Type | Description |
| --- | --- |
| `DetectionDecision` | The decision: ``selected`` is a builtin reader id, or ``None`` when no candidate |
| `DetectionDecision` | is confident enough (the candidates and their evidence say why). |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If the file does not exist. |
| `InvalidCSVFormatError` | If the file is empty or larger than ``max_bytes``. |
| `AmbiguousFormatError` | If the encoding or the line layout cannot be determined (``.decision`` carries no candidates then). |

---

## `DetectionDecision` *dataclass* [#src.rdetoolkit.graph.DetectionDecision]

```python
class DetectionDecision(
    selected: str | None,
    forced: bool,
    candidates: tuple[FormatCandidate, ...],
    encoding: str | None = None,
    delimiter: str | None = None,
    sampled_bytes: int = 0,
    sampled_rows: int = 0,
    truncated: bool = False,
    preview_columns: tuple[str, ...] = (),
    data_rows: int | None = None,
)
```

Which reader was selected for a file and why.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `selected` | `str \| None` | The chosen reader id; ``None`` when the choice was ambiguous. |
| `forced` | `bool` | ``True`` when the caller named the reader (id or instance). |
| `candidates` | `tuple[FormatCandidate, ...]` | Readers considered, by confidence (descending) then id. |
| `encoding` | `str \| None` | Detected text encoding, when content was sniffed. |
| `delimiter` | `str \| None` | Detected delimiter, when content was sniffed. |
| `sampled_bytes` | `int` | Bytes read to decide. |
| `sampled_rows` | `int` | Rows read to decide. |
| `truncated` | `bool` | ``True`` when the file is larger than the sample. |
| `preview_columns` | `tuple[str, ...]` | Column names the selected reader would produce, when known. |
| `data_rows` | `int \| None` | Exact data-row count when known. |

### `candidates` [#src.rdetoolkit.graph.DetectionDecision.candidates]

```python
candidates: tuple[FormatCandidate, ...]
```

### `data_rows` [#src.rdetoolkit.graph.DetectionDecision.data_rows]

```python
data_rows: int | None = None
```

### `delimiter` [#src.rdetoolkit.graph.DetectionDecision.delimiter]

```python
delimiter: str | None = None
```

### `encoding` [#src.rdetoolkit.graph.DetectionDecision.encoding]

```python
encoding: str | None = None
```

### `forced` [#src.rdetoolkit.graph.DetectionDecision.forced]

```python
forced: bool
```

### `preview_columns` [#src.rdetoolkit.graph.DetectionDecision.preview_columns]

```python
preview_columns: tuple[str, ...] = ()
```

### `sampled_bytes` [#src.rdetoolkit.graph.DetectionDecision.sampled_bytes]

```python
sampled_bytes: int = 0
```

### `sampled_rows` [#src.rdetoolkit.graph.DetectionDecision.sampled_rows]

```python
sampled_rows: int = 0
```

### `selected` [#src.rdetoolkit.graph.DetectionDecision.selected]

```python
selected: str | None
```

### `truncated` [#src.rdetoolkit.graph.DetectionDecision.truncated]

```python
truncated: bool = False
```

### `explain` [#src.rdetoolkit.graph.DetectionDecision.explain]

```python
def explain(self) -> str
```

Describe the decision as text, one line per fact.

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The selection (or ``"none (ambiguous)"``); for a sniffed decision the |
| `str` | encoding, delimiter, sample size, previewed columns and row count; then |
| `str` | every candidate with its confidence and evidence. |

---

## `TableReader` [#src.rdetoolkit.graph.TableReader]

```python
class TableReader()
```

A file-format adapter usable by ``render_graph``, ``read_table`` and ``csv2graph``.

Implementations need no base class: any object with these members qualifies.

### `extensions` *property* [#src.rdetoolkit.graph.TableReader.extensions]

```python
extensions: tuple[str, ...]
```

Lower-case suffixes with a dot this reader claims under ``"auto"``; ``()`` claims none.

### `reader_id` *property* [#src.rdetoolkit.graph.TableReader.reader_id]

```python
reader_id: str
```

Unique id, for example ``"vendor.instrument"`` (``"auto"`` is reserved).

### `read` [#src.rdetoolkit.graph.TableReader.read]

```python
def read(self, path: Path) -> TableData
```

Read ``path`` into a ``TableData``.

---

## `TableData` *dataclass* [#src.rdetoolkit.graph.TableData]

```python
class TableData(
    frame: pd.DataFrame,
    reader_id: str,
    columns: tuple[ColumnProvenance, ...],
    metadata: Mapping[str, Any] = dict(),
)
```

One table read from a file.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `frame` | `pd.DataFrame` | The table; columns are addressed by position. |
| `reader_id` | `str` | Id of the reader that produced it. |
| `columns` | `tuple[ColumnProvenance, ...]` | One provenance entry per frame column, in column order. |
| `metadata` | `Mapping[str, Any]` | Read-only extra information (for example ``{"title": ...}``). |

### `columns` [#src.rdetoolkit.graph.TableData.columns]

```python
columns: tuple[ColumnProvenance, ...]
```

### `frame` [#src.rdetoolkit.graph.TableData.frame]

```python
frame: pd.DataFrame
```

### `metadata` [#src.rdetoolkit.graph.TableData.metadata]

```python
metadata: Mapping[str, Any] = field(default_factory=dict)
```

### `reader_id` [#src.rdetoolkit.graph.TableData.reader_id]

```python
reader_id: str
```

### `__post_init__` [#src.rdetoolkit.graph.TableData.__post_init__]

```python
def __post_init__(self) -> None
```

Freeze the provenance and metadata and check they describe the frame.

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If ``reader_id`` is empty or the provenance count differs from the number of frame columns. |

---

## `ReaderRegistry` [#src.rdetoolkit.graph.ReaderRegistry]

```python
class ReaderRegistry(readers: Iterable[TableReader] = ())
```

An explicit, caller-owned set of table readers keyed by id.

Entry-point readers (from ``discover_readers``) are loaded on first request.

### `__contains__` [#src.rdetoolkit.graph.ReaderRegistry.__contains__]

```python
def __contains__(self, reader_id: object) -> bool
```

Return whether ``reader_id`` is registered (loaded or not).

### `for_extension` [#src.rdetoolkit.graph.ReaderRegistry.for_extension]

```python
def for_extension(self, suffix: str) -> tuple[TableReader, ...]
```

Return the readers claiming ``suffix`` (case-insensitive), sorted by id.

Entry points are loaded to learn their suffixes; one that cannot be loaded is
skipped with a ``GraphUserWarning`` (it still fails when requested by id).

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `suffix` | `str` | A file suffix with its dot, for example ``".instrument"``. | *required* |

### `get` [#src.rdetoolkit.graph.ReaderRegistry.get]

```python
def get(self, reader_id: str) -> TableReader
```

Return the reader registered as ``reader_id``, loading an entry point if needed.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `reader_id` | `str` | The id. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `TableReader` | The reader. |

**Raises:**

| Type | Description |
| --- | --- |
| `UnknownReaderError` | If no reader has this id. |
| `ReaderPluginError` | If the entry point cannot be loaded or breaks the contract. |

### `ids` [#src.rdetoolkit.graph.ReaderRegistry.ids]

```python
def ids(self) -> tuple[str, ...]
```

Return every registered id, sorted.

### `origin` [#src.rdetoolkit.graph.ReaderRegistry.origin]

```python
def origin(self, reader_id: str) -> str
```

Describe where ``reader_id`` came from (a class path or an entry point).

**Raises:**

| Type | Description |
| --- | --- |
| `UnknownReaderError` | If no reader has this id. |

### `register` [#src.rdetoolkit.graph.ReaderRegistry.register]

```python
def register(self, reader: TableReader, *, replace: bool = False) -> None
```

Add ``reader`` under its ``reader_id``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `reader` | `TableReader` | The reader instance. | *required* |
| `replace` | `bool` | Replace an existing reader with the same id instead of failing. | `False` |

**Raises:**

| Type | Description |
| --- | --- |
| `DuplicateReaderError` | If the id exists and ``replace`` is false, or is ``"auto"``. |
| `TypeError` | If ``reader`` is not a ``TableReader`` instance. |
| `ValueError` | If the reader id is empty. |

---

## `builtin_readers` [#src.rdetoolkit.graph.builtin_readers]

```python
def builtin_readers() -> ReaderRegistry
```

Return a new registry of the builtin readers.

**Returns:**

| Type | Description |
| --- | --- |
| `ReaderRegistry` | ``"meta_block"``, ``"noheader"``, ``"standard"`` and ``"transpose"``, as fresh |
| `ReaderRegistry` | instances (no state is shared between calls). |

---

## `discover_readers` [#src.rdetoolkit.graph.discover_readers]

```python
def discover_readers() -> ReaderRegistry
```

Return a new registry of the installed ``rdetoolkit.graph.readers`` entry points.

Entry points are listed now and loaded on first request; nothing is cached between
calls. The entry-point name is the reader id; the target is a ``TableReader``
instance or a zero-argument callable returning one (a reader class is
instantiated with no arguments).

**Returns:**

| Type | Description |
| --- | --- |
| `ReaderRegistry` | The registry (empty when no entry point is installed). |

**Raises:**

| Type | Description |
| --- | --- |
| `DuplicateReaderError` | If an entry point takes a builtin id or ``"auto"``, or two entry points share a name (both targets are named). |

---

## `GraphRenderer` [#src.rdetoolkit.graph.GraphRenderer]

```python
class GraphRenderer()
```

A renderer of planned figures (spec API).

Instances are created per registry and a registry per graph operation, so a
renderer may keep per-operation state but never process-global state.

### `capabilities` *property* [#src.rdetoolkit.graph.GraphRenderer.capabilities]

```python
capabilities: RendererCapabilities
```

The formats, figure kinds and optional dependencies of this renderer.

### `close` [#src.rdetoolkit.graph.GraphRenderer.close]

```python
def close(self, handle: Any) -> None
```

Release a handle the caller will never receive (after export or on failure).

### `export` [#src.rdetoolkit.graph.GraphRenderer.export]

```python
def export(self, handle: Any, fmt: str, *, dpi: int) -> bytes
```

Serialize a rendered handle.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `handle` | `Any` | A value returned by ``render``. | *required* |
| `fmt` | `str` | One of the declared formats. | *required* |
| `dpi` | `int` | Raster resolution (ignored by non-raster formats). | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `bytes` | The artifact content. |

### `render` [#src.rdetoolkit.graph.GraphRenderer.render]

```python
def render(self, plan: PlotPlan, figure: FigurePlan, data: PlotData) -> Any
```

Draw one planned figure and return a self-contained handle.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `plan` | `PlotPlan` | The executed plan (columns, labels, colours, style). | *required* |
| `figure` | `FigurePlan` | One of ``plan.figures``, of a kind the renderer declares. | *required* |
| `data` | `PlotData` | The frames the plan was built from. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Any` | A handle ``export`` turns into the same bytes whatever the ambient global |
| `Any` | state; handed to the caller as is when no output is requested. |

---

## `RendererRegistry` [#src.rdetoolkit.graph.RendererRegistry]

```python
class RendererRegistry(renderers: Iterable[GraphRenderer] = ())
```

An explicit, ordered set of graph renderers keyed by ``renderer_id``.

### `for_format` [#src.rdetoolkit.graph.RendererRegistry.for_format]

```python
def for_format(self, fmt: str, kind: str) -> GraphRenderer
```

Return the first registered renderer producing ``fmt`` for figures of ``kind``.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `fmt` | `str` | Output format (case-insensitive), for example ``"png"``. | *required* |
| `kind` | `str` | ``"overlay"`` or ``"individual"``. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `GraphRenderer` | The selected renderer. |

**Raises:**

| Type | Description |
| --- | --- |
| `UnsupportedFormatError` | If no registered renderer covers the request. |

### `for_kind` [#src.rdetoolkit.graph.RendererRegistry.for_kind]

```python
def for_kind(self, kind: str) -> GraphRenderer
```

Return the first registered renderer drawing figures of ``kind`` (any format).

Used for in-memory output, where nothing is exported.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `kind` | `str` | ``"overlay"`` or ``"individual"``. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `GraphRenderer` | The selected renderer. |

**Raises:**

| Type | Description |
| --- | --- |
| `UnsupportedFormatError` | If no registered renderer draws ``kind`` figures. |

### `ids` [#src.rdetoolkit.graph.RendererRegistry.ids]

```python
def ids(self) -> tuple[str, ...]
```

Return the registered ids in selection order.

### `register` [#src.rdetoolkit.graph.RendererRegistry.register]

```python
def register(self, renderer: GraphRenderer, *, replace: bool = False) -> None
```

Add ``renderer`` after the registered ones.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `renderer` | `GraphRenderer` | The renderer instance. | *required* |
| `replace` | `bool` | Replace the renderer with the same id, keeping its position, instead of failing. | `False` |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If ``renderer`` is not a ``GraphRenderer`` instance. |
| `ValueError` | If the id is registered already and ``replace`` is false. |

---

## `builtin_renderers` [#src.rdetoolkit.graph.builtin_renderers]

```python
def builtin_renderers() -> RendererRegistry
```

Return a new registry with new builtin renderer instances: Matplotlib, then Plotly.

**Returns:**

| Type | Description |
| --- | --- |
| `RendererRegistry` | A registry owned by the caller; nothing is shared between calls. |

---

## `PlotRequestError` [#src.rdetoolkit.graph.PlotRequestError]

```python
class PlotRequestError(message: str, *, reason: str)
```

Raised when a plot request is invalid before anything is rendered or written.

It is a ``PlotConfigError`` for graph-aware callers and a ``ValueError`` so that
callers catching the builtin type (for example the CLI command) keep working.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Human-readable description of the problem. | *required* |
| `reason` | `str` | Stable machine-readable identifier, for example ``"invalid_mode"``, ``"contradictory_switches"`` or ``"no_figures"``. | *required* |

### `reason` [#src.rdetoolkit.graph.PlotRequestError.reason]

```python
reason: str = reason
```

---

## `GraphUserWarning` [#src.rdetoolkit.graph.GraphUserWarning]

```python
class GraphUserWarning()
```

Warning category for graph requests that succeed with a caveat.

---

## `AmbiguousFormatError` [#src.rdetoolkit.graph.AmbiguousFormatError]

```python
class AmbiguousFormatError(message: str, *, decision: Any)
```

Raised when automatic table-format detection cannot choose a reader.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `message` | `str` | Explanation naming the candidates, their evidence and the remedy. | *required* |
| `decision` | `Any` | The detection decision that was ambiguous. | *required* |

### `decision` [#src.rdetoolkit.graph.AmbiguousFormatError.decision]

```python
decision: Any = decision
```

---

## `UnknownReaderError` [#src.rdetoolkit.graph.UnknownReaderError]

```python
class UnknownReaderError()
```

Raised when a table reader id is not registered.

The message starts with ``"Unsupported CSV format: "`` like the legacy
``ParserFactory`` error, which callers may match.

---

## `RendererUnavailableError` [#src.rdetoolkit.graph.RendererUnavailableError]

```python
class RendererUnavailableError()
```

Raised when a renderer's optional dependency is not installed.

---

## `UnsupportedFormatError` [#src.rdetoolkit.graph.UnsupportedFormatError]

```python
class UnsupportedFormatError()
```

Raised when no renderer supports an output format for a figure kind.

---

## `OutputPathError` [#src.rdetoolkit.graph.OutputPathError]

```python
class OutputPathError()
```

Raised when an artifact destination is unsafe or unusable.

Messages keep the legacy ``PathValidator`` wording (for example
``"contains path separators"`` or ``"Output path is not a directory"``).

---

## `ArtifactCollisionError` [#src.rdetoolkit.graph.ArtifactCollisionError]

```python
class ArtifactCollisionError()
```

Raised when artifact destinations clash, before anything is rendered.

## Names at the package root

This table lists every name that `rdetoolkit.graph` exposes at the package root. Each name belongs to exactly one tier.

- `supported`: supported public API. Listed in `rdetoolkit.graph.__all__`, typed in the package stub, and covered by compatibility guarantees.
- `compatibility`: kept in `__all__` and the stub because earlier releases promised them there. They keep working, but new code should import them from the defining module shown in the table. They may be deprecated in a later release.
- `private`: implementation helpers. They are not in `__all__`, `dir()` or the stub, so a strict type checker rejects `from rdetoolkit.graph import ...` for them. The attribute still resolves at run time for backward compatibility, with no stability guarantee. Do not depend on them.

This table matches the runtime `__all__` and the package stub.

{/* graph-export-inventory:start */}
| Name | Tier | Defining module |
|------|------|------|
| `csv2graph` | supported | `rdetoolkit.graph.api` |
| `plot_from_dataframe` | supported | `rdetoolkit.graph.api` |
| `GraphPlottingError` | supported | `rdetoolkit.graph.exceptions` |
| `ColumnNotFoundError` | supported | `rdetoolkit.graph.exceptions` |
| `InvalidMetadataError` | supported | `rdetoolkit.graph.exceptions` |
| `InvalidCSVFormatError` | supported | `rdetoolkit.graph.exceptions` |
| `DirectionError` | supported | `rdetoolkit.graph.exceptions` |
| `DualAxisError` | supported | `rdetoolkit.graph.exceptions` |
| `PlotConfigError` | supported | `rdetoolkit.graph.exceptions` |
| `RendererError` | supported | `rdetoolkit.graph.exceptions` |
| `PlotMode` | supported | `rdetoolkit.graph.models` |
| `CSVFormat` | supported | `rdetoolkit.graph.models` |
| `Direction` | supported | `rdetoolkit.graph.models` |
| `AxisConfig` | supported | `rdetoolkit.graph.models` |
| `LegendConfig` | supported | `rdetoolkit.graph.models` |
| `DirectionConfig` | supported | `rdetoolkit.graph.models` |
| `OutputConfig` | supported | `rdetoolkit.graph.models` |
| `PlotConfig` | supported | `rdetoolkit.graph.models` |
| `CSVMetadata` | supported | `rdetoolkit.graph.models` |
| `ParsedData` | supported | `rdetoolkit.graph.models` |
| `PlotRequestError` | supported | `rdetoolkit.graph.exceptions` |
| `GraphUserWarning` | supported | `rdetoolkit.graph.exceptions` |
| `render_graph` | supported | `rdetoolkit.graph.engine` |
| `build_plot_plan` | supported | `rdetoolkit.graph.plan` |
| `GraphSpec` | supported | `rdetoolkit.graph.spec` |
| `SeriesSpec` | supported | `rdetoolkit.graph.spec` |
| `AxisSpec` | supported | `rdetoolkit.graph.spec` |
| `LegendSpec` | supported | `rdetoolkit.graph.spec` |
| `StyleSpec` | supported | `rdetoolkit.graph.spec` |
| `OutputSpec` | supported | `rdetoolkit.graph.spec` |
| `PlotPlan` | supported | `rdetoolkit.graph.plan` |
| `SeriesPlan` | supported | `rdetoolkit.graph.plan` |
| `FigurePlan` | supported | `rdetoolkit.graph.plan` |
| `GraphDiagnostic` | supported | `rdetoolkit.graph.plan` |
| `PlotData` | supported | `rdetoolkit.graph.plan` |
| `GraphResult` | supported | `rdetoolkit.graph.result` |
| `Artifact` | supported | `rdetoolkit.graph.result` |
| `TableReader` | supported | `rdetoolkit.graph.readers` |
| `TableData` | supported | `rdetoolkit.graph.readers` |
| `ColumnProvenance` | supported | `rdetoolkit.graph.readers` |
| `ReaderRegistry` | supported | `rdetoolkit.graph.readers` |
| `builtin_readers` | supported | `rdetoolkit.graph.readers` |
| `discover_readers` | supported | `rdetoolkit.graph.readers` |
| `read_table` | supported | `rdetoolkit.graph.readers` |
| `detect_table_format` | supported | `rdetoolkit.graph.readers` |
| `DetectionDecision` | supported | `rdetoolkit.graph.readers` |
| `FormatCandidate` | supported | `rdetoolkit.graph.readers` |
| `UnknownReaderError` | supported | `rdetoolkit.graph.exceptions` |
| `AmbiguousFormatError` | supported | `rdetoolkit.graph.exceptions` |
| `DuplicateReaderError` | supported | `rdetoolkit.graph.exceptions` |
| `ReaderPluginError` | supported | `rdetoolkit.graph.exceptions` |
| `GraphRenderer` | supported | `rdetoolkit.graph.renderers.base` |
| `RendererCapabilities` | supported | `rdetoolkit.graph.renderers.base` |
| `RendererRegistry` | supported | `rdetoolkit.graph.renderers.registry` |
| `builtin_renderers` | supported | `rdetoolkit.graph.renderers.registry` |
| `RendererUnavailableError` | supported | `rdetoolkit.graph.exceptions` |
| `UnsupportedFormatError` | supported | `rdetoolkit.graph.exceptions` |
| `ArtifactSink` | supported | `rdetoolkit.graph.outputs` |
| `DirectorySink` | supported | `rdetoolkit.graph.outputs` |
| `OutputContextSink` | supported | `rdetoolkit.graph.outputs` |
| `OutputPathError` | supported | `rdetoolkit.graph.exceptions` |
| `ArtifactCollisionError` | supported | `rdetoolkit.graph.exceptions` |
| `titleize` | compatibility | `rdetoolkit.graph.textutils` |
| `sanitize_filename` | compatibility | `rdetoolkit.graph.textutils` |
| `to_snake_case` | compatibility | `rdetoolkit.graph.textutils` |
| `parse_header` | compatibility | `rdetoolkit.graph.textutils` |
| `ColumnNormalizer` | compatibility | `rdetoolkit.graph.normalizers` |
| `validate_column_specs` | compatibility | `rdetoolkit.graph.normalizers` |
| `PlotConfigBuilder` | compatibility | `rdetoolkit.graph.config` |
| `apply_matplotlib_config` | compatibility | `rdetoolkit.graph.config` |
| `DEFAULT_FIG_SIZE` | compatibility | `rdetoolkit.graph.config` |
| `DEFAULT_PLOT_PARAMS` | compatibility | `rdetoolkit.graph.config` |
| `normalize_direction_filter` | private | `rdetoolkit.graph.models` |
| `build_direction_config` | private | `rdetoolkit.graph.models` |
| `RenderResult` | private | `rdetoolkit.graph.models` |
| `MatplotlibArtifact` | private | `rdetoolkit.graph.models` |
| `NormalizedColumns` | private | `rdetoolkit.graph.models` |
| `RenderCollections` | private | `rdetoolkit.graph.models` |
| `resolve_column_index` | private | `rdetoolkit.graph.normalizers` |
| `determine_titles` | private | `rdetoolkit.graph.config` |
| `determine_formats` | private | `rdetoolkit.graph.config` |
| `normalize_axis_limits` | private | `rdetoolkit.graph.config` |
| `collect_render_results` | private | `rdetoolkit.graph.strategies` |
| `build_matplotlib_artifacts` | private | `rdetoolkit.graph.strategies` |
{/* graph-export-inventory:end */}
