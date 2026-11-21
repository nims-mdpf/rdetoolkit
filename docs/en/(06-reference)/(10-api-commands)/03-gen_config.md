---
title: rdetoolkit.cmd.gen_config
slug: rdetoolkit/cmd/gen_config
---

`rdetoolkit.cmd.gen_config` implements the CLI command `new config` (its deprecated alias `gen-config` runs the same code). The `rdeconfig.yaml` it writes is in the v1 format, so place it in `data/tasksupport/`. At the project root it is read as the v2 format, and v1 keys such as `traceback:` cause E1002.

---

<include>/_api/src.rdetoolkit.cmd.gen_config.GenerateConfigCommand.md</include>
