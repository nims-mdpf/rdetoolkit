---
title: "RDE_SEM: dispatching by format and the Runner's raw copy"
slug: migration/cases/sem
sidebar:
  label: RDE_SEM
---

This case rewrites a scanning electron microscope (SEM) template for v2. v1's factory-based dispatch by format is replaced with a dictionary of functions inside a single `@flow`. The page also shows how to handle v1's behavior of modifying the Runner's raw copy. The v1 template is at [nims-mdpf/RDE_SEM](https://github.com/nims-mdpf/RDE_SEM).

:::caution[Check the source repository first]
This page rewrites the template at commit [`b954a45`](https://github.com/nims-mdpf/RDE_SEM/tree/b954a458e21607ce29b6fcdb4b950e912f5248a1) (2026-08-25) of [nims-mdpf/RDE_SEM](https://github.com/nims-mdpf/RDE_SEM), and stays at that point in time. Once the source repository supports v2, use that repository instead of this page. When you migrate the template, always check the latest state of the source repository first.
:::

:::warning[Verified scope]
Only `tiff_exif` (ZEISS and Thermo Fisher TIFF) was compared against the v1 output. The input came from another, non-public template. `jeol_maiml`, `jeol_fe`, and SmartTable were checked only for reference with synthesized inputs, and have no formal comparison cases.
:::

:::note[Recorded version and later fixes]
The comparison used rdetoolkit 1.7.1 for v1 and a 2.0.0rc1-series pre-release for v2. After the record, `@flow(error_code=)` stopped overwriting a `StructuredError` raised in the body ([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)), and the default indent of `save_meta` became 4 ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). The body of this page is written to match, and the comparison results are shown as recorded. The comparison was not rerun.
:::

## About this template

- Target: scanning electron microscope images. `sem.manufacturer` in `tasksupport/rdeconfig.yaml` switches among three formats.
  - `tiff_exif`: TIFF from ZEISS (Fibics XML inside a TIFF tag, or text in the `AP_` / `SV_` / `DP_` format) and Thermo Fisher Helios (INI format). The tasksupport folders are `templates/zeiss` and `templates/thermo_fisher`.
  - `jeol_maiml`: a pair of a JEOL MaiML file and an image.
  - `jeol_fe`: a pair of a JEOL txt file and an image (may be bundled in a zip).
- Modes: `tiff_exif` and `jeol_fe` use MultiDataTile (`extended_mode: "MultiDataTile"`), and `jeol_maiml` uses invoice mode. Every format can use magic variables and SmartTable.
- v1 structure: `main.py` (4 lines) calls `workflows.run(custom_dataset_function=datasets_process.dataset)`. The body is `modules_sem/` (about 2300 lines), made of a factory, per-format readers, an EXIF parser, and handlers for metadata / images / structured output.
- What this case teaches:
  - Writing the dispatch by format as an ordinary Python branch inside `@flow`.
  - Moving the v1 decorator's `error_code=50` to `@flow(error_code=...)`.
  - Writing output formats that built-in nodes cannot produce (JSON with indent 4, PNG conversion into `main_image`; [#599](https://github.com/nims-mdpf/rdetoolkit/issues/599)) as custom nodes.
  - How to handle, in v2, v1's behavior of modifying the Runner's raw copy.

## Inventory of the v1 processing

| Step | v1 code | Output | Conditions and errors |
|---|---|---|---|
| Load settings | `SemFactory.get_config` reads `tasksupport/rdeconfig.yaml` with yaml. Dispatches on `sem.manufacturer` after lowercasing it | — | Key missing: `StructuredError("Invalid config: 'sem.manufacturer' is missing.")`. Unsupported value: `Unsupported manufacturer`. The factory checks the value again before lowercasing, so `TIFF_EXIF` is rejected |
| Select the TIFF | The first file found by globbing `raw/`, then `nonshared_raw/` | — | None found: `.tif file not found.`. Wrong extension: `Unsupported file format` |
| Parse EXIF | Passes Pillow's `tag_v2` to the parsers in the order Fibics → Helios → prefixed text | `structured/tif_info.json` (`indent=4, ensure_ascii=False`) | Not readable as an image: a Pillow exception (50 via the decorator) |
| Metadata | Takes values by the `path` column of `mapping.csv`. Fills missing values with the `default` in metadata-def and writes with `Meta` | `meta/metadata.json` | — |
| Representative image | Converts to PNG with Pillow | `main_image/<stem>.png` | — |
| Measurement date | Converts `date` (ISO or `%m/%d/%Y`) to `YYYY-MM-DD` | `custom.measurement_measured_date` in `invoice/invoice.json` | Written only when the invoice value is null |
| jeol_maiml | Converts the image to PNG if its file name matches the MaiML `uri` | main_image, metadata.json, measurement date | Fails if the MaiML has no dateTime (even if the invoice has a date) |
| jeol_fe | Extracts a zip inside the raw copy and replaces it with its members. Takes one pair of txt and image | main_image (tif / jpg converted to PNG, png copied as is), metadata.json, `dataName` = the txt stem, measurement date | Three or more files: `exactly one pair`. No txt, or names that do not match: StructuredError |
| Runner | — | `nonshared_raw/`, `thumbnail/`, magic variables, `divided/` for MultiDataTile | — |
| Overall | `@catch_exception_with_message(error_message="ERROR: failed in data processing", error_code=50)` | `job.failed` | A StructuredError keeps its inner code (default 1); any other exception becomes 50 |

## Design in v2

The shape of the flow:

```text
workflows.run(flow=pipeline, exit_on_failure=True)
└─ pipeline(paths, out, config, invoice)   @flow(error_code=50, error_message=...)   # once per tile
     sem_manufacturer(config.custom) selects the processing function
     ├─ tiff_exif : select_tif → read_tif_exif → tif_metadata_values(read_mapping)
     │              → save_tif_info → build_meta / save_meta → save_main_png
     │              → tif_measured_date → set_measured_date → save_invoice
     ├─ jeol_maiml: select_maiml_inputs → read_maiml → maiml_metadata_values
     │              → (maiml_image_matches) save_main_png → save_meta → maiml_measured_date → save_invoice
     └─ jeol_fe   : expand_raw_copies → check_jeol_file_count → save_jeol_images
                    → check_txt_image_pair → jeol_txt_metadata_values → save_meta → jeol_fe_invoice → save_invoice
```

- The package `sem_native/` has three files.
  - `parsers.py`: pure functions that do not depend on rdetoolkit (the three EXIF parsers, value extraction by mapping).
  - `nodes.py`: the `@node` functions.
  - `pipeline.py`: the `@flow` and the per-format processing functions.
- Built-in nodes: `build_meta`, `save_meta`, `read_json`, `save_invoice`, `save_main_image`.
- There are 22 custom nodes. The main ones:
  - `sem_manufacturer`: validates `config.custom["sem"]` with v1's messages.
  - `with_metadef_defaults`: fills missing values with the `default` in metadata-def, as v1 does.
  - `save_tif_info`: writes JSON with indent 4 through `out.write_bytes("struct", ...)`.
  - `save_main_png`: converts to PNG with Pillow and writes it through `out.write_bytes("main_image", ...)`.
  - `read_tif_exif`: reads the TIFF tags and tries the parsers in order.
  - `set_measured_date` / `jeol_fe_invoice`: return a copy of the invoice. Saving is done by `save_invoice`.
  - `expand_raw_copies`: replaces a zip inside the Runner's raw copy with its members.
- ProcessingTemplate is not used. Each format has a different sequence of steps, so there is no benefit in fitting them into a common skeleton. Dispatch by dictionary plus per-format functions reads well enough.
- Error codes: the v1 decorator's `error_code=50` and `error_message` were moved as they are to `@flow(error_code=50, error_message="ERROR: failed in data processing")`.

## Replacement map

| v1 | v2 | Notes |
|---|---|---|
| `rdetoolkit.workflows.run(custom_dataset_function=datasets_process.dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | Exits with code 1 on failure |
| `@catch_exception_with_message(error_code=50, ...)` | `@flow(error_code=50, error_message=...)` | An inner StructuredError keeps its own code (see "Pitfalls") |
| `SemFactory.get_config` (reads the yaml itself) | `config.custom["sem"]` of `config: RdeConfig` | The Runner reads the rdeconfig in tasksupport |
| Glob `resource_paths.raw` / `nonshared_raw` and take the first | `paths.rawfiles` (the tile's input) | For tiff_exif and jeol_maiml. jeol_fe uses the raw copy, as in v1 |
| `read_from_json_file(resource_paths.invoice / "invoice.json")` | `invoice.raw` of `invoice: InvoiceData` | Changes are made on a copy and saved with `save_invoice(..., out)` |
| `Meta(metadata-def)` + `MetaParser.save_meta` | `with_metadef_defaults` → `build_meta(values, metadef_path)` → `save_meta(meta, out)` | Filling defaults is the v1 template's own processing, so it became a custom node |
| Write to `resource_paths.struct` with `json.dump(..., indent=4)` | Custom node `save_tif_info` (`out.write_bytes("struct", ...)`) | The recorded version of `save_json` had no indent option ([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599)). Now it has `indent=` / `ensure_ascii=` |
| `img.save(main_image/<stem>.png)` | Custom node `save_main_png` | The recorded version of `to_png` could only write to other_image ([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599)). Now you can pass `kind="main_image"` |

Imports used in the excerpts (only the rdetoolkit names are shown; `PROCESSORS`, `sem_manufacturer`, `select_tif`, and the like are names from the rewrite's `sem_native/`):

```python
import json
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from rdetoolkit import flow, node
from rdetoolkit.nodes import build_meta, read_json, save_invoice, save_meta
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext, RdeConfig
```

Entry point and dispatch (before / after):

```python
# v1 modules_sem/datasets_process.py
@catch_exception_with_message(
    error_message="ERROR: failed in data processing", error_code=50,
)
def dataset(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath) -> None:
    config = SemFactory.get_config(srcpaths.tasksupport)
    ...
    handler = dispatch_table[manufacturer]
    return handler(srcpaths, resource_paths, config)
```

```python
# v2 sem_native/pipeline.py
@flow(id="sem_native.pipeline", error_code=ERROR_CODE, error_message=ERROR_MESSAGE)
def pipeline(paths: InputPaths, out: OutputContext, config: RdeConfig, invoice: InvoiceData) -> None:
    """Dispatch the tile to the processing of the configured SEM format."""
    PROCESSORS[sem_manufacturer(config.custom)](paths, out, invoice)
```

TIFF processing (before / after):

```python
# v1 modules_sem/datasets_process.py
def tiff_exif(srcpaths, resource_paths, config) -> None:
    module = SemFactory.get_objects(srcpaths.tasksupport, config)
    invoice_obj, exif_obj, meta, tif_file = module.file_reader.read(srcpaths, resource_paths)
    module.structured_processer.to_json(exif_obj, resource_paths.struct.joinpath("tif_info.json"))
    module.meta_parser.save_meta(
        resource_paths.meta.joinpath("metadata.json"),
        Meta(srcpaths.tasksupport.joinpath("metadata-def.json")),
        const_meta_info=meta,
        repeated_meta_info={},
    )
    module.graph_plotter.save_image(tif_file, resource_paths.main_image.joinpath(f"{Path(tif_file).stem}.png"))
    module.file_reader.overwrite_invoice_if_needed(invoice_obj, meta, resource_paths)
```

```python
# v2 sem_native/pipeline.py
def process_tiff_exif(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    tif_file = select_tif(paths.rawfiles)
    exif = read_tif_exif(tif_file)
    values = tif_metadata_values(read_mapping(paths.tasksupport / MAPPING), exif)
    save_tif_info(exif, out)
    _save_metadata(values, paths.tasksupport, out)
    save_main_png(tif_file, out, f"{tif_file.stem}.png")
    date_str = tif_measured_date(values)
    if date_str is not None and invoice.raw["custom"][MEASURED_DATE_KEY] is None:
        save_invoice(set_measured_date(invoice.raw, date_str), out)

def _save_metadata(values: dict, tasksupport: Path, out: OutputContext) -> None:
    metadef_path = tasksupport / METADEF
    save_meta(build_meta(with_metadef_defaults(values, read_json(metadef_path)), metadef_path), out)
```

Output formats that no built-in node provides are written with the low-level helpers on `out`.

```python
# v2 sem_native/nodes.py
@node(id="sem_native.save_tif_info")
def save_tif_info(exif: Mapping[str, Any], out: OutputContext, filename: str = "tif_info.json") -> Path:
    text = json.dumps(exif, indent=4, ensure_ascii=False)
    return out.write_bytes("struct", filename, text.encode("utf-8"))
```

## Rewrite steps

1. Inventory: read the v1 code and built the inventory table. Then ran it on v2 through the v1 entry point (`main.py`) as is, and confirmed that all four cases matched the v1 (rdetoolkit 1.7.1) output. This was the starting point of the rewrite.
2. Package creation: created `container/sem_native/`, which does not import v1's `modules_sem/`. The analysis logic (the three EXIF parsers, the mapping extraction) moved to `parsers.py`. The way v1 raises exceptions (which exception occurs where) was ported as well.
3. Nodes: each v1 step became one `@node`. Every file is written through `out` (a built-in node or `out.write_bytes`). The invoice handling was split into nodes that return a copy and `save_invoice`.
4. main.py: reduced to just `workflows.run(flow=pipeline, exit_on_failure=True)` (8 lines).
5. Tests: per-node tests run against an output destination made with `rdetoolkit.testing.make_output_context`. The end-to-end tests build a data root in a temporary directory and go through the Runner with `workflows.run(flow=pipeline)`. There are three of them, for tiff_exif MultiDataTile, two jeol_fe zip pairs, and ErrorCode 50 for a broken TIFF; 27 tests pass in total. `rdetoolkit nodes lint --module sem_native.nodes --module sem_native.pipeline` reported 0 violations.
6. Comparison: compared four cases against the v1 output (see "Verification").
7. Resolving differences:
   - Matched the indent and `ensure_ascii` of `tif_info.json` with a custom node.
   - Ported the filling of defaults from metadata-def.
   - Ported the two measurement date formats.
   - Reproduced v1's check of the setting value (checked twice, before and after lowercasing).

## Pitfalls

- The indent of `save_json`: the recorded version of `save_json` had no `indent=` / `ensure_ascii=` options ([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599)). JSON that must match v1 byte for byte was written with `json.dumps` and `out.write_bytes(kind, name, bytes)`. `indent=` / `ensure_ascii=` were added after the record, but comparisons with them swapped in were not rerun.
- PNG from a TIFF into `main_image`: the recorded version of `to_png` could only write to `other_image` (#599). The rewrite converted with Pillow and wrote with `out.write_bytes("main_image", ...)`. After the record, `to_png(path, out, name, kind="main_image")` can write to the representative image. If you only need to place a PNG file as is, you can use `save_main_image` (the png in jeol_fe).
- The indent of metadata.json: in the recorded version, `save_meta` wrote with 2 spaces and v1's `Meta.writefile` wrote with 4, so the files were compared as JSON. The current `save_meta` writes with 4 spaces by default and is specified to match v1's `Meta.writefile` byte for byte ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). The values match because `build_meta`, like v1, drops empty strings.
- v1's own default filling: the v1 template's `MetaParser.save_meta` filled in the `default` from metadata-def as values. This is not an rdetoolkit feature. If you miss it, values go missing, so move it into a custom node.
- `@flow(error_code=)` and `StructuredError`: the v1 decorator kept the code (default 1) and message of a `StructuredError` raised by the template. The current `@flow(error_code=50, error_message=...)` does the same. A `StructuredError` keeps its own code and message, and only other exceptions become 50 with the fixed message.
  - At the time of the record, a `StructuredError` was also replaced with 50 and the fixed message ([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589), fixed later). So jeol_fe validation errors (such as no image matching the txt) were ErrorCode 1 in v1 and 50 in v2.
  - With the current code, this error should also be 1, as in v1. There is no comparison case, so this has not been confirmed.
- The job.failed message: v1 prefixed it with `Error: `, but `@flow(error_message=)` does not.
- The template's own config section: `sem:` can be read as `config.custom["sem"]`. In the recorded version, each run emitted a `UserWarning` (`Legacy configuration key 'sem' is preserved under custom.`). Now no warning is emitted ([#624](https://github.com/nims-mdpf/rdetoolkit/issues/624)). In either version, behavior is not affected.
- How the input is taken: v1 took its input not from `inputdata/` but by globbing the `raw/` / `nonshared_raw/` that the Runner copied.
  - tiff_exif and jeol_maiml were changed to `paths.rawfiles` (the tile's input). In the verified cases, the result is the same.
  - Only for jeol_fe did v1 change the shape of the registered data, by replacing a zip inside the raw copy with its members. To keep that behavior, the rewrite works on the raw copy directly.
- Modifying the raw copy: the recorded version had no API to replace the raw copy that the Runner made. A custom node extracted into `out.nonshared_raw` / `out.raw` and deleted the zip.
  - After the record, a built-in node `replace_raw_copy(out, config, filename, members)` was added ([#623](https://github.com/nims-mdpf/rdetoolkit/issues/623)). It copies the members by file name (without keeping subdirectories) and then deletes the original copy. Comparisons with it swapped in were not rerun.
  - `unzip_inputs` was not used. `unzip_inputs` always repairs Shift-JIS file names ([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599)), whereas v1 used `zipfile.extractall`, which does not.
- Reproducing the original template's behavior (each one reproduced so that the result is the same as v1):
  - Outside SmartTable, jeol_fe overwrites `basic.dataName` with the txt stem.
  - jeol_maiml parses the MaiML date and time first, even if the invoice has a date.
  - An uppercase value such as `TIFF_EXIF` is not accepted.
- The Runner follows the template's settings: confirmed that the Runner follows the MultiDataTile, `nonshared_raw`, and thumbnail settings written in the rdeconfig in tasksupport (fixed in [#565](https://github.com/nims-mdpf/rdetoolkit/issues/565)).

## Verification

The comparison baseline is the output of processing the same input with v1 (rdetoolkit 1.7.1). The items compared:

- The file set and the structure of `divided/`
- `invoice.json`
- `metadata.json` (including unit and variable)
- `structured/tif_info.json`
- Image file names
- The ErrorCode in `job.failed`

Inputs used:

- The RDE_SEM repository does not publish measurement data (the tryout instructions say "the measurement data to input (RAW data) is not provided"). The `inputdata/` that the template's tests expect is not committed either.
- For the TIFFs, data from another, non-public template was used. The file names were set to the names the template's tests expect (`CrossBeam550_自動_1.tif`, `CrossBeam550_手動_1.tif`, `CrossBeam1540EsB_1.tif`, `Helios 5_1.tif`, `HeliosG4.tif`).
- The invoice was `tryout/invoice_sample.json`, and the tasksupport was `templates/<format>/tasksupport`.

| Case | Input | Result |
|---|---|---|
| zeiss_mdt | ZEISS, MultiDataTile with 2 tiles (a TIFF with Fibics XML + a TIFF with AP_ / SV_ text) | Match |
| zeiss_manual | ZEISS, 1 tile (a TIFF with AP_ / SV_ / DP_ text) | Match |
| thermo_mdt | Thermo Fisher, MultiDataTile with 2 tiles (Helios INI) | Match. Includes the path that writes the measurement date from a `%m/%d/%Y` date |
| fail_garbage_tif | `CrossBeam1540EsB_1.tif` whose content is text | Match (ErrorCode 50; the Pillow exception becomes 50 in the flow) |

- Breakdown of the match:
  - `tif_info.json` and `invoice.json` matched byte for byte.
  - `metadata.json` matched as JSON (in the recorded version, only the indent differed).
  - The image names and the file set also matched.
  - Running on v2 through the v1 entry point as is also matched in all four cases.
- Accepted differences: none.
- What could not be verified:
  - `jeol_maiml` and `jeol_fe`: there are no MaiML or JEOL txt samples anywhere. Synthesized inputs confirmed, for reference, that the output is the same as v1, but these are not formal comparison cases.
  - SmartTable: `smarttable_SEM.xlsx` is not committed.
  - The ErrorCode of jeol_fe validation errors: at the time of the record, v1 gave 1 and v2 gave 50 (#589). The behavior after the fix is as described in "Pitfalls", and it is not part of the comparison cases.

## Applying this to other templates

- Dispatch by format or manufacturer can be written with a dictionary and ordinary function calls inside `@flow`. v1's factory classes are no longer needed.
- Post-processing that the v1 template did on its own (filling defaults from metadata-def, JSON with indent 4, and so on) is not an rdetoolkit feature. Write it into the inventory table and keep it as custom nodes.
- When a built-in node lacks the output destination or option you need, write with `out.write_bytes(kind, filename, bytes)`. Route every output through `out`.
- For a template that used a decorator with `error_code` in v1 and raises `StructuredError` inside, always compare the ErrorCode of the failure cases. The current `@flow(error_code=)` keeps the inner code, as v1 does, but the recorded version overwrote it, so rerun any comparison taken on the old version.
- Check whether v1 reads or modifies the Runner's raw copy. As a rule, take the input from `paths.rawfiles`. Reproduce the behavior explicitly only when v1 changed the shape of the registered data.
