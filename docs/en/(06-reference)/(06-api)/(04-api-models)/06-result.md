---
title: rdetoolkit.models.result
slug: rdetoolkit/models/result
---

`rdetoolkit.models.result` defines the model for each element (`WorkflowExecutionStatus`) of the JSON returned by the v1 entry point `run(custom_dataset_function=...)`. The flow entry point returns a `RunReport` instead ([rdetoolkit.report](<../(01-api-core)/09-report.mdx>)).

`WorkflowResultManager` is deprecated. Nothing inside rdetoolkit calls it, and it remains only for compatibility.

---

<include>/_api/src.rdetoolkit.models.result.WorkflowExecutionStatus.md</include>

---

<include>/_api/src.rdetoolkit.models.result.WorkflowExecutionResults.md</include>

---

<include>/_api/src.rdetoolkit.models.result.WorkflowResultManager.md</include>
