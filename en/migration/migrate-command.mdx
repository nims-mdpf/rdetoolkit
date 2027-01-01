---
title: Find what to migrate with migrate check
slug: migration/migrate-command
sidebar:
  label: migrate check
---

`rdetoolkit migrate check` scans the source of a v1 structuring process and lists the lines you need to change when you rewrite it as a v2 flow. It is read-only and changes no files. This page explains how to use check and read its findings, and how to rename the v1 `templates/` directory to `template/`.

You do the rewrite itself by hand. For how to write it, see [Implementation recipes](/rdetoolkit/en/migration/recipes) and the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping). To have an AI coding agent do it, follow [Replace v1 processing with v2 using an AI agent](/rdetoolkit/en/ai/migrate-v1).

The output on this page comes from running the commands with v2.0.1 (absolute paths are shortened).

## The v1 code used in the examples

Call the following v1-style file `legacy.py`. It holds a handler class, a callback that calls it, and the v1 entry point in one file.

{/* test: legacy-source */}
```python title="legacy.py"
import rdetoolkit.workflows as legacy_workflows


class TextHandler:
    def process(self, srcpaths, resource_paths):
        source = next(srcpaths.inputdata.glob("*.txt"))
        destination = resource_paths.struct / "structured.txt"
        destination.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")


def custom_dataset_function(srcpaths, resource_paths):
    TextHandler().process(srcpaths, resource_paths)


if __name__ == "__main__":
    legacy_workflows.run(custom_dataset_function=custom_dataset_function)
```

## Check legacy.py

{/* test: migrate-check */}
```bash
rdetoolkit migrate check legacy.py
```

```text
legacy.py:4: possible old handler class TextHandler
legacy.py:16: custom_dataset_function keyword
```

It reports five kinds of findings.

- `custom_dataset_function keyword`: a call that passes `custom_dataset_function=`.
- `possible old handler class <name>`: a class with a method of the form `(self, input, resource_paths)`. v1 has no common base class for handlers, so this is inferred from the shape.
- `direct RdeOutputResourcePath reference`: a place that refers to `RdeOutputResourcePath` by name.
- `renamed CLI command '<old>' -> use '<new>'`: an `rdetoolkit` command renamed in v2.0. It searches Python string literals and `*.sh`, `*.yml`, `*.yaml`, `*.toml`, `*.cfg`, `Makefile`, and `Dockerfile`. The replacements are in [CLI command renames](/rdetoolkit/en/migration/cli-renames).
- `legacy templates/ directory; rename it to template/ (migrate apply does this)`: a `templates/` directory in the v1 layout. See [Rename templates/ to template/](#rename-templates) below.

Without an argument, it checks the current directory; given a directory, it checks everything under it recursively. The exit code is 0 whether or not it finds something. It is 3 only when the given path does not exist.

## Reading the findings

A finding marks a place to change when you rewrite; it does not mean that the v1 processing fails on v2. When we tried the published v1 templates, templates with `direct RdeOutputResourcePath reference` or `possible old handler class` findings still ran on v2 as long as they kept the v1 entry point `workflows.run(custom_dataset_function=...)`. These findings show what to change when you rewrite into a flow. To decide whether to keep the v1 entry point, see [Migrating from v1 to v2](/rdetoolkit/en/migration).

The following pages show how to rewrite the reported lines.

- `custom_dataset_function keyword` and `possible old handler class`: "Entry point and callback" in the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping), and [Implementation recipes](/rdetoolkit/en/migration/recipes).
- `direct RdeOutputResourcePath reference`: "Output destinations" in the [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping).
- `renamed CLI command`: [CLI command renames](/rdetoolkit/en/migration/cli-renames).

Some things are not reported. `migrate check` does not report uses of the deprecated `catch_exception_with_message` decorator. For how to replace it, see [Specifying error codes](/rdetoolkit/en/migration/api-mapping#error-codes).

## Rename templates/ to template/ [#rename-templates]

Starting with GA (2.0.1), `rdetoolkit init` creates `template/tasksupport/` instead of `templates/tasksupport/` (#615). The directories it creates (`container/`, `input/`, and `template/`) are all singular. A project created with v1 still has `templates/tasksupport/`, so rename it with the following steps. The hint `Run 'rdetoolkit migrate apply' to rename templates/ to template/.` that `rdetoolkit init` and `rdetoolkit validate` print refers to these steps.

1. Run `rdetoolkit migrate check <project>` on the project root. If `templates/` remains, it reports `<project>/templates: legacy templates/ directory; ...`.
2. Run `rdetoolkit migrate apply <project> --no-dry-run -o <destination>`. It copies the project to the destination and renames `templates/` to `template/` in the copy. It prints `Renamed templates/ to template/ in <destination>`, and the input directory is unchanged.

Note the following about the rename.

- Only a `templates/tasksupport/` directly under the directory you pass is reported and renamed. A layout that groups directories by instrument or format, such as `templates/<variant>/tasksupport/`, is not reported, and `migrate apply` copies `templates/` as is without renaming it. Reorganize such a layout by hand.
- The whole project is copied to the destination. Python files in the copy may be rewritten, so to take over only the rename, use the `template/` in the destination. You can also rename `templates/` to `template/` by hand.
- If both `templates/` and `template/` exist, `migrate apply` stops with exit code 3 and does not merge them. Move the files you want to keep into `template/`, delete `templates/`, and run it again.
- If the destination already exists, or is inside the input directory, it also writes nothing and stops with exit code 3.
- Until you migrate, `rdetoolkit validate all` reads `templates/tasksupport/` when `template/tasksupport/` does not exist, and emits a `deprecated_layout` warning. The warning does not change the exit code, but with `--strict` it becomes a failure.
- If you run `rdetoolkit init` in a directory that has `templates/tasksupport/`, it does not create `template/` and shows a warning that points you to `migrate apply`.
- Paths written inside files do not change. Rewrite by hand any paths you wrote yourself, such as `[tool.rdetoolkit.init]` in `pyproject.toml` or CI scripts that copy schemas to `templates/tasksupport/`.
- Old command names in scripts or CI definitions are not rewritten either. Fix the lines that `migrate check` reports, using the table in [CLI command renames](/rdetoolkit/en/migration/cli-renames).

## Next steps

- [Implementation recipes](/rdetoolkit/en/migration/recipes): Runnable examples of common processing written as v2 flows.
- [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping): The mapping table to use when rewriting the reported lines.
- [Cases where results differ from v1](/rdetoolkit/en/migration/differences): After the rewrite, check the cases where the output or error codes differ from v1.
- [CLI command renames](/rdetoolkit/en/migration/cli-renames): The replacements for the old command names that `migrate check` reports.
- [Replace v1 processing with v2 using an AI agent](/rdetoolkit/en/ai/migrate-v1): Steps for rewriting with an agent, starting from the check list.
