---
title: rdetoolkit.rdelogger
slug: rdetoolkit/rdelogger
---

`rdetoolkit.rdelogger` はロガーの取得とログ出力の補助を提供します。v1 の入口 `run(custom_dataset_function=...)` は実行のたびに `data/logs/rdesys_<タイムスタンプ>.log` をこのモジュールで作ります。ログの出力先は [ログ出力](/usage/logging) を参照してください。

---

<include>/_api/src.rdetoolkit.rdelogger.get_logger.md</include>

---

<include>/_api/src.rdetoolkit.rdelogger.CustomLog.md</include>

---

<include>/_api/src.rdetoolkit.rdelogger.log_decorator.md</include>

---

<include>/_api/src.rdetoolkit.rdelogger.generate_log_timestamp.md</include>
