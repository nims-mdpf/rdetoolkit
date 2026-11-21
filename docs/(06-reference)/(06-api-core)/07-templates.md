---
title: rdetoolkit.templates
slug: rdetoolkit/templates
---

`rdetoolkit.templates` は処理スケルトンを作るための `ProcessingTemplate` と `@slot` を提供します。処理スケルトンは、処理の骨組みをドメインパッケージ側が持ち、利用者は穴(スロット)にあたるメソッドだけを書く仕組みです。CLI では skeleton と呼び、`rdetoolkit skeletons list` / `rdetoolkit skeletons show` で一覧と詳細を、`rdetoolkit new processing` で雛形のコードを作ります。

使い方は [処理スケルトンを使う・作る](/usage/processing-templates)、考え方は [処理スケルトンと段階的な書き方](/concepts/templates) を参照してください。

rdetoolkit 本体には登録済みの処理スケルトンは含まれていません。スケルトンを提供するパッケージを入れるか、自分で宣言したモジュールを `--module` で指定します。

---

<include>/_api/src.rdetoolkit.templates.ProcessingTemplate.md</include>

---

<include>/_api/src.rdetoolkit.templates.slot.md</include>
