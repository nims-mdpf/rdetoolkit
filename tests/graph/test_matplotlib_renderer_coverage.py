"""MatplotlibRenderer unit tests for column selection and figure layout.

Equivalence Partitioning Table
| API | Input/State Partition | Rationale | Expected outcome | Test ID |
| --- | --- | --- | --- | --- |
| render_overlay | Named x/y, explicit axis limits, inverted axes, shifted title | Honor plot configuration on the returned figure | Named data, limits and centered title | TC-EP-001 |
| render_overlay | Repeated and blank series labels | Omit duplicates and empty labels in the legend | Only the distinct, named labels are shown | TC-EP-002 |
| render_individual | Direction colors keyed by raw values or strings, with unmapped values | Apply overrides and use Matplotlib defaults otherwise | Legend segments list their directions and use the selected colors | TC-EP-003 |
| render_overlay | Legend info with hidden, empty, or visible legend | Display information even with limited legend geometry | Text, alignment, and size follow the legend or default placement | TC-EP-004 |
| render_overlay | Canvas missing or lacking a renderer, or missing axes bounds | Backend may not report geometry | Outside legend falls back to a fixed anchor | TC-EP-005 |
| _add_legend_info | Blank legend information | Avoid drawing an empty annotation | No new text is drawn | TC-EP-006 |
| render_overlay | Missing columns, unknown name, duplicate name, invalid index type, or mismatched lists | Reject unresolvable overlay axes | ValueError, KeyError, or TypeError with the expected message | TC-EP-007 |
| render_individual | Missing x/y or empty x list | Reject incomplete individual plot | ValueError names the required selection | TC-EP-008 |
| render_overlay and render_individual | Matplotlib rejects an invalid line color or fails to plot | Renderer must surface backend errors | ValueError or RuntimeError propagates to the caller | TC-EP-009 |
| render_overlay | Pandas lookup adapter returns multiple positions | Reject an ambiguous result at the dependency boundary | ValueError reports the column and returned positions | TC-EP-010 |

Boundary Value Table
| API | Boundary | Rationale | Expected outcome | Test ID |
| --- | --- | --- | --- | --- |
| render_individual | Position 0, last configured position, first past the configured positions, no direction columns | Choose paired axes and handle absent directions | Line data and direction match the position | TC-BV-001 |
| render_overlay | Direction list shorter than, equal to, or longer than y list | Pad partial directions and reject surplus directions | Lines reflect the direction filter or raise ValueError for excess | TC-BV-002 |
| render_overlay and render_individual | Column positions at first, last, or just past either end | Pandas positional indices have finite bounds | Valid positions give the selected series, out-of-range indices raise IndexError | TC-BV-003 |
| render_overlay | Legend within, on, and beyond the figure edge | Resize only for overflow | Figure dimensions incorporate only required overflow and margin | TC-BV-004 |
| render_overlay | Legend above/below midline and near the top of tall lower legends | Keep information clear of the legend | Alignment and position match the available space | TC-BV-005 |

Direct (active Python 3.12 environment): python -m pytest -q -m 'not graph_outputs' --cov=rdetoolkit.graph.renderers.matplotlib_renderer --cov-branch --cov-report=term-missing --cov-report=html --cov-fail-under=100 tests
Via tox: tox run -e py312-module -x 'testenv:py312-module.commands=python -m pytest -q -m "not graph_outputs" --cov=rdetoolkit.graph.renderers.matplotlib_renderer --cov-branch --cov-report=term-missing --cov-report=html --cov-fail-under=100 tests'
"""

from __future__ import annotations

import re
from collections.abc import Iterator
from typing import Any, Literal, NoReturn

import matplotlib as mpl
import matplotlib.pyplot as plt
import pandas as pd
import pytest
from matplotlib.axes import Axes
from matplotlib.legend import Legend
from matplotlib.transforms import Bbox

from rdetoolkit.graph.models import AxisConfig, Direction, DirectionConfig, LegendConfig, PlotConfig
from rdetoolkit.graph.renderers.matplotlib_renderer import MatplotlibRenderer

mpl.use("Agg")


@pytest.fixture(autouse=True)
def close_new_figures() -> Iterator[None]:
    existing = set(plt.get_fignums())
    yield
    for number in set(plt.get_fignums()) - existing:
        plt.close(number)


@pytest.fixture
def sample_data() -> pd.DataFrame:
    return pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})


def test_render_overlay_axes_and_title__tc_ep_001(sample_data: pd.DataFrame, monkeypatch: pytest.MonkeyPatch) -> None:
    # Given: an existing title artist shifted from center and explicit axis settings
    fig, ax = plt.subplots()
    ax.title.set_position((0.2, 1.0))
    monkeypatch.setattr(plt, "subplots", lambda **kwargs: (fig, ax))
    config = PlotConfig(
        x_col="x",
        y_cols=["y"],
        title="Measurements",
        humanize=True,
        x_axis=AxisConfig(label="", lim=(0, 4), invert=True),
        y_axis=AxisConfig(label="", lim=(3, 7), invert=True),
    )

    # When: rendering by column name
    result = MatplotlibRenderer().render_overlay(sample_data, config).axes[0]

    # Then: the line, axes and title reflect the selected data and settings
    assert list(result.lines[0].get_xdata()) == [1, 2, 3]
    assert list(result.lines[0].get_ydata()) == [4, 5, 6]
    assert (result.get_xlabel(), result.get_xlim()) == ("X", (4, 0))
    assert (result.get_ylabel(), result.get_ylim()) == ("Y", (7, 3))
    assert (result.get_title(), result.title.get_position()[0]) == ("Measurements", 0.5)


def test_render_overlay_deduplicates_legend__tc_ep_002() -> None:
    # Given: multiple series with a shared legend label, plus an unnamed series
    df = pd.DataFrame([[1, 2, 3, 4, 5]], columns=["x", "Run: A", "Run: B", "", "Control"])
    config = PlotConfig(x_col=0, y_cols=[1, 2, 3, 4], legend=LegendConfig(policy="inside"))

    # When: rendering the overlay and its legend
    ax = MatplotlibRenderer().render_overlay(df, config).axes[0]

    # Then: all four series are plotted and the legend only lists visible, distinct labels
    assert len(ax.lines) == 4
    assert [text.get_text() for text in ax.get_legend().get_texts()] == ["Run", "Control"]


def test_render_individual_direction_colors_and_legend__tc_ep_003(sample_data: pd.DataFrame) -> None:
    # Given: direction keys represented by an enum, an integer and an unmapped string
    sample_data["direction"] = pd.Series([Direction.CHARGE, 7, "unknown"], dtype="object")
    config = PlotConfig(
        x_col=0,
        y_cols=[1],
        direction_cols=[2],
        humanize=True,
        legend=LegendConfig(policy="inside"),
        direction=DirectionConfig(use_custom_colors=True, colors={Direction.CHARGE: "red", "7": "blue"}),
    )
    with plt.rc_context({"axes.prop_cycle": plt.cycler(color=["black"])}):
        # When: rendering an individual plot split by direction
        ax = MatplotlibRenderer().render_individual(sample_data, config, 1).axes[0]

    # Then: the legend names all segments and missing overrides use the default cycle
    assert [text.get_text() for text in ax.get_legend().get_texts()] == ["Charge", "7", "unknown"]
    assert [line.get_color() for line in ax.lines] == ["red", "blue", "black"]


@pytest.mark.parametrize(
    ("policy", "empty_legend", "legend_font", "expected_font"),
    [
        pytest.param("hide", False, "large", 10, id="hidden"),
        pytest.param("inside", True, 16, 14, id="no-text-artists"),
        pytest.param("inside", False, 16, 14, id="visible"),
    ],
)
def test_render_overlay_legend_info_font__tc_ep_004(
    sample_data: pd.DataFrame,
    monkeypatch: pytest.MonkeyPatch,
    policy: Literal["hide", "inside"],
    empty_legend: bool,
    legend_font: str | int,
    expected_font: int,
) -> None:
    # Given: multiline information and a hidden, empty or visible legend
    if empty_legend:
        monkeypatch.setattr(Legend, "get_texts", lambda self: [])
    config = PlotConfig(x_col=0, y_cols=[1], legend=LegendConfig(policy=policy, loc="upper right", info=r"a\nb"))

    # When: rendering with the configured legend font
    with plt.rc_context({"legend.fontsize": legend_font}):
        ax = MatplotlibRenderer().render_overlay(sample_data, config).axes[0]

    # Then: the text preserves the line break and has the expected size
    (info,) = ax.texts
    assert (info.get_text(), info.get_fontsize()) == ("a\nb", expected_font)
    if policy == "hide":
        assert (info.get_position(), info.get_horizontalalignment(), info.get_verticalalignment()) == ((0.98, 0.98), "right", "top")


@pytest.mark.parametrize("failure", ["no-canvas", "no-renderer", "no-bounds"])
def test_render_overlay_fallback_legend_anchor__tc_ep_005(
    sample_data: pd.DataFrame,
    monkeypatch: pytest.MonkeyPatch,
    failure: str,
) -> None:
    # Given: Matplotlib cannot supply all coordinates needed to position the legend
    fig, ax = plt.subplots()
    size = tuple(fig.get_size_inches())
    if failure == "no-canvas":
        monkeypatch.setattr(fig, "canvas", None)
    elif failure == "no-renderer":

        def unavailable() -> NoReturn:
            message = "canvas has no renderer"
            raise AttributeError(message)

        monkeypatch.setattr(fig.canvas, "get_renderer", unavailable)
        monkeypatch.setattr(fig.canvas, "draw", lambda: None)
    else:
        monkeypatch.setattr(ax, "get_tightbbox", lambda renderer: None)
    monkeypatch.setattr(plt, "subplots", lambda **kwargs: (fig, ax))
    config = PlotConfig(x_col=0, y_cols=[1], legend=LegendConfig(policy="outside_right", info="Details"))

    # When: rendering an outside legend despite the geometry failure
    result = MatplotlibRenderer().render_overlay(sample_data, config)

    # Then: the legend uses a fixed anchor and unavailable renderers use default text placement
    legend = result.axes[0].get_legend()
    assert legend.get_bbox_to_anchor().transformed(ax.transAxes.inverted()).bounds == pytest.approx((1.02, 0.5, 0, 0))
    if failure != "no-bounds":
        assert tuple(result.get_size_inches()) == size
        assert ax.texts[0].get_position() == (0.98, 0.98)


def test_add_legend_info_skips_empty_text__tc_ep_006() -> None:
    # Given: an axis with no legend or annotation
    _, ax = plt.subplots()

    # When: the legend annotation receives an empty value
    MatplotlibRenderer()._add_legend_info(ax, None, "")

    # Then: the axis still has no annotation
    assert not ax.texts


@pytest.mark.parametrize(
    ("overrides", "error", "message"),
    [
        pytest.param({"x_col": None}, ValueError, "x_col and y_cols must be specified", id="missing-x"),
        pytest.param({"y_cols": None}, ValueError, "x_col and y_cols must be specified", id="missing-y"),
        pytest.param({"x_col": [0, 1]}, ValueError, "x_cols (2) and y_cols (1) must match", id="mismatched"),
        pytest.param({"x_col": "missing"}, KeyError, "'missing'", id="unknown-name"),
        pytest.param({"x_col": "duplicate"}, ValueError, "'duplicate' resolved to a slice", id="duplicate-name"),
        pytest.param({"x_col": [{}]}, pd.errors.InvalidIndexError, "{}", id="invalid-type"),
    ],
)
def test_render_overlay_rejects_invalid_columns__tc_ep_007(
    overrides: dict[str, Any],
    error: type[Exception],
    message: str,
) -> None:
    # Given: a frame with a duplicated column name and an invalid axis selection
    df = pd.DataFrame([[1, 2, 3, 4]], columns=["duplicate", "duplicate", "x", "y"])
    config = PlotConfig(**{"x_col": 2, "y_cols": [3], **overrides})

    # When / Then: rendering fails with the expected error for that selection
    with pytest.raises(error, match=re.escape(message)):
        MatplotlibRenderer().render_overlay(df, config)


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        pytest.param({"x_col": None}, "x_col must be specified in PlotConfig", id="missing-x"),
        pytest.param({"y_cols": None}, "y_cols must be specified in PlotConfig", id="missing-y"),
        pytest.param({"x_col": []}, "At least one x_col is required when providing a list", id="empty-x"),
    ],
)
def test_render_individual_requires_columns__tc_ep_008(
    sample_data: pd.DataFrame,
    overrides: dict[str, Any],
    message: str,
) -> None:
    # Given: an incomplete individual plot configuration
    config = PlotConfig(**{"x_col": 0, "y_cols": [1], **overrides})

    # When / Then: rendering reports the missing selection
    with pytest.raises(ValueError, match=re.escape(message)):
        MatplotlibRenderer().render_individual(sample_data, config, 1)


@pytest.mark.parametrize("mode", ["overlay", "individual"])
@pytest.mark.parametrize("failure", ["invalid-color", "plot-error"])
def test_render_propagates_plotting_failure__tc_ep_009(
    sample_data: pd.DataFrame,
    monkeypatch: pytest.MonkeyPatch,
    mode: str,
    failure: str,
) -> None:
    # Given: an invalid direction color or a backend whose plot call fails
    sample_data["direction"] = "A"
    config = PlotConfig(x_col=0, y_cols=[1], direction_cols=[2])
    if failure == "invalid-color":
        config.direction = DirectionConfig(use_custom_colors=True, colors={"A": "invalid-color"})
        error, message = ValueError, "invalid-color"
    else:
        error, message = RuntimeError, "backend plot failed"

        def fail_plot(self: Axes, *args: Any, **kwargs: Any) -> NoReturn:
            raise RuntimeError(message)

        monkeypatch.setattr(Axes, "plot", fail_plot)

    # When / Then: both rendering entry points let the caller see the backend error
    renderer = MatplotlibRenderer()
    with pytest.raises(error, match=message):
        if mode == "overlay":
            renderer.render_overlay(sample_data, config)
        else:
            renderer.render_individual(sample_data, config, 1)


def test_render_overlay_rejects_multiple_lookup_positions__tc_ep_010(
    sample_data: pd.DataFrame,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given: a column lookup dependency that returns a list of ambiguous positions
    monkeypatch.setattr(sample_data.columns, "get_loc", lambda key: [0, 1])
    config = PlotConfig(x_col="x", y_cols=[1])

    # When / Then: the renderer rejects the ambiguous result at the lookup boundary
    with pytest.raises(ValueError, match=re.escape("Column specification 'x' resolved to multiple columns: [0, 1]")):
        MatplotlibRenderer().render_overlay(sample_data, config)


@pytest.mark.parametrize(
    ("position", "directions", "x_values", "labels"),
    [
        pytest.param(0, ["d0", "d1"], [1, 2, 3], ["A"], id="first"),
        pytest.param(1, ["d0", "d1"], [7, 8, 9], ["B"], id="last"),
        pytest.param(2, ["d0", "d1"], [1, 2, 3], [], id="past-end"),
        pytest.param(0, None, [1, 2, 3], [], id="no-directions"),
    ],
)
def test_render_individual_series_position__tc_bv_001(
    position: int,
    directions: list[str | int | None] | None,
    x_values: list[int],
    labels: list[str],
) -> None:
    # Given: two positions with separate x and direction columns
    df = pd.DataFrame({"x0": [1, 2, 3], "x1": [7, 8, 9], "y": [4, 5, 6], "d0": "A", "d1": "B"})
    config = PlotConfig(x_col=["x0", "x1"], y_cols=[2, 2], direction_cols=directions)

    # When: selecting an axis pair or falling back beyond the configured positions
    ax = MatplotlibRenderer().render_individual(df, config, 2, series_position=position).axes[0]

    # Then: the line uses the paired x values and direction or defaults to an unlabelled series
    (line,) = ax.lines
    assert list(line.get_xdata()) == x_values
    assert ax.get_legend_handles_labels()[1] == labels


@pytest.mark.parametrize("directions", [[3], [3, None]], ids=["padded", "exact"])
def test_render_overlay_partial_or_complete_direction_columns__tc_bv_002(directions: list[int | None]) -> None:
    # Given: two series with a direction column on only the first
    df = pd.DataFrame({"x": [1, 2], "y1": [3, 4], "y2": [5, 6], "direction": ["A", "B"]})
    config = PlotConfig(x_col=0, y_cols=[1, 2], direction_cols=directions, direction=DirectionConfig(filters=["A"]))

    # When: rendering the split series and the unsegmented series together
    ax = MatplotlibRenderer().render_overlay(df, config).axes[0]

    # Then: the direction filter only affects the first series
    assert [list(line.get_ydata()) for line in ax.lines] == [[3], [5, 6]]


def test_render_overlay_excess_direction_columns__tc_bv_002() -> None:
    # Given: one y column and one more direction entry than it can use
    config = PlotConfig(x_col=0, y_cols=[1], direction_cols=[None, None])

    # When / Then: the renderer reports both lengths
    with pytest.raises(ValueError, match=re.escape("direction_cols length (2) cannot exceed number of y columns (1)")):
        MatplotlibRenderer().render_overlay(pd.DataFrame({"x": [1], "y": [2]}), config)


@pytest.mark.parametrize(
    ("index", "values"),
    [pytest.param(0, [1, 2, 3], id="first"), pytest.param(1, [4, 5, 6], id="last")],
)
def test_render_overlay_index_within_bounds__tc_bv_003(sample_data: pd.DataFrame, index: int, values: list[int]) -> None:
    # Given: the first or last index in the frame
    config = PlotConfig(x_col=0, y_cols=[index])

    # When: rendering the selected series
    ax = MatplotlibRenderer().render_overlay(sample_data, config).axes[0]

    # Then: the plotted y values come from that column
    assert list(ax.lines[0].get_ydata()) == values


@pytest.mark.parametrize("index", [-3, 2], ids=["before-first", "after-last"])
@pytest.mark.parametrize("mode", ["overlay", "individual"])
def test_render_index_outside_bounds__tc_bv_003(sample_data: pd.DataFrame, mode: str, index: int) -> None:
    # Given: an index one position outside the supported pandas index range
    config = PlotConfig(x_col=0, y_cols=[index])

    # When / Then: the plot fails with the positional index error
    renderer = MatplotlibRenderer()
    with pytest.raises(IndexError, match="single positional indexer is out-of-bounds"):
        if mode == "overlay":
            renderer.render_overlay(sample_data, config)
        else:
            renderer.render_individual(sample_data, config, index)


@pytest.mark.parametrize(
    ("edge_delta", "width_added"),
    [(-1, 0), (0, 0), (1, 1.2)],
    ids=["inside", "touching", "overflowing"],
)
def test_render_overlay_legend_figure_size__tc_bv_004(
    sample_data: pd.DataFrame,
    monkeypatch: pytest.MonkeyPatch,
    edge_delta: int,
    width_added: float,
) -> None:
    # Given: a legend whose reported extent reaches just inside, on, or outside the figure edge
    fig, ax = plt.subplots(figsize=(8, 6), dpi=100)
    monkeypatch.setattr(plt, "subplots", lambda **kwargs: (fig, ax))
    extent = Bbox.from_extents(4, 4, fig.bbox.x1 + 100 * edge_delta, 50)
    monkeypatch.setattr(Legend, "get_window_extent", lambda self, renderer=None: extent)
    config = PlotConfig(x_col=0, y_cols=[1], legend=LegendConfig(policy="outside_right"))

    # When: rendering the figure with its outside legend
    result = MatplotlibRenderer().render_overlay(sample_data, config)

    # Then: only overflow expands the figure, including the outside margin
    assert tuple(result.get_size_inches()) == pytest.approx((8 + width_added, 6))


@pytest.mark.parametrize(
    ("bounds", "position", "alignment"),
    [
        pytest.param((0.1, 0.6, 0.3, 0.8), (0.1, 0.55), ("left", "top"), id="upper-left"),
        pytest.param((0.6, 0.2, 0.8, 0.4), (0.8, 0.42), ("right", "bottom"), id="lower-right"),
        pytest.param((0.1, -0.1, 0.3, 0.9), (0.98, 0.92), ("right", "bottom"), id="tall-lower"),
        pytest.param((0.1, -0.1, 0.3, 0.95), (0.98, 0.98), ("right", "top"), id="reaches-top"),
    ],
)
def test_render_overlay_legend_info_placement__tc_bv_005(
    sample_data: pd.DataFrame,
    monkeypatch: pytest.MonkeyPatch,
    bounds: tuple[float, float, float, float],
    position: tuple[float, float],
    alignment: tuple[str, str],
) -> None:
    # Given: a legend with a fixed extent in axes coordinates and information to place
    fig, ax = plt.subplots()
    monkeypatch.setattr(plt, "subplots", lambda **kwargs: (fig, ax))
    monkeypatch.setattr(Legend, "get_window_extent", lambda self, renderer=None: Bbox.from_extents(*bounds).transformed(ax.transAxes))
    config = PlotConfig(x_col=0, y_cols=[1], legend=LegendConfig(policy="inside", info="Details"))

    # When: rendering with the legend occupying that extent
    MatplotlibRenderer().render_overlay(sample_data, config)

    # Then: the information is anchored on the side with available space
    (info,) = ax.texts
    assert info.get_position() == pytest.approx(position)
    assert (info.get_horizontalalignment(), info.get_verticalalignment()) == alignment
