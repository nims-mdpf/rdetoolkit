---
title: Write CSV, metadata and graphs from measurement data
slug: migration/recipes/measurement-outputs
sidebar:
  label: CSV, metadata and graphs
---

## What you want to do

Read a text measurement file that an instrument wrote, and produce the artifacts below. This is the most common shape of a structuring process with analysis. RDE_XRD and RDE_SAXS have this shape.

- Write the table of measured values as a CSV in `structured/`
- Write the header values to `meta/metadata.json` as `metadata-def.json` defines them
- Plot the measured values as the main image and as another image with a log axis
- If the invoice's measurement date is empty, fill it with the date in the file

## The v1 shape

The v1 templates split reading, metadata, graphs and the invoice into separate classes and accumulated per-region values in instance variables. They assigned the metadata to `rde2util.Meta`, and wrote the measurement date to the run-wide `invoice_org` before copying it to the tile's invoice.

{/* no-test: excerpt of the v1 shape */}
```python
meta = Meta(metadef_path)
meta.assign_vals(const_meta)
meta.writefile(resource_paths.meta / "metadata.json")
fig, ax = plt.subplots()
ax.plot(data[col_x], data[col_y])
fig.savefig(resource_paths.main_image / f"{stem}.png")
overwrite_invoicefile_for_dpfterm(invoice_obj, resource_paths.invoice_org, resource_paths.invoice_schema_json, update)
```

## The v2 flow

The input has `*KEY "value"` header lines and two numeric columns between `*DATA_START` and `*DATA_END`.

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

In `metadata-def.json`, `originalName` holds the header name used in the file. When `build_meta` does not find a value under the definition key, it looks it up by `originalName`.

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

The `custom` section of `invoice.schema.json` defines `measured_date` (`string`, format `date`).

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

With `sample01.ras` as input, the flow writes these files:

- `structured/sample01.csv` (two columns, `two_theta,intensity`)
- `meta/metadata.json` (`sample_name` is `alpha`, `tube_voltage` is `40` with the unit `kV`). `DATE` is not defined, so it is left out.
- `main_image/sample01.png` and `other_image/sample01_log.png`
- `invoice/invoice.json` (updated to `2023-07-19` only when `custom.measured_date` was empty)

The flow is built on three points:

- Only `read_scan` depends on the file format. Values travel through arguments and return values, so no state builds up in instance variables as in v1.
- `originalName` in `metadata-def.json` maps the names for the metadata. You do not need code of your own that rebuilds the value dictionary with definition keys.
- `set_custom_fields` fits an invoice value to the type and format in `invoice.schema.json`, and `save_invoice` writes it. `2023/07/19` becomes `2023-07-19` to match format `date`.

## Notes

- The default of `build_meta` (`match="both"`) follows the same rule as v1's `Meta.assign_vals`. It looks up the definition key first, and uses `originalName` only when the definition key is not in the value dictionary. `match=` changes the rule.
- `save_invoice` writes only the tile's invoice. v1 wrote the measurement date to the run-wide `invoice_org`, so in MultiDataTile and ExcelInvoice the first tile's date carried over to later tiles. v2 does not support writing to `invoice_org` ([Cases where results differ from v1](/rdetoolkit/en/migration/differences)). Work out per-tile values in that tile's flow.
- `plot_lines` and `save_figure` default to `dpi=150` and `bbox_inches="tight"`. For an image the same size as v1's `fig.savefig(path)`, pass `dpi=100, bbox_inches=None`. `plot_lines` cannot set the tick format or the fonts, so to match v1 pixel for pixel, build a `Figure` yourself and save it with `save_figure`.
- To overlay several regions in one image, pass a list of data frames to `plot_lines`. Their x values and lengths may differ.
- To also keep an interactive graph (plotly HTML), use `save_html_figure`. The div id comes from the file name, so the file is the same on every run. It does not match the output of v1's `plotly.offline.plot` byte for byte.
- `read_lines` detects the encoding with the same rule as v1. A short, mostly ASCII Shift_JIS file can be detected as another encoding, so pass `encoding="cp932"` for such files.

## Related pages

- [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes): arguments of `save_csv`, `build_meta`, `plot_lines` and `set_custom_fields`
- [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping): replacing `rde2util.Meta` and `castval`
- Rewriting the public templates: [RDE_XRD](/rdetoolkit/en/migration/cases/xrd), [RDE_SAXS](/rdetoolkit/en/migration/cases/saxs)
