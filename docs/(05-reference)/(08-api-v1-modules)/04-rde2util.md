---
title: rdetoolkit.rde2util
slug: rdetoolkit/rde2util
---

`rdetoolkit.rde2util` は v1 から続くユーティリティです。`Meta` はメタデータ定義(`metadata-def.json`)に従って値を変換し、`metadata.json` を書き出します。flow では組込ノード `build_meta` / `save_meta` が同じ役割を持ちます([rdetoolkit.nodes](<../(06-api-core)/04-nodes.mdx>))。

v2 では `Meta.assign_vals` が値 `None` を受け取ったとき、そのキーを代入せずに残りを書き出すよう修正されています(#570)。v1 との違いは [v1 と結果が変わるケース](/migration/differences) を参照してください。

---

<include>/_api/src.rdetoolkit.rde2util.Meta.md</include>

---

<include>/_api/src.rdetoolkit.rde2util.StorageDir.md</include>

---

<include>/_api/src.rdetoolkit.rde2util.get_default_values.md</include>

---

<include>/_api/src.rdetoolkit.rde2util.CharDecEncoding.md</include>

---

<include>/_api/src.rdetoolkit.rde2util.unzip_japanese_zip.md</include>

---

<include>/_api/src.rdetoolkit.rde2util.read_from_json_file.md</include>

---

<include>/_api/src.rdetoolkit.rde2util.write_to_json_file.md</include>

---

<include>/_api/src.rdetoolkit.rde2util.castval.md</include>

---

<include>/_api/src.rdetoolkit.rde2util.ValueCaster.md</include>

---

<include>/_api/src.rdetoolkit.rde2util.dict2meta.md</include>
