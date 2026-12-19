---
title: rdetoolkit.rdelogger
slug: rdetoolkit/rdelogger
---

`rdetoolkit.rdelogger` provides logger retrieval and logging helpers. On every run, the v1 entry point `run(custom_dataset_function=...)` uses this module to create `data/logs/rdesys_<timestamp>.log`. For where logs are written, see [Logging with get_logger](/usage/logging).

---

<include>/_api/src.rdetoolkit.rdelogger.get_logger.md</include>

---

<include>/_api/src.rdetoolkit.rdelogger.CustomLog.md</include>

---

<include>/_api/src.rdetoolkit.rdelogger.log_decorator.md</include>

---

<include>/_api/src.rdetoolkit.rdelogger.generate_log_timestamp.md</include>
