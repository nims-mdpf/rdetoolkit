---
title: 測定データから CSV、メタデータ、グラフを作る
slug: migration/recipes/measurement-outputs
sidebar:
  label: CSV、メタデータ、グラフ
---

## やりたいこと

装置が書いたテキストの測定ファイルを読み、次の成果物を作ります。解析のある構造化処理でいちばん多い形です。RDE_XRD と RDE_SAXS がこの形です。

- 測定値の表を `structured/` の CSV にする
- ヘッダーの値を `metadata-def.json` に従って `meta/metadata.json` にする
- 測定値を代表画像のグラフと、対数軸のその他の画像にする
- 送り状の測定日が空なら、ファイルの日付で埋める

## v1 での形

v1 のテンプレートは読み込み、メタデータ、グラフ、送り状をそれぞれクラスに分け、領域ごとの値をインスタンス変数にためていました。メタデータは `rde2util.Meta` に値を割り当て、測定日は実行全体の `invoice_org` に書いてからタイルの送り状にコピーしていました。

{/* no-test: v1 の形の抜粋 */}
```python
meta = Meta(metadef_path)
meta.assign_vals(const_meta)
meta.writefile(resource_paths.meta / "metadata.json")
fig, ax = plt.subplots()
ax.plot(data[col_x], data[col_y])
fig.savefig(resource_paths.main_image / f"{stem}.png")
overwrite_invoicefile_for_dpfterm(invoice_obj, resource_paths.invoice_org, resource_paths.invoice_schema_json, update)
```

## v2 の flow

入力は `*キー "値"` のヘッダー行と、`*DATA_START` から `*DATA_END` までの 2 列の数値です。

{/* test: measurement-outputs-input */}
```text title="sample01.ras"
*SAMPLE "alpha"
*DATE "2023/07/19"
*VOLTAGE "40"
*DATA_START
10.00 120
10.02 135
10.04 128
*DATA_END
```

`metadata-def.json` にはファイルのヘッダーの名前を `originalName` に書きます。`build_meta` は定義キーで値が見つからないとき、`originalName` で探します。

{/* test: measurement-outputs-metadef */}
```json title="data/tasksupport/metadata-def.json"
{
    "sample_name": {
        "name": {"ja": "試料名", "en": "Sample name"},
        "schema": {"type": "string"},
        "originalName": "SAMPLE"
    },
    "tube_voltage": {
        "name": {"ja": "管電圧", "en": "Tube voltage"},
        "schema": {"type": "number"},
        "unit": "kV",
        "originalName": "VOLTAGE"
    }
}
```

`invoice.schema.json` の `custom` に `measured_date`(`string`、format `date`)を定義しています。

{/* test: measurement-outputs-flow */}
```python title="main.py"
from pathlib import Path

import pandas as pd

from rdetoolkit import flow, node, workflows
from rdetoolkit.nodes import (
    build_meta,
    plot_lines,
    read_lines,
    save_csv,
    save_invoice,
    save_meta,
    set_custom_fields,
)
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext


@node
def read_scan(path: Path) -> tuple[dict[str, str], pd.DataFrame]:
    """Read *KEY "value" header lines and the rows between *DATA_START and *DATA_END."""
    header: dict[str, str] = {}
    rows: list[list[float]] = []
    in_data = False
    for line in read_lines(path):
        if line == "*DATA_START":
            in_data = True
        elif line == "*DATA_END":
            in_data = False
        elif in_data:
            rows.append([float(cell) for cell in line.split()])
        elif line.startswith("*"):
            key, _, value = line[1:].partition(" ")
            header[key] = value.strip('"')
    return header, pd.DataFrame(rows, columns=["two_theta", "intensity"])


@flow
def pipeline(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    source = paths.rawfiles[0]
    header, scan = read_scan(source)

    save_csv(scan, out, f"{source.stem}.csv")
    save_meta(build_meta(header, paths.tasksupport / "metadata-def.json"), out)
    axes = {"x": "two_theta", "y": "intensity", "xlabel": "2theta (deg)", "ylabel": "Intensity (counts)"}
    plot_lines(scan, out, f"{source.stem}.png", legend=False, **axes)
    plot_lines(scan, out, f"{source.stem}_log.png", yscale="log", legend=False, kind="other_image", **axes)

    if not invoice.raw["custom"].get("measured_date"):
        save_invoice(set_custom_fields(invoice, {"measured_date": header["DATE"]}), out)


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

`sample01.ras` を入力にすると、次のファイルが書かれます。

- `structured/sample01.csv`(`two_theta,intensity` の 2 列)
- `meta/metadata.json`(`sample_name` が `alpha`、`tube_voltage` が単位 `kV` 付きの `40`)。`DATE` は定義にないので入りません。
- `main_image/sample01.png` と `other_image/sample01_log.png`
- `invoice/invoice.json`(`custom.measured_date` が空だった場合だけ、`2023-07-19` で更新)

組み立て方の要点は次の 3 つです。

- ファイルの形式に依存するのは `read_scan` だけです。値を引数と戻り値で受け渡すので、v1 のようにインスタンス変数に状態をためません。
- メタデータの名前の対応付けは `metadata-def.json` の `originalName` に任せます。値の辞書を定義キーに作り直す自前の処理は要りません。
- 送り状の値は `set_custom_fields` で `invoice.schema.json` の型と format に合わせてから `save_invoice` で書きます。`2023/07/19` は format `date` に合わせて `2023-07-19` になります。

## 注意点

- `build_meta` の既定(`match="both"`)は v1 の `Meta.assign_vals` と同じ規則です。定義キーを先に探し、定義キーが値の辞書にないときだけ `originalName` で探します。規則は `match=` で変えられます。
- `save_invoice` が書くのはそのタイルの送り状だけです。v1 は実行全体の `invoice_org` に測定日を書いていたので、MultiDataTile や ExcelInvoice では 1 つ目のタイルの日付が後のタイルに引き継がれていました。v2 では `invoice_org` への書き込みはサポートしません([v1 と結果が変わるケース](/rdetoolkit/migration/differences))。タイルごとの値はそのタイルの flow で求めます。
- `plot_lines` と `save_figure` の既定は `dpi=150` と `bbox_inches="tight"` です。v1 の `fig.savefig(path)` と同じ大きさの画像にするには、`dpi=100, bbox_inches=None` を指定します。軸の目盛りの書式やフォントは `plot_lines` では指定できないので、画素まで合わせる場合は自分で `Figure` を作って `save_figure` で保存します。
- 複数の領域を 1 枚に重ねるときは、`plot_lines` にデータフレームのリストを渡します。x の値や長さが違ってもかまいません。
- 操作できるグラフ(plotly の HTML)も残す場合は `save_html_figure` を使います。div の id がファイル名から決まるので、毎回同じファイルになります。v1 の `plotly.offline.plot` とバイト単位で同じにはなりません。
- `read_lines` は v1 と同じ規則で文字コードを判定します。短くてほとんど ASCII の Shift_JIS のファイルは別の文字コードと判定されることがあるので、`encoding="cp932"` を指定します。

## 関連するページ

- [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes): `save_csv`、`build_meta`、`plot_lines`、`set_custom_fields` の引数
- [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping): `rde2util.Meta` と `castval` からの置き換え
- 公開テンプレートの書き直し: [RDE_XRD](/rdetoolkit/migration/cases/xrd)、[RDE_SAXS](/rdetoolkit/migration/cases/saxs)
