---
title: モードの判定の前に入力を作り替える
slug: migration/recipes/prepare-inputs
sidebar:
  label: 入力の前処理
---

## やりたいこと

1 つの Excel のブックに書かれた記録を、行ごとに別のデータタイルとして登録します。Runner がタイルを切るのは入力ファイルの単位なので、モードを判定する前にブックを行ごとのファイルに分けておく必要があります。分けたファイルは途中の生成物なので、raw データとしては残しません。RDE_ELN がこの形です。

## v1 での形

v1 のテンプレートは `main.py` で `run()` を呼ぶ前にブックを分けていました。分けた行のファイルはデータセット関数の中で `meta/` へ移し、Runner が作った raw のコピーを消していました。

{/* no-test: v1 の形の抜粋 */}
```python
divider = ExcelDivider(file_path=Path("data/inputdata"), output_dir=Path("data"))
divider.divide()
rdetoolkit.workflows.run(custom_dataset_function=datasets_process.dataset)
```

## v2 の flow

ブックの各行をタイルにするため、設定で MultiDataTile を選びます。

{/* test: prepare-inputs-config */}
```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: MultiDataTile
```

ブックには `data` という名前のシートがあり、1 行目が見出しです。`metadata-def.json` には見出しと同じ `sample_name` と `temperature` を定義しています。

{/* test: prepare-inputs-flow */}
```python title="main.py"
import json
from pathlib import Path

from rdetoolkit import flow, workflows
from rdetoolkit.nodes import build_meta, read_excel, read_json, remove_raw_copy, save_meta
from rdetoolkit.types import InputPaths, OutputContext, RdeConfig


def split_workbook(inputdata: Path, config: RdeConfig) -> None:
    """Write one JSON file per data row, so that each row becomes its own tile.

    The Runner may call this again on inputs it already prepared (rerun, repro),
    so it overwrites the same files instead of adding new ones.
    """
    for workbook in sorted(inputdata.glob("*.xlsx")):
        table = read_excel(workbook, sheet_name="data", dtype=str)
        for number, row in enumerate(table.to_dict(orient="records"), start=1):
            values = {key: value for key, value in row.items() if isinstance(value, str)}
            target = inputdata / f"{workbook.stem}_row{number:03d}.json"
            target.write_text(json.dumps(values, ensure_ascii=False), encoding="utf-8")


@flow(prepare=split_workbook)
def pipeline(paths: InputPaths, out: OutputContext, config: RdeConfig) -> None:
    source = paths.rawfiles[0]
    if source.suffix == ".xlsx":
        return  # the workbook's own tile registers the workbook as raw data
    row = read_json(source)
    save_meta(build_meta(row, paths.tasksupport / "metadata-def.json"), out)
    remove_raw_copy(out, config, source.name)  # the row file is an intermediate, not raw data


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

データが 2 行の `notebook.xlsx` をアップロードすると、`prepare=` が `notebook_row001.json` と `notebook_row002.json` を `inputdata/` に書きます。Runner はこの 3 ファイルを 3 つのタイルにします。

- ブックのタイル(データルートの直下)には `nonshared_raw/notebook.xlsx` が残ります。
- 行のタイル(`divided/0001`、`divided/0002`)にはその行の値から作った `meta/metadata.json` が書かれます。行のファイルの raw のコピーは `remove_raw_copy` で取り除かれます。

組み立て方の要点は次の 3 つです。

- 入力の作り替えは `@flow(prepare=...)` で宣言します。Runner は設定を読んだ後、モードを判定する前に 1 回だけ呼ぶので、`python main.py` でも `rdetoolkit run main:pipeline` でも、作り替えた後のファイルでタイルが決まります。
- 前処理の関数は `(inputdata: Path, config: RdeConfig) -> None` の普通の関数です。組込ノードの `read_excel` はここからも呼べます。
- 行のファイルは途中の生成物なので、メタデータを書いた後に `remove_raw_copy` で raw のコピーから外します。

## 注意点

- 再実行や `rdetoolkit repro` では、作り替えた後の入力に対してもう一度呼ばれます。`--validate-only` でも実行されます。何度呼んでも結果が変わらないように、同じ名前のファイルを上書きする形で書きます。上の例では `*.xlsx` だけを読むので、行のファイルを読み直すことはありません。
- v1 の `main.py` で `run()` の前に呼んでいた前処理では、失敗しても `job.failed` が書かれませんでした。`prepare=` の失敗は Runner の中で起きるので、`job.failed` に書かれます。flow の `error_code` / `error_message` も前処理の失敗に当てはまります。
- `remove_raw_copy` が取り除くのは Runner がコピーした `raw/` と `nonshared_raw/` のファイルだけです。`inputdata/` のファイルを消す API はありません。v1 は行のファイルを `meta/` へ移していたので、`inputdata/` からも消えていました。
- RDE_ELN は行の値を `metadata-def.json` を通さずにそのまま metadata.json にしていました。`build_meta` を使うと、定義にない列が落ち、型の変換と単位が加わります。v1 と同じ内容を残す場合は、`Metadata(custom=..., variable=...)` を直接作って `save_meta` に渡します。
- `read_excel` の `usecols` には `range(n)` ではなく `list(range(n))` を渡します。`dtype=str` で読むと空のセルは NaN のままなので、上の例では文字列の値だけを残しています。
- 前処理が呼ばれるのは Runner が実行する flow だけです。テストで flow を直接呼んだときや、flow の中から呼んだ別の flow の `prepare` は呼ばれません。

## 関連するページ

- [`@node` と `@flow`](/rdetoolkit/concepts/node-and-flow#入力の前処理を宣言する): `prepare=` の仕組み
- [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping#実行前に入力を準備する-prepare)
- [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes#raw-のコピーを差し替える): `remove_raw_copy` の引数
- 公開テンプレートの書き直し: [RDE_ELN](/rdetoolkit/migration/cases/eln)
