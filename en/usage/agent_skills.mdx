---
title: Install the Agent Skills
slug: usage/agent_skills
sidebar:
  label: Install the Agent Skills
---

This page shows how to add the Agent Skills pack to your project. The pack teaches AI coding agents such as Claude Code and Codex how to write RDEToolKit code. It is for people who build structuring processes together with an agent, and for people who want an agent to migrate their v1 processing.

## What Agent Skills are

A Skill is a set of instructions that an agent loads when a task needs it. One Skill is one directory. It holds `SKILL.md` and the files `SKILL.md` refers to: `references/` (detailed procedures and worked examples), `scripts/` (helper scripts) and `examples/` (sample code). The top of `SKILL.md` contains only `name` and `description`. The agent reads `description` and picks the Skill that fits the current task by itself.

The rdetoolkit Skills pack contains the following five Skills.

| Skill | When it is used | What it teaches the agent |
|---|---|---|
| `rdetoolkit-flow-authoring` | Writing a new structuring process | Before guessing an API, look for existing nodes, flows and processing skeletons with `nodes list` / `flows list` / `skeletons list`. Write the processing as a `@flow` that runs as plain Python and as reusable `@node` functions. Import reserved types from `rdetoolkit.types`, and receive injected values only through flow arguments. Check with `doctor` before the first run |
| `rdetoolkit-metadata` | Handling metadata and the invoice | Read `metadata-def.json` and the invoice schema, and write output with `build_meta` / `save_meta`. Do not guess units. Do not fill empty repeated cells with values that were not measured |
| `rdetoolkit-testing` | Writing tests | Build independent test data with `make_input_paths` / `make_invoice` / `run_flow` from `rdetoolkit.testing`, and run it through the real Runner. Check the content of output files, units, `job.failed` and failure cases. Include `nodes lint --json` in the regression tests |
| `rdetoolkit-debugging` | Investigating and fixing a failed run | Copy the input before you reproduce the failure. Read the run report and `job.failed`, and find the failed node with `report diagnose` / `report show`. Match files by `run_id`; do not rely on the newest file name. Do not send data or stack traces outside |
| `rdetoolkit-v1-migration` | Migrating v1 processing to v2 | Record the v1 results first, then go through `migrate check` → preview → write, compare the artifacts, and adopt the result only when they match. Do not use it as a model for new processing |

The four Skills for writing new processing do not recommend the v1 style (`custom_dataset_function=`, the v1 path types and so on). Only the migration Skill touches the v1 API.

## Why the Skills are not in the Python package

The Skills pack is not part of the wheel or the sdist that `pip install rdetoolkit` installs. The Skills are documents for agents, not runtime code. The CLI also has no command that installs or shows the Skills.

Instead, the Skills pack is built with the same version number as rdetoolkit and attached to the GitHub Release of that version.

- `rdetoolkit-skills-<version>.zip`: The Skills, the installer `install_skills.py`, and `manifest.json`, which records the SHA-256 of each file
- `rdetoolkit-skills-<version>.zip.sha256`: The checksum of the ZIP

The installer requires the pack version to match the installed rdetoolkit version exactly. If they differ, including suffixes such as `a` / `b` / `rc`, it refuses to install. This keeps the agent from reading instructions that use APIs your installed rdetoolkit does not have.

## Add the pack to your project

Work in the root of your structuring process project, with the Python environment that has rdetoolkit activated. The installer reads the rdetoolkit version installed in the Python that runs it.

### 1. Check the rdetoolkit version

```bash
rdetoolkit version
```

Use the pack with the same version as the one shown (for example, `2.0.1`). The following examples store this value in `VERSION`.

```bash
VERSION=$(rdetoolkit version)
```

### 2. Download the pack

On the GitHub [Releases](https://github.com/nims-mdpf/rdetoolkit/releases) page, get both `rdetoolkit-skills-<version>.zip` and `.zip.sha256` from the release tagged `v<version>`. With the GitHub CLI:

```bash
gh release download "v$VERSION" --repo nims-mdpf/rdetoolkit --pattern "rdetoolkit-skills-$VERSION.zip*"
```

### 3. Verify the checksum

Make sure the ZIP is not corrupted. Run the command in the directory that holds the two files. If it prints `OK`, the file is intact.

```bash
shasum -a 256 -c "rdetoolkit-skills-$VERSION.zip.sha256"    # macOS
sha256sum -c "rdetoolkit-skills-$VERSION.zip.sha256"        # Linux
```

```text
rdetoolkit-skills-2.0.1.zip: OK
```

On Windows, compute the SHA-256 of the ZIP with PowerShell's `Get-FileHash` and compare it with the value in the `.sha256` file. The checksum detects only file corruption; it does not prove that the publisher is genuine. Get both the ZIP and the `.sha256` file from a GitHub Release you trust.

### 4. Extract the installer and install into the project

Extracting the ZIP gives you the bundled installer `install_skills.py`. You can extract it with Python's standard `zipfile` module.

```bash
python -m zipfile -e "rdetoolkit-skills-$VERSION.zip" skills-pack
```

Pass `--agent` for the agent you use and install into the project. `--project` is the project root.

```bash
# Install for Claude Code (placed in .claude/skills/)
python skills-pack/install_skills.py install --pack "rdetoolkit-skills-$VERSION.zip" --project . --agent claude

# Install for Codex (placed in .agents/skills/)
python skills-pack/install_skills.py install --pack "rdetoolkit-skills-$VERSION.zip" --project . --agent codex
```

On success, the installer prints nothing and exits with code 0. If you use both agents, run both commands. The installer only copies files: it does not connect to the network and does not start an agent. If you keep the ZIP, you can reinstall offline.

### 5. Check that the agent sees the Skills

After installing, restart the agent in the project root. Before you use the Skills, check that the five names appear: in Claude Code as project slash commands such as `/rdetoolkit-flow-authoring`, and in Codex in the Skills list.

## What goes where

With `--agent claude`, the project gets the following files. With `--agent codex`, `.agents/skills/` takes the place of `.claude/skills/`.

```text
your-project/
└── .claude/
    └── skills/
        ├── .rdetoolkit-skills.json        # install record (version and SHA-256 of each file)
        ├── rdetoolkit-debugging/
        ├── rdetoolkit-flow-authoring/
        ├── rdetoolkit-metadata/
        ├── rdetoolkit-testing/
        └── rdetoolkit-v1-migration/
```

`.rdetoolkit-skills.json` is the install record. It stores the installed pack version and the SHA-256 of each file, and uninstall checks against it. At the start of its procedure, each Skill has the agent check that the version in this record matches the output of `rdetoolkit version`.

| Agent | `--agent` | Destination | What has been verified |
|---|---|---|---|
| Claude Code | `claude` | `.claude/skills/<name>/` | The five Skills are recognized as project Skills |
| Codex | `codex` | `.agents/skills/<name>/` | The five Skills are recognized as repository Skills |

The verification covers only the agent finding the Skills. It does not cover which Skill the model actually picks and uses. Other agents, such as GitHub Copilot, Cursor and Gemini CLI, are not verified, and the installer does not support them. To use one of them, copy the Skill directories to match that agent's conventions. The installer refuses to write if the destination or one of its parent directories is a symbolic link.

## When the versions do not match

If the pack version differs from the installed rdetoolkit version, the installer exits with code 1 and the following error, and copies nothing.

```text
ERROR: Skills pack version must exactly match the installed runtime version
```

Check the rdetoolkit version and get the pack with the same version again. The installer reads the version from the package metadata. If you have confirmed the version another way, you can also state it with `--version <version>`.

## Update and uninstall

The installer does not overwrite existing files. If the destination already has a Skill with the same name or an install record, it stops with exit code 1 before copying anything.

```text
ERROR: destination exists: .../.claude/skills/rdetoolkit-flow-authoring; uninstall the previous pack or preserve your Skill first
```

After you upgrade rdetoolkit, uninstall the old pack and then install the pack that matches the new version. Get, verify and extract the new pack the same way as in steps 2 to 4.

```bash
# 1) Remove the old pack
python skills-pack/install_skills.py uninstall --project . --agent claude

# 2) After upgrading rdetoolkit, install the pack for the new version
VERSION=$(rdetoolkit version)
python -m zipfile -e "rdetoolkit-skills-$VERSION.zip" skills-pack-new
python skills-pack-new/install_skills.py install --pack "rdetoolkit-skills-$VERSION.zip" --project . --agent claude
```

Uninstall compares the installed files with the SHA-256 values in the install record. If a Skill file was edited, added or deleted, it stops with exit code 1 and deletes nothing. This keeps you from losing local changes.

```text
ERROR: modified installed Skill: rdetoolkit-metadata/SKILL.md; preserve changes before uninstalling
```

In that case, move your changes somewhere else, return the Skill to its installed state, and run uninstall again. For the same reason, write project-specific rules in your project's `CLAUDE.md` or `AGENTS.md` instead of editing the Skill files directly. Uninstall removes only the five Skills and the install record, and leaves other Skills in place.

## Handling research data

Installing the Skills does not send research data or diagnostics to a cloud model. However, when the agent reads command output, that output goes to the model the agent uses. The Skills give the agent the following instructions.

- Keep invoice values, raw data, file names, stack traces, environment variable values, run reports and reproduction archives local. Share them outside only after the user explicitly allows it and has reviewed the content.
- Only the JSON on standard output of `report diagnose --json`, `doctor --format json` and `nodes lint --json` contains no error messages or values. Before any of it goes outside, the user reviews the IDs and digests in that JSON, and the standard error output.

The text output of `report show` and `report explain`, and `job.failed`, contain exception messages and input values as they are. If you do not want to pass data to an external model, set up the agent and phrase your requests so that it does not read them.

## The retired Agent Guide

The agent guide that shipped inside the package up to 2.0.0rc1 has been removed. That means the CLI `agent-guide` command, the `rdetoolkit.get_agent_guide()` function, and the `.agents/` directory inside the package. The package has no replacement API. Use the Skills pack on this page and discovery commands such as `rdetoolkit nodes list --json` instead.

## Let AI read this documentation site

This documentation site publishes the following files for AI tools. rdetoolkit does not provide an MCP server.

- `https://nims-mdpf.github.io/rdetoolkit/llms.txt`: The list of pages
- `https://nims-mdpf.github.io/rdetoolkit/llms-full.txt`: The text of every page
- Each page's URL with `.md` appended: That page's Markdown

## Next steps

- [Build a structuring process from scratch with an AI agent](/rdetoolkit/en/ai/build-from-scratch): How to build processing with an agent after you install the Skills
- [Replace v1 processing with v2 using an AI agent](/rdetoolkit/en/ai/migrate-v1): How to use the migration Skill
- [Build your first structuring process](/rdetoolkit/en/tutorials/first-flow): Building it by hand without an agent
