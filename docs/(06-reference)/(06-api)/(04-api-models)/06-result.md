---
title: rdetoolkit.models.result
slug: rdetoolkit/models/result
---

`rdetoolkit.models.result` は、v1 の入口 `run(custom_dataset_function=...)` が返す JSON の各要素(`WorkflowExecutionStatus`)を表すモデルを定義します。flow の入口は代わりに `RunReport` を返します([rdetoolkit.report](<../(06-api-core)/09-report.mdx>))。

`WorkflowResultManager` は非推奨です。rdetoolkit 内部からは呼ばれておらず、互換のためだけに残っています。

---

<include>/_api/src.rdetoolkit.models.result.WorkflowExecutionStatus.md</include>

---

<include>/_api/src.rdetoolkit.models.result.WorkflowExecutionResults.md</include>

---

<include>/_api/src.rdetoolkit.models.result.WorkflowResultManager.md</include>
