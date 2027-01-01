---
title: RDEFormatモードとは
slug: usage/mode/mode_rdeformat
sidebar:
  label: RDEFormatモード
---

## 目的

RDEFormat モードは、RDE の登録形式に整ったデータを zip にまとめて、そのまま RDE に登録するモードです。別のシステムが出力した RDE 形式のデータを登録する場合などに使います。

![rdeformat](/rdetoolkit/blume-assets/content/img/rdeformat.svg)

## 特徴

- RDE の登録形式 (`raw/`、`structured/`、`meta/` などのディレクトリ構成) の zip をそのまま登録できます。
- `@flow` 関数で処理を足すこともできます。

## 使用場面

- 他のシステムで作った RDE 形式のデータを RDE に登録したい場合
- 見本用のデータセット（モック）を開設し、用意済みのデータを登録したい場合

## 設定方法

`system.extended_mode` に `rdeformat` を指定します。値は大文字と小文字を区別するので、この表記のとおりに書いてください。v1 形式の設定（`data/tasksupport/rdeconfig.yaml`）でも v2 形式の設定（プロジェクト直下の `rdeconfig.yaml`）でも同じ綴りです。

v2 形式の設定では旧名の `RDEFormat` も書けますが、`RDEFormat` を `rdeformat` と同じ意味に読むのは flow の入口だけです。v1 のコールバック入口では `RDEFormat` は RDEFormat モードになりません。どちらの入口でも使える小文字の `rdeformat` を書いてください。

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: "rdeformat"
```

## 入力ファイル

RDE の登録形式のディレクトリ構成を zip で圧縮し、`inputdata` に 1 つだけ置きます。flow の入口では、zip がない場合はエラー 1008（`ModeInputMissing`）、2 つ以上ある場合や、zip に危険なパスや大文字と小文字だけが違う名前がある場合はエラー 1007（`AmbiguousModeInput`）で、登録の前に止まります。

```bash
input.zip
├── main_image
│   └── sample1.png
├── meta
│   └── metadata.json
├── nonshared_raw
├── other_image
│   └── other_sampling.png
├── raw
│   └── sample1.raw
└── structured
    └── sample1.csv
```

### 振り分けの規則

Runner は zip を `data/temp/` に展開し、ファイルのパスに含まれるディレクトリ名を見て、タイルの同じ名前のディレクトリへコピーします。振り分け先になるディレクトリ名は次のとおりです。

- `raw`
- `main_image`
- `other_image`
- `meta`
- `structured`
- `logs`
- `nonshared_raw`

パスに複数の候補が含まれる場合は、上のリストで先にあるものが選ばれます。どの名前も含まないパスのファイル (たとえば `other/x.txt`) はコピーされません。RDEFormat モードでは `system.save_raw` と `system.save_nonshared_raw` の設定は使われず、この規則だけでコピー先が決まります。

### 複数のタイルを登録する

zip の中を `0000/`、`0001/` … のように 4 桁の番号のフォルダで分けると、フォルダごとに別のタイルになります。タイルは番号の小さい順に並び、最初のタイルは `data/` 直下に、2 番目以降は `divided/0001/`、`divided/0002/` … に登録されます。番号のフォルダがない zip は 1 タイルです。

`divided/` の番号はタイルの順番で、zip 内のフォルダの番号ではありません。たとえば zip に `0000/` と `0002/` だけがあると、`0002/` の中身は `divided/0001/` に登録されます。どの番号のフォルダにも入っていないファイルは、最初のタイルの入力ファイルになります。

```bash
input.zip
├── 0000
│   ├── raw
│   │   └── first.txt
│   └── structured
│       └── result.csv
└── 0001
    ├── meta
    │   └── metadata.json
    └── raw
        └── second.txt
```

## ディレクトリ構造

`inputdata` に zip ファイルを置きます。

```bash
data/
├── inputdata/
│   └── input.zip
├── invoice/
└── tasksupport/
    └── rdeconfig.yaml
```

実行後は、zip の内容がそのまま登録されます。

```bash
data/
├── inputdata/
│   └── input.zip
├── invoice/
├── tasksupport/
├── main_image
│   └── sample1.png
├── meta
│   └── metadata.json
├── nonshared_raw
├── other_image
│   └── other_sampling.png
├── raw
│   └── sample1.raw
├── structured
│   └── sample1.csv
└── temp/            # zip の展開先
```

## flow の書き方

RDEFormat モードでも、Runner はタイルごとに `@flow` 関数を呼びます。`paths.rawfiles` には、そのタイルに属する展開済みのファイルが入ります。zip の内容をそのまま登録するだけなら、何もしない flow で構いません。

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.types import InputPaths


@flow
def pipeline(paths: InputPaths) -> None:
    print([src.name for src in paths.rawfiles])


if __name__ == "__main__":
    report = workflows.run(flow=pipeline)
    if report.status != "success":
        raise SystemExit(1)
```

zip に含めた `meta/metadata.json` は flow の実行後に、ほかのモードと同じく `metadata.json` の書式で検証されます。書式が正しくない場合は `ErrorCode=4002` (`MetadataDefinitionInvalid`) で失敗します。

## よくあるエラーや質問

### RDEFormat モードで構造化処理を書けますか

書けます。Invoice モードなどと同じように `@flow` 関数を書けば、登録時にその処理が実行されます。

### RDEFormat モードで invoice.json を上書きできますか

できません。振り分け先に `invoice` は含まれないため、zip に `invoice/invoice.json` を入れても登録されません。

### マジック変数は使えますか

使えません。RDEFormat モードの後処理は、サムネイル作成とデータタイル説明欄への転記だけです。マジック変数の置換と、送り状を `structured/` に保存する処理は行われません。

## v1 の入口で変わらないこと

v1 形式のコールバックでも、振り分けの規則、タイルの分け方、出力ディレクトリは同じです。

## 次のステップ

- [データ登録モードの概要](/rdetoolkit/usage/mode/mode)に戻る
- [マジック変数](/rdetoolkit/usage/config/magic_variable)
- [エラーハンドリング](/rdetoolkit/usage/structured_process/errorhandling)
