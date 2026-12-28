---
title: "RDE_SAXS: separating heavy computation from writing output"
slug: migration/cases/saxs
sidebar:
  label: RDE_SAXS
---

This case rewrites a small-angle X-ray scattering (SAXS) template for v2. It separates a heavy differential-evolution fit from file I/O, outputs the plotly HTML with the same content as v1, and draws figures without global matplotlib settings. The v1 template is at [nims-mdpf/RDE_SAXS](https://github.com/nims-mdpf/RDE_SAXS).

:::caution[Check the source repository first]
This page rewrites the template at commit [`1552352`](https://github.com/nims-mdpf/RDE_SAXS/tree/155235216a76076bdbfde1a2c3538d314d64edbf) (2026-07-23) of [nims-mdpf/RDE_SAXS](https://github.com/nims-mdpf/RDE_SAXS), and stays at that point in time. Once the source repository supports v2, use that repository instead of this page. When you migrate the template, always check the latest state of the source repository first.
:::

:::note[Recorded version and later fixes]
The comparison used rdetoolkit 1.7.1 for v1 and a 2.0.0rc1-series pre-release for v2. After the record, the default indent of `save_meta` and the margin options of `save_figure` changed ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)), and `@flow(error_code=)` stopped overwriting a `StructuredError` raised in the body ([#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)). In addition, `set_custom_fields`, which casts invoice custom values with the schema, was added ([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603)). The body is written to match these, and the comparison results are shown as recorded. The comparison was not rerun.
:::

## About this template

- The target is small-angle X-ray scattering measurement data.
  - Input: Rigaku `.ras` / `.rasx`, or a user-defined CSV.
  - When one reference (blank) file is added, it also outputs the subtracted intensity (`Corrected:`).
- Modes: invoice mode only. `saxs:` in `rdeconfig.yaml` (`manufacturer`, `mode`, `main_image_setting`) switches between three variants.
  - `saxs`: structures ras / rasx.
  - `saxs_fitting`: structures ras / rasx and fits the particle size distribution.
  - `saxs_fitting_csv`: fits with a CSV as the input.
- v1 structure: about 4600 lines.
  - `main.py` calls `workflows.run(custom_dataset_function=datasets_process.dataset)`.
  - `modules_saxs/`: the factory, readers, and the metadata, invoice, and figure handlers.
  - `modules_tool/`: the differential-evolution fit `saxs_fit_de.py` and the figure drawing `csv2graph.py`.
- What this case teaches:
  - Putting heavy numerical computation (differential evolution, parallel execution with joblib) into nodes and separating it from file I/O.
  - Outputting the plotly HTML with the same content as v1.
  - Drawing figures without global matplotlib settings.
  - Migrating a v1 template that has no error decorator.

## Inventory of the v1 processing

| Step | v1 code | Output | Conditions and errors |
|---|---|---|---|
| Check settings and input | `SaxsFactory.get_config` / `get_objects`: validates `saxs:`. Up to 2 input files. Checks the extension and selects `metadata-def_<maker>_<ext>.json` | — | All are StructuredError (code 1) |
| Tell measurement from reference | Each reader: the file with the shorter stem is the measurement, the longer one is the reference | — | — |
| Read and convert | ras / rasx / csv readers: q = 4π/λ·sinθ. Columns are `data:` / `ref:` / `Corrected:` | — | Invalid format: `Cannot read the file because it is formatted incorrectly` (code 1) |
| Fit (saxs_fitting) | `saxs_fit_de`: tries 10 seeds in parallel with joblib and takes the one with the lowest cost. Each worker appends to the log | `structured/<stem>_fitting.log`, `other_image/gaussian_distribution_<region>.png` | Does not converge: StructuredError |
| CSV | `structured_handler.save_csv` | `structured/<base>[_fitting][_N].csv`, `saxs_fitting_results.csv` (`%.5f`) | — |
| rasx members | `save_structured_contents` | `structured/<member>` | Only for rasx |
| Figures (saxs) | `graph_handler.plot_main` | `main_image/<base>.png`, `other_image/<base>_raw_ref.png` (when there is a reference), `structured/<base>.html` | — |
| Figures (fitting) | Same as above | `main_image/<base>_fitting.png`, `other_image/<base>.png`, `structured/<base>_fitting.html`, `structured/<base>_raw.html` | With 2 regions, the overlay goes to `main_image/<stem of rawfiles[0]>.png` |
| Measurement date | `invoice_handler.overwrite_invoice_measured_date`: casts the date from the instrument header to `YYYY-MM-DD` according to the schema, writes it to invoice_org, then copies it to the tile's invoice | `invoice/invoice.json` | Only when empty |
| Metadata | `Meta(metadata_def)`: header values go into variable rows; `main_image_setting` and the fit results become constants | `meta/metadata.json` | — |
| Overall | No error decorator | `job.failed` | The template's StructuredError uses code 1 |

## Design in v2

The shape of the flow:

```text
workflows.run(flow=pipeline, exit_on_failure=True)
└─ pipeline(paths, out, config)   @flow
     load_settings(config) → select_inputs(paths.rawfiles) → read_json(metadef) → read_measurement
     [saxs_fitting: fit_measurement(log via save_text) → save_size_distributions]
     → collect_meta
     for each region: save_region_csv → plot_saxs_region or plot_fitting_region
     → [save_fit_results] → [rasx: save_rasx_members]
     → build_invoice → save_invoice(if changed)
     → meta_constants → build_meta(..., repeated=...) → save_meta
     → [2 regions: plot_two_regions]
```

- The package is `saxs/`. It is split into pure-function modules and nodes.
  - Pure functions: `settings`, `ras`, `rasx` (and `rasx_models` carried over from v1), `csv_input`, `fitting` (the numerical computation is unchanged from v1), `meta_rules`, `invoice_rules`, `plotting`.
  - Nodes: `nodes.py`.
- Built-in nodes: `read_text`, `read_json`, `save_csv` (including `float_format="%.5f"`), `save_text` (HTML, logs, rasx members), `save_figure` (kind, dpi), `save_invoice`, `build_meta` + `save_meta`.
- There are 14 custom nodes. The main ones:
  - `load_settings`: validates with v1's messages.
  - `select_inputs`: checks the number of inputs and the extensions, tells the measurement from the reference, and decides the output names.
  - `read_measurement`.
  - `fit_measurement`: fits, and writes the log with `save_text`, including on failure.
  - `save_size_distributions`, `save_region_csv`, `save_fit_results`, `save_rasx_members`.
  - `plot_saxs_region` / `plot_fitting_region` / `plot_two_regions`.
  - `collect_meta`, `meta_constants`.
  - `build_invoice`: fills in the measurement date and casts it with the schema.
- ProcessingTemplate is not used. The places where the steps change by mode (whether to fit, the kind of figure) only need an `if`. There are no sibling templates that share a common skeleton.
- Error codes: v1 has no decorator, so `@flow` gets no `error_code`. Errors the template detects are raised with an explicit code, as `StructuredError(msg, 1)`.

## Replacement map

| v1 | v2 | Notes |
|---|---|---|
| `workflows.run(custom_dataset_function=datasets_process.dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | — |
| `SaxsFactory.get_config` (reads the YAML) | `config.custom["saxs"]` of `config: RdeConfig` | — |
| `resource_paths.rawfiles` | `paths.rawfiles` | — |
| `to_csv(struct/...)` | `save_csv(frame, out, name)`, `save_csv(table, out, "saxs_fitting_results.csv", float_format="%.5f")` | — |
| Each worker appends to the log file | `fit_regions` returns the log as a string, and `save_text(log.text, out, log_name)` writes it | Written on failure too |
| Drawing with `plt` state + `fig.savefig(path)` | A private `Figure` created inside `rc_context` + `save_figure(fig, out, name, kind=..., dpi=...)` | dpi is v1's default 100; fit figures use 300 |
| `plotly.offline.plot(fig, filename=...)` | `plotly.tools.return_figure_from_figure_or_data` + `plotly.io.to_html(...)` → `save_text` | See "Pitfalls" |
| Gaussian distribution figure (v1 uses `rdetoolkit.graph.api.csv2graph`) | Custom Figure + `save_figure` | `csv2graph` is exposed from `rdetoolkit.graph`, but it is not a built-in node |
| `overwrite_invoicefile_for_dpfterm` + `InvoiceFile.overwrite` | `build_invoice` (custom cast) → `save_invoice` | Writes only to the tile's invoice |
| `Meta(metadata_def)` + `assign_vals` + `writefile` | `build_meta(map_original_names(const, metadef), metadef_path, repeated=...)` + `save_meta` | — |

Imports used in the excerpts (only the rdetoolkit names are shown. `fit_regions`, `FitFailedError`, `RegionFit`, and others are names from the rewrite's `saxs/` package):

```python
from rdetoolkit import node
from rdetoolkit.exceptions import StructuredError
from rdetoolkit.nodes import save_text
from rdetoolkit.types import OutputContext
```

Processing by mode (before / after):

```python
# v1 modules_saxs/datasets_process.py (the saxs_fitting branch)
if mode == "saxs_fitting":
    for data, meta, fitting_data, fitting_result in module.file_reader.read(resource_paths):
        region_num = module.file_reader.get_region_number()
        const_meta, repeat_meta = module.meta_parser.parse(meta)
        module.structured_processor.save_csv(resource_paths, fitting_data, fitting_result, region_num=region_num)
        if resource_paths.rawfiles[0].suffix == ".rasx":
            compressd_files = module.file_reader.get_files_from_rasx(resource_paths.rawfiles[0])
            module.structured_processor.save_structured_contents(resource_paths, compressd_files)
        module.graph_plotter.plot_main(data, resource_paths, region_num, repeat_meta, fitting_data)
        module.invoice_writer.overwrite_invoice_measured_date(
            resource_paths.rawfiles[0].suffix, resource_paths, const_meta, repeat_meta,
        )
    module.meta_parser.set_const_meta(config, fitting_result)
```

```python
# v2 saxs/pipeline.py
fits = None
if settings.mode == "saxs_fitting":
    fits = fit_measurement(measurement, selection, settings, out)
    save_size_distributions(fits, out)
collected = collect_meta(measurement, selection, metadef)

count = len(measurement.regions)
for index, region in enumerate(measurement.regions, start=1):
    if fits is None:
        save_region_csv(region.data, selection, settings, index, count, out)
        plot_saxs_region(region.data, selection, settings, target_name(collected), index, count, out)
    else:
        save_region_csv(fits[index - 1].fitted, selection, settings, index, count, out)
        plot_fitting_region(region.data, fits[index - 1], selection, settings, index, count, out)
```

The fit log (separating computation from writing):

```python
# v2 saxs/nodes.py
@node(version="1.0.0")
def fit_measurement(measurement: Measurement, selection: InputSelection, settings: SaxsSettings,
                    out: OutputContext) -> list[RegionFit]:
    sample_id = selection.data.stem
    log_name = f"{sample_id}_fitting.log"
    regions = {region.key: region.fit_input for region in measurement.regions}
    try:
        fits, log = fit_regions(regions, sample_id, str(selection.data), settings.bounds)
    except FitFailedError as err:
        save_text(err.log.text, out, log_name)
        raise StructuredError(err.message, 1) from None
    save_text(log.text, out, log_name)
    return fits
```

## Rewrite steps

1. Inventory: read the v1 code and built the inventory table. Ran it on v2 through the v1 entry point unchanged and compared it with the v1 (1.7.1) output. Everything except the HTML and the fit log matched.
2. Package creation: created `saxs/`, which does not import v1's `modules_saxs/` or `modules_tool/`.
   - Input classification and settings validation moved into `settings.py`.
   - The readers moved into `ras.py` / `rasx.py` / `csv_input.py`.
   - The fit moved into `fitting.py`. The seeds, the bounds, and the SciPy calls are unchanged.
3. Nodes: made the computation that writes no files (the fit, metadata collection, computing the invoice update values) into pure functions. Writing happens inside nodes, through built-in nodes. v1's rule that "every drawing failure becomes `Error: Could not draw graph` (code 1)" is converted the same way in the figure nodes.
4. main.py: reduced to `rdetoolkit.workflows.run(flow=pipeline, exit_on_failure=True)`.
5. Tests: 30 tests pass.
   - Per-node unit tests (using `rdetoolkit.testing.make_output_context`). These include a synthesized 2-region RAS.
   - An end-to-end test that runs the saxs_rasx case with `workflows.run(flow=pipeline)` and checks it against the v1 output by bytes / JSON.
   - `rdetoolkit nodes lint` reported 0 violations.
6. Comparison: compared 5 cases with the v1 output (see "Verification"). The fit takes about 100 seconds per case on 16 cores.
7. Resolving differences:
   - Matched the content of the plotly HTML (the order of the layout keys).
   - Matched the figure dpi (100 / 300).
   - Matched the key mapping of the rasx metadata (including units in the `$Key` form).
   - Matched the naming rules for 2 regions.

## Pitfalls

- Reproducing the plotly HTML:
  - v1 wrote the file with `plotly.offline.plot(fig, filename=..., auto_open=False)`.
  - To get the same content as a string, the figure had to go through `plotly.tools.return_figure_from_figure_or_data(fig, True)` before calling `plotly.io.to_html(figure, config={"responsive": True}, include_plotlyjs=True, ...)`. Without this step, the order of the layout keys does not match v1.
  - It is written with `save_text`. The recorded version had no built-in node for HTML.
  - After the record, a built-in node `save_html_figure` that writes a plotly Figure was added ([#625](https://github.com/nims-mdpf/rdetoolkit/issues/625)). However, it has no argument for passing `config=`, and the div id is a fixed value derived from the file name. Whether it produces the same content as v1 has not been checked.
- Global matplotlib settings: v1 modified rcParams before drawing. In v2, each figure is created as a private `Figure` inside `mpl.rc_context(...)`, so the settings do not leak into other figures.
- dpi: v1's `fig.savefig(path)` does not set dpi (the rcParams default of 100). The default of `save_figure` is 150, so set `dpi=` explicitly.
- Margins: in the recorded version, `save_figure` was fixed at `bbox_inches="tight"`, and the pixel size sometimes did not match v1. Figures were compared by image name. Now `bbox_inches` / `pad_inches` can be set, and `bbox_inches=None` writes the whole figure, like v1's `fig.savefig(path)` ([#590](https://github.com/nims-mdpf/rdetoolkit/issues/590)). The pixel comparison was not rerun.
- An rdetoolkit drawing function that v1 used: the Gaussian distribution figure was drawn with `rdetoolkit.graph.api.csv2graph`. `csv2graph` is exposed from `rdetoolkit.graph`, but it is not a built-in node. This rewrite draws it with a custom Figure and saves it with `save_figure`. The recorded version of `plot_lines` had no `xlim` / `ylim` option. These were added after the record ([#626](https://github.com/nims-mdpf/rdetoolkit/issues/626)), but comparisons with them swapped in were not rerun.
- The fit log: in v1, each worker process appended to the same log file. In v2, `fit_regions` returns the log as a string, and the node writes it with `save_text`. On failure too, it writes the log so far and then raises `StructuredError(msg, 1)`. The log contains the run time, so its content changes on every run (see "Verification").
- Casting the invoice: the recorded version had no public API to cast invoice custom values with the schema. A function was written that, like v1's `castval`, formats `date` / `date-time` / `time` with dateutil. After the record, the built-in node `set_custom_fields` was added ([#603](https://github.com/nims-mdpf/rdetoolkit/issues/603)), but the comparison has not been rerun with it in place.
- Error codes:
  - v1 has no decorator, so `@flow` gets no `error_code` either.
  - A `@flow` with no options keeps the code and message of a `StructuredError` from the body as they are. A bare exception becomes 3001.
  - Adding `error_code` changes the code of exceptions other than `StructuredError` from v1. A `StructuredError` keeps its own code even with `error_code` (at the time of the record it was overwritten, but this was fixed in [#589](https://github.com/nims-mdpf/rdetoolkit/issues/589)). For templates that had no decorator in v1, it is safer not to add it.
- Reproducing the original template's behavior (all reproduced to give the same output as v1):
  - In a 2-region fit with a reference file, the raw-data figure is always numbered `_1`, so the second region overwrites the first.
  - The raw-data figure of the fit has q on the x axis, but its label is `2theta (deg)`.
  - The fit uses a fixed λ = 0.154 nm and q [1/nm]. The saxs CSV, on the other hand, uses the wavelength from the header and q [1/Å].
  - For the rasx measurement date, a date with no time zone is converted from the execution environment's local time zone to Asia/Tokyo. So in time zones east of Japan, it becomes one day earlier.
  - `tasksupport/metadata-def.json` is not used.

## Verification

The comparison baseline is the output of v1 (rdetoolkit 1.7.1) for the same input. The items compared were:

- The file set
- `invoice.json` (the measurement date, the description of the fit results)
- `metadata.json` (including unit and variable)
- The CSVs and rasx members in `structured/`
- The image names
- The ErrorCode in `job.failed`

Inputs used:

- The RDE_SAXS repository does not publish measurement data (as stated in the tryout description). The `inputdata/` that the tests refer to is not committed either.
- The inputs were the test data of the public repository [RDE_XRD](https://github.com/nims-mdpf/RDE_XRD) (Rigaku `test.ras`, `test_material.ras`, `test.rasx`).
- The invoice came from `tryout/`, and the tasksupport from `templates/<kind>/tasksupport`.

| Case | Input | Result |
|---|---|---|
| saxs_ras_ref | saxs, test.ras (measurement) + test_material.ras (reference) | Match (except the HTML). The measurement date is 2017-11-21 |
| saxs_rasx | saxs, test.rasx | Match (except the HTML). The rasx members and the measurement date also match |
| fit_ras | saxs_fitting, test.ras | Match (except the HTML and the log). The fit CSV matches byte for byte |
| fit_csv | saxs_fitting_csv, the `structured/test.csv` that v1 output for saxs_ras_ref (the CSV input format described in the manual) | Match (except the HTML and the log) |
| fail_garbage | A .ras with no header and no data | Match (ErrorCode 1. The message is also the same) |

- Details of the matches:
  - The CSVs matched byte for byte.
  - invoice.json matched byte for byte.
  - metadata.json matched as JSON. This is because the recorded version's `save_meta` wrote with 2 spaces and v1 wrote with 4 spaces. The current `save_meta` writes 4 spaces by default, but this was not rerun.
  - The image names matched.
- Accepted differences (properties of the template):
  - `structured/*.html`: plotly assigns a random div id (UUID) on every run, so two runs of v1 also differ from each other. After normalizing the UUIDs, it matched v1.
  - `structured/<stem>_fitting.log`: it contains the run time, and in v1 the line order also changes with the write order of the parallel workers. After normalizing the times and the order, it matched.
- Running on v2 through the v1 entry point unchanged gave the same results.
- Not verified:
  - RAS / rasx with 2 regions: there are no samples. Only unit tests with synthesized files were done.
  - Fitting rasx, and rasx reference pairs.

## Applying this to other templates

- Make heavy computation into pure functions that write no files, and have the node only write the result to `out`. Avoid designs where each parallel process writes to a file. In this case, the numerical code was moved without changes, and the fit CSV matched byte for byte.
- Replace v1 code that modifies matplotlib rcParams with `rc_context` and a private `Figure`, and pass `dpi` to `save_figure` explicitly.
- During the inventory, check whether v1 writes files directly, for example through rdetoolkit's drawing functions. If it does, plan to replace those with saving through `out`.
- For templates that had no error decorator in v1, do not add `error_code` to `@flow`. Give errors the template detects an explicit code with `StructuredError(msg, code)`.
- Check output that changes on every run, such as plotly output or logs, with a normalized comparison. If you show that two v1 runs also differ, you can treat it as a property of the template.
