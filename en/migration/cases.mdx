---
title: Rewriting the public templates
slug: migration/cases
sidebar:
  label: Case list
---

This is a record of rewriting eight public v1 templates of structuring processes with v2 `@flow` / `@node`. Within the [implementation recipes](/rdetoolkit/en/migration/recipes), these pages walk through the migration of one whole template from start to finish. Each page goes from an inventory of the v1 processing, through the v2 design and the replacement map, to a comparison against the v1 output. When you migrate your own template, start with the case whose structure is closest to yours.

:::caution[Check the source repository first]
Each page rewrites the template at a fixed commit of its source repository, and stays at that point in time. The commits are listed in [Source commits of the rewrites](#source-commits). Once a source repository supports v2, use that repository instead of these pages. When you migrate a template, always check the latest state of the source repository first.
:::

## Cases

"Verified scope" is the range of inputs for which the v2 output was compared against the v1 output and found to match. Formats and modes outside that range are listed in the "Verification" section of each page.

| Template | Verified scope | Main lessons |
|---|---|---|
| [RDE_SIMPLE_REGISTRATION](/rdetoolkit/en/migration/cases/simple_registration) | All modes: invoice / MultiDataTile / ExcelInvoice. Matches on the samples bundled with the template | Implicit rules of a template with no analysis (the representative image, the invoice snapshot, image conversion) |
| [RDE_ELN](/rdetoolkit/en/migration/cases/eln) | Matches on the bundled ELN workbook | Putting input preprocessing before `run()` (#573); behavior that consumes the input |
| [RDE_XRD](/rdetoolkit/en/migration/cases/xrd) | Matches on the bundled test data (except the random ids in the plotly HTML) | Passing state along, the implicit mapping in `Meta`, casting invoice values |
| [RDE_SAXS](/rdetoolkit/en/migration/cases/saxs) | Matches on the test data of the public RDE_XRD repository (except the HTML ids and the log timestamps) | Separating heavy computation, reproducing the plotly HTML, `rc_context` |
| [RDE_SEM](/rdetoolkit/en/migration/cases/sem) | ZEISS / Thermo Fisher TIFF only. The two JEOL formats and SmartTable were not compared | Dispatching by format, how the Runner's raw copy is handled |
| [RDE_VSM](/rdetoolkit/en/migration/cases/vsm) | MPMS format only. LakeShore / TAMAKAWA were not compared | Replacing a factory with branches, porting the conditions under which the invoice is "not written" |
| [RDE_XPS](/rdetoolkit/en/migration/cases/xps) | VAMAS format only. The ULVAC-PHI format was neither ported nor compared | Rewriting a line-by-line parser, explicitly stopping paths that cannot be verified |
| [RDE_ELECTRON_MICROSCOPE_STANDARD](/rdetoolkit/en/migration/cases/electron_microscope_standard) | SmartTable (TED) matched at the time of the record. After #525, tile 1's `basic.dataName` differs from v1 (v1's carry-over). For the Em family, everything matches except one item derived from `st_ctime` | Aligning dependency library versions, `out.path_for` versus writes by the library itself, `config.custom` at the v1 entry point (#586, fixed after the record) |

All the v1 templates are in public repositories under [nims-mdpf](https://github.com/nims-mdpf). RDE_SEM and RDE_VSM do not publish measurement data, so the input came from another, non-public template. RDE_SAXS used the test data of the public RDE_XRD repository.

## Source commits of the rewrites [#source-commits]

The rewrites are based on the templates at the following commits. Each is the latest commit on the `main` branch of its repository at the time of the record (2026-11-10). If a source repository changes later, the pages still describe the commit in this table.

| Template | Commit | Commit date |
|---|---|---|
| [nims-mdpf/RDE_SIMPLE_REGISTRATION](https://github.com/nims-mdpf/RDE_SIMPLE_REGISTRATION) | [`f161d4a`](https://github.com/nims-mdpf/RDE_SIMPLE_REGISTRATION/tree/f161d4a24551c3450a2a7a6d7258c4fb7bb5d03d) | 2026-08-25 |
| [nims-mdpf/RDE_ELN](https://github.com/nims-mdpf/RDE_ELN) | [`78e1c38`](https://github.com/nims-mdpf/RDE_ELN/tree/78e1c3891e4f60d88998ee3a9ee2c2aa6d58079f) | 2026-08-25 |
| [nims-mdpf/RDE_XRD](https://github.com/nims-mdpf/RDE_XRD) | [`e691a42`](https://github.com/nims-mdpf/RDE_XRD/tree/e691a42dbc8f65387772561ecdddc852f1e1dff6) | 2026-08-25 |
| [nims-mdpf/RDE_SAXS](https://github.com/nims-mdpf/RDE_SAXS) | [`1552352`](https://github.com/nims-mdpf/RDE_SAXS/tree/155235216a76076bdbfde1a2c3538d314d64edbf) | 2026-07-23 |
| [nims-mdpf/RDE_SEM](https://github.com/nims-mdpf/RDE_SEM) | [`b954a45`](https://github.com/nims-mdpf/RDE_SEM/tree/b954a458e21607ce29b6fcdb4b950e912f5248a1) | 2026-08-25 |
| [nims-mdpf/RDE_VSM](https://github.com/nims-mdpf/RDE_VSM) | [`78637d0`](https://github.com/nims-mdpf/RDE_VSM/tree/78637d05f3fc4bfc75429529a698b45bfde32a52) | 2026-08-25 |
| [nims-mdpf/RDE_XPS](https://github.com/nims-mdpf/RDE_XPS) | [`70e0849`](https://github.com/nims-mdpf/RDE_XPS/tree/70e0849c1c6810a700f51901e880978e4f79343f) | 2026-08-25 |
| [nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD](https://github.com/nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD) | [`5800edd`](https://github.com/nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD/tree/5800eddd20bf8aebdcce5afe9e13918da35f2164) | 2026-08-25 |

## How each page is organized

Every page has the same eight sections.

1. About this template. The target data, the supported modes, the v1 structure, and what this case teaches.
2. Inventory of the v1 processing. A table of what the v1 code outputs and under which conditions.
3. Design in v2. The shape of the flow, and the split between built-in nodes and custom nodes.
4. Replacement map. How the v1 code maps to the v2 code, with before / after excerpts.
5. Rewrite steps. The order in which the work actually went.
6. Pitfalls. Where differences from v1 tend to appear, and how they were handled.
7. Verification. The comparison criteria, the inputs used, the result for each case, the accepted differences, and what could not be verified.
8. Applying this to other templates.

The code is excerpted from the rewrites. Calls that start with `nodes.` refer to the module of custom nodes written for the rewrite, which is not the same as the built-in nodes in `rdetoolkit.nodes`. The "Imports used in the excerpts" part of each page shows where each name was imported from.

## The recorded versions and later fixes

The comparisons used rdetoolkit 1.7.1 for v1 and a 2.0.0rc1-series pre-release for v2. After the records were made, the following four issues, which the cases had listed as "limitations of this version", were fixed. The body of each page has been rewritten to match the fixed behavior, but comparisons whose results the fixes could change were not rerun. Each such place carries a note.

- [#589](https://github.com/nims-mdpf/rdetoolkit/issues/589). At the time of the record, `@flow(error_code=..., error_message=...)` also overwrote the code and message of a `StructuredError` raised in the body. Now a `StructuredError` keeps its own code and message, and `error_code` / `error_message` apply only to other exceptions. This is the same handling as v1's `catch_exception_with_message`.
- [#590](https://github.com/nims-mdpf/rdetoolkit/issues/590). Some built-in nodes lacked options, so a few places could not be made byte-identical to v1. They now work as follows.
  - `save_meta` writes with a 4-space indent by default (the same as v1's `Meta.writefile`), and `indent=` changes it.
  - `save_figure` and `plot_lines` accept `bbox_inches` / `pad_inches`. With `bbox_inches=None`, they write the whole figure, like v1's `fig.savefig(path)`.
  - `@flow(error_message=)` can embed `{error}` (the exception text) and `{error_type}` (the exception class name).
  - The `originalName` mapping in `build_meta` and its precedence are now documented. `match=` selects the mapping rule ([#598](https://github.com/nims-mdpf/rdetoolkit/issues/598)).
- [#586](https://github.com/nims-mdpf/rdetoolkit/issues/586). In the recorded version, `srcpaths.config.custom` was lost at the v1 entry point. Now, as in v1.7.1, the `custom:` section of the config file is passed as `srcpaths.config.custom`. The flow's `config.custom` is unchanged.
- [#603](https://github.com/nims-mdpf/rdetoolkit/issues/603). At the time of the record, there was no public API to cast invoice custom values with the schema. Now there is a built-in node `set_custom_fields` and a function `resolve_custom_key` ([Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes)). No way to write to the run-wide invoice (`invoice_org`) was added. That usage is documented as unsupported in [Cases where results differ from v1](/rdetoolkit/en/migration/differences). The cases still show their own cast functions as recorded.

Also after the records were made, built-in APIs were added for much of the processing that the cases covered with their own nodes. The cases still show their code as recorded, and comparisons with these APIs swapped in were not rerun. Each such place carries a note.

| Processing the cases covered themselves | Added API | Issue |
|---|---|---|
| Rework the input before the mode is detected | `prepare=` on the flow decorator | [#573](https://github.com/nims-mdpf/rdetoolkit/issues/573) |
| Byte-for-byte copy to any output destination, the output destination of `to_png`, `indent` for `save_json`, quoting and line terminator for `save_csv` | `copy_file`, `to_png(..., kind=...)`, `save_json(..., indent=...)`, `save_csv(..., quoting=..., lineterminator=...)` | [#599](https://github.com/nims-mdpf/rdetoolkit/issues/599) |
| Remove or replace the Runner's raw copy | `remove_raw_copy`, `replace_raw_copy` | [#623](https://github.com/nims-mdpf/rdetoolkit/issues/623) |
| The warning issued every time a custom tasksupport section was read | Put the section into `config.custom` without a warning | [#624](https://github.com/nims-mdpf/rdetoolkit/issues/624) |
| Write plotly HTML | `save_html_figure` (also fixes the div id) | [#625](https://github.com/nims-mdpf/rdetoolkit/issues/625) |
| Axis ranges in `plot_lines`, overlaying several data frames | `plot_lines(..., xlim=..., ylim=...)`, a list of data frames | [#626](https://github.com/nims-mdpf/rdetoolkit/issues/626) |
| Make a PNG from a PDF / SVG | `render_png` | [#627](https://github.com/nims-mdpf/rdetoolkit/issues/627) |
| Read `default_value.csv` as a dictionary | `read_key_values` | [#629](https://github.com/nims-mdpf/rdetoolkit/issues/629) |
| Call an external conversion program (including through wine) | `run_program`, `to_wine_path` | [#630](https://github.com/nims-mdpf/rdetoolkit/issues/630) |

For how to use them, see the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping). [Implementation recipes](/rdetoolkit/en/migration/recipes) combine these APIs into the way you would write the same processing today. Use the recipes, not the case-study code, as the model for new code.

## Notes on reading the cases

- "Matches" means a match under the criteria in the "Verification" section of each page. Images are compared by name, not by pixel. metadata.json was compared as JSON in some cases and byte for byte in others.
- v1's implicit behavior (including behavior that looks like a bug) determines the shape of the output, so it is reproduced in v2 without being fixed. Each page collects these as "reproducing the original template's behavior".
- The ErrorCode on failure is handled differently depending on whether v1 had an error decorator. A bare exception raised in a body without a decorator becomes 3001, not v1's 999. The migration guide treats this as an intentional difference ([Cases where results differ from v1](/rdetoolkit/en/migration/differences)).

For the overall migration flow, see [Migrating from v1 to v2](/rdetoolkit/en/migration). For name mappings, see the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping).
