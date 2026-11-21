---
title: rdetoolkit.graph (csv2graph)
slug: rdetoolkit/csv2graph
---

`csv2graph` and `plot_from_dataframe` create graph images from a CSV file or a DataFrame. Both can be imported from `rdetoolkit.graph`, as in `from rdetoolkit.graph import csv2graph`. The CLI command `rdetoolkit csv2graph` calls `csv2graph` ([CLI reference](<../02-cli.mdx>)).

These two are not built-in nodes. Called inside a flow, they run as ordinary function calls and are not recorded in the call log.

---

<include>/_api/src.rdetoolkit.graph.api.csv2graph.md</include>

---

<include>/_api/src.rdetoolkit.graph.api.plot_from_dataframe.md</include>
