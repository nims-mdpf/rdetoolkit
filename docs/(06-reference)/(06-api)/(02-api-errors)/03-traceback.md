---
title: rdetoolkit.traceback
slug: rdetoolkit/traceback
---

`rdetoolkit.traceback` は、v1 から続く整形トレースバックの設定を扱います。構造化処理が失敗したとき、標準エラー出力へ出すトレースバックを短い形式に整えます。設定は v1 の設定ファイルの `traceback:` セクションか、環境変数 `TRACE_VERBOSE` / `TRACE_FORMAT` で行います。v2 でもこの機能の動作は変わらず、互換のために残っています。

失敗の原因を調べるときや、AI エージェントに渡すときは、このトレースバックではなく `rdetoolkit report explain` と `rdetoolkit report diagnose --json` を使ってください。使い分けは [失敗した実行の原因を調べる](/tutorials/debugging) と [トレースバックの互換性](/usage/structured_process/traceback) を参照してください。

このトレースバックを出すのは v1 の入口 `run(custom_dataset_function=...)` だけです。flow の入口(`run(flow=...)`、`rdetoolkit run REF`)は出力しません。また、プロジェクト直下の v2 形式 `rdeconfig.yaml` に `traceback:` を書くと E1002 になります。

整形器は [formatter](<./04-formatter.md>)、機密情報のマスクは [masking](<./05-masking.md>) にあります。

---

<include>/_api/src.rdetoolkit.models.config.TracebackSettings.md</include>

---

<include>/_api/src.rdetoolkit.config.get_traceback_settings_from_env.md</include>
