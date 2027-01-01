---
title: "RDE_XRD: turning per-region state into values passed between nodes"
slug: migration/cases/xrd
sidebar:
  label: RDE_XRD
---

This case rewrites an X-ray diffraction (XRD) template for v2. The per-region state that v1 kept in instance variables is replaced by node arguments and return values. The implicit mapping in `Meta` and the casting of invoice values also move into explicit nodes. The v1 template is at [nims-mdpf/RDE_XRD](https://github.com/nims-mdpf/RDE_XRD).

:::caution[Check the source repository first]
This page rewrites the template at commit [`e691a42`](https://github.com/nims-mdpf/RDE_XRD/tree/e691a42dbc8f65387772561ecdddc852f1e1dff6) (2026-08-25) of [nims-mdpf/RDE_XRD](https://github.com/nims-mdpf/RDE_XRD), and stays at that point in time. Once the source repository supports v2, use that repository instead of this page. When you migrate the template, always check the latest state of the source repository first.
:::

:::note[Recorded version and later fixes]
The comparison used rdetoolkit 1.7.1 for v1 and a 2.0.0rc1-series pre-release for v2. After the record, the default indent of `save_meta`, the margin options of `save_figure` / `plot_lines`, and documentation of the `build_meta` mapping were added ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). In addition, `set_custom_fields`, which casts invoice custom values with the schema, was added ([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603)). The body is written to match these, and the comparison results are shown as recorded. The comparison was not rerun.
:::

## About this template

- The target is X-ray diffraction measurement data. `xrd.manufacturer` in `tasksupport/rdeconfig.yaml` selects the variant.
  - `rigaku`: `.ras` (up to 2 regions), `.rasx` (zip format), `.TXT` (tab-separated / space-separated).
  - `bruker`: `.uxd`.
- Modes: invoice mode (`extended_mode` is commented out) and magic variables. In SmartTable, it searches for and registers RDE samples only when an API token is available.
- v1 structure: about 2900 lines.
  - `main.py` calls `workflows.run(custom_dataset_function=datasets_process.dataset)`.
  - `datasets_process.py`, `dynamic_factory.py`, and `sample_api_client.py` sit directly in the container.
  - The per-format readers and handlers are in `file_formats/`.
- What this case teaches:
  - Replacing the per-region state that v1 kept in instance variables (accumulated metadata, file name numbering) with values passed between nodes.
  - Carrying over the `originalName` mapping in `Meta` and the casting of invoice values with the schema.
  - Choosing between the built-in `plot_lines` and custom figures / plotly HTML.

## Inventory of the v1 processing

| Step | v1 code | Output | Conditions and errors |
|---|---|---|---|
| Select the input and settings | `DynamicFactory.get_config`: picks one file by extension priority (.rasx > .ras > .txt). Reads `rdeconfig.yaml` as YAML. For TXT, detects the delimiter | — | rdeconfig missing or broken: StructuredError |
| Decide the format | `DynamicFactory.get_objects`: picks the reader from the manufacturer and extension, and selects `metadata-def_<maker>_<ext>[_tab\|_space].json` | — | Invalid extension: `Format Error: ...`. Unsupported combination: StructuredError |
| Read | `file_reader.read` returns `(data, meta)` per region | — | rasx root.xml has no measurement conditions: StructuredError |
| CSV | `save_csv` (`to_csv(index=False)`) | `structured/<stem>.csv` (with 2 regions, `<stem>_1.csv`, `<stem>_2.csv`) | 3 or more regions: `illegal region number` |
| rasx members | `save_structured_contents` | `structured/<data file names listed in root.xml>` | Only when the extension is a lowercase `.rasx` |
| Figures | `plot_main` | `main_image/<stem>.png` (linear), `other_image/<stem>_log.png`, `structured/<stem>.html` (plotly, linear figure) | `main_image_setting: log` swaps linear and log. With 2 regions, each region goes to other_image and the overlay goes to main_image |
| Measurement date | `overwrite_invoice_measured_date` casts with `overwrite_invoicefile_for_dpfterm` according to invoice.schema, writes to invoice_org, then copies it to the tile's invoice | `invoice/invoice.json` | Only when the invoice value is empty |
| Metadata | Accumulates `MetaParser.parse` per region and writes with `Meta(metadata_def)`. Adds `main_image_setting` as a repeated value | `meta/metadata.json` (variable rows) | — |
| SmartTable | `overwrite_invoice_if_needed` searches for and registers the sample through the RDE API | `sample` in the invoice | Only when `fsmarttable*.csv` exists and an API token is available |
| Runner | — | `nonshared_raw/`, `thumbnail/`, magic variables | — |
| Overall | `@catch_exception_with_message()` with no arguments | `job.failed` | Default ErrorCode 1 |

## Design in v2

The shape of the flow:

```text
workflows.run(flow=pipeline, exit_on_failure=True)
└─ pipeline(paths, out, config)   @flow(error_code=1)
     select_measurement_file(paths.rawfiles) → xrd_settings(config.custom) [→ with_txt_settings]
     → resolve_format → read_json(metadef) → read_regions
     for each region:
       merge_meta(region_meta) → save_csv → [save_rasx_members] → plot_lines / save_plotly_html
       → measured_date_value → cast_invoice_custom → set_invoice_custom
     → save_invoice(if changed) → with_main_image_setting → map_metadef_keys
     → build_meta(..., repeated=...) → save_meta
     → [SmartTable: smarttable_sample → save_invoice]
     → [2 regions: save_overlay_plot → save_figure]
```

- The package is `xrd_native/`.
  - `formats.py`: per-format parsing. Pure functions.
  - `rasx_schema.py`: the XML schema carried over from v1.
  - `sample_api.py`: the sample API.
  - `nodes.py`, `pipeline.py`.
- Built-in nodes: `read_text`, `read_json`, `save_csv`, `save_text`, `plot_lines`, `save_figure`, `build_meta`, `save_meta`, `save_invoice`.
- There are 17 custom nodes. The main ones:
  - `select_measurement_file`: picks the input by extension priority.
  - `resolve_format`: decides the reader type, the metadata-def name, and the figure scale.
  - `merge_meta`: v1's per-region accumulation. Constants are overwritten, and repeated values are appended.
  - `region_file_name`: reproduces v1's `_1` / `_2` numbering and `illegal region number`.
  - `save_rasx_members`.
  - `save_plotly_html`.
  - `save_overlay_plot`: the overlay of 2 regions.
  - `cast_invoice_custom`: casting with invoice.schema.
  - `map_metadef_keys`: makes v1's key mapping in `Meta` explicit.
  - `smarttable_sample`: a port of the sample API.
- ProcessingTemplate is not used. The single flow only has a few branches by format, and there are no sibling templates that share a skeleton. A plain `@flow` was enough.
- Error codes: v1 uses a decorator with no arguments (ErrorCode 1), so this became `@flow(error_code=1)`.

## Replacement map

| v1 | v2 | Notes |
|---|---|---|
| `workflows.run(custom_dataset_function=datasets_process.dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | — |
| `@catch_exception_with_message()` | `@flow(error_code=1)` | — |
| Sort `resource_paths.rawfiles` by priority | `select_measurement_file(paths.rawfiles)` | — |
| `yaml.safe_load(rdeconfig.yaml)["xrd"]` | `config.custom["xrd"]` | — |
| Custom encoding detection | `read_text(path)` | Shares the same detection rules as v1 |
| `dataframe.to_csv(struct/<stem>.csv, index=False)` | `save_csv(data, out, name)` | The default is `index=False` |
| Write the rasx members to `struct/` | `save_text(..., out, name, kind="struct")` | — |
| `plt.subplots()` + `fig.savefig()` | `plot_lines(df, out, name, x=, y=, title=, yscale=, legend=False, figsize=(6.4, 4.8), dpi=100, kind=)` | Matches v1's matplotlib defaults |
| Overlay of 2 regions | Custom `Figure` + `save_figure(fig, out, name, kind="main_image")` | The recorded version of `plot_lines` accepted only one DataFrame. Now it accepts a list of data frames ([#626](https://github.com/nims-mdpf/rdetoolkit/issues/626)) |
| Write `px.line(...).to_html()` to a file | Custom node `save_plotly_html` + `save_text` | The recorded version had no built-in node for interactive graphs. Now there is `save_html_figure` ([#625](https://github.com/nims-mdpf/rdetoolkit/issues/625)) |
| `overwrite_invoicefile_for_dpfterm` + `InvoiceFile(invoice_org).overwrite(...)` | `cast_invoice_custom` → `set_invoice_custom` → `save_invoice(obj, out)` | Writes only to the tile's invoice (see "Pitfalls") |
| `Meta(metadata_def)` + `assign_vals` + `writefile` | `build_meta(map_metadef_keys(const, metadef), metadef_path, repeated=...)` + `save_meta` | — |

Imports used in the excerpts (only the rdetoolkit names are shown. `measured_date_value`, `cast_invoice_custom`, and `set_invoice_custom` are custom nodes in the rewrite's `xrd_native/`):

```python
from pathlib import Path

import pandas as pd
import plotly.express as px

from rdetoolkit import node
from rdetoolkit.nodes import read_json, save_invoice, save_text
from rdetoolkit.types import OutputContext
```

Writing the measurement date (before / after):

```python
# v1 file_formats/file.py  BaseInvoiceWriter.overwrite_invoice_measured_date
invoice_obj = readf_json(resource_paths.invoice_org)
update_invoice_term_info = self._get_update_mesurement_date_dpf_metadata(
    suffix, invoice_obj, const_meta, repeat_meta,
)
if update_invoice_term_info:
    overwrite_invoicefile_for_dpfterm(
        invoice_obj,
        resource_paths.invoice_org,
        resource_paths.invoice_schema_json,
        update_invoice_term_info,
    )
    invoice_org_obj = InvoiceFile(resource_paths.invoice_org)
    invoice_org_obj.overwrite(resource_paths.invoice.joinpath("invoice.json"))
```

```python
# v2 xrd_native/pipeline.py (inside and after the region loop)
invoice_obj = read_json(paths.invoice_org)
invoice_schema = read_json(paths.tasksupport / INVOICE_SCHEMA)
...
    date_value = measured_date_value(spec.suffix, invoice_obj, values)
    if date_value is not None:
        casted = cast_invoice_custom(date_value, MEASURED_DATE_KEY, invoice_schema)
        invoice_obj = set_invoice_custom(invoice_obj, MEASURED_DATE_KEY, casted)
        invoice_changed = True
if invoice_changed:
    save_invoice(invoice_obj, out)
```

plotly HTML (before / after):

```python
# v1 file_formats/file.py  BaseGraphPlotter._to_html
fig = px.line(data, x=col_x, y=col_y)
with open(htmlpath, "w") as f:
    f.write(fig.to_html(include_plotlyjs="cdn"))
```

```python
# v2 xrd_native/nodes.py
@node(id="xrd_native.save_plotly_html")
def save_plotly_html(data: pd.DataFrame, out: OutputContext, filename: str) -> Path:
    col = data.columns
    html = px.line(data, x=col[0], y=col[1]).to_html(include_plotlyjs="cdn")
    return save_text(html, out, filename, kind="struct")
```

## Rewrite steps

1. Inventory: read the v1 code and built the inventory table. Ran it on v2 through the v1 entry point unchanged, and compared it with the v1 (1.7.1) output. Everything except the HTML matched. The HTML difference is explained in "Verification".
2. Package creation: created `xrd_native/`, which does not import v1's `file_formats/` or the top-level modules.
   - The per-format parsing (ras, rasx, TXT, uxd) moved into pure functions in `formats.py`.
   - The rasx XML schema was carried over from v1 (194 lines).
3. Nodes:
   - v1 kept state in instance variables: the metadata accumulated on `self` across regions, the number of regions, and the file name numbering.
   - These became `merge_meta`, which returns a new value, and `region_file_name(stem, suffix, index, count)`.
4. main.py: reduced to `workflows.run(flow=pipeline, exit_on_failure=True)`.
5. Tests: 25 tests pass, made up of per-node unit tests (`rdetoolkit.testing.make_output_context`) and 2 tests that run through the Runner. The 2 tests cover the path where uxd writes the measurement date, and ErrorCode 1 for a broken rasx. `rdetoolkit nodes lint` reported 0 violations.
6. Comparison: compared 5 cases with the v1 output (see "Verification").
7. Resolving differences:
   - Metadata keys: when a metadata-def key has no value, `Meta` looks for the value by `originalName`. This mapping, and the source values for units in the `$Key` form, are built explicitly in `map_metadef_keys`.
   - Figure size: passed v1's `plt.subplots()` defaults (6.4×4.8 inches, 100 dpi) to `plot_lines`.
   - Measurement date: cast according to `format: date` in invoice.schema, giving the same value as v1.

## Pitfalls

- The implicit mapping in `Meta`: v1's `rde2util.Meta` looks up a value by the `originalName` name when a metadata-def key has no value.
  - In the recorded version, the similar mapping in `build_meta` was not documented, and its precedence sometimes differed from v1. So the value dictionary was rebuilt with metadata-def keys in `map_metadef_keys` before being passed to `build_meta`.
  - The current `build_meta` is documented to use the same rule as v1's `Meta.assign_vals` by default (`match="both"`). It looks at the definition key first, and looks at `originalName` only when that key is not in the input. `match="key"` / `"original_name"` selects the rule ([#598](https://github.com/nims-mdpf/rdetoolkit/issues/598)). Whether `map_metadef_keys` can now be skipped has not been checked.
- Casting invoice values: v1's `overwrite_invoicefile_for_dpfterm` cast values by the type and format in invoice.schema. The recorded version had no public API to cast invoice custom values with the schema. So a custom node `cast_invoice_custom` was written (it formats `date` / `date-time` / `time` with dateutil).
  - After the record, the built-in node `set_custom_fields` was added ([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603)). It formats string dates with the same dateutil conversion as v1's `castval`. The comparison has not been rerun with `cast_invoice_custom` replaced by `set_custom_fields`.
- Writing to invoice_org: v1 wrote the measurement date into invoice_org, which the whole run uses, then copied it to the tile's invoice. v2 treats `paths.invoice_org` as read-only and writes only to the tile's invoice with `save_invoice(obj, out)`.
  - In invoice mode the result is the same.
  - In MultiDataTile and ExcelInvoice, v1 carries the first tile's date over to later tiles. This rewrite does not reproduce that (there is no comparison case). After the record, writing to the run-wide invoice was documented as a usage v2 does not support (#603, [Cases where results differ from v1](/rdetoolkit/en/migration/differences)).
- Overlaying 2 regions: the recorded version of `plot_lines` accepted only one DataFrame. To overlay 2 regions with different x values, the rewrite built a custom `matplotlib.figure.Figure` and saved it with `save_figure`. After the record, `plot_lines` started to accept a list of data frames (#626). Comparisons with it swapped in were not rerun.
- How figures look: `plot_lines` has no option for the axis format v1 used (`ScalarFormatter(useMathText=True)`) or for fonts. So the figures do not match v1 pixel for pixel, and they were compared by image name.
  - In the recorded version, `save_figure` / `plot_lines` were fixed at `bbox_inches="tight"`. Now `bbox_inches` / `pad_inches` can be set, and `bbox_inches=None` writes the whole figure, like v1's `fig.savefig(path)` ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). The axis format difference remains.
- Encoding: `read_text` uses the same detection rules as v1. The template's `test.TXT` contains Japanese headers, but both v1 and v2 detect it as ISO-8859-15. The result is the same as v1, including the garbled characters in the metadata.
- Paths in error messages: the paths v2 passes to the flow are relative to the current directory, so the paths in messages are the same as v1 (fixed in [#567](https://github.com/nims-mdpf/rdetoolkit/issues/567)).
- `@flow(error_code=1)`: a `StructuredError` raised in the body keeps its own code, and other exceptions become 1. This is the same handling as v1's decorator with no arguments (at the time of the record, the inner code was also replaced with 1, but this was fixed in [#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)). In this template the inner code is also 1, so the result is the same either way.
- Reproducing the original template's behavior (all reproduced to match v1):
  - rasx members are saved only when the extension is exactly `.rasx` (not for `.RASX`).
  - For uxd timestamps, a time with no time zone is converted to UTC from the container's local time zone. So depending on the execution environment, the date can shift by one day.
  - `filename_mapping_rule: true` is never called in v1, so it has no effect.

## Verification

The comparison baseline is the output of v1 (rdetoolkit 1.7.1) for the same input. The items compared were:

- The file set
- `invoice.json`
- `metadata.json` (including unit and variable)
- The CSVs and rasx members in `structured/`
- The image names
- The ErrorCode in `job.failed`

The inputs were the test data bundled with the template.

- `test.ras`, `test.rasx`, `test.TXT`, `test.uxd`, and `test_empty.rasx` in `container/tests/inputdata/`
- The invoice is `tryout/invoice_sample.json`
- The tasksupport is `template/<maker>/tasksupport`

| Case | Input | Result |
|---|---|---|
| ras | rigaku, test.ras (1 region), invoice as in the sample | Match (except the HTML) |
| rasx_magic | rigaku, test.rasx, `dataName="${filename}"`, `sample.names=[""]` | Match (except the HTML). The rasx members match byte for byte |
| txt | rigaku, test.TXT (tab-separated) | Match (except the HTML) |
| uxd_nodate | bruker, test.uxd, invoice with the measurement date set to null | Match (except the HTML). The measurement date 2018-08-26 is written |
| fail_empty_rasx | The bundled invalid test_empty.rasx | Match (ErrorCode 1. The relative path in the message is also the same) |

- Details of the matches:
  - The CSVs and invoice.json matched byte for byte.
  - metadata.json matched as JSON. This is because the recorded version's `save_meta` wrote with 2 spaces and v1 wrote with 4 spaces. The current `save_meta` writes 4 spaces by default, so it is expected to match byte for byte as well, but this was not rerun.
  - The image names matched.
- The HTML difference (a property of the template):
  - `structured/<stem>.html` changes on every run, because plotly assigns a random div id (UUID) each time. Two runs of v1 also differ from each other.
  - So it is not a difference from v2. After normalizing the UUIDs, it matched v1, so it was judged a match.
  - To get the same HTML every time, pass a fixed id to plotly's `to_html(..., div_id=...)` in the template. This rewrite keeps the same output as v1, so it does not change this.
  - The built-in node `save_html_figure` (#625), added after the record, uses a fixed id derived from the file name, so it writes the same HTML every time. Its id differs from the v1 output.
- Running on v2 through the v1 entry point unchanged gave the same results (matches except the HTML).
- The only accepted difference is the plotly div id.
- Not verified (no samples):
  - .ras with 2 regions, `main_image_setting: log`, space-separated TXT.
  - MultiDataTile / ExcelInvoice.
  - SmartTable (needs `fsmarttable*.csv` and an API token).
  - For 2 regions and log, inputs made by modifying the bundled data were confirmed, for reference, to give the same output as v1. These are not formal comparison cases.

## Applying this to other templates

- Turn the state that v1 classes kept in instance variables (accumulation across regions, numbering) into node arguments and return values. Tests become easier to write, and you can compare node by node.
- For templates that used `rde2util.Meta`, check whether they rely on the implicit mapping through `originalName` or `$Key` units. If they do, check whether the `match=` rule of `build_meta` agrees with it. If it does not, build the value dictionary with metadata-def keys before passing it.
- When modifying the invoice, read `paths.invoice_org`, edit a copy, and write it with `save_invoice(obj, out)`. If v1 wrote to invoice_org, the carry-over behavior in MultiDataTile changes.
- Draw figures with the built-in `plot_lines` where it is enough, and draw overlays or special axes with a custom Figure and `save_figure`. Save both through `out`.
- For output that changes on every run (plotly HTML and the like), check before comparing whether two v1 runs also differ. If they do, treat it as a property of the template.
