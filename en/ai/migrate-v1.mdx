---
title: Replace v1 processing with v2 using an AI agent
slug: ai/migrate-v1
sidebar:
  label: Replace v1 processing with v2
---

This page shows how to migrate a structuring process written for v1 to v2 with an AI coding agent and the `rdetoolkit-v1-migration` Skill. It goes step by step through which command tells you what, what it does not tell you, and where you make the decisions.

For the big picture of the migration and how v1 maps to v2, see [Migrating from v1 to v2](/rdetoolkit/en/migration). For the details of `migrate check`, see [Find what to migrate with migrate check](/rdetoolkit/en/migration/migrate-command). This page covers how to proceed when you hand that work to an agent.

:::note[Prerequisites]
Your project must have the Agent Skills pack installed. For how to install it, see [Install the Agent Skills](/rdetoolkit/en/usage/agent_skills). All migration work stays on your machine, and you need no external LLM service or API key.
:::

## When the migration counts as done

The migration Skill has the agent work with the following principle.

> A successful source rewrite is not a migration; only matching artifacts and outcomes on representative inputs are.

The migration is not done until you run the v1 processing and the v2 processing on the same input and confirm that the output files and the outcome match. If you cannot show that they match, the right decision is to keep running v1.

## Decide the target first

Before you start, you decide how far to migrate.

| Target | What it means | When it fits |
|---|---|---|
| Keep running v1-compatible code on v2 | Keep `workflows.run(custom_dataset_function=...)` and the v1 path types, and upgrade only rdetoolkit to v2 | You want to move to v2 first, and you do not want to touch the processing itself |
| Replace it with the v2 style | Turn the callback into a `@flow`, then split it into `@node` functions and built-in nodes while you confirm that the comparison passes | You will keep developing the processing, and you want the v2 diagnostics and testing features |

Running v1-compatible code is officially supported in v2 too, and it is a valid place to stop partway through the migration. Whichever target you choose, removing the compatibility API is not a condition for finishing the migration.

## Migration steps

### 1. Record the v1 results

First, record the results of the v1 processing before you change anything. These become the baseline that you later compare the v2 results against.

- Record the source revision, the installed rdetoolkit version, the configuration file, the data registration mode and the checksums of the input files.
- Run the unchanged v1 processing on a copy of real data. Save the whole `data/` directory and the exit code (for example, as `v1/data`).
- For each mode you support, also prepare a case with deliberately broken input. In modes that process several tiles, also prepare a case that fails on the second or a later tile.

### 2. Find the places that need rewriting

`migrate check` lists the lines you need to change for v2 in the form `path:line: description`. It does not change any files. The output below is for the `legacy.py` example on [Find what to migrate with migrate check](/rdetoolkit/en/migration/migrate-command).

```bash
rdetoolkit migrate check legacy.py
```

```text
legacy.py:4: possible old handler class TextHandler
legacy.py:16: custom_dataset_function keyword
```

### 3. Rewrite from the check list

The agent starts from the lines that `migrate check` reported and rewrites the v1 callback and handlers as a v2 `@flow`. Have it create the rewritten code in a directory separate from the original source (for example, `migrated/`) and leave the original files unchanged. How to write it is in [Implementation recipes](/rdetoolkit/en/migration/recipes) and the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping).

The list is a starting point for the rewrite, not every place you need to change. For example, the deprecated `catch_exception_with_message` decorator is not reported. Have the agent also review the code that the reported lines call.

### 4. Review the rewritten processing

The Skill tells the agent to stop and ask you for confirmation in the following cases. Review the rewritten code together with the agent's explanation.

- The callback is imported from another module, is chosen dynamically (`globals`, `getattr`, dispatch through a dict), is an instance method, or is passed as a lambda, a wrapper or an alias.
- The handler receives the whole v1 path bundle.
- A v1 attribute has no v2 destination. `srcpaths.config` and `resource_paths.smarttable_row_data` cannot be handled by renaming; they need a redesign.
- The call to the entry point has other processing written into it.

Do not let the agent rewrite the error codes and messages of user-defined `StructuredError`, the data formats, or the substance of non-trivial processing, unless a comparison shows that the result is equivalent.

The error policy also differs. The v1 entry point stops at the first tile that fails (unless you set `multidata_tile.ignore_errors`). The default at the flow entry point depends on where the configuration was read from. Read from a v1-format `data/tasksupport/rdeconfig.yaml`, it is `fail_fast`, as in v1. Read from a v2-format `rdeconfig.yaml` at the project root, or with no configuration file, it is `continue`, and the remaining tiles are processed after a failed one. To keep the v1 behavior, write `execution.on_iteration_error: fail_fast` ([Behavior differences between v1 and v2](/rdetoolkit/en/migration/differences)). You decide whether to adopt the new behavior in which only some tiles fail (partial).

### 5. Run the v2 processing on the same input and compare

Run the rewritten processing on a fresh copy of the same input as in step 1. Run it from the CLI, as in `rdetoolkit run legacy:pipeline`, or from a test with `rdetoolkit.testing.run_flow(pipeline, data_root=...)`. `run_flow(fixture_dir=...)` runs with a synthesized invoice and deletes the output after the run, so you cannot use it as evidence for the comparison.

Compare the outcome on the following points.

- `RunReport.status` and the exit code (0 success, 1 failure, 2 partial)
- The outcome of each tile, and the error code, name and message
- Do not compare `call_id`, times or the run ID, which change on every run

Next, compare the two saved `data/` directories with `compare_artifacts.py`. It is under `.agents/skills/` if you installed the Skill with `--agent codex`, and under `.claude/skills/` if you installed it with `--agent claude`.

```bash
python .claude/skills/rdetoolkit-v1-migration/scripts/compare_artifacts.py v1/data v2/data
```

```json
{
  "parity": true,
  "differences": []
}
```

The exit codes mean the following.

| Exit code | Meaning | Output |
|---|---|---|
| 0 | All artifacts matched | `"parity": true` |
| 1 | There were differences | `"parity": false` and the list of differing paths |
| 2 | The directories cannot serve as evidence for the comparison | `"parity": false` and the reason: `invoice/invoice.json` is missing, there is a symbolic link, the JSON is broken, and so on |

When there are differences, the differing paths are shown like this.

```json
{
  "parity": false,
  "differences": [
    "structured/structured.txt"
  ]
}
```

The comparison works as follows. `invoice/invoice.json` and `meta/metadata.json` (including the ones under `divided/NNNN/`) are compared as JSON values. Differences in line breaks and whitespace are ignored, but `1`, `1.0` and `true` count as different values, and units and the order of repeated rows are compared too. All other files, including structured files, images, copies of raw data and `job.failed`, are compared byte for byte, and empty directories count too. Only the contents of `logs/` and `divided/NNNN/logs/`, which the Runner writes, are left out of the comparison.

Do not add excluded paths or rebuild the v1 baseline to make the comparison pass. The Skill gives the agent the same instruction.

### 6. Decide whether to adopt v2 or go back to v1

Adopt the v2 processing only when one of the following holds.

- The artifacts and outcomes matched on every representative input and under every error policy you use.
- For each place that did not match, you have separately confirmed the expected output.

Otherwise, keep operating with the unchanged v1 source (or the v1-compatible form). Going back to v1 means deciding to keep using the baseline; it does not mean deleting files. Keep the failed candidate so that you can investigate the cause.

As a record of the decision, keep the following on your machine: the versions, checksums, input and output paths, the findings and how they were handled, the commands you ran and their results, the run reports, and the reason you accepted each difference.

## What the helper scripts show and do not show

The migration Skill includes three helper scripts. Each reports its result as JSON or as pytest output, and none connects to an external service.

| Script | What it shows | What it does not show |
|---|---|---|
| `compare_artifacts.py BASELINE CANDIDATE` | Whether the artifacts in two `data/` directories match, and the list of differing paths | Whether the exit codes and the run report outcomes match (the `job.failed` file is compared). Whether the input is representative. Whether results match for inputs you did not compare |
| `exercise_migration.py --work-dir DIR` | That the whole sequence, check → preview → write → v1 and v2 runs → comparison, works on the bundled sample callback | That your program migrates correctly |
| `check_mode_parity.py` | A check used in rdetoolkit development. It runs only inside a checkout of the rdetoolkit source; run from your own project, it checks nothing and fails | That your program, input and output formats migrate correctly |

### Run the whole sequence as practice

`exercise_migration.py` runs the whole migration procedure once, using the sample v1 callback bundled with the Skill. For two cases, a valid input and an input that fails, it runs three versions: the v1 entry point, the converted flow, and a flow rewritten with built-in nodes. It then compares their artifacts and outcomes. Pass a directory that does not exist yet to `--work-dir`. Run it with the Python that has rdetoolkit installed.

```bash
python .claude/skills/rdetoolkit-v1-migration/scripts/exercise_migration.py --work-dir migration-exercise
```

Partway through, the v1 traceback of the failing case is printed to standard error; that failure is intended. Judge the result by the JSON printed at the end. If anything does not match, the script stops with an `AssertionError` and exits with a non-zero code.

```json
{
  "success": {
    "status": "success",
    "exit_code": 0,
    "error_code": null,
    "iterations": 1
  },
  "failure": {
    "status": "failed",
    "exit_code": 1,
    "error_code": 999,
    "iterations": 1
  },
  "source_unchanged": true,
  "parity": true,
  "output_path": ".../migration-exercise/migrated"
}
```

`"parity": true` means that the artifacts and outcomes of the three runs matched. `"source_unchanged": true` means that the original source did not change during the conversion. In the failing case too, the error code `999` set in v1 is kept as it is.

## Example requests to the agent

The following requests are written as examples for this page. They are not quoted from the Skills.

```text title="Start the migration"
Following rdetoolkit-v1-migration, migrate the v1 process in main.py to v2.
First run the v1 process on a copy of the input and save the result to v1/data.
Next, show me the results of migrate check and explain how you will rewrite each reported line.
After I approve the plan, create the rewrite in migrated/ and leave main.py and modules/ unchanged.
```

```text title="Compare and decide"
Run the pipeline in migrated/ on a new copy of the same input as v1/data, and save the result to v2/data.
Compare v1/data and v2/data with compare_artifacts.py, and explain the reason for each difference, path by path.
Do not report that the migration is finished until parity is true.
Do not change the codes or messages of StructuredError. Set the error policy to fail_fast.
```

```text title="Practice the workflow"
Run exercise_migration.py with --work-dir migration-exercise, and explain
what each stage of the migration checks and what the parity verdict means.
```

## Where you decide

Do not leave the following decisions to the agent; you make them.

- The target (keep running v1-compatible code, or replace it with the v2 style)
- Whether to accept the rewrite plan the agent proposes
- Which inputs to choose as representative, and whether there are enough broken-input cases
- Whether to set the error policy to `fail_fast` or accept `continue`
- Whether each difference that `compare_artifacts.py` shows is an intended change or a bug
- Whether to adopt v2 or keep operating with v1

[Cases where results differ from v1](/rdetoolkit/en/migration/differences) lists the places where v1 and v2 results change on purpose. When you see a difference, check that page first.

## Next steps

- [Migrating from v1 to v2](/rdetoolkit/en/migration): The big picture of the migration
- [Find what to migrate with migrate check](/rdetoolkit/en/migration/migrate-command): Details of `migrate check`
- [Implementation recipes](/rdetoolkit/en/migration/recipes): Common processing written as v2 flows
- [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping): What each v1 API corresponds to in v2
- [Registration modes](/rdetoolkit/en/concepts/registration-modes): How to choose between a v2 flow and a v1 callback
