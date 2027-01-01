---
title: rdetoolkit パッケージ
slug: rdetoolkit
---

`rdetoolkit` パッケージのトップレベルから import できる名前と、それぞれを説明しているページの一覧です。トップレベルの名前は、初めて参照したときに定義元のモジュールから読み込まれます。そのため `import rdetoolkit` だけでは重いサブモジュールは読み込まれません。

下の表の名前は、すべて `rdetoolkit.__all__` に含まれています。`from rdetoolkit import *` でも読み込まれます。

{/* top-level-api:start */}
| 名前 | 種別 | 解決先 |
|------|------|--------|
| `node` | v2 デコレーター | `rdetoolkit.core.node.node` |
| `flow` | v2 デコレーター | `rdetoolkit.core.flow.flow` |
| `as_node` | v2 アダプター | `rdetoolkit.nodes.as_node` |
| `Result` | 型エイリアス | `rdetoolkit.result.Result` |
| `Success` | クラス | `rdetoolkit.result.Success` |
| `Failure` | クラス | `rdetoolkit.result.Failure` |
| `try_result` | デコレーター | `rdetoolkit.result.try_result` |
| `DirectoryOps` | クラス (Rust 拡張) | `rdetoolkit.core.DirectoryOps` |
| `ManagedDirectory` | クラス (Rust 拡張) | `rdetoolkit.core.ManagedDirectory` |
| `detect_encoding` | 関数 (Rust 拡張) | `rdetoolkit.core.detect_encoding` |
| `resize_image_aspect_ratio` | 関数 (Rust 拡張) | `rdetoolkit.core.resize_image_aspect_ratio` |
| `workflows` | モジュール | `rdetoolkit.workflows` |
| `errors` | モジュール | `rdetoolkit.errors` |
| `exceptions` | モジュール | `rdetoolkit.exceptions` |
| `img2thumb` | モジュール | `rdetoolkit.img2thumb` |
| `invoicefile` | モジュール | `rdetoolkit.invoicefile` |
| `rde2util` | モジュール | `rdetoolkit.rde2util` |
| `rdelogger` | モジュール | `rdetoolkit.rdelogger` |
| `storage` | モジュール | `rdetoolkit.storage` |
| `traceback` | モジュール | `rdetoolkit.traceback` |
| `models` | モジュール | `rdetoolkit.models` |
| `config` | モジュール | `rdetoolkit.config` |
| `invoice` | モジュール | `rdetoolkit.models.invoice` |
| `invoice_schema` | モジュール | `rdetoolkit.models.invoice_schema` |
| `metadata` | モジュール | `rdetoolkit.models.metadata` |
| `rde2types` | モジュール | `rdetoolkit.models.rde2types` |
{/* top-level-api:end */}

`__version__` もトップレベルから参照できます(定義は `rdetoolkit/__init__.py`)。`invoice`、`invoice_schema`、`metadata`、`rde2types` は `rdetoolkit.models` 配下の同名モジュールを指し、`config` はインポートの順序にかかわらず設定読み込みのパッケージ `rdetoolkit.config` を指します。

各名前を説明しているページは次のとおりです。

- `node`、`flow`、Rust 拡張の 4 つ: [rdetoolkit.core](</rdetoolkit/rdetoolkit/core>)
- `as_node`: [rdetoolkit.nodes](</rdetoolkit/rdetoolkit/nodes>)
- `Result`、`Success`、`Failure`、`try_result`: [rdetoolkit.result](</rdetoolkit/api/result>)
