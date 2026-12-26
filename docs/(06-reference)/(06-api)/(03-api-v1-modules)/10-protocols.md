---
title: rdetoolkit.protocols
slug: rdetoolkit/protocols
---

`rdetoolkit.protocols` は、v1 でクラスとして書いたファイル読み込み、メタデータ抽出、データ処理、結果の書き出し、可視化の部品を v2 へ移すときに使う 5 つの Protocol を定義します。移行のためだけのもので、新しく書くコードでは [rdetoolkit.templates](<../(01-api-core)/07-templates.md>) か普通の関数を使います。

5 つとも `runtime_checkable` なので、既存のクラスが同じ名前のメソッドを持つかを `isinstance` で確かめられます。引数と戻り値の型までは確かめません。`from rdetoolkit.protocols import FileReader` のように import します。

---

<include>/_api/src.rdetoolkit.protocols.FileReader.md</include>

---

<include>/_api/src.rdetoolkit.protocols.MetadataExtractor.md</include>

---

<include>/_api/src.rdetoolkit.protocols.DataProcessor.md</include>

---

<include>/_api/src.rdetoolkit.protocols.ResultWriter.md</include>

---

<include>/_api/src.rdetoolkit.protocols.Visualizer.md</include>
