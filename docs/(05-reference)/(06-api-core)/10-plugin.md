---
title: rdetoolkit.plugin
slug: rdetoolkit/plugin
---

`rdetoolkit.plugin` は、インストール済みパッケージが `rdetoolkit.plugins` エントリポイントで公開しているノード、テンプレート、ファイル形式ハンドラを検出します。`rdetoolkit nodes list --plugin` と `rdetoolkit formats list` はこの検出結果を表示します。

---

<include>/_api/src.rdetoolkit.plugin.discover_plugins.md</include>

---

<include>/_api/src.rdetoolkit.plugin.DiscoveredPlugin.md</include>

---

<include>/_api/src.rdetoolkit.plugin.FormatHandler.md</include>
