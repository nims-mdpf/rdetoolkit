---
title: 複数の装置形式を 1 つのテンプレートで扱う
slug: migration/recipes/format-dispatch
sidebar:
  label: 装置形式の振り分け
---

## やりたいこと

1 つのテンプレートで複数の装置メーカーの形式を受け付けます。どの形式で読むかは `tasksupport/rdeconfig.yaml` の設定で選び、読み込んだ後の CSV、メタデータ、グラフの書き出しはどの形式でも同じ処理にします。RDE_SEM、RDE_VSM、RDE_XPS がこの形です。

## v1 での形

v1 のテンプレートでは、ファクトリが `rdeconfig.yaml` を自分で読み、メーカーの値に合わせてリーダー、メタデータ、グラフのクラスの組を作っていました。データセット関数はその組を順に呼びます。

{/* no-test: v1 の形の抜粋 */}
```python
@catch_exception_with_message(error_message="ERROR: failed in data processing", error_code=50)
def dataset(srcpaths, resource_paths):
    config = SemFactory.get_config(srcpaths.tasksupport)
    module = SemFactory.get_objects(srcpaths.tasksupport, config)
    invoice_obj, exif_obj, meta, tif_file = module.file_reader.read(srcpaths, resource_paths)
    module.meta_parser.save_meta(...)
```

## v2 の flow

ここでは磁化測定の 2 つの形式を例にします。テンプレート独自の設定は v1 と同じく `rdeconfig.yaml` の最上位の節に書きます。

{/* test: format-dispatch-config */}
```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_thumbnail_image: true
vsm:
  manufacturer: mpms
```

`mpms` の入力は `[Data]` の行までがヘッダーで、その後に見出し付きの CSV が続きます。

{/* test: format-dispatch-mpms-input */}
```text title="run1.dat"
SAMPLE,alpha
TEMPERATURE,300
[Data]
Field (Oe),Moment (emu)
-1000,-0.52
0,0.01
1000,0.53
```

`lakeshore` の入力は `***DATA***` の行までがヘッダーで、その後に空白区切りの 2 列が続きます。

{/* test: format-dispatch-lakeshore-input */}
```text title="run2.txt"
Sample: beta
Temperature (K): 10
***DATA***
-1000 -0.41
0 0.00
1000 0.42
```

flow は次のとおりです。`metadata-def.json` には `sample_name` と `temperature` を定義しています。

{/* test: format-dispatch-flow */}
```python title="main.py"
from pathlib import Path

import pandas as pd

from rdetoolkit import flow, node, workflows
from rdetoolkit.exceptions import ProcessingError
from rdetoolkit.nodes import build_meta, plot_lines, read_lines, save_csv, save_meta
from rdetoolkit.types import InputPaths, OutputContext, RdeConfig


@node
def read_mpms(path: Path) -> tuple[pd.DataFrame, dict[str, str]]:
    """MPMS .dat: "key,value" lines, then [Data] and a CSV table with a header row."""
    lines = read_lines(path)
    start = lines.index("[Data]")
    header = dict(line.split(",", 1) for line in lines[:start])
    rows = [line.split(",") for line in lines[start + 2 :] if line]
    curve = pd.DataFrame(rows, columns=["field", "moment"]).astype(float)
    return curve, {"sample_name": header["SAMPLE"], "temperature": header["TEMPERATURE"]}


@node
def read_lakeshore(path: Path) -> tuple[pd.DataFrame, dict[str, str]]:
    """LakeShore .txt: "key: value" lines up to ***DATA***, then two columns."""
    lines = read_lines(path)
    start = lines.index("***DATA***")
    header = dict(line.split(": ", 1) for line in lines[:start])
    rows = [line.split() for line in lines[start + 1 :] if line.strip()]
    curve = pd.DataFrame(rows, columns=["field", "moment"]).astype(float)
    return curve, {"sample_name": header["Sample"], "temperature": header["Temperature (K)"]}


# manufacturer -> (file extension, reader). Every reader returns the same shape.
READERS = {"mpms": (".dat", read_mpms), "lakeshore": (".txt", read_lakeshore)}


@flow
def pipeline(paths: InputPaths, out: OutputContext, config: RdeConfig) -> None:
    manufacturer = config.custom.get("vsm", {}).get("manufacturer")
    if manufacturer not in READERS:
        raise ProcessingError(
            f"vsm.manufacturer is {manufacturer!r}.",
            remediation=f"Set vsm.manufacturer in tasksupport/rdeconfig.yaml to one of: {', '.join(READERS)}.",
        )
    suffix, reader = READERS[manufacturer]
    source = next((path for path in paths.rawfiles if path.suffix.lower() == suffix), None)
    if source is None:
        raise ProcessingError(f"No {suffix} file was uploaded.", remediation=f"Upload the {manufacturer} {suffix} file.")

    curve, values = reader(source)
    save_csv(curve, out, f"{source.stem}.csv")
    save_meta(build_meta(values, paths.tasksupport / "metadata-def.json"), out)
    plot_lines(
        curve, out, f"{source.stem}.png",
        x="field", y="moment", xlabel="Field (Oe)", ylabel="Moment (emu)", legend=False,
    )


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

`run1.dat` を入力にすると、`structured/run1.csv`、`meta/metadata.json`、`main_image/run1.png` が書かれ、Runner が `thumbnail/run1.png` を作ります。`manufacturer` を `lakeshore` にして `run2.txt` を入力にしても、同じ形の成果物になります。

組み立て方の要点は次の 3 つです。

- 形式ごとに違うのは読み込みだけにします。リーダーはどれも同じ形の値(曲線の `DataFrame` と、メタデータの値の辞書)を返し、書き出しは flow に 1 回だけ書きます。
- ファクトリのクラスの代わりに、メーカーの値からリーダーを引く辞書を使います。形式を足すときは、リーダーを 1 つ書いて辞書に 1 行加えます。
- 設定の値とアップロードされたファイルが合わないときは、何も書き出さずに [E3007](/rdetoolkit/reference/error-catalog#e3007) の `ProcessingError` で止めます。対処の方法は `remediation` に書きます。

## 注意点

- Runner はテンプレート独自の節(この例の `vsm:`)を `config.custom["vsm"]` として渡します。v1 のように `rdeconfig.yaml` を自分で読む必要はありません。プロジェクト直下の v2 形式の `rdeconfig.yaml` に書く場合は `custom:` の下に置きます([テンプレート固有の設定](/rdetoolkit/migration/api-mapping#テンプレート固有の設定))。
- v1 のファクトリには、値を小文字にしてから振り分け、その後にもとの値でもう一度確かめるものがありました(RDE_SEM では `TIFF_EXIF` が拒否されます)。辞書を引く前に、大文字と小文字を区別するかどうかを決めてください。
- v1 には入力を `inputdata/` ではなく Runner がコピーした `raw/` や `nonshared_raw/` から探すテンプレートがあります。v2 ではタイルの入力を `paths.rawfiles` から取ります。
- `job.failed` のコードを v1 と同じにしたい場合は、`@flow(error_code=50, error_message=...)` を付けます。`ProcessingError` と `StructuredError` は付けたコードで置き換わらず、自分のコードを保ちます([エラーコードの指定](/rdetoolkit/migration/api-mapping#error-codes))。
- 形式によって成果物の有無が変わる場合(RDE_VSM では装置と条件によって invoice.json を書きません)は、その条件もリーダーの戻り値で表し、flow で書くかどうかを決めます。

## 関連するページ

- [組込ノードで読み書きする](/rdetoolkit/usage/builtin-nodes): `read_lines`、`save_csv`、`build_meta`、`plot_lines` の引数
- [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping)
- [変換できない入力で明示的に止める](/rdetoolkit/migration/recipes/stop-on-unsupported)
- 公開テンプレートの書き直し: [RDE_SEM](/rdetoolkit/migration/cases/sem)、[RDE_VSM](/rdetoolkit/migration/cases/vsm)、[RDE_XPS](/rdetoolkit/migration/cases/xps)
