---
title: Release notes
slug: releases
---

This is the list of releases in the rdetoolkit v2 series. The full changes for each version are in the repository's [CHANGELOG_v2.md](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/CHANGELOG_v2.md) (in English). For the change history of the v1 series (up to 1.7.1), see the [v1 release notes](/rdetoolkit/en/v1/releases).

## Versions

| Version | Release date | Published to | Summary |
|---|---|---|---|
| 2.0.1 | 2026-12-30 | PyPI | The `<noun> <verb>` CLI structure, diagnostic commands, `ProcessingError`, `@flow(prepare=)`, test kit extensions, the graph engine, the Agent Skills pack, and more. Fixes that bring the output closer to v1 |
| 2.0.0rc1 | 2026-10-19 | PyPI (pre-release) | The first release candidate. Every entry point goes through a single Runner. Removes the v1 execution path |
| 2.0.0a1 | 2026-07-14 | Git tag `v2.0.0a1` only | Alpha version. The first version of `@node` / `@flow`, the Runner, and RunReport |

The general availability (GA) release is `2.0.1`. The version number `2.0.0` cannot be used on PyPI, so it is skipped.

## 2.0.1

The first general availability release of v2. This manual is written for this version. [What's new in v2](/rdetoolkit/en/whats-new) gives the overall picture by area. The main changes since 2.0.0rc1 are as follows.

- The CLI now follows the `rdetoolkit <noun> <verb>` structure. `run --flow` became `run <module>:<function>`, `graph` became `report trace`, and `templates` became `skeletons`. The old names inherited from v1 remain with a warning. The mapping is in [CLI command renames](/rdetoolkit/en/migration/cli-renames).
- Added `doctor`, `run --validate-only --explain`, `report diagnose`, and `report explain` for diagnosis, and the failure diagnostics file `diagnostics_<run_id>.json`.
- Added `ProcessingError` (3007), `@flow(prepare=...)`, rejection of concurrent runs on the same data root (3008), and detection of duplicate flow ids (2007). At the flow entry point, a mismatch between an explicitly set registration mode and the input is now an error (1005, 1007, 1008).
- Added `rde_runner`, `rde_case`, snapshots, checks, and `rdetoolkit test` to the test kit, and `repro inspect` and `repro to-pytest` for reproduction.
- Added the graph engine, the v2 specification of interpolation (magic variables), and separate distribution of the Agent Skills pack. Removed the `agent-guide` command and `get_agent_guide()`.
- `rdetoolkit init` now generates `template/tasksupport/` instead of `templates/tasksupport/`. `validate all` still reads an existing `templates/tasksupport/` but warns about it. `rdetoolkit migrate apply` migrates it (#615).
- The event log gains `node.invocation_started` / `node.invocation_finished`, which record when a node starts and ends. If the process stops in the middle of a long node, the log shows which node it stopped in.
- `repro export` warns that an archive may contain confidential data before it writes one, and no longer overwrites an existing file. The new `--manifest-only` option writes an archive without file names or values (#671).
- New built-in nodes: `build_meta` (builds metadata according to metadata-def.json), `read_json`, `read_lines`, `read_key_values`, `list_excel_sheets`, `detect_encoding`, `describe_features`, `save_text`, `save_invoice`, `save_figure`, `save_html_figure`, `render_png`, `read_excel_fills`, `run_program` (runs an external converter program), and `remove_raw_copy` / `replace_raw_copy`.
- Extended built-in nodes: sheet, row, and column selection in `read_excel`; number format, header, and index options in `save_csv`; destination selection in `save_json` / `save_text`; `x` / `y` / column pairs, legend, axes, size, and DPI options in `plot_lines`; and 4-space indentation in `save_meta` (the same as v1's `Meta.writefile`). `unzip_inputs` returns the list of extracted files and also extracts tar archives.
- `multidata_tile.order` (`name` / `filesystem`) selects how MultiDataTile numbers its tiles (#597).
- `workflows.run(flow=..., exit_on_failure=True)` can now end the process with exit code 1 on failure and 2 on partial failure. The same value is available as `RunReport.exit_code`.
- `@flow(error_code=..., error_message=...)` can now wrap exceptions from the flow body in the code and message you specify. You can embed `{error}` and `{error_type}` in the message. A `StructuredError` raised in the flow body keeps its own code and message.
- `rdetoolkit.runner.load_run_config` can now load the configuration with the same rules as the Runner, override part of it, and pass it to `run(flow=..., config=...)`.
- `rdetoolkit.testing.run_flow(flow, data_root=...)` can now run a real RDE directory as is. `make_input_paths(files=...)` puts the given files into `rawfiles` and rejects names that point outside `inputdata/` with error code 1003.
- The `InputPaths` injected into a flow gains `invoice_org`, which points to the original invoice of the whole run.
- An Excel invoice that has only a header and no data rows is reported as 999 at the v1 entry point and as 4004 (`EmptyExcelInvoice`) at the flow entry point.
- `rde2util.Meta.assign_vals` now excludes the value `None` instead of converting it (#570). This applies to the v1 entry point too.
- `migrate apply` now keeps the comments and formatting of converted files. It rewrites v1 output attributes to the correct side, `out.` or `paths.`, and adds `TODO(rdetoolkit-migrate)` lines where an attribute has no v2 counterpart and where a whole object is passed to another function.

- The CLI works with typer 0.26 and later, which bundle click and no longer depend on the `click` package (#740).

### Deprecated

- `rdetoolkit.errors.catch_exception_with_message` emits a `DeprecationWarning` when it is applied. Raise `ProcessingError` instead. It keeps its v1 behavior throughout v2 (#634).

### Security

- The graph output check (`PathValidator`) now decides containment on path components instead of a string prefix. It also rejects a symbolic link inside the output directory that points to a sibling directory whose name starts the same way (for example `out2` next to `out`) (#720).

:::warning[Compatibility with 2.0.0rc1 run reports]
The calculation of `RunReport.config_digest` changed and no longer depends on the order of the configuration keys. As a result, the digest in run reports written by 2.0.0rc1 does not match the new calculation, and `rdetoolkit repro export` rejects 2.0.0rc1 run reports (exit code 3). Even if the configuration is the same, rerun the job with this version to recreate the run report.
:::

## 2.0.0rc1 (2026-10-19)

The first release candidate of the unified execution platform.

- Every entry point now goes through a single Runner. `run(custom_dataset_function=...)` keeps v1's return value, exit code, fail-fast, output directory layout, `data/job.failed`, and `rdesys_<ts>.log`. This behavior is protected by tests that compare against results recorded and frozen from the v1 execution path.
- Removed the v1 execution path. `rdetoolkit.modeproc`, `rdetoolkit.processing`, and the per-mode functions of `rdetoolkit.workflows` are gone, and `impl` and `interfaces` are now internal implementation.
- Absorbed the changes from the v1.7 series: excluding SmartTable row CSVs from `rawfiles` (#503), requiring metadata-def.json for `meta/` columns (#496), cp932 file names inside ZIPs (#515), and the additional features of csv2graph.
- Stopped building manylinux i686 wheels (#552). On 32-bit x86 Linux, you can use the musllinux i686 wheel and the sdist. The targets of the other wheels are unchanged.
- Every run writes `data/logs/events_<run_id>.jsonl` (capped at 64 MiB; exceeding the cap gives warning W1002). The run report is written atomically, and `data/logs/iterations/` is emptied at the start of a run.
- Added the v1-to-v2 migration guide. It covers cases where results differ from v1, deprecated helpers, rollback to 1.7.1, and the release plan.

To roll back, pin `rdetoolkit==1.7.1`. For details, see [Migrating from v1 to v2](/rdetoolkit/en/migration).

## 2.0.0a1 (2026-07-14)

An alpha version not published on PyPI, available only at the git tag `v2.0.0a1`. The `__version__` of this tag shows `2.0.0`. It contains both the v1 execution path and the v2 Runner. Because it predates the removal of the v1 execution path in 2.0.0rc1, you can use it to isolate problems.

This version introduced the basic mechanisms of v2.

- Eagerly executed `@node` / `@flow`, run-time call recording, and output of the Call Sequence after execution.
- The RDE Runner lifecycle, the five data registration modes, validation, the policy for tile failures, Events, `RunReport`, `job.failed`, the `report` / `graph` / `repro` commands, and test fixtures.
- Built-in nodes for input, structured output, metadata, images, and graphs.
- `ProcessingTemplate` and `@slot`, template discovery, the `templates` command, and skeleton generation with `init --processing-template`.
- Adding nodes, file formats, and templates through plugins, plus `formats list` and `nodes list --plugin`.
- `migrate check` / `migrate apply`, which default to a dry run, and `rdetoolkit.testing.run_flow`.
- Automatic generation of the error catalog documentation.
