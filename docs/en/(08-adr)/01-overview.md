---
title: Architecture decision records (ADR)
slug: adr
sidebar:
  label: List of ADRs
---

A record of the major decisions that shaped the design of rdetoolkit v2, and the reasons for them (Architecture Decision Records, ADRs). Each ADR has three sections: "Context", "Decision", and "Consequences". An ADR records a decision as of the time it was made, so where the code changed afterwards, a note is added at the end of that ADR.

## List of ADRs

| ADR | Title | Status |
| --- | --- | --- |
| [ADR-020](/adr/020) | Retire the trace approach and move to eager execution | Accepted |
| [ADR-021](/adr/021) | Condition-based sunset of the v1 code path | Absorbed into ADR-023 |
| [ADR-022](/adr/022) | Limit the run record to a call log and do not track value lineage | Accepted |
| [ADR-023](/adr/023) | Unification into a single Runner and contract-level v1 compatibility | Accepted |

ADR-001 to ADR-019 belong to a design examined early in v2 development, in which flow functions were traced to build a DAG before execution. That design was replaced by ADR-020 and is not part of the released v2, so those records are not listed here.

## v2 design principles

A summary of the v2 principles that follow from the ADRs above.

- Flows run as ordinary Python. There is no tracing, no compilation, and no pre-execution DAG (ADR-020).
- A node is just a function. The `@node` decorator only registers it and records its calls. Only when the setting `execution.type_check` is `warn` or `strict` does it also check the input and output types while recording.
- The Runner owns the RDE procedures (mode detection, validation, `job.failed`, the directory layout) (ADR-023).
- The run record is a record of calls. It does not infer data flow (ADR-022).
- Dependency injection happens once, at the flow boundary, based only on type annotations.
- Error codes are gathered in a single catalog, and every error comes with a remedy ([Error catalog](/reference/error-catalog)).
- rdetoolkit is not a workflow engine. It does not provide scheduling, parallel execution of nodes, resuming from the middle, or caching.

For background, see [Eager execution and "the graph is observed"](/concepts/eager-execution) and [The Runner lifecycle and where data registration modes fit](/concepts/runner).
