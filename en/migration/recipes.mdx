---
title: Implementation recipes
slug: migration/recipes
sidebar:
  label: Recipe list
---

These are processing patterns that v1 templates use often, written with today's v2 API. Each recipe is a complete, runnable flow that combines several built-in nodes to finish one task. The code on these pages is executed by the test suite.

The arguments and behavior of each single API are in [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes) and the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping). The recipes do not repeat them. They show how the pieces fit together and what tends to go wrong when you move the pattern from v1.

## Recipes and rewrites of the public templates

The implementation recipes have two kinds of pages.

- Recipes (listed below): common processing written with today's v2 API. Use them as the model for new code.
- [Rewriting the public templates](/rdetoolkit/en/migration/cases): records that walk through the migration of one public v1 template to v2 from start to finish. Each rewrite is based on a fixed commit of the source repository, and to keep the comparison with the v1 output meaningful, its code is kept as it was recorded. That includes self-written nodes that built-in APIs added later (`prepare=`, `copy_file`, `render_png`, `run_program` and others) now replace.

Read the template rewrites when you need to know which v1 behavior shaped the artifacts, or how closely the rewrite matched the v1 output. Each recipe ends with links to the template rewrites it is based on.

## List of recipes

| Recipe | What it does | Main APIs | Based on |
|---|---|---|---|
| [Handle several instrument formats in one template](/rdetoolkit/en/migration/recipes/format-dispatch) | Use the reader that the setting selects, and share the output steps | `read_lines`, `save_csv`, `build_meta`, `plot_lines` | RDE_SEM, RDE_VSM, RDE_XPS |
| [Register files without analysis](/rdetoolkit/en/migration/recipes/register-files) | Register the main image and the other images, and keep empty metadata and an invoice copy | `copy_file`, `to_png`, `render_png`, `build_meta` | RDE_SIMPLE_REGISTRATION |
| [Rework the input before mode detection](/rdetoolkit/en/migration/recipes/prepare-inputs) | Split an Excel workbook into one file per row, so that each row becomes a tile | `prepare=`, `read_excel`, `build_meta`, `remove_raw_copy` | RDE_ELN |
| [Write CSV, metadata and graphs from measurement data](/rdetoolkit/en/migration/recipes/measurement-outputs) | Read a measurement file and write structured CSV, metadata.json, graphs and the invoice's measurement date | `read_lines`, `save_csv`, `build_meta`, `plot_lines`, `set_custom_fields` | RDE_XRD, RDE_SAXS |
| [Call an external converter](/rdetoolkit/en/migration/recipes/external-converter) | Run the vendor's converter, register its output and render the main image from a PDF | `run_program`, `to_wine_path`, `copy_file`, `render_png` | RDE_XPS |
| [Stop explicitly on input you cannot convert](/rdetoolkit/en/migration/recipes/stop-on-unsupported) | Stop on unsupported formats with an error that says what to do | `ProcessingError`, `read_lines`, `save_text` | RDE_XPS |

## How each recipe is organized

Each page has the same sections:

1. What you want to do
2. The v1 shape (a short excerpt)
3. The v2 flow (complete and runnable)
4. Notes
5. Related pages

The flows live in `main.py` and run with `python main.py`. `rdetoolkit run main:pipeline` works the same way. For the differences between the entry points, see [Migrating from v1 to v2](/rdetoolkit/en/migration).
