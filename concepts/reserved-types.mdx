---
title: 予約型と依存性注入
slug: concepts/reserved-types
---

flow が Runner から受け取れる値は、5 つの予約型だけです。引数に予約型の型注釈を書くと、Runner がタイルごとにその値を渡します(依存性注入、DI)。このページでは、注入の規則と、各予約型が持つ情報を説明します。

## 5 つの予約型

予約型はすべて `rdetoolkit.types` にあります。

| 型 | 推奨する引数名 | 中身 |
|----|----------------|------|
| `InputPaths` | `paths` | 現在のタイルの入力パス |
| `OutputContext` | `out` | 現在のタイルの出力ディレクトリ |
| `RdeConfig` | `config` | 正規化済みの設定 |
| `InvoiceData` | `invoice` | 現在のタイルの invoice |
| `IterationInfo` | `iteration` | 何番目のタイルか、全体で何タイルか |

```python title="main.py"
from rdetoolkit import flow
from rdetoolkit.types import InputPaths, InvoiceData, IterationInfo, OutputContext, RdeConfig


@flow
def pipeline(
    paths: InputPaths,
    out: OutputContext,
    config: RdeConfig,
    invoice: InvoiceData,
    iteration: IterationInfo,
) -> None:
    ...
```

5 つすべてを受け取る必要はありません。使うものだけを引数に書いてください。

## 注入の規則

注入は flow の境界で、タイルごとに 1 回だけ起きます。Runner は flow の各引数を次の順で判定します。

1. 型注釈が 5 つの予約型のどれかなら、その値を渡します。引数名は判定に使いません。
2. そうでなく、引数にデフォルト値があれば、何も渡しません(デフォルト値が使われます)。
3. どちらでもなければ、[E2003](/rdetoolkit/reference/error-catalog#e2003)(`UnresolvableFlowParam`)になります。

引数名は自由です。`input_paths: InputPaths` と書いても注入されます。推奨名(`paths`、`out`、`config`、`invoice`、`iteration`)はドキュメントと雛形で揃えるための慣習です。

型注釈は予約型そのものを書いてください。`InputPaths | None` や `Optional[InputPaths]` は予約型として扱われないので、デフォルト値がなければ E2003 になります。予約型の注釈にデフォルト値を付けた場合は、規則 1 が優先されて値が注入されます。`*args` と `**kwargs` は判定の対象外です。

同じ予約型を 2 つ以上の引数に書くと、[E2006](/rdetoolkit/reference/error-catalog#e2006)(`DuplicateReservedTypeAnnotation`)になります。`rdetoolkit nodes lint` でも事前に検出できます。flow の引数の注入は `rdetoolkit doctor --ref <モジュール>:<関数>` で、実行の前に確かめられます。

E2003 と E2006 は各タイルで flow を呼ぶ直前に判定されます。この場合、flow は一度も呼ばれず、すべてのタイルが失敗として記録され、実行全体は `failed` になります。

## `@node` には注入しない

注入は flow の引数にだけ起きます。ノードが `OutputContext` などを必要とするときは、flow から引数で渡してください。値の受け渡しがすべてコード上に見えるようにするためです。

```python
from pathlib import Path

from rdetoolkit import flow, node
from rdetoolkit.types import InputPaths, OutputContext


@node
def write_count(n: int, out: OutputContext) -> Path:
    return out.write_bytes("struct", "count.txt", str(n).encode())


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    write_count(len(paths.rawfiles), out)   # out を明示的に渡す
```

## `InputPaths`

現在のタイルの入力パスです。

| フィールド | 型 | 中身 |
|------------|----|------|
| `inputdata` | `Path` | 入力データのディレクトリ |
| `invoice` | `Path` | invoice のディレクトリ |
| `tasksupport` | `Path` | tasksupport のディレクトリ |
| `raw` | `Path \| None` | タイル単位のモードで使う raw 入力のディレクトリ |
| `rawfiles` | `tuple[Path, ...]` | このタイルの入力ファイル |
| `smarttable_rawfile` | `Path \| None` | SmartTable モードで、このタイルの行から生成された CSV。それ以外のモードと、元のテーブルを保持するタイルでは `None` |
| `invoice_org` | `Path \| None` | Runner がこの実行の invoice の元として選んだファイル。全タイルで共通の読み取り専用の入力で、処理中に書き込むことはサポートしません |

flow に渡されるパスは、v1 と同じく作業ディレクトリからの相対パスです(例: `data/inputdata/sample.csv`)。

`rawfiles` に何が入るかはモードで決まります。たとえば invoice モードでは入力ファイルすべて、MultiDataTile モードではファイル 1 つです。SmartTable モードでは、その行が参照するファイルだけが入り、行から生成された CSV は入りません(行の CSV は `smarttable_rawfile` で受け取ります)。モードごとのタイルの切り方は [登録モードの考え方](/rdetoolkit/concepts/registration-modes) を参照してください。

## `OutputContext`

現在のタイルの出力ディレクトリです。次の 10 種類のディレクトリをフィールドとして持ちます。

`struct`、`meta`、`main_image`、`other_image`、`thumbnail`、`attachment`、`nonshared_raw`、`raw`、`invoice`、`logs`

構造化データ、メタデータ、画像の保存には組込ノード(`save_csv`、`save_meta`、`save_main_image` など)を使ってください。組込ノードで保存すると、成果物の生成がコールログに残ります。一覧は [組込ノード](/rdetoolkit/usage/builtin-nodes) を参照してください。

組込ノードが対応していない形式を書き出すときだけ、次の 2 つの低レベルなメソッドを使います。

- `out.path_for(kind, filename)`: `kind` のディレクトリにある `filename` のパスを返します。ファイルは作りません。
- `out.write_bytes(kind, filename, content)`: `kind` のディレクトリに `filename` としてバイト列を書き、そのパスを返します。

`kind` には上の 10 種類の名前を文字列で渡します。`filename` はディレクトリを含まないファイル名でなければならず、`sub/a.txt` や `..` を渡すと `ValueError` になります。

v1 の出力ディレクトリにある `temp/` と `invoice_patch/` は、Runner がタイルごとに作りますが、`OutputContext` には含まれません。一時ファイルが必要なときは Python 標準の `tempfile` を使ってください。

`OutputContext` は直接作れません(`TypeError` になります)。テストで必要なときは `rdetoolkit.testing.make_output_context(tmp_path)` を使います。v1 の `RdeOutputResourcePath` から作るときは `OutputContext.from_resource_paths()` を使います。

## `RdeConfig`

Runner が正規化した設定です。次のセクションを持ちます。

| セクション | 中身 |
|------------|------|
| `system` | モード、raw の保存、サムネイル、マジック変数などの設定 |
| `execution` | `on_iteration_error`、`type_check` |
| `provenance` | コールログに値の `repr` を残すかどうか(`repr_head`、`repr_head_len`) |
| `custom` | ユーザーが自由に使う値 |
| `smarttable` | SmartTable の設定(`save_table_file`) |
| `multidata_tile` | MultiDataTile のタイルの処理順(`order`) |
| `registration` | 受け付ける登録モードの方針(`selection`、`mode`、`supported_modes`、`fallback_mode`)。書いていなければ `None` |

`RdeConfig` とその下のモデルは未知のキーを受け付けません。キーの書き間違いは設定を読み込んだ時点でエラーになります。flow に固有のパラメータは `config.custom` に置いて、`config.custom.get("normalize", True)` のように読みます。設定ファイルの書き方は [設定ファイル](/rdetoolkit/user-guide/config) を参照してください。

## `InvoiceData`

現在のタイルの invoice を解析したものです。

- `raw`: invoice の内容(辞書)
- `mode`: 決定されたモード名(`invoice`、`excelinvoice`、`multidatatile`、`smarttable`、`rdeformat`)
- `schema`: invoice のスキーマ(ない場合は `None`)
- `get_field(key, default=None)`: invoice の最上位の項目を返します。
- `get_custom_fields()`: invoice の `custom` セクションを辞書で返します。`custom` がオブジェクトでなければ空の辞書を返します。

## `IterationInfo`

現在のタイルの位置です。

- `index`: 0 から始まるタイル番号
- `total`: この実行のタイル数
- `mode`: 決定されたモード名

flow は通常、自分が何番目のタイルかを知る必要がありません。タイル番号で処理を変えたいときだけ、`IterationInfo` の引数を書いてください。

## `Metadata`(予約型ではない)

`rdetoolkit.types.Metadata` は注入される型ではありませんが、メタデータを組み立てて `save_meta` に渡すために使います。

```python
from rdetoolkit import flow
from rdetoolkit.nodes import save_meta
from rdetoolkit.types import Metadata, OutputContext


@flow
def pipeline(out: OutputContext) -> None:
    meta = Metadata()
    meta.set("wavelength", 1.5406)
    save_meta(meta, out)
```

- `custom`: 値の辞書。`set(key, value)` で設定し、`get(key, default=None)` で読みます。
- `basic`: 基本情報。`save_meta` は `metadata.json` に書きません。
- `units`: 値の単位。`set(key, value, unit=...)` の `unit` 引数で設定します。
- `variable`: 繰り返し値の行。

## 実行時の型チェック

設定 `execution.type_check` で、`@node` の引数と戻り値を型注釈と照合できます。

```yaml
execution:
  type_check: strict   # off(既定)| warn | strict
```

- `off`: 照合しません。
- `warn`: 合わないときに Python の `UserWarning` を出し、処理を続けます。
- `strict`: 合わないときに [E3002](/rdetoolkit/reference/error-catalog#e3002)(`NodeTypeMismatch`)で失敗します。引数が合わなかった場合は、ノード id、引数名、期待した型、実際の型名がエラーの `detail` と失敗診断ファイル(phase は `node_argument_validation`)に入り、イベントログに `node.argument_rejected` が書かれます。値そのものは記録しません。

照合は `isinstance` による浅い検査です。`list[int]` なら値が `list` かどうかだけを見て、要素は見ません。引数が合わない場合はノードの本体を実行しないので、コールログにも記録されません。戻り値が合わない場合は、そのノードの呼び出しが `failed` として記録されます。照合は Runner の実行中に呼ばれたノードだけが対象で、flow の引数は照合しません。

既定が `off` なのは、eager 実行ではノードに渡す値を取り違えると、その場で `AttributeError` などとして表に出ることが多いからです。

## 次に読むページ

- [Runner と実行の流れ](/rdetoolkit/concepts/runner)
- [組込ノード](/rdetoolkit/usage/builtin-nodes)
- [設定ファイル](/rdetoolkit/user-guide/config)
