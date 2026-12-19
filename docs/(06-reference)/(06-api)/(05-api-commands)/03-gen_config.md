---
title: rdetoolkit.cmd.gen_config
slug: rdetoolkit/cmd/gen_config
---

`rdetoolkit.cmd.gen_config` は CLI の `new config` の実装です(非推奨の別名 `gen-config` も同じ処理です)。書き出す `rdeconfig.yaml` は v1 形式なので、`data/tasksupport/` に置いて使います。プロジェクト直下に置くと v2 形式として読まれ、`traceback:` などの v1 のキーが E1002 になります。

---

<include>/_api/src.rdetoolkit.cmd.gen_config.GenerateConfigCommand.md</include>
