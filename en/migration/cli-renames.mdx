---
title: CLI command renames
slug: migration/cli-renames
---

This page lists the `rdetoolkit` commands that were renamed in v2.0 and their replacements. It is for you if your scripts, CI definitions, Dockerfiles, or READMEs use commands from v1 or 2.0.0rc1.

In v2.0, the CLI is reorganized into the form `rdetoolkit <noun> <verb>` (#616). Renamed commands are handled in one of two ways, depending on where they come from.

- Commands that were in a v1 release work as deprecated aliases in v2.0.x. When you run one, it prints a warning and then does the same work as the new command. The aliases are removed in v2.1.
- Commands that existed only in the v2 release candidates (such as 2.0.0rc1) were removed without aliases. If you run an old name, you get an error saying that the command or option does not exist.

In both cases, switch to the new names soon. `rdetoolkit migrate check` finds the places you need to rewrite ([Find old command names](#find-old-names)).

## Old and new names

| Old | New | Origin and handling of the old name |
|---|---|---|
| `gen-config [OUTPUT_DIR] [--template X] [--overwrite]` | `new config [-o DIR] [--preset X] [--force]` | v1. Works as a deprecated alias; removed in v2.1 |
| `gen-invoice` | `new invoice` | v1. Deprecated alias |
| `make-excelinvoice` | `new excelinvoice` | v1. Deprecated alias |
| `csv2graph` | `plot` | v1. Deprecated alias |
| `artifact --output-archive` | `package -o` (`--output`) | v1. Deprecated alias |
| `run TARGET` (the `module::attr` form) | `run --legacy TARGET` | v1. The `::` form without `--legacy` also runs, and because its output does not change, it prints no warning. `--legacy` becomes required in v2.1 |
| `init --processing-template X` | `new processing X` | v2 release candidates only. Removed without an alias |
| `run --flow X` | `run X` | v2 release candidates only. Removed |
| `graph REPORT` | `report trace REPORT` | v2 release candidates only. Removed |
| `templates list` / `templates describe` | `skeletons list` / `skeletons show` | v2 release candidates only. Removed |
| `nodes describe` | `nodes show` | v2 release candidates only. Removed |
| `flows describe` | `flows show` | v2 release candidates only. Removed |
| `migrate apply --out DIR` | `migrate apply -o DIR` (`--output`) | v2 release candidates only. Removed |

`gen-config` also changes its option names. Specify the output directory with `-o` instead of a positional argument, the kind of scaffold with `--preset` instead of `--template`, and permission to overwrite with `--force` instead of `--overwrite`.

The `agent-guide` command, added in v1.6.0, was removed without a new name. There is no replacement command. Guidance for AI agents is provided by the separately distributed [Agent Skills](/rdetoolkit/en/usage/agent_skills).

`rdetoolkit init` and `rdetoolkit validate` keep both their names and their options.

## Output when you run a deprecated alias

When you run a v1 name, two lines go to standard error before the work starts. The first line is the warning `Warning: '<old-command>' is deprecated and will be removed in rdetoolkit v2.1.`. The second line, `Remediation: use '<new-command>' instead ...`, shows the replacement. The work done and the exit code are the same as for the new command.

If this warning appears in a CI log, it is your cue to rewrite that job's definition.

## Find old command names [#find-old-names]

In addition to v1 callbacks and handler classes, `rdetoolkit migrate check` reports calls to renamed commands. It looks in the following places.

- String literals in Python files (including argument lists such as `subprocess.run(["rdetoolkit", ...])`)
- `*.sh`, `*.yml`, `*.yaml`, `*.toml`, `*.cfg`, `Makefile`, and `Dockerfile`

When you pass the project root, it checks everything under it.

{/* no-test: the output depends on the reader's own project files */}
```bash
rdetoolkit migrate check .
```

Each finding is shown on one line in the form `<file>:<line>: renamed CLI command '<old>' -> use '<new>'`. If a v1 `templates/` directory remains, it also reports `<directory>/templates: legacy templates/ directory; rename it to template/ (migrate apply does this)`. The exit code is 0 whether or not anything is found.

`migrate check` only reports; it does not rewrite files. Fix the reported lines by hand, using the table above. For how to use `migrate check`, see [Find what to migrate with migrate check](/rdetoolkit/en/migration/migrate-command).

## Next steps

- [Using the CLI](/rdetoolkit/en/usage/cli): How to use the new commands, following the order of your work.
- [CLI reference](/rdetoolkit/en/reference/cli): The options and exit codes of each command.
- [Migrating from v1 to v2](/rdetoolkit/en/migration): What else changed besides the commands, and how to proceed with the migration.
