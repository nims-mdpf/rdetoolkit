---
title: Migrating from v1 to v2
slug: migration
search:
  keywords: ["v1", "upgrade", "custom_dataset_function", "1.7.1"]
---

This page is the starting point if you want to run a structuring process written for v1 on v2. It explains what still works, what was removed, and how to proceed with the migration. The content matches v2.0.1.

v2 removes the v1 execution path (the iteration loop and the per-mode processing), and every entry point goes through a single Runner. Even so, the v1 entry point `workflows.run(custom_dataset_function=...)` remains. The v1 promises (the contract) about the entry point, the artifacts, and how a run exits also stay the same. The output of the v1 entry point is checked by tests that compare it with the output of v1.7.1.

## Keep the v1 entry point or rewrite as a flow

The first decision is whether to keep using the v1 entry point or to rewrite your code as a function with the flow decorator (`@flow`).

- Keep the v1 entry point: if you do not import anything listed under "Removed" below directly, your code runs on v2 without changing `main.py` or the callback. The returned JSON, `SystemExit(1)` on failure, stopping at the first failure, the format of `job.failed`, and the output directory layout are the same as in v1. However, a few cases produce different results from v1. For example, a plain exception raised by the callback is recorded in `job.failed` as 3001, not 999. Check [Cases where results differ from v1](/rdetoolkit/en/migration/differences).
- Rewrite as a flow: you gain the run report (RunReport), per-node call records, inspection with `rdetoolkit report show` / `rdetoolkit report trace`, and testing with `rdetoolkit.testing`. The mapping from v1 APIs is in the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping).

You can also move to v2 with the v1 entry point first, confirm that it works, and then move to a flow step by step.

:::tip[Get help from an AI agent]
If you use a coding agent such as Claude Code, follow the steps in [Replace v1 processing with v2 using an AI agent](/rdetoolkit/en/ai/migrate-v1). That page also shows how to install the Agent Skills that you give to the agent.
:::

## Kept

- Entry point: the signature of `rdetoolkit.workflows.run(custom_dataset_function=...)`. The callback still receives `(srcpaths, resource_paths)`.
- The v1 contract: the returned JSON (the list of each tile's status), `SystemExit(1)` on failure, the default immediate stop (fail-fast), the format of `data/job.failed`, the output directory layout (`raw/`, `structured/`, `divided/NNNN/`, and so on), and `data/logs/rdesys_<timestamp>.log`.
- Tier 1 APIs (public APIs with guaranteed compatibility): `rdetoolkit.models.rde2types`, `rdetoolkit.rde2util`, `rdetoolkit.invoicefile`, `rdetoolkit.errors`, `rdetoolkit.exceptions`, `workflows.check_files` / `check_files_result`, and `workflows.generate_folder_paths_iterator`.
- v1 CLI commands: `rdetoolkit init` and `rdetoolkit validate` keep their names. v1 commands that were renamed still work in v2.0.x as deprecated aliases. For the new names, see [CLI command renames](/rdetoolkit/en/migration/cli-renames).

## Removed

### Removed in 2.0.0rc1

- The `rdetoolkit.modeproc` module.
- The `rdetoolkit.processing` package (`Pipeline`, `ProcessingContext`, `Processor`, and all its subclasses).
- The per-mode functions of `rdetoolkit.workflows`: `invoice_mode_process`, `excel_invoice_mode_process`, `multifile_mode_process`, `rdeformat_mode_process`, and `smarttable_invoice_mode_process`.
- The public exports of `impl` and `interfaces` from the `rdetoolkit` package. Both modules remain as internal implementation of the Runner, but they are not public APIs.

Code that imports these directly should either go back to calling through `run(custom_dataset_function=...)` or move to a flow function.

### Removed in GA (2.0.1)

- The AI agent guide bundled in the package, added in v1.6.0: `rdetoolkit.get_agent_guide()`, the CLI `agent-guide` command, the internal module `rdetoolkit._agent` and its bundled Markdown, and the `.agents/` guide inside the package (#644). There is no replacement API. Remove the calls from your code and scripts. Guidance for agents working with v2 is provided by the [Agent Skills](/rdetoolkit/en/usage/agent_skills), distributed separately with matching versions.
- The draft error system from the v2 pre-releases: the string `rdetoolkit.errors.ErrorCode` enum (`E001` to `E025`), `RdeGraphError`, `RdeCompileError`, `RdeIOError`, `UnconnectedInputError`, and the constants `E_CYCLE` / `E_UNCONNECTED_INPUT` / `E_DUPLICATE_ID` / `E_AMBIGUOUS_DEPENDENCY` (#646). All of them existed only in the 2.0.0a1 / 2.0.0rc1 pre-releases, not in v1. Use the `RdeError` subclasses that carry an integer code from `ERROR_CATALOG` (`RdeConfigError`, `RdeRegistryError`, `RdeExecutionError`, `RdeValidationError`, and `RdeInternalError`).
- CLI names that existed only in 2.0.0rc1 (`run --flow`, `templates`, `nodes describe`, and others). The replacements are in [CLI command renames](/rdetoolkit/en/migration/cli-renames).

## Deprecated

The following two have no callers and remain only for compatibility. Do not use them in new code.

- `rdetoolkit.errors.handle_and_exit_on_structured_error`
- `rdetoolkit.models.result.WorkflowResultManager`

The `smarttable_rowfile=` argument of `RdeOutputResourcePath` is also, as in v1.7, a deprecated alias for `smarttable_rawfile`.

The `catch_exception_with_message` decorator is also deprecated. Applying it emits a `DeprecationWarning`, but its behavior does not change, and v2 does not remove it. For how to replace it, see [Specifying error codes](/rdetoolkit/en/migration/api-mapping#error-codes).

## Behavior changes

### Changes introduced in v1.7 (unchanged in v2)

If you upgrade from v1.6 or earlier, the following changes also affect you.

- The row CSVs of SmartTable mode (`fsmarttable_*.csv`) are not included in `rawfiles` (#503). If you need the row CSV, use `smarttable_rawfile` (the old name `smarttable_rowfile` was renamed to fix a typo).
- When `smarttable.save_table_file: true`, the original SmartTable file is registered first as `divided/0001`, and the data rows shift to `divided/0002` and later (#503).
- Using the `meta/<key>` columns of SmartTable requires `tasksupport/metadata-def.json`. Without it, the columns are not ignored; the run fails with a `StructuredError` (#496).

### Changes introduced in 2.0.0rc1

- A per-run event log, `data/logs/events_<run_id>.jsonl`, is written by default. The file is capped at 64 MiB per run. When it exceeds the cap, the warning W1002 (`EventsLogTruncated`) is recorded once, and only the later per-node events are omitted (run-level and tile-level events and warnings are kept). `data/logs/**` is outside the scope of the v1 artifact contract.
- `data/logs/iterations/` is emptied when tile iteration starts. `job.failed`, `run_report_*`, and `events_*` persist across runs as before.

### Change in GA (2.0.1): `templates/` renamed to `template/`

`rdetoolkit init` now creates the directories `container/`, `input/`, and `template/`, all singular (#615). Configuration and schemas go in `template/tasksupport/` instead of `templates/tasksupport/`. You can rename the directory in a project created with v1 by using `rdetoolkit migrate apply`. For the steps, see [Rename templates/ to template/](/rdetoolkit/en/migration/migrate-command#rename-templates).

Cases where the results themselves differ from v1 are collected in [Cases where results differ from v1](/rdetoolkit/en/migration/differences).

## How to migrate

When you rewrite as a flow, do not throw away your existing handler classes all at once. Proceed in small rewrites.

1. Inspect: `rdetoolkit migrate check` lists the locations of `custom_dataset_function` calls, v1 handler classes, and renamed CLI commands. It is a read-only command. For how to use it, see [Find what to migrate with migrate check](/rdetoolkit/en/migration/migrate-command).
2. Rewrite by hand: rewrite the listed places as a flow, using [Implementation recipes](/rdetoolkit/en/migration/recipes) and the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping). For the migration period only, you can bridge methods of existing handler classes by turning them into ordinary nodes with `as_node`. The final form is one of two. For routine processing that has a matching processing skeleton (a template that shares the shape of the processing), fill in its slots. For processing without a skeleton, write one flow function and use the built-in nodes from `rdetoolkit.nodes` for saving.
3. Test and compare with v1: write tests for the rewritten flow, run v1 and v2 on the same inputs, and confirm that the contents of the output directories and the outcomes match. How to write the tests is in [Test your flow and nodes](/rdetoolkit/en/tutorials/testing).

`as_node` builds a node from an instance and a method name.

{/* test: as-node-bridge */}
```python
from rdetoolkit import as_node


class LegacyReader:
    def read(self, name: str) -> str:
        return name.upper()


read_legacy = as_node(LegacyReader(), method="read", id="docs.migration.legacy_reader")
result = read_legacy("sample.txt")
assert result == "SAMPLE.TXT"
```

At this stage, you can keep the class, but pass values between nodes as explicit arguments and do not add hidden state such as `self.df`. `as_node` is a migration aid, not an entry point for newly written processing.

:::note[About processing skeletons]
To use a processing skeleton, check its slots with `rdetoolkit skeletons show <name>` and generate the scaffold with `rdetoolkit new processing <name>`. However, rdetoolkit itself ships with no skeletons. In an environment without a package that provides skeletons, `rdetoolkit skeletons list` prints nothing. In that case, write a flow function. The ideas behind skeletons are in [ProcessingTemplate and progressive disclosure](/rdetoolkit/en/concepts/templates).
:::

Records of actually rewriting the published v1 templates are in [Rewriting the public templates](/rdetoolkit/en/migration/cases). Common processing patterns written with today's API are in [Implementation recipes](/rdetoolkit/en/migration/recipes).

## Roll back to v1 if problems occur

If you run into problems with v2, pin the latest v1 release, `1.7.1` (for example, `rdetoolkit==1.7.1` in `requirements.txt`). The development version that contains the old path is not on PyPI; you can install it only from source at the git tag `v2.0.0a1`. It is meant for isolating problems. The `__version__` of this tag shows `2.0.0`.

## Version numbers

The first general availability (GA) release of v2 is `2.0.1`. The version number `2.0.0` is skipped and was not published as a release.

## Next steps

- [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping): Look up how to write each v1 API in v2.
- [Find what to migrate with migrate check](/rdetoolkit/en/migration/migrate-command): How to find the places to rewrite, and how to rename `templates/`.
- [Cases where results differ from v1](/rdetoolkit/en/migration/differences): The list of cases where error codes, outputs, or the choice of registration mode differ from v1.
- [CLI command renames](/rdetoolkit/en/migration/cli-renames): The mapping table to use when you rewrite scripts and CI.
- [Build a structuring process from scratch with v2](/rdetoolkit/en/tutorials/first-flow): Walk through writing a structuring process as a flow from the beginning.
