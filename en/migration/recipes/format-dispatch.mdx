---
title: Handle several instrument formats in one template
slug: migration/recipes/format-dispatch
sidebar:
  label: Format dispatch
---

## What you want to do

One template accepts the formats of several instrument vendors. A setting in `tasksupport/rdeconfig.yaml` selects the format to read. After reading, every format goes through the same steps that write the CSV, the metadata and the graph. RDE_SEM, RDE_VSM and RDE_XPS have this shape.

## The v1 shape

In the v1 templates, a factory read `rdeconfig.yaml` itself and built a set of reader, metadata and graph classes for the vendor value. The dataset function then called that set in order.

{/* no-test: excerpt of the v1 shape */}
```python
@catch_exception_with_message(error_message="ERROR: failed in data processing", error_code=50)
def dataset(srcpaths, resource_paths):
    config = SemFactory.get_config(srcpaths.tasksupport)
    module = SemFactory.get_objects(srcpaths.tasksupport, config)
    invoice_obj, exif_obj, meta, tif_file = module.file_reader.read(srcpaths, resource_paths)
    module.meta_parser.save_meta(...)
```

## The v2 flow

The example uses two magnetometry formats. As in v1, the template's own setting goes in a top-level section of `rdeconfig.yaml`.

{/* test: format-dispatch-config */}
```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_thumbnail_image: true
vsm:
  manufacturer: mpms
```

An `mpms` file has header lines up to the `[Data]` line, followed by a CSV table with a heading row.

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

A `lakeshore` file has header lines up to the `***DATA***` line, followed by two whitespace-separated columns.

{/* test: format-dispatch-lakeshore-input */}
```text title="run2.txt"
Sample: beta
Temperature (K): 10
***DATA***
-1000 -0.41
0 0.00
1000 0.42
```

The flow is below. `metadata-def.json` defines `sample_name` and `temperature`.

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

With `run1.dat` as input, the flow writes `structured/run1.csv`, `meta/metadata.json` and `main_image/run1.png`, and the Runner makes `thumbnail/run1.png`. With `manufacturer` set to `lakeshore` and `run2.txt` as input, the artifacts have the same shape.

The flow is built on three points:

- Only reading differs between formats. Every reader returns values of the same shape (a `DataFrame` with the curve and a dictionary of metadata values), and the flow writes the outputs once.
- A dictionary from the vendor value to the reader replaces the factory classes. To add a format, write one reader and add one line to the dictionary.
- When the setting and the uploaded file do not match, the flow writes nothing and stops with a `ProcessingError`, which is [E3007](/rdetoolkit/en/reference/error-catalog#e3007). The `remediation` says what to do.

## Notes

- The Runner passes the template's own section (`vsm:` here) as `config.custom["vsm"]`. You do not read `rdeconfig.yaml` yourself as in v1. In a v2-style `rdeconfig.yaml` at the project root, put the section under `custom:` ([Template-specific settings](/rdetoolkit/en/migration/api-mapping#template-specific-settings)).
- Some v1 factories lowercased the value to dispatch and then checked the original value again (RDE_SEM rejects `TIFF_EXIF`). Decide whether the lookup is case-sensitive before you look up the dictionary.
- Some v1 templates looked for the input in the Runner's copies under `raw/` or `nonshared_raw/` rather than in `inputdata/`. In v2, take the tile's input from `paths.rawfiles`.
- To keep the `job.failed` code of v1, add `@flow(error_code=50, error_message=...)`. `ProcessingError` and `StructuredError` keep their own code instead of the one you set ([Specifying error codes](/rdetoolkit/en/migration/api-mapping#error-codes)).
- If the set of artifacts depends on the format (RDE_VSM does not write invoice.json for some instruments and conditions), express that condition in the reader's return value too, and let the flow decide whether to write.

## Related pages

- [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes): arguments of `read_lines`, `save_csv`, `build_meta` and `plot_lines`
- [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping)
- [Stop explicitly on input you cannot convert](/rdetoolkit/en/migration/recipes/stop-on-unsupported)
- Rewriting the public templates: [RDE_SEM](/rdetoolkit/en/migration/cases/sem), [RDE_VSM](/rdetoolkit/en/migration/cases/vsm), [RDE_XPS](/rdetoolkit/en/migration/cases/xps)
