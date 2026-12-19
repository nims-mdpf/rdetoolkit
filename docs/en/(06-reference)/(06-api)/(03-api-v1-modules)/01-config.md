---
title: rdetoolkit.config
slug: rdetoolkit/config
---

`rdetoolkit.config` reads v1 configuration files (`rdeconfig.yaml`, `rdeconfig.yml`, and `[tool.rdetoolkit]` in `pyproject.toml`) and returns the v1 `Config` model. The v1 entry point `run(custom_dataset_function=...)` reads the configuration in `data/tasksupport/` with this module's `load_config()`. The flow entry point also uses this module when there is no v2 configuration at the project root: it reads the configuration in `data/tasksupport/` and converts it to `RdeConfig`.

To load a v2 `RdeConfig` with the same rules as the Runner, use `load_run_config()` in [rdetoolkit.runner](<../(01-api-core)/06-runner.mdx>). For the differences between the two, see [Configuration file specification](<../../01-config.mdx>).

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
