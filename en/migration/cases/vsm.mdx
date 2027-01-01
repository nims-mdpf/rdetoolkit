---
title: "RDE_VSM: replacing a factory and a class hierarchy with branches"
slug: migration/cases/vsm
sidebar:
  label: RDE_VSM
---

This case rewrites a magnetization measurement (VSM) template for v2. The per-instrument factory and class hierarchy are split into `if` branches inside `@flow` and small `@node` functions. The conditions for updating the invoice are carried over as they are, including "the cases where v1 did not write invoice.json". The v1 template is at [nims-mdpf/RDE_VSM](https://github.com/nims-mdpf/RDE_VSM).

:::caution[Check the source repository first]
This page rewrites the template at commit [`78637d0`](https://github.com/nims-mdpf/RDE_VSM/tree/78637d05f3fc4bfc75429529a698b45bfde32a52) (2026-08-25) of [nims-mdpf/RDE_VSM](https://github.com/nims-mdpf/RDE_VSM), and stays at that point in time. Once the source repository supports v2, use that repository instead of this page. When you migrate the template, always check the latest state of the source repository first.
:::

:::warning[Verified scope]
Only the MPMS format (`.dat`) was compared against the v1 output. The input came from another, non-public template. LakeShore (`.txt`) and TAMAKAWA (`.vsm`) were checked only for reference with synthesized inputs, and are not part of the recorded comparison.
:::

:::note[Recorded version and later fixes]
The comparison used rdetoolkit 1.7.1 for v1 and a 2.0.0rc1-series pre-release for v2. After the record, the default indent of `save_meta`, the margin options of `save_figure`, the documentation of the `build_meta` mapping, and `{error}` in `error_message` were added ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)), and `@flow(error_code=)` stopped overwriting a `StructuredError` raised in the body ([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)). The body of this page is written to match, and the comparison results are shown as recorded. The comparison was not rerun.
:::

## About this template

- Target data: M-H (hysteresis) curves from magnetization measurements. Each instrument has a different input format, and `vsm.manufacturer` in `tasksupport/rdeconfig.yaml` switches the reading logic.
  - `mpms`: `.dat`. The file name rule is `<instrument>_<sample name (including the fabrication date)>_<type>_<name>.dat`.
  - `LakeShore`: `.txt`. Everything up to the `***DATA***` line is the header.
  - `TAMAKAWA`: `.vsm`. Read after guessing the character encoding. If `filename_mapping_rule.txt` exists, sample information is taken from the file name.
- Supported modes: the three tasksupport folders (`templates/{mpms,LakeShore,TAMAKAWA}/tasksupport`) all use MultiDataTile (one file per tile). They use `magic_variable` and `save_thumbnail_image`.
- Outputs:
  - Three CSV files in `structured/` (`<stem>_param.csv`, `<stem>_raw.csv`, `<stem>.csv`)
  - `meta/metadata.json`
  - `invoice/invoice.json` (the conditions for writing it differ by instrument)
  - Graphs of the measured curve and the corrected curve
- v1 structure: about 1970 lines in total.
  - `main.py` (5 lines)
  - `modules/datasets_process.py` (101 lines, the `dataset()` callback)
  - `modules_vsm/` (1864 lines: the factory, per-instrument FileReader / MetaParser, structuring process, graphs)
- v2 structure: the package `vsm_v2/` (797 lines) and `main.py` (7 lines). The tests are 470 lines.
- What this case teaches:
  - Splitting v1 code that switches instruments with a factory and a class hierarchy into `if` branches inside `@flow` and small `@node` functions.
  - Building a CSV format that the built-in nodes at the time of the record could not produce (every field quoted, CRLF; [#599](https://github.com/nims-mdpf/rdetoolkit/issues/599)) as text and saving it with `save_text`.
  - Carrying over the conditions for updating the invoice as they are, including "the cases where v1 did not write invoice.json".
  - Working out what can be verified for a template whose repository has no measurement data.

## Inventory of the v1 processing

| Step | v1 code | Output | Conditions and errors |
|---|---|---|---|
| Load settings | `VsmFactory.get_config` (reads `rdeconfig.yaml` in tasksupport itself with `yaml.safe_load`) | The `vsm` section (manufacturer, main_image_settings, plot_bs_curve / plot_ms_curve) | StructuredError if the file is missing or unreadable |
| Check the extension | `VsmFactory.get_objects` | — | Only `.dat` for mpms, `.txt` for LakeShore, and `.vsm` for TAMAKAWA. Anything else: `Format Error: Input data extension is incorrect` |
| Read | Per-instrument `FileReader.read` | Header dictionary, data table, file name tokens | mpms: `Unknown filename pattern(...)` if the file name does not have 4 tokens or the sample name has no date |
| Identify columns | `identify_columns` | Field column, moment column, DC moment column | If the last row of the moment column is NaN, the DC moment column is used |
| Read the invoice | `read_invoice(resource_paths.invoice_org)` | Invoice dictionary | — |
| Structured CSV | `StructuredDataProcesser.to_csv_3types` | `<stem>_param.csv`, `<stem>_raw.csv`, `<stem>.csv` | `_param.csv` is output only when `custom.feature_acquisition` is true. Hampel filter, linear regression on the top 20 % of the high-field side, Bs / Ms / Br / Hc |
| metadata.json | `MetaParser.parse` → `Meta.assign_vals` (twice: constants and derived values) | `meta/metadata.json` | Values are strings. Empty strings are not registered |
| invoice.json | `FileReader.overwrite_invoice` | `invoice/invoice.json` | mpms always writes it. LakeShore writes it only when it filled in the date from `Start Time`. TAMAKAWA writes it only when there is a rule file or a `date` |
| Graphs | `GraphPlotter.plot_corrected_original` | `other_image/<stem>_raw.png`, `<stem>_ms.png` / `<stem>_bs.png` | The side chosen by `main_image_settings` goes to main_image, and the other to other_image |
| Runner processing | rdetoolkit | Copy to nonshared_raw, thumbnails, `${filename}` substitution, copying feature values into the description | — |
| Errors | `@catch_exception_with_message()` (no arguments) | `job.failed` | Every exception in the body gives ErrorCode 1. The message is `Error: <exception text>` |

The inventory found the following v1-specific behaviors. Each was reproduced as the original template's behavior.

- Subtracting the background slope happens when `spike_removal` is true, not `background_removal`. `background_removal` only affects the y range of the graph.
- Parsing `SAMPLE_SIZE` on the structured side has no try/except (the metadata side does). So if the value is not a number, the whole run fails.

## Design in v2

The shape of the flow:

```text
main.py: workflows.run(flow=pipeline, exit_on_failure=True)
└ pipeline(paths, out, config)        @flow(error_code=1)   called by the Runner once per tile
   ├ check_extension
   ├ mpms     : read_text + mpms_filename_tokens   → parse_mpms_dat
   │ LakeShore: read_text                          → parse_lakeshore_txt
   │ TAMAKAWA : (tamakawa_filename_tokens) + read_text_chardet → parse_tamakawa_vsm
   ├ identify_columns, read_json(paths.invoice_org)
   ├ moment_column → fit_hysteresis → structured_sample_size → characteristic_values
   │   └ save_text(_param.csv) / save_csv(_raw.csv) / save_csv(<stem>.csv)
   ├ header_meta + derived_meta → metadef_values → build_meta → save_meta
   ├ updated_invoice → save_invoice unless None
   └ figure_original, curve_plan → figure_corrected → save_png(save_figure)
Runner: nonshared_raw, thumbnails, ${filename}, feature values in the description (done by the Runner, as in v1)
```

Built-in nodes: `read_text`, `read_json` (invoice_org and metadata-def), `save_text` (`_param.csv`), `save_csv` (`_raw.csv`, `<stem>.csv`), `build_meta` + `save_meta`, `save_invoice`, `save_figure` (used inside `save_png`).

There are 26 custom nodes.

- `formats.py`: extension check, file name tokens, the three per-instrument parsers, reading with chardet, column identification.
- `analysis.py`:
  - Selecting the moment column
  - Hysteresis analysis (Hampel, regression, Bs / Ms / Br / Hc)
  - Flattening the header, sample dimensions, characteristic values
  - The text of `_param.csv`
  - The three tables for the CSV files
- `records.py`: header-derived metadata, sample dimensions, derived metadata (per instrument), explicit mapping to metadata-def keys, invoice update.
- `graphs.py`: the measured curve, the corrected curve, which curve goes to which kind, saving PNGs.

ProcessingTemplate is not used. There is a single processing skeleton, and the instruments differ only in reading and in the conditions for updating the invoice. So `if` inside `@flow` is enough.

Error codes: v1 used `@catch_exception_with_message()` with no arguments, so everything is ErrorCode 1. v2 uses `@flow(error_code=1)`. An inner `StructuredError` also has code 1, so how `@flow` treats the inner code does not show up in the result (the issue where it was overwritten at the time of the record, [#589](https://github.com/nims-mdpf/rdetoolkit/issues/589), has since been fixed).

## Replacement map

| v1 | v2 | Notes |
|---|---|---|
| `workflows.run(custom_dataset_function=datasets_process.dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | Exits with 1 on failure |
| `@catch_exception_with_message()` | `@flow(error_code=1)` | The message gets no `Error: ` prefix |
| `dataset(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath)` | `pipeline(paths: InputPaths, out: OutputContext, config: RdeConfig)` | Arguments are injected by type annotation |
| `resource_paths.rawfiles[0]`, `srcpaths.tasksupport` | `paths.rawfiles[0]`, `paths.tasksupport` | In MultiDataTile, this is the input of each tile |
| `vsm` from `yaml.safe_load(rdeconfig.yaml)` | `config.custom["vsm"]` | See "Pitfalls" |
| `read_invoice(resource_paths.invoice_org)` | `read_json(paths.invoice_org)` | In MultiDataTile, the original invoice of the whole run |
| `df.to_csv(resource_paths.struct.joinpath(...), index=False)` | `save_csv(table, out, name)` | Byte-identical |
| Write to a file with `csv.writer(..., quoting=csv.QUOTE_NONNUMERIC)` | Build the text and call `save_text(text, out, name)` | At the time of the record, `save_csv` had no quoting / line ending options ([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599)). Now [`quoting=` and `lineterminator=` of `save_csv`](/rdetoolkit/en/usage/builtin-nodes#csv) set them |
| `Meta(metadata-def)` + `assign_vals` | `build_meta(values, metadef_path)` + `save_meta(meta, out)` | The key mapping is made explicit in custom code |
| `overwrite_invoice(..., resource_paths.invoice.joinpath("invoice.json"))` | `updated_invoice(...)` + `save_invoice(invoice, out)` | Returns `None` when v1 would not write it |
| `fig.savefig(path)` + `plt.close(fig)` | `save_figure(fig, out, name, kind=kind, dpi=100)` + `plt.close(fig)` | The v1 dpi is set explicitly |

Imports used in the excerpts (only the rdetoolkit names are shown; `header_meta`, `updated_invoice`, `V1_DPI`, and the like are names from the rewrite's `vsm_v2/`):

```python
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt

from rdetoolkit import node
from rdetoolkit.nodes import build_meta, read_json, save_figure, save_invoice, save_meta, save_text
from rdetoolkit.types import OutputContext
```

metadata.json (v1):

```python
    const_meta_info, repeated_meta_info = module.meta_parser.parse(meta, characteristic_values, invoice_obj)
    module.meta_parser.save_meta(
        resource_paths.meta.joinpath("metadata.json"),
        Meta(srcpaths.tasksupport.joinpath("metadata-def.json")),
        const_meta_info=const_meta_info,
        repeated_meta_info=repeated_meta_info,
    )
```

metadata.json (v2):

```python
    const = header_meta(measurement.header, manufacturer)
    derived = derived_meta(values, custom, meta_sample_size(custom, const), manufacturer)
    metadef_path = paths.tasksupport / "metadata-def.json"
    save_meta(build_meta(metadef_values([const, derived], read_json(metadef_path)), metadef_path), out)
```

`metadef_values` maps values to metadata-def keys with the same rules as v1's `assign_vals`. The rules are:

- If there is no identical key, use `originalName`.
- Convert values to `str`.
- Skip empty strings.
- Values from later dictionaries take precedence.

Type conversion, units, and key order are left to `build_meta`.

```python
@node(version="1.0.0")
def metadef_values(sources: Sequence[Mapping[str, Any]], metadef: Mapping[str, Any]) -> dict[str, Any]:
    ...
    values: dict[str, Any] = {}
    for source in sources:
        for key, definition in metadef.items():
            src = key if key in source else definition.get("originalName", key)
            if src not in source:
                continue
            value = _as_v1_str(source[src])
            if isinstance(value, list) or value == "":
                continue
            values[key] = value
    return values
```

`_param.csv` (v1):

```python
        with open(csv_path_param, "w", newline="\n") as f:
            writer = csv.writer(f, quoting=csv.QUOTE_NONNUMERIC)
            writer.writerow(keys)
            writer.writerow(values)
```

`_param.csv` (v2) separates the node that builds the text from the save.

```python
    buf = io.StringIO()
    writer = csv.writer(buf, quoting=csv.QUOTE_NONNUMERIC)
    writer.writerow(keys)
    writer.writerow(row)
    return buf.getvalue()
...
    if custom["feature_acquisition"]:
        save_text(param_csv_text(values), out, f"{stem}_param.csv")
```

The v2 node that updates invoice.json returns `None` in the cases where v1 did not write invoice.json.

```python
    invoice = updated_invoice(source, measurement.header, measurement.tokens, manufacturer, mapping_rule)
    if invoice is not None:
        save_invoice(invoice, out)
```

Graphs (v2):

```python
@node(version="1.0.0")
def save_png(fig: plt.Figure, out: OutputContext, filename: str, kind: str) -> Path:
    """``save_figure`` at the v1 dpi, then close the figure (``save_figure`` leaves it open)."""
    try:
        return save_figure(fig, out, filename, kind=kind, dpi=V1_DPI)
    finally:
        plt.close(fig)
```

## Rewrite steps

1. Took the inventory. Read from `main.py` through `modules_vsm/` and built the inventory table. Then wrote down, for each instrument, the conditions under which invoice.json is and is not written, the conditions for outputting `_param.csv`, and the rules for the graph output destinations.
2. Created the package. The v1 code (`modules/`, `modules_vsm/`) was kept for reference and is not imported. A new package `vsm_v2/` was created.
3. Split into nodes. v1's methods were moved into `@node` functions that take their inputs as arguments and return values.
   - The file name rules, header parsing, regression steps, and the `%.2e` format were copied from v1 unchanged.
   - Writing to files is done only through `out` and built-in nodes.
   - Unit tests that call each node directly confirmed that it matches the corresponding part of the v1 output (CSV bytes, metadata values).
4. Rewrote `main.py`. Its content is just the single line `workflows.run(flow=pipeline, exit_on_failure=True)`.
5. Wrote tests. Per-node tests (at least one per node) were made with `rdetoolkit.testing.make_output_context`. Two end-to-end tests call `workflows.run(flow=pipeline)` on a real data root.
   - The first is the success case with two tiles. It checks that the output matches v1, including `divided/0001`.
   - The second is an invalid file name. It checks that `report.exit_code == 1` and that `job.failed` starts with `ErrorCode=1`.
6. Compared against the v1 output. Using the v1 (rdetoolkit 1.7.1) run results as the baseline, the items in "Verification" were compared for each case.
7. Eliminated the differences. The remaining differences (metadata.json indent, image pixel size, error message prefix) were each traced to the specification of a built-in node.
8. The deployment files also need to match v2. The `requirements.txt` left from v1 pins rdetoolkit 1.7.1, and the `Dockerfile` copies `modules/` and `modules_vsm/`. For production use, update them for the v2 rdetoolkit and `vsm_v2/`.

## Pitfalls

- The custom section `vsm:` in tasksupport:
  - v1 read `rdeconfig.yaml` itself. In v2, the top-level `vsm:` section is passed as `config.custom["vsm"]`.
  - In the recorded version, every run emitted the UserWarning `Legacy configuration key 'vsm' is preserved under custom.`. Now a mapping section goes into `config.custom` without this warning ([#624](https://github.com/nims-mdpf/rdetoolkit/issues/624)).
- Mapping metadata-def keys:
  - In the recorded version, `build_meta` also mapped by `originalName` implicitly, but this was not documented. So the rules of v1's `assign_vals` (identical key, otherwise `originalName`, convert to `str`, skip empty strings) were made explicit in a custom node, and `build_meta` was given metadata-def keys.
  - The current `build_meta` is documented to use the same precedence as v1's `Meta.assign_vals` by default (`match="both"`) ([#598](https://github.com/nims-mdpf/rdetoolkit/issues/598)). Whether removing `metadef_values` gives the same result has not been checked.
- Cases where invoice.json is "not written":
  - In v1, depending on the instrument and conditions, invoice.json is sometimes not written. LakeShore with no date is one such case.
  - Always calling `save_invoice` changes the file set. So the update node returns `None`, and the flow decides whether to save.
- CSV format:
  - In `<stem>_param.csv`, every field is quoted and the line ending is CRLF. The recorded version of `save_csv` had no quoting or line ending options ([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599)).
  - So the text was built with `csv.writer` and saved with `save_text`. `quoting=` and `lineterminator=` were added to `save_csv` after the record, but comparisons with them swapped in were not rerun. The other two CSV files matched byte for byte with `save_csv`.
- Graphs:
  - The default dpi of `save_figure` is 150, while v1 (the matplotlib default) uses 100. Set `dpi=100` explicitly.
  - `save_figure` does not close the figure (#599), so the caller calls `plt.close(fig)`.
  - In the recorded version, `save_figure` was fixed to `bbox_inches="tight"`, and the pixel size did not match v1, so only the image names were compared. Now `bbox_inches=None` writes the whole figure, like v1's `fig.savefig(path)` ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). The pixel comparison was not rerun.
- Error messages:
  - With `@flow(error_code=1)`, the code matches v1.
  - Without `error_message`, v1's `Error: <exception text>` prefix is not added. In the recorded version, `error_message` was a fixed string and could not embed the exception text.
  - Now `error_message` can embed `{error}` (the exception text) ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). With `@flow(error_code=1, error_message="Error: {error}")`, exceptions other than `StructuredError` should get a message in the same form as v1. A `StructuredError` raised in the body keeps its own message, so it gets no prefix. Neither has been tried.
- v1's implicit behaviors were reproduced. Each one determines the shape of the output, so they were copied without being fixed.
  - Whether the background slope is subtracted is decided by `spike_removal`.
  - LakeShore's `skiprows` follows a rule in which some lines are not counted.
  - TAMAKAWA passes derived values under `bs*` keys. metadata-def has `ms*`, so the Ms values do not end up in metadata.json.
- pandas 3:
  - The `delim_whitespace=True` that v1 uses to read LakeShore was removed in pandas 3. It works on pandas 2.2.3, which the template pins.
  - The rewrite uses `sep=r"\s+"`.

## Verification

Comparison criteria:

- The file set (including `divided/`)
- invoice.json (content)
- metadata.json (JSON content; the recorded version's `save_meta` uses indent 2, v1 uses 4)
- The structured CSV files (bytes)
- Image names
- The ErrorCode in job.failed and the exit code

Inputs used:

- The RDE_VSM repository has no measurement data (tryout says "the measurement data to input is not provided").
- For the MPMS cases, `BGULVAC_T20221013-2_VSM_P20221016.dat`, which tryout names, and `EIKO@643_O20230125-3_VSM_In20230126.dat`, which the manual mentions, were used. Both were taken from the data of another, non-public template.
- The tasksupport was `templates/mpms/tasksupport`, and the invoice was `tryout/invoice_sample.json`.

| Case | Description | Result |
|---|---|---|
| mpms_single | 1 file, 1 tile (SAMPLE_SIZE in the header has two values, so the path that computes Brt runs) | Match |
| mpms_multi | 2 files, 2 tiles (`divided/0001`; one has an empty SAMPLE_SIZE) | Match (both tiles) |
| fail_badname | A `.dat` that does not follow the file name rule | Match (ErrorCode 1, exit 1) |

Accepted differences:

- The difference in metadata.json indentation. The content matches, so it was compared by content.
- The difference in image pixel size. Only image names were compared.
- The difference in the job.failed message text (the `Error: ` prefix). Only the ErrorCode was compared.

What could not be verified:

- LakeShore (`.txt`) and TAMAKAWA (`.vsm`) have no samples anywhere, so they are not part of the recorded verification.
- The unit tests used small synthesized text files in the format shown in the manual's figures, and checked only the parsing rules.
- As a supplement, v1 and v2 outputs were compared on synthesized inputs of the same formats and found to match. This is outside the record, however, and confirmation on real data remains to be done.

For reference: running the v1 program unchanged through the v1 entry point (`custom_dataset_function=`) also matched in all three cases.

## Applying this to other templates

- v1 code that switches with factories and classes can be replaced with plain branches and nodes inside `@flow`.
- When moving it, first tabulate the branch conditions (extension, setting values, whether a file exists).
- Outputs that v1 "did not write" are part of the contract too. If a node returns `None` and the flow decides whether to save, the conditions can be carried over as they are.
- Make the mapping to metadata-def explicit in custom code, and pass `build_meta` the metadata-def keys. Then the result does not depend on `build_meta`'s mapping rules.
- When a built-in node has no format option, split the work into a node that builds the text or bytes and a save node. Decide the format in a custom node and leave only the save to a built-in node.
- Set the dpi of `save_figure` explicitly to match v1.
- For a template with no measurement data, look for the files that tryout or the manual names. Write down separately the cases that were compared and the formats that could not be.
