---
title: rdetoolkit.config
slug: rdetoolkit/config
---

`rdetoolkit.config` は v1 形式の設定ファイル(`rdeconfig.yaml`、`rdeconfig.yml`、`pyproject.toml` の `[tool.rdetoolkit]`)を読み込み、v1 の `Config` モデルを返します。v1 の入口 `run(custom_dataset_function=...)` はこの `load_config()` で `data/tasksupport/` の設定を読みます。flow の入口でも、プロジェクト直下に v2 形式の設定がない場合は `data/tasksupport/` の設定をこのモジュールで読み、`RdeConfig` に変換します。

v2 の `RdeConfig` を Runner と同じ規則で読み込むには [rdetoolkit.runner](<../(01-api-core)/06-runner.mdx>) の `load_run_config()` を使います。両者の違いは [設定ファイル仕様](<../../01-config.mdx>) を参照してください。

---

<include>/_api/src.rdetoolkit.config.parse_config_file.md</include>

---

<include>/_api/src.rdetoolkit.config.find_config_files.md</include>

---

<include>/_api/src.rdetoolkit.config.get_config.md</include>

---

<include>/_api/src.rdetoolkit.config.load_config.md</include>

---

<include>/_api/src.rdetoolkit.config.is_toml.md</include>

---

<include>/_api/src.rdetoolkit.config.is_yaml.md</include>

---

<include>/_api/src.rdetoolkit.config.get_pyproject_toml.md</include>
