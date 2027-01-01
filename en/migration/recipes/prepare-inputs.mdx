---
title: Rework the input before mode detection
slug: migration/recipes/prepare-inputs
sidebar:
  label: Input preprocessing
---

## What you want to do

Register the records in one Excel workbook as separate data tiles, one per row. The Runner cuts tiles by input file, so the workbook has to be split into one file per row before the mode is detected. The split files are intermediates and are not kept as raw data. RDE_ELN has this shape.

## The v1 shape

The v1 template split the workbook in `main.py` before calling `run()`. Inside the dataset function, it moved each row file to `meta/` and deleted the raw copy the Runner had made.

{/* no-test: excerpt of the v1 shape */}
```python
divider = ExcelDivider(file_path=Path("data/inputdata"), output_dir=Path("data"))
divider.divide()
rdetoolkit.workflows.run(custom_dataset_function=datasets_process.dataset)
```

## The v2 flow

To make each row a tile, the setting selects MultiDataTile.

{/* test: prepare-inputs-config */}
```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: MultiDataTile
```

The workbook has a sheet named `data` whose first row holds the headings. `metadata-def.json` defines `sample_name` and `temperature`, the same names as the headings.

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

When `notebook.xlsx` with two data rows is uploaded, `prepare=` writes `notebook_row001.json` and `notebook_row002.json` to `inputdata/`. The Runner makes three tiles from these three files.

- The workbook's tile (directly under the data root) keeps `nonshared_raw/notebook.xlsx`.
- Each row's tile (`divided/0001`, `divided/0002`) gets a `meta/metadata.json` built from the row's values. `remove_raw_copy` removes the raw copy of the row file.

The flow is built on three points:

- Declare the input rework with `@flow(prepare=...)`. The Runner calls it once, after reading the configuration and before detecting the mode, so the reworked files decide the tiles whether you run `python main.py` or `rdetoolkit run main:pipeline`.
- The prepare function is an ordinary function, `(inputdata: Path, config: RdeConfig) -> None`. It can call built-in nodes such as `read_excel`.
- The row files are intermediates, so after writing the metadata the flow takes them out of the raw copies with `remove_raw_copy`.

## Notes

- On a rerun and with `rdetoolkit repro`, the function is called again on the inputs it already reworked. It also runs with `--validate-only`. Write it so that calling it again gives the same result, by overwriting files with the same names. The example only reads `*.xlsx`, so it never reads its own row files.
- A preprocessing step that v1's `main.py` called before `run()` wrote no `job.failed` when it failed. A `prepare=` failure happens inside the Runner, so it is written to `job.failed`. The flow's `error_code` / `error_message` apply to preprocessing failures as well.
- `remove_raw_copy` only removes the files the Runner copied to `raw/` and `nonshared_raw/`. There is no API that deletes files in `inputdata/`. v1 moved the row files to `meta/`, so they also disappeared from `inputdata/`.
- RDE_ELN wrote the row values to metadata.json as they were, without `metadata-def.json`. `build_meta` drops columns that are not defined and adds type conversion and units. To keep the v1 content, build `Metadata(custom=..., variable=...)` directly and pass it to `save_meta`.
- Pass `list(range(n))`, not `range(n)`, to the `usecols` of `read_excel`. Reading with `dtype=str` leaves empty cells as NaN, so the example keeps only string values.
- Only flows that the Runner runs get their preprocessing called. It is not called when a test calls the flow directly, or for the `prepare` of a flow called from inside another flow.

## Related pages

- [`@node` and `@flow`](/rdetoolkit/en/concepts/node-and-flow#declare-input-preprocessing): how `prepare=` works
- [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping#prepare-inputs-before-the-run-prepare)
- [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes#replacing-the-raw-copies): arguments of `remove_raw_copy`
- Rewriting the public templates: [RDE_ELN](/rdetoolkit/en/migration/cases/eln)
