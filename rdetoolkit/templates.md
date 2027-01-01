---
title: rdetoolkit.templates
slug: rdetoolkit/templates
---

`rdetoolkit.templates` は処理スケルトンを作るための `ProcessingTemplate` と `@slot` を提供します。処理スケルトンは、処理の骨組みをドメインパッケージ側が持ち、利用者は穴(スロット)にあたるメソッドだけを書く仕組みです。CLI では skeleton と呼び、`rdetoolkit skeletons list` / `rdetoolkit skeletons show` で一覧と詳細を、`rdetoolkit new processing` で雛形のコードを作ります。

使い方は [処理スケルトンを使う・作る](/rdetoolkit/usage/processing-templates)、考え方は [処理スケルトンと段階的な書き方](/rdetoolkit/concepts/templates) を参照してください。

rdetoolkit 本体には登録済みの処理スケルトンは含まれていません。スケルトンを提供するパッケージを入れるか、自分で宣言したモジュールを `--module` で指定します。

---

## `ProcessingTemplate` [#src.rdetoolkit.templates.ProcessingTemplate]

```python
class ProcessingTemplate()
```

Base class for one-level domain processing template skeletons.

### `__init_subclass__` [#src.rdetoolkit.templates.ProcessingTemplate.__init_subclass__]

```python
def __init_subclass__(cls, **kwargs: Any = {}) -> None
```

Validate and register template subclasses at definition time.

---

## `slot` [#src.rdetoolkit.templates.slot]

```python
def slot(func: F) -> F
```

Mark a skeleton method as a required template slot.

The marker deliberately does not register a node. Concrete overrides are
registered only when a depth-2 user class is defined.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `func` | `F` | Required slot declaration on a template skeleton. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `F` | The declaration unchanged apart from private marker metadata. |
