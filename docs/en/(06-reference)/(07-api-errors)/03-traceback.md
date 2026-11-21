---
title: rdetoolkit.traceback
slug: rdetoolkit/traceback
---

`rdetoolkit.traceback` formats the traceback written to standard error when structuring processing fails, so that LLMs and AI agents can read it easily. Configure it with the `traceback:` section of the v1 configuration file, or with the environment variables `TRACE_VERBOSE` / `TRACE_FORMAT`. For usage, see [LLM/AI-friendly traceback](/usage/structured_process/traceback).

Only the v1 entry point `run(custom_dataset_function=...)` writes this traceback. The flow entry point (`run(flow=...)`, `rdetoolkit run --flow`) does not. Also, writing `traceback:` in a v2 `rdeconfig.yaml` at the project root causes E1002.

The formatter is in [formatter](<./04-formatter.md>), and masking of sensitive information is in [masking](<./05-masking.md>).

---

<include>/_api/src.rdetoolkit.models.config.TracebackSettings.md</include>

---

<include>/_api/src.rdetoolkit.config.get_traceback_settings_from_env.md</include>
