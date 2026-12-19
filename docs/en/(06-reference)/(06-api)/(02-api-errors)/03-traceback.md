---
title: rdetoolkit.traceback
slug: rdetoolkit/traceback
---

`rdetoolkit.traceback` handles the settings of the formatted traceback carried over from v1. When structuring processing fails, it formats the traceback written to standard error into a short form. Configure it with the `traceback:` section of the v1 configuration file, or with the environment variables `TRACE_VERBOSE` / `TRACE_FORMAT`. In v2, this feature behaves the same and remains for compatibility.

To investigate the cause of a failure, or to hand a failure to an AI agent, use `rdetoolkit report explain` and `rdetoolkit report diagnose --json` instead of this traceback. For when to use which, see [Investigate a failed run](/tutorials/debugging) and [Traceback compatibility](/usage/structured_process/traceback).

Only the v1 entry point `run(custom_dataset_function=...)` writes this traceback. The flow entry point (`run(flow=...)`, `rdetoolkit run REF`) does not. Also, writing `traceback:` in a v2 `rdeconfig.yaml` at the project root causes E1002.

The formatter is in [formatter](<./04-formatter.md>), and masking of sensitive information is in [masking](<./05-masking.md>).

---

<include>/_api/src.rdetoolkit.models.config.TracebackSettings.md</include>

---

<include>/_api/src.rdetoolkit.config.get_traceback_settings_from_env.md</include>
