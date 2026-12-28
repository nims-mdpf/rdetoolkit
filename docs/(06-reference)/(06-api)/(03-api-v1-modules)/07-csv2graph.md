---
title: rdetoolkit.graph (csv2graph)
slug: rdetoolkit/csv2graph
---

`csv2graph` と `plot_from_dataframe` は CSV や DataFrame からグラフ画像を作ります。どちらも `from rdetoolkit.graph import csv2graph` のように `rdetoolkit.graph` から import できます。CLI の `rdetoolkit plot` は `csv2graph` を呼びます([CLI リファレンス](<../../02-cli.mdx>))。

どちらの関数も v1 のシグネチャのまま、[グラフエンジン](<../(01-api-core)/12-graph.mdx>) の上で動きます。2 本の y 軸を使う描画(dual-axis)には対応していません。`mode` に指定できるのは `"overlay"` と `"individual"` だけで、`"dual_axis"` は描画の前に `PlotRequestError` になります。単位の違う系列を比べるときは、`render_graph` で `GraphSpec(unit_policy="split")` を指定してください。

この 2 つは組込ノードではありません。flow の中で呼ぶと普通の関数呼び出しとして実行され、コールログには記録されません。

---

<include>/_api/src.rdetoolkit.graph.api.csv2graph.md</include>

---

<include>/_api/src.rdetoolkit.graph.api.plot_from_dataframe.md</include>
