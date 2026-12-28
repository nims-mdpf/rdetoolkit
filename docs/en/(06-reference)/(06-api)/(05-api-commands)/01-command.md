---
title: rdetoolkit.cmd.command
slug: rdetoolkit/cmd/command
---

`rdetoolkit.cmd.command` holds the implementation of the CLI commands `init` and `version`, and defines the classes that generate the files `init` writes. For how to use the commands, see [CLI reference](<../../02-cli.mdx>).

The `container/main.py` that `init` writes is in the v1 style (it calls `rdetoolkit.workflows.run()`).

---

<include>/_api/src.rdetoolkit.cmd.command.Command.md</include>

---

<include>/_api/src.rdetoolkit.cmd.command.InitCommand.md</include>

---

<include>/_api/src.rdetoolkit.cmd.command.VersionCommand.md</include>

---

<include>/_api/src.rdetoolkit.cmd.command.DockerfileGenerator.md</include>

---

<include>/_api/src.rdetoolkit.cmd.command.RequirementsTxtGenerator.md</include>

---

<include>/_api/src.rdetoolkit.cmd.command.InvoiceSchemaJsonGenerator.md</include>

---

<include>/_api/src.rdetoolkit.cmd.command.MetadataDefJsonGenerator.md</include>

---

<include>/_api/src.rdetoolkit.cmd.command.InvoiceJsonGenerator.md</include>

---

<include>/_api/src.rdetoolkit.cmd.command.MainScriptGenerator.md</include>
