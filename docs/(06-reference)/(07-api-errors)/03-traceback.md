---
title: rdetoolkit.traceback
slug: rdetoolkit/traceback
---

`rdetoolkit.traceback` は、構造化処理が失敗したときに標準エラー出力へ出すトレースバックを、LLM や AI エージェントが読みやすい形に整形します。設定は v1 の設定ファイルの `traceback:` セクションか、環境変数 `TRACE_VERBOSE` / `TRACE_FORMAT` で行います。使い方は [LLM/AI向けトレースバック](/usage/structured_process/traceback) を参照してください。

このトレースバックを出すのは v1 入口 `run(custom_dataset_function=...)` だけです。flow 入口(`run(flow=...)`、`rdetoolkit run --flow`)は出力しません。また、プロジェクト直下の v2 形式 `rdeconfig.yaml` に `traceback:` を書くと E1002 になります。

整形器は [formatter](<./04-formatter.md>)、機密情報のマスクは [masking](<./05-masking.md>) にあります。

---

<include>/_api/src.rdetoolkit.models.config.TracebackSettings.md</include>

---

<include>/_api/src.rdetoolkit.config.get_traceback_settings_from_env.md</include>
