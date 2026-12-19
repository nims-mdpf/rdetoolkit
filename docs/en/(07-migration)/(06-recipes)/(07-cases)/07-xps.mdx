---
title: "RDE_XPS: a line-by-line parser, and how to stop paths that cannot be verified"
slug: migration/cases/xps
sidebar:
  label: RDE_XPS
---

This case rewrites an X-ray photoelectron spectroscopy (XPS) template for v2. A parser that reads line by line while holding state is rewritten as a pure function that takes text and returns values. The path that depends on an external conversion tool is not ported. It is stopped explicitly. The v1 template is at [nims-mdpf/RDE_XPS](https://github.com/nims-mdpf/RDE_XPS).

:::caution[Check the source repository first]
This page rewrites the template at commit [`70e0849`](https://github.com/nims-mdpf/RDE_XPS/tree/70e0849c1c6810a700f51901e880978e4f79343f) (2026-08-25) of [nims-mdpf/RDE_XPS](https://github.com/nims-mdpf/RDE_XPS), and stays at that point in time. Once the source repository supports v2, use that repository instead of this page. When you migrate the template, always check the latest state of the source repository first.
:::

:::warning[Verified scope]
Only the VAMAS format (`.vms`) was compared against the v1 output. The ULVAC-PHI formats (`.spe` / `.pro` / `.ang`) were neither ported nor compared. The rewritten flow stops with an error when it receives ULVAC-PHI input. ULVAC-PHI users should keep using the v1 entry point until that path is ported and verified.
:::

:::note[Recorded version and later fixes]
The comparison used rdetoolkit 1.7.1 for v1 and a 2.0.0rc1-series pre-release for v2. After the record, `@flow(error_code=)` stopped overwriting a `StructuredError` raised in the body ([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)), and the margin options of `save_figure` and `{error}` in `error_message` were added ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). The text follows these fixes, while the comparison results are shown as recorded. The comparison was not rerun.
:::

## About this template

- Target: X-ray photoelectron spectroscopy measurement files. The instrument manufacturer is selected by `xps.manufacturer` in `tasksupport/rdeconfig.yaml`.
  - `scienta_omicron`: `.vms` files in the VAMAS format (ISO 14976). Read in pure Python.
  - `ulvac_phi`: `.spe` / `.pro` / `.ang`. The bundled Windows executable `MPExport.exe` is run under wine to convert them to text, and that text is read.
- Supported modes: invoice only. `extended_mode` is not set. `magic_variable` and `save_thumbnail_image` are enabled.
- v1 structure:
  - `main.py` calls `workflows.run(custom_dataset_function=datasets_process.dataset)`.
  - `dataset` in `modules/datasets_process.py` is wrapped in `@catch_exception_with_message()` (with no arguments).
  - The body of the processing is in `modules_xps/`. It contains a factory, FileReader / MetaParser / GraphPlotter classes per manufacturer and per extension, and the code that outputs the structured files.
  - About 3,600 lines in total, of which about 1,700 lines concern the `.vms` path.
- What this case teaches:
  - How to rewrite a parser that reads line by line while holding state as a pure function that takes text and returns values.
  - How to pass constant metadata and metadata repeated per block straight to `build_meta(..., repeated=...)`.
  - How to handle a template-specific config section (`xps:`) with v2's `config.custom`.
  - The decision to stop a path that depends on an external conversion tool explicitly instead of porting it.

## Inventory of the v1 processing

| Step | v1 code | Output | Conditions and errors |
|---|---|---|---|
| Load settings | `XpsFactory.get_config`: reads `rdeconfig.yaml` itself with `yaml.safe_load`, then overrides it with `custom.no3dimage` from invoice_org | None | StructuredError if the file is missing or unreadable |
| Select the input | `XpsFactory.get_objects`: checks the extension for each manufacturer and chooses the classes to use. Also reads `default_value.csv` | None | `Format Error: Input data extension is incorrect` if the extension is wrong |
| Convert (ULVAC-PHI only) | `convert_raw2txt_with_wine` | Puts the converted text in `structured/` | Requires wine and `MPExport.exe` |
| Read | vms `FileReader.read`: detects the character encoding and reads the header and blocks line by line | None | `end of file: <stem>` if the file ends partway |
| Metadata | Collects values with vms `MetaParser.parse`, calls `Meta.assign_vals` three times (defaults → constants → repeated), then writes with `writefile` | `meta/metadata.json` (constant, and variable rows per block, with units) | Always output |
| Structured files | `StructuredDataProcessor.save_file` | `structured/<stem>.txt` (the header and blocks written out), `structured/<stem>.csv` | If there are multiple blocks, `(dataN)` is appended to the CSV column names |
| Graphs | vms `GraphPlotter.plot_main` | `main_image/<stem>.png`. One `other_image/<stem>_<legend>.png` per series | other_image is output only when there are two or more blocks |
| Rewrite the invoice (ULVAC-PHI only) | `InvoiceWriter.overwrite_invoice_measured_date` | The measurement date in `invoice/invoice.json` | ULVAC-PHI only |
| Runner | Framework | `nonshared_raw/`, `thumbnail/`, `invoice/` (magic variable) | Follows the settings in `rdeconfig.yaml` |
| Errors | `@catch_exception_with_message()` (no arguments) | `job.failed` | Every failure is ErrorCode 1. The message is `Error: <inner message>` |

## Design in v2

The shape of the flow:

```text
main.py: workflows.run(flow=pipeline, exit_on_failure=True)
  pipeline(paths, out, config)               @flow(error_code=1)
    load_settings(config.custom, read_json(paths.invoice_org))
    select_input(paths.rawfiles, settings)
    read_default_values(read_text(default_value.csv))
    read_vamas(read_text(rawfile)) → build_spectra_table
    collect_meta → build_meta → save_meta                 → meta/metadata.json
    render_vamas_text → save_text(kind="struct")          → structured/<stem>.txt
    name_csv_columns → save_csv                           → structured/<stem>.csv
    plot_options → plan_graphs → draw_graph → save_figure → main_image/ and other_image/
  Runner: nonshared_raw/, thumbnail/, invoice/ (as set in rdeconfig.yaml)
```

Built-in nodes:

- `read_json`: reads invoice_org.
- `read_text`: reads `.vms` and `default_value.csv`. Character encodings are handled by the same rules as v1.
- `build_meta` / `save_meta`: build and write metadata.json.
- `save_text(kind="struct")`: writes the `.txt`.
- `save_csv`: writes the `.csv`.
- `save_figure(kind=main_image|other_image)`: writes the images.

Custom nodes (11):

- `load_settings`: reads `config.custom["xps"]` and overrides it with the invoice's `custom.no3dimage` (the counterpart of v1's `get_config`).
- `select_input`: checks the manufacturer and the extension. Stops ULVAC-PHI input with a `StructuredError`.
- `read_default_values`: converts `default_value.csv` into a dict.
- `read_vamas`: the VAMAS parser. Its body lives in a separate module, `vamas.py`.
- `build_spectra_table`: builds pairs of (x, y) columns for each block.
- `collect_meta`: collects the constant values and the repeated columns per block.
- `render_vamas_text`: builds the body of the `.txt`.
- `name_csv_columns`: gives the CSV the same column names as v1.
- `plot_options`: decides the graph title, the axis names, whether to reverse the x axis, and the legend.
- `plan_graphs`: builds the list of images to draw.
- `draw_graph`: draws one figure with the same matplotlib formatting as v1.

ProcessingTemplate was not used. The number and order of the steps (read → metadata → txt → csv → graphs) are fixed by v1, and the number of graphs changes with the number of blocks. Writing it as an ordinary `@flow` with a `for` loop makes the correspondence with v1 easier to follow.

Error codes:

- The v1 decorator takes no arguments, so every failure is ErrorCode 1. In v2 this became `@flow(error_code=1)`.
- Every `StructuredError` raised inside the custom nodes also uses code 1.
- A `StructuredError` raised in the body keeps its own code and message even with `@flow(error_code=...)` (at the time of the record it was overwritten, but this was fixed in [#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)). In this template the inner errors are all code 1 too, so the ErrorCode is the same in either version.

v1's `modules_xps/` remains in the container (the Dockerfile copies it). The v2 flow does not import it, though.

## Replacement map

| v1 | v2 | Notes |
|---|---|---|
| `workflows.run(custom_dataset_function=dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | Exits with 1 on failure and 2 on partial failure |
| `@catch_exception_with_message()` | `@flow(error_code=1)` | The message in `job.failed` has no `Error: ` prefix (see "Pitfalls") |
| `get_config` reads `rdeconfig.yaml` itself with `yaml.safe_load` | `config.custom["xps"]` of `config: RdeConfig` | The top-level `xps:` is moved into `custom` and kept |
| Reads `resource_paths.invoice_org` with `read_from_json_file` | `read_json(paths.invoice_org)` | |
| `rde2util.get_default_values(...)` | Custom node `read_default_values(read_text(...))` | |
| `FileReader.read` (holds the open file as state) | `read_vamas(read_text(rawfile), rawfile.stem)` → `VamasFile` | `read_text` detects the character encoding |
| `assign_vals` three times on `Meta(metadata_def)`, then `writefile` | `build_meta(values, metadef_path, repeated=...)` and `save_meta(..., out)` | Example below |
| `pretreated_data.to_csv(resource_paths.struct / ..., index=False)` | `save_csv(df, out, f"{stem}.csv")` | `index=False` is the default |
| Writes to `open(txt_file, "w")` with `print` | `render_vamas_text` returns a string, written with `save_text(..., kind="struct")` | |
| `fig.savefig(png_file_path)` | `save_figure(fig, out, name, kind=..., dpi=100.0)` | Closing the figure is the caller's job |

Imports used in the excerpts (only the rdetoolkit names are shown; `collect_meta`, `plan_graphs`, `XpsSettings`, and so on are names from the rewrite's package):

```python
from typing import Any

import matplotlib.pyplot as plt

from rdetoolkit import node
from rdetoolkit.exceptions import StructuredError
from rdetoolkit.nodes import build_meta, save_figure, save_meta
```

Metadata (v1):

```python
metaobj.assign_vals(self.default_value)
metaobj.assign_vals(const_meta_info)
metaobj.assign_vals(repeated_meta_info)

metaobj.writefile(str(save_path))
```

Metadata (v2): `collect_meta` gathers the defaults and constants into `values`, and the per-block values into `repeated`.

```python
collected = collect_meta(vamas, defaults)
save_meta(build_meta(collected.values, metadef_path, repeated=collected.repeated), out)
```

```python
    repeated = {k: [block.get(k) for block in blocks] for k in keys if k not in const and k not in columns}
    repeated.update(columns)
    return CollectedMeta(values={**defaults, **const}, repeated=repeated)
```

v1 put lists such as `abscissa_end` in the dict of constants. v2 moves them to `repeated`. Both are items marked `variable` in metadata-def, so the output metadata.json is the same.

Settings (v1):

```python
with open(rdeconfig_file) as file:
    config: dict = yaml.safe_load(file)
...
invoice_obj = read_from_json_file(invoice_org_path)
config["xps"]["no3dimage"] = invoice_obj["custom"]["no3dimage"] \
    if invoice_obj.get("custom", "").get("no3dimage") is not None \
    else False
```

Settings (v2):

```python
@node(version="1.0.0")
def load_settings(custom: dict[str, Any], invoice_org: dict[str, Any]) -> XpsSettings:
    xps = custom.get("xps")
    if not isinstance(xps, dict) or "manufacturer" not in xps:
        msg = "Invalid configuration file: rdeconfig.yaml has no 'xps.manufacturer'"
        raise StructuredError(msg, 1)
    no3dimage = invoice_org.get("custom", {}).get("no3dimage")
    ...
```

The graphs (v2) are split into deciding how many to make (`plan_graphs`), drawing (`draw_graph`), and saving (`save_figure`).

```python
    for graph in plan_graphs(table, options):
        fig = draw_graph(graph, options)
        try:
            save_figure(fig, out, graph.filename, kind=graph.kind, dpi=FIGURE_DPI)
        finally:
            plt.close(fig)
```

## Rewrite steps

1. Inventory: traced the paths called from `dataset` for each combination of manufacturer and extension, and built the inventory table.
   - Wrote down the output conditions (other_image only with two or more blocks, `(dataN)` in the CSV column names).
   - Confirmed that the error code is always 1.
   - Fixed the boundary between the `.vms` path and the ULVAC-PHI path.
2. Package creation: created a new package for v2.
   - `pipeline.py`: the flow
   - `nodes.py`: the nodes
   - `vamas.py`: the parser
   - `main.py` became three lines that only call v2's `workflows.run(flow=...)`.
3. Porting the parser:
   - v1's FileReader keeps state in instance attributes and reads the open file one line at a time. In v2 it became a function `parse_vamas` that takes text and returns `VamasFile(stem, meta, blocks)`.
   - Lines are handled the same way as in v1. Three rules: strip trailing whitespace, remove NUL, and turn `1E37` into `""`.
   - Confirmed with both samples that the `.txt` matches the v1 output byte for byte.
4. Nodes: split the metadata, `.txt`, `.csv`, and graph processing into nodes that return values. Writing was left to built-in nodes. Unit tests that call the nodes directly confirmed that metadata.json produced through `collect_meta`, `build_meta`, and `save_meta` matches v1 as JSON.
5. Flow and main.py: wrote `pipeline` with the steps in v1's order and added `@flow(error_code=1)`.
6. Tests:
   - Wrote per-node tests.
   - Wrote three end-to-end tests that run `workflows.run(flow=pipeline)` on a real input tree. Two succeed, and one fails on an empty file.
   - The failure test confirms that `job.failed` starts with `ErrorCode=1`.
7. Comparison: compared the v1 (rdetoolkit 1.7.1) output and the v2 flow output under the criteria in "Verification". The output of running v2 through the unchanged v1 entry point was compared under the same criteria.
8. Resolving differences:
   - For image resolution, `dpi=100.0` and `figsize=(6.4, 4.8)` were set explicitly to match the v1 defaults.
   - The column naming and the decimal rounding rules were copied from v1.
   - The only remaining differences were the two listed in "Verification".

## Pitfalls

- The template-specific config section:
  - v1 read the top-level `xps:` in `rdeconfig.yaml` by itself. The v2 config is strict and does not accept unknown keys.
  - The top-level `xps:` is moved into `config.custom["xps"]` and kept. In the recorded version, each run then emitted a UserWarning (`Legacy configuration key 'xps' is preserved under custom.`).
  - This case accepted the warning so that tasksupport did not have to change. Now a mapping section goes into `config.custom` without this warning ([#624](https://github.com/nims-mdpf/rdetoolkit/issues/624)). If you write the settings in a v2-format `rdeconfig.yaml` at the project root, put them under `custom:`.
- The message in job.failed:
  - v1 writes `Error: end of file: XPS_empty`, and v2's `@flow(error_code=1)` writes `end of file: XPS_empty`.
  - In the recorded version, setting `error_message=` replaced the inner message and lost it, and there was no format option to add a prefix.
  - Now, a `StructuredError` raised in the body keeps its own message even with `error_message=` ([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)). `{error}` in `error_message` is available only for other exceptions ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). So to add the `Error: ` prefix to a failure stopped with a `StructuredError`, you have to write the prefix in the raised message itself. This rewrite accepted the prefix difference.
- `default_value.csv`: in the recorded version, no built-in node read a tasksupport file in `key,value` format as a dict. `read_csv_with_header` returns a DataFrame. A custom node of a few lines (`csv.DictReader`) handled it. After the record, a built-in node `read_key_values` that returns the same result as v1's `get_default_values` was added ([#629](https://github.com/nims-mdpf/rdetoolkit/issues/629)). Comparisons with it swapped in were not rerun.
- Saving images: the recorded version of `save_figure` always saved with `bbox_inches="tight"`, so the image size differed from v1's `fig.savefig` (the file names were the same). Now `bbox_inches=None` writes the whole figure, as in v1 ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). The image comparison was not rerun.
- The fine rules of a line-by-line parser: the most work in the port went into keeping v1's line handling unchanged down to the byte. The details that were reproduced are recorded in comments in the parser.
  - The four header lines are read without checking for the end of the file. A blank line there therefore causes a `ValueError`.
  - `1E37` is the VAMAS marker for "no value" and is replaced with `""`.
  - Abscissa values are rounded to the number of decimal places of the increment.
- Reproducing the original template's behavior. The following points were reproduced as v1 behaves.
  - The `.txt` code has logic that wraps multi-line `comment` / `block_comment` in quotes. But the values are overwritten with the originals before output, so they are output without quotes.
  - The fields reserved for future extension in the VAMAS experiment header (experiment entries) are read using the count of block entries.
  - `measurement.measured_date` is computed from the date, but it is not in metadata-def, so it does not remain in the output. v1 calls `.astimezone()` on a date with no time, so the computed result depends on the time zone of the runtime environment.
  - The XML model left over from the XRD template (`models.py`) is used only for type aliases, so it was not moved to v2.
- The ULVAC-PHI path (not ported):
  - In v1, this path runs the conversion tool `MPExport.exe` under wine, writes the resulting text to `structured/`, and then reads it. In v1, the code for reading `.spe` / `.pro`, the metadata, and the graphs alone is about 1,900 lines.
  - The recorded version had no built-in node that calls an external conversion tool. After the record, a built-in node `run_program` was added ([#630](https://github.com/nims-mdpf/rdetoolkit/issues/630)). With `wine="auto"`, it prefixes `wine` on systems other than Windows and converts path arguments to the Windows form. Whether this path can be ported with `run_program` has not been tried.
  - This path cannot be verified (see "Verification"). So in the v2 flow, `select_input` explicitly stops input for this path with a `StructuredError` (code 1). It never silently produces different output.

```python
    if settings.manufacturer != "scienta_omicron":
        # ULVAC-PHI needs MPExport.exe under wine (not ported: no oracle could be produced without wine)
        msg = f"ULVAC-PHI input ({suffix}) is not supported by this flow: the MPExport.exe conversion under wine is not ported"
        raise StructuredError(msg, 1)
```

## Verification

Comparison criteria:

- The file set
- `invoice/invoice.json`
- `meta/metadata.json` (compared as JSON, including the unit and the variable rows)
- The `.txt` and `.csv` in `structured/` (compared byte for byte)
- The image file names
- The ErrorCode in `job.failed`

Images were compared by name only. The matplotlib in the comparison environment differs from the version the template pins, and the recorded version of `save_figure` saved with `bbox_inches="tight"`. The body of the `job.failed` message was also left out of the comparison.

All inputs were the samples bundled with the template.

| Case | Input | Result of the v2 flow |
|---|---|---|
| 1 block | `XPS.vms` and the bundled invoice | Match. txt / csv / invoice match byte for byte, metadata matches as JSON, and the image names (1 main_image) match |
| 5 blocks | `Si_SR.vms` and the tryout invoice | Match. The names of 1 main_image and 5 other_image files, the `(dataN)` CSV column names, the txt bytes, and the 5 variable rows all match |
| Empty file | `XPS_empty.vms` (0 bytes) | Match. ErrorCode 1 in both v1 and v2 (`end of file: XPS_empty`) |

Running the unchanged v1 code through v2's compatibility entry point also matched in all three cases.

Accepted differences:

1. The `job.failed` message has no `Error: ` prefix. The ErrorCode matches.
2. The image sizes differ. This comes from `bbox_inches="tight"` in the recorded version. The file names match.

What could not be verified (ULVAC-PHI):

- The ULVAC-PHI (`.spe` / `.pro` / `.ang`) path was not verified.
- The template includes `XPS.spe` and `XPS.pro`. But the conversion requires wine (32-bit) and the bundled Windows executable, and cannot run outside the template's Docker image.
- The converted text is not in the template either, so no baseline for comparison (v1 output) could be produced.
- For this reason the v2 flow does not port this path, and raises an error as soon as it receives such input. ULVAC-PHI users need to keep using the v1 entry point until the path is ported and verified.

Size, roughly: v2 is about 600 lines (`main.py`, the flow, the nodes, the parser), and the tests are about 240 lines. v1's `.vms` path was about 1,700 lines.

## Applying this to other templates

- Make the parser a "text → values" function. Turn a FileReader that holds an open file as state into a function that takes the string read by `read_text` and returns a dataclass. Copy the fine per-line rules (how whitespace is stripped, the marker for invalid values, how the end of the file is detected) without changing them, and record them in comments.
- For metadata, just pass `values` and `repeated` separately. v1's `assign_vals` order (defaults → constants → repeated) can be expressed with `{**defaults, **const}` and `repeated=`. Passed as is, `build_meta` does the filtering by metadata-def, the type conversion, and the unit assignment the same way v1 did.
- Read template-specific settings from `config.custom`. A custom top-level section is moved into `custom`. At the time of the record, each move emitted a warning, but now a mapping section emits no warning ([#624](https://github.com/nims-mdpf/rdetoolkit/issues/624)). Write code that assumes `config.custom`, and if you can, also move the section under `custom:` on the tasksupport side.
- Keep the inner and outer error codes the same. If the v1 decorator takes no arguments, use `@flow(error_code=1)` and give inner `StructuredError`s the same code. Then the result does not depend on how a given `@flow` version handles them.
- Do not port paths that cannot be verified. Stop them explicitly. For paths that depend on external tools or on inputs you do not have, port only the part you can verify. Make the rest fail with a clear message, and document that scope.
- Split graphs into "plan", "draw", and "save". Use a node that decides the number and names, a node that draws one figure, and the built-in `save_figure`. Then a unit test can check the number and names without producing any images.
