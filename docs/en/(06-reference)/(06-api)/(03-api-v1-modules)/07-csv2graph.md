---
title: rdetoolkit.graph (csv2graph)
slug: rdetoolkit/csv2graph
---

`csv2graph` and `plot_from_dataframe` create graph images from a CSV file or a DataFrame. Both can be imported from `rdetoolkit.graph`, as in `from rdetoolkit.graph import csv2graph`. The CLI command `rdetoolkit plot` calls `csv2graph` ([CLI reference](<../../02-cli.mdx>)).

Both functions keep their v1 signatures and run on top of the [graph engine](<../(01-api-core)/12-graph.mdx>). They do not support drawing with two y-axes (dual-axis). `mode` accepts only `"overlay"` and `"individual"`; `"dual_axis"` raises `PlotRequestError` before drawing. To compare series with different units, pass `GraphSpec(unit_policy="split")` to `render_graph`.

These two are not built-in nodes. Called inside a flow, they run as ordinary function calls and are not recorded in the call log.

---

<include>/_api/src.rdetoolkit.graph.api.csv2graph.md</include>

---

<include>/_api/src.rdetoolkit.graph.api.plot_from_dataframe.md</include>
