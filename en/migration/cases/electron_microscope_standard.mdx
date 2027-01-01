---
title: "RDE_ELECTRON_MICROSCOPE_STANDARD: two branches split by a setting, and writes by a library"
slug: migration/cases/electron_microscope_standard
sidebar:
  label: RDE_ELECTRON_MICROSCOPE_STANDARD
---

This case rewrites a template for electron microscope data for v2. Processing that splits into two branches on a setting is combined into one flow, and a library that writes its own files, such as HyperSpy, is given a path from `out.path_for`. The page also shows how to align dependency library versions before comparing. The v1 template is at [nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD](https://github.com/nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD).

:::caution[Check the source repository first]
This page rewrites the template at commit [`5800edd`](https://github.com/nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD/tree/5800eddd20bf8aebdcce5afe9e13918da35f2164) (2026-08-25) of [nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD](https://github.com/nims-mdpf/RDE_ELECTRON_MICROSCOPE_STANDARD), and stays at that point in time. Once the source repository supports v2, use that repository instead of this page. When you migrate the template, always check the latest state of the source repository first.
:::

:::note[Recorded version and later fixes]
The comparison used rdetoolkit 1.7.1 for v1 and a 2.0.0rc1-series pre-release for v2. After the record, `@flow(error_code=)` stopped overwriting a `StructuredError` raised in the body ([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)). In the record, one failure case (`fail_baddm3`) had an ErrorCode that disagreed with v1, and #589 was given as the cause. It should match with the fixed code, but this case was not rerun. The loss of `srcpaths.config.custom` at the v1 entry point ([#586](https://github.com/nims-mdpf/rdetoolkit/issues/586)) and the missing public API for casting invoice values ([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603)) were also resolved after the record. Those comparisons were not rerun either. After the change that made `paths.invoice_org` in SmartTable point to the original invoice ([#525](https://github.com/nims-mdpf/rdetoolkit/issues/525)), the SmartTable case was rerun and the invoice source was changed (see Pitfalls).
:::

## About this template

- Target data: electron microscope data. The input formats are DigitalMicrograph (`.dm3` / `.dm4`), TIFF, and common image formats (png, bmp, gif, jpeg, and so on). HyperSpy is used for reading.
- Modes: the processing splits into two branches on `custom.tem_dm3_mode` in the tasksupport `rdeconfig.yaml`.
  - TEM-DM3 (`templates/template_TemDm3`, `tem_dm3_mode: true`):
    - One `.dm3` per tile.
    - Determines the measurement method (TEM / STEM / TED / EELS) from the tags, and uses the per-method `metadata-def_<METHOD>.json` and `default_value_<METHOD>.csv`.
    - Supports invoice mode and SmartTable mode.
  - Em (`templates/template_Em`, `tem_dm3_mode: false`):
    - Determines Image / Tiff / DigitalMicrograph from the extension, and uses the per-type `metadata-def_<type>.json`.
    - Runs in invoice mode.
- Outputs:
  - `structured/<stem>_metadata.csv` (a key / value table of the original metadata)
  - `meta/metadata.json`
  - Images. For image data, it outputs `structured/<stem>.tif`, `other_image/<stem>.png`, and a contrast-adjusted `main_image/<stem>_conv.png`. For spectra, it outputs `main_image/<stem>.png`.
  - TEM-DM3 also outputs `invoice/invoice.json`.
- v1 structure: `main.py` (5 lines) and `modules/` (1976 lines: `datasets_process.py`, `modules_temdm3/`, `modules_em/`, and shared analysis, structuring, and metadata code).
- v2 structure: the package `em_v2/` (494 lines) and `main.py` (7 lines). The tests are 331 lines.
- What this case teaches:
  - Combining processing that splits into two branches on a setting into one flow.
  - Handling processing in which a library writes its own files, such as HyperSpy, with `out.path_for`.
  - Replacing v1's approach of rewriting the run-wide invoice_org and then copying it with reading the current tile's invoice and writing it with `save_invoice`.
  - Aligning the comparison environment when v1 itself stops working depending on dependency library versions.

## Inventory of the v1 processing

| Step | v1 code | Output | Conditions and errors |
|---|---|---|---|
| Mode detection | `srcpaths.config.custom.get("tem_dm3_mode", False)` in `dataset()` | — | TEM-DM3 if true, Em if false or unset |
| Input check (TEM-DM3) | `FileReader.check_for_consistency` | — | Two or more `.dm3` files: `Too many data files.`; none: `Missing data file. ...` (code 1) |
| Method detection (TEM-DM3) | `assign_objects_by_method` | TEM / STEM / TED / EELS, and the per-method definition files | EDS (`X-ray`) gives `ERROR: unknown dm3 file type` |
| Type detection (Em) | `EmFactory.get_objects` | Image / Tiff / DigitalMicrograph, and the per-type definition files | Unsupported extensions give `Non-supported extensions` |
| Original metadata CSV | `parse()` → `structured_processor.save_csv` | `structured/<stem>_metadata.csv` | The code says `to_csv(header=None)`, but a header row is output |
| metadata.json | Per-method / per-type `MetaParser.parse` → `Meta.assign_vals` | `meta/metadata.json` | TEM-DM3: splits the acquisition date and time, pixel size, `measurement_technique`. Em: builds `file_last_modified_date_time` from the input file's `st_ctime` |
| Images | `spectral_analizer.visualize` | tif / png / `_conv.png`, or a spectrum plot | For Em dm3, `is_spectral` (which uses the private `hyperspy._signals`) decides whether it is an image or a spectrum |
| invoice | `InvoiceWriter.overwrite_invoice_*` | `invoice/invoice.json` | Converts the default values, `common_data_type`, and dates to types with invoice.schema.json. Writes the result to the run-wide `invoice_org`, then copies that to each tile's invoice.json |
| Errors | The outer one is `@catch_exception_with_message(error_message="ERROR: failed in data processing", error_code=50)`. Each inner method has a decorator with no code | `job.failed` | An inner StructuredError keeps its code (mostly 1). A bare exception becomes 50 |

The inventory turned up these v1-specific behaviors. All of them were reproduced as the original template's behavior.

- `READABLE_EXTENSIONS = ('.dm3')` is a string, not a tuple, so the extension check becomes a substring check.
- The condition for overwriting the measurement date looks at the top-level keys of the invoice, but the field is inside `custom`. So it is never actually written.
- The x-direction result of the pixel size goes into a key that is not in metadata-def, so it is dropped.
- Empty lists in the original metadata go into metadata.json as the string `"[]"`.
- In SmartTable, each tile's invoice.json ends up with the same content as the run-wide invoice_org. This is the one behavior v2 does not reproduce (see Pitfalls).
- `file_last_modified_date_time` is built from `st_ctime` (the time of the copy), so its value changes on every run.

## Design in v2

The shape of the flow:

```text
main.py: workflows.run(flow=pipeline, exit_on_failure=True)
└ pipeline(paths, out, config)   @flow(error_code=50, error_message="ERROR: failed in data processing")
   ├ config.custom["tem_dm3_mode"] is true → _temdm3
   │   temdm3_rawfile → load_signal → original_metadata_table → measurement_method
   │   ├ save_csv(<stem>_metadata.csv)
   │   ├ with_temdm3_defaults → values_by_original_name → operation_datetime → temdm3_values
   │   │   → metadef_values → build_meta → save_meta
   │   ├ EELS: save_spectrum_plot / otherwise: save_signal(.tif) + save_signal_plot + save_contrast_adjusted_plot
   │   └ read_json(out.invoice / "invoice.json") + default_values → updated_invoice → save_invoice
   └ otherwise → _em
       em_file_type → load_signal → original_metadata_table → save_csv
       ├ Image: save_signal(png) / Tiff: 2 figures / dm: is_spectral → spectrum plot or the 3 image outputs
       └ values_by_original_name + file_ctime_value → metadef_values → build_meta → save_meta
```

Built-in nodes: `read_json`, `read_text`, `save_csv`, `build_meta` + `save_meta`, `save_invoice`, `save_figure` (used inside the image nodes).

There are 19 custom nodes.

- `signals.py`: the input check (v1's substring rule), the Em type, `hs.load`, the original metadata table, the measurement method, spectrum detection (the public API `hs.signals.Signal1D`), and turning a table into a dict.
- `meta.py`: the TEM-DM3 defaults, extraction by `originalName`, the acquisition date and time, the per-method values, the `st_ctime` value, and the mapping to metadata-def keys.
- `images.py`: saving with `signal.save`, the HyperSpy plot, the contrast-adjusted plot, and the spectrum plot.
- `invoice.py`: reading the default values CSV and updating the invoice (including type conversion by the schema).

ProcessingTemplate is not used. The two branches differ in both the number of steps and the outputs, and fitting them into a shared skeleton would leave many empty slots. So the branch is made inside a single `@flow`.

Error codes: v1's outer decorator became `@flow(error_code=50, error_message="ERROR: failed in data processing")`. A `StructuredError` raised in the body keeps its own code (1 here), and other exceptions become 50. This is the same handling as v1's outer decorator. At the time of the record, the code of a `StructuredError` was also overwritten with 50 ([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)), so failures that return code 1 from the inside did not match v1 (see "Verification"). The rewrite did not work around this difference and left it as is.

## Replacement map

| v1 | v2 | Notes |
|---|---|---|
| `workflows.run(custom_dataset_function=datasets_process.dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | — |
| `@catch_exception_with_message(error_message=..., error_code=50)` | `@flow(error_code=50, error_message=...)` | An inner StructuredError keeps its own code (at the time of the record it became 50; #589) |
| `srcpaths.config.custom.get("tem_dm3_mode", False)` | `(config.custom or {}).get("tem_dm3_mode", False)` | Received as `config: RdeConfig` |
| `resource_paths.struct.joinpath(f"{stem}_metadata.csv")` + `to_csv` | `save_csv(table, out, f"{stem}_metadata.csv")` | With a header row (the same as v1's actual output) |
| `Meta(metadata_def)` + `assign_vals` | `build_meta(metadef_values(...), metadef_path)` + `save_meta(..., out)` | — |
| `isinstance(s, hs_signals.signal1d.Signal1D)` | `isinstance(signal, hs.signals.Signal1D)` | Changed to the public API |
| `signal.save(resource_paths.struct / ...)` | `signal.save(out.path_for(kind, filename))` | A file written by the library |
| `plt.savefig(path)` | `save_figure(plt.gcf(), out, filename, kind=kind, dpi=100)` + `plt.close("all")` | — |
| Rewrites invoice_org and copies it to `invoice.json` | `read_json(out.invoice / "invoice.json")` → `updated_invoice` → `save_invoice(invoice, out)` | Reads the current tile's invoice. Does not write back to invoice_org |
| Calls `hs.load` on the same file up to three times | Calls `load_signal` once and passes the result as an argument | Reading has no side effects |

Imports used in the excerpts (only the rdetoolkit names are shown; `updated_invoice`, `default_values`, and so on are names from the rewrite's `em_v2/`):

```python
from pathlib import Path

import hyperspy.api as hs
from hyperspy.signal import BaseSignal

from rdetoolkit import node
from rdetoolkit.nodes import read_json, read_text, save_invoice
from rdetoolkit.types import OutputContext
```

Spectrum detection (v1):

```python
import hyperspy._signals as hs_signals
import hyperspy.api as hs
...
        try:
            s = hs.load(input_path)
            if isinstance(s, hs_signals.signal1d.Signal1D):
                return True
        except Exception:
            err_msg = f"Invalid raw file: {input_path}"
            raise StructuredError(err_msg) from None
        return False
```

Spectrum detection (v2):

```python
@node(version="1.0.0")
def is_spectral(signal: BaseSignal) -> bool:
    """True for a 1-D spectrum (``Signal1D`` and subclasses, e.g. EELS), else an image."""
    return isinstance(signal, hs.signals.Signal1D)
```

Updating the invoice (v1) rewrites the run-wide invoice_org and copies it to the tile.

```python
        invoice_obj = read_from_json_file(resource_paths.invoice_org)
        overwrite_invoicefile_for_dpfterm(
            invoice_obj,
            resource_paths.invoice_org,
            resource_paths.invoice_schema_json,
            new_values,
        )
        invoice_org_obj = InvoiceFile(resource_paths.invoice_org)
        invoice_org_obj.overwrite(resource_paths.invoice.joinpath("invoice.json"))
```

Updating the invoice (v2) reads the current tile's invoice (`out.invoice / "invoice.json"`) and writes only that tile's invoice.

```python
    source = read_json(out.invoice / "invoice.json")
    schema = read_json(paths.tasksupport / "invoice.schema.json")
    save_invoice(updated_invoice(source, schema, default_values(read_text(defaults_path)), method, when), out)
```

A file that HyperSpy writes itself (v2):

```python
@node(version="1.0.0")
def save_signal(signal: BaseSignal, out: OutputContext, kind: str, filename: str) -> Path:
    """``signal.save`` (format by extension: ``.tif`` structured copy, ``.png`` image copy) into ``out``."""
    path = out.path_for(kind, filename)
    signal.save(path)
    return path
```

## Rewrite steps

1. Took the inventory. Traced the calls of each of the two branches from `datasets_process.py` and built the inventory table. Wrote down the per-method / per-type definition file names, which images are output when, and the order in which the invoice is rewritten (default values, `common_data_type`, dates).
2. Aligned the comparison environment. Installed the versions the template pins in both the v1 and v2 environments: hyperspy 2.2.0, exspy 0.3.1, numpy 1.26.4, matplotlib 3.9.4, pandas 2.2.3, and others. As described in "Pitfalls", v1 itself fails with different versions.
3. Created the package. Kept v1's `modules/` for reference and created a new package `em_v2/`.
4. Split the work into nodes.
   - In v1, each analyzer object read the file on its own. This was collapsed into one call to `load_signal`, with the result passed as an argument.
   - The per-method MetaParser classes were combined into branches inside `temdm3_values`.
   - Confirmed that the original metadata CSV and `structured/<stem>.tif` match the v1 output byte for byte, and that the TED metadata.json matches v1's `divided/0001`.
5. Rewrote `main.py` as `workflows.run(flow=pipeline, exit_on_failure=True)`.
6. Wrote tests. There are 25 tests, with at least one per node. Three end-to-end tests run through `workflows.run(flow=pipeline)`.
   - An Em tif succeeds.
   - A broken tif fails with 50 (the same as v1).
   - A broken dm3 failed with 50 in the recorded version (v1 gives 1; #589).
7. Compared against the v1 output. Compared the items in "Verification" for each case.
8. Isolated the differences.
   - Two kinds of difference remained. `file_last_modified_date_time` was a value that changes even between two runs of v1. The ErrorCode difference came from #589.
   - Confirmed that neither was a mistake in the rewrite.

## Pitfalls

- The hyperspy and exspy versions (comparison environment):
  - v1's `is_spectral` refers to the private `hyperspy._signals.signal1d`. This attribute exists only when exspy is installed and has been loaded. The template pins exspy, but its code does not import it.
  - As a result, in an environment with hyperspy 2.5 and no exspy, v1 itself fails on every `.dm3` in Em mode with `Invalid raw file`.
  - Before comparing, align both the v1 and v2 environments to the hyperspy 2.2.0 and exspy 0.3.1 that the template pins. Otherwise the v1 output cannot serve as the baseline.
  - The rewrite uses the public API `hs.signals.Signal1D`.
- `config.custom` at the v1 entry point ([#586](https://github.com/nims-mdpf/rdetoolkit/issues/586)):
  - At the v1 entry point of the recorded version, running the v1 program unchanged lost `srcpaths.config.custom`.
  - As a result, `tem_dm3_mode` could not be read, the processing branched to Em, and the SmartTable (TEM-DM3) case failed with an error saying `metadata-def_DigitalMicrograph.json` was not found (ErrorCode 1).
  - #586 was fixed after the record, and the v1 entry point now passes the `custom:` section as `srcpaths.config.custom`, as in v1.7.1. This case at the v1 entry point was not rerun.
  - The v2 flow reads `RdeConfig.custom`, so it is not affected either before or after the fix.
- The code of an inner `StructuredError`:
  - v1's outer decorator kept the code of an inner `StructuredError` (1 here) as is. The current `@flow(error_code=50)` handles it the same way.
  - The recorded version of `@flow(error_code=50)` overwrote that with 50 too ([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589), fixed later). So the ErrorCode of an unreadable `.dm3` was 1 in v1 and 50 in v2.
  - Bare exceptions give 50 in both v1 and v2.
- Rewriting invoice_org:
  - v1 rewrote the run-wide invoice_org file and copied it to each tile. In SmartTable, invoice_org is `invoice/invoice.json` itself, so the values tile 0 wrote carry over to tile 1.
  - v2 reads the current tile's `out.invoice / "invoice.json"` and writes only that tile's invoice with `save_invoice`. Before calling the flow, the Runner builds each tile's invoice from the registered invoice and the values of its row.
  - The rewrite at the time of the record read `paths.invoice_org`. Back then, `paths.invoice_org` was `invoice/invoice.json` after tile 0 had overwritten it, so the result matched v1.
  - After the record, `paths.invoice_org` in SmartTable started to point to `logs/invoice_org.json`, which stores the original invoice before the rows are merged ([#525](https://github.com/nims-mdpf/rdetoolkit/issues/525)). A rerun with the current code showed that, still reading `paths.invoice_org`, `basic.dataName`, `sample.ownerId` and `sample.names[0]` went back to the original invoice values on both tiles. The rewrite therefore now reads the current tile's invoice.
  - With the new source, tile 0's invoice matches v1. Tile 1's `basic.dataName` gets a value different from tile 0, so it does not match v1, which carries tile 0's value over. Carrying values over to later tiles is a behavior v2 does not support, and writing to the run-wide invoice is documented as an unsupported usage ([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603), [Cases where results differ from v1](/rdetoolkit/en/migration/differences)).
  - The recorded version had no public API for converting value types with invoice.schema.json. So the same rules as v1 were written as a custom function. The built-in node `set_custom_fields` was added after the record (#603), but no comparison was rerun with it in place.
- Files and figures that the library writes itself:
  - Pass HyperSpy's `signal.save` a path from `out.path_for(kind, filename)`.
  - HyperSpy can open several figures, so call `plt.close("all")` after `save_figure`.
  - Set dpi to 100 explicitly to match v1. The default for `save_figure` is 150.
  - The recorded version of `save_figure` was fixed to `bbox_inches="tight"`, so the pixel size did not match v1. Now `bbox_inches=None` writes the whole figure, like v1's `plt.savefig(path)` ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). The pixel comparison was not rerun.
- Values that cannot be reproduced:
  - `file_last_modified_date_time` is built from the input's `st_ctime`, so its value changes with the time the file was placed.
  - In the comparison, a difference in this one item alone is told apart from a mistake in the rewrite.
- v1's implicit behavior:
  - A header row is output even with `to_csv(header=None)`. So the rewrite follows the default of `save_csv`, which writes a header.
  - The other behaviors (the extension checked as a string, the measurement date never written, the x direction of the pixel size dropped, `"[]"` going into the output) determine the output, so they were copied without being fixed.

## Verification

Comparison criteria:

- The file set (including `divided/`)
- invoice.json (content)
- metadata.json (JSON content)
- The original metadata CSV and the `.tif` (bytes)
- The image names
- The ErrorCode in job.failed and the exit code

All inputs were samples bundled with the template. The invoice was `tryout/invoice_sample.json`.

| Case | Content | Result |
|---|---|---|
| smarttable_temdm3 | TEM-DM3, SmartTable (a zip with two `.dm3` files + `smarttable_em.xlsx`), both tiles TED | Matched at the time of the record (2 tiles. The tile order and the invoice carried over are also the same as v1). Rerun after #525 with the code that reads the current tile's invoice: tile 0's invoice matches, and tile 1 differs in `basic.dataName` |
| em_dm3 | Em, one `.dm3` from the zip above | tif / CSV / invoice / image names match. metadata.json differs only in `file_last_modified_date_time` |
| em_tif | Em, the bundled `.tif` | Same as em_dm3 |
| fail_baddm3 | TEM-DM3 invoice mode, a broken `.dm3` | No match in the recorded version. ErrorCode is 1 in v1 and 50 in v2 (#589). The exit code is 1 in both. Not rerun after the fix |

How the mismatches were handled:

- The tile 1 difference in smarttable_temdm3 comes from v1 carrying tile 0's values over to later tiles, a behavior v2 does not support. The code as first published (reading `paths.invoice_org`) put 3 items back to the original invoice values on both tiles after #525, so the source was changed.
- The difference in em_dm3 and em_tif was a single item whose value changes even between two runs of v1. The comparison verdict records it as a mismatch, but the cause is the original template's behavior.
- At the time of the record, fail_baddm3 was recorded as an open issue on the rdetoolkit side (#589), and no workaround was added. #589 is fixed, and with the current code the `StructuredError` code 1 is kept as is, so it should match v1. Until it is rerun, it is treated as unconfirmed.

What could not be verified: EELS / TEM / STEM `.dm3`, image formats (png and others), and `.dm4`. There were no samples for any of them.

For reference, the results of running the v1 program unchanged through the v1 entry point were as follows.

- smarttable_temdm3 failed because of #586 (#586 was fixed after the record. It was not rerun).
- em_dm3 and em_tif differed only in `file_last_modified_date_time`.
- fail_baddm3 matched with ErrorCode 1.

## Applying this to other templates

- For a template that pins dependency library versions, align both the v1 and v2 environments to those versions before comparing.
- Replace uses of private modules (those starting with `_`) with public APIs during the rewrite.
- If v1 rewrote the run-wide invoice_org, read the current tile's `out.invoice / "invoice.json"` and write only that tile's invoice with `save_invoice`. In SmartTable, `paths.invoice_org` is the original invoice before the row is applied (#525), so it does not hold the row values. Check whether the result differs from v1 for input whose content differs from tile to tile.
- When a library writes its own files, pass it a path from `out.path_for(kind, filename)`. Always close figures after saving them.
- If v1's outer decorator kept the code of an inner `StructuredError`, the current `@flow(error_code=)` keeps it too. For failure cases compared on an older version, rerun them and check that the difference is gone.
- For values that change on every run, such as `st_ctime`, check them by running v1 twice. Then you can tell them apart from differences in the rewrite.
