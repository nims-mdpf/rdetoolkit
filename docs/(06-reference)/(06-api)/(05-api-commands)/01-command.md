---
title: rdetoolkit.cmd.command
slug: rdetoolkit/cmd/command
---

`rdetoolkit.cmd.command` は CLI の `init` と `version` の実装と、`init` が書き出すファイルの生成クラスを定義します。コマンドの使い方は [CLI リファレンス](<../../02-cli.mdx>) を参照してください。

`init` が書き出す `container/main.py` は v1 形式(`rdetoolkit.workflows.run()` を呼ぶもの)です。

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
