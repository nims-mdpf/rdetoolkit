---
title: rdetoolkit.graph (csv2graph)
slug: rdetoolkit/csv2graph
---

`csv2graph` と `plot_from_dataframe` は CSV や DataFrame からグラフ画像を作ります。どちらも `from rdetoolkit.graph import csv2graph` のように `rdetoolkit.graph` から import できます。CLI の `rdetoolkit csv2graph` は `csv2graph` を呼びます([CLI リファレンス](<../02-cli.mdx>))。

この 2 つは組込ノードではありません。flow の中で呼ぶと普通の関数呼び出しとして実行され、コールログには記録されません。

---

<include>/_api/src.rdetoolkit.graph.api.csv2graph.md</include>

---

<include>/_api/src.rdetoolkit.graph.api.plot_from_dataframe.md</include>
