---
title: rdetoolkit.rde2util
slug: rdetoolkit/rde2util
---

`rdetoolkit.rde2util` holds utilities carried over from v1. `Meta` converts values according to the metadata definition (`metadata-def.json`) and writes `metadata.json`. In a flow, the built-in nodes `build_meta` / `save_meta` do the same job ([rdetoolkit.nodes](<../(06-api-core)/04-nodes.mdx>)).

In v2, `Meta.assign_vals` was fixed so that when it receives the value `None`, it skips that key and writes the rest (#570). For the differences from v1, see [Cases where results differ from v1](/migration/differences).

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
