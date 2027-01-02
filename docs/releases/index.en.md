# Changelog

## Version Index

| Version | Release Date | Key Changes | Details |
| ------- | ------------ | ----------- | ------- |
| v1.7.2  | unreleased   | Let SmartTable `inputdataN` name a folder in the ZIP / Keep `uri` / `uuid` / `markdown` string values unchanged instead of parsing them as dates / Keep categorical and datetime tick labels under the default csv2graph axis formatting / Cap `polars` below 2.0 and `charset-normalizer` below 3.5 / Stop `artifact` from writing an empty ZIP by default | [v1.7.2](#v172-unreleased) |
| v1.7.1  | 2026-07-29   | Decode cp932 filenames correctly when extracting ZIP archives created on Japanese Windows / Protect ZIP extraction from path traversal | [v1.7.1](#v171-2026-07-29) |
| v1.7.0  | 2026-07-13   | **BREAKING**: SmartTable row CSV excluded from `rawfiles` / `smarttable_rowfile` renamed to `smarttable_rawfile` / `save_table_file: true` original file now registers at `divided/0001` / SmartTable `meta/` columns now require `metadata-def.json` / csv2graph legend placement policy and axis tick label formatting added | [v1.7.0](#v170-2026-07-13) |
| v1.6.4  | 2026-06-03   | Fix SmartTable data registration order to follow table row order / Remove direct click dependency from CLI | [v1.6.4](#v164-2026-06-03) |
| v1.6.3  | 2026-04-13   | Fix SmartTable new sample `sampleId` set to None instead of empty string / Support uppercase image extensions in thumbnail copy | [v1.6.3](#v163-2026-04-13) |
| v1.6.2  | 2026-03-16   | Fix silent inheritance of dummy sampleId when SmartTable specifies `sample/names` / Improve error messages for missing SmartTable file references in zip | [v1.6.2](#v162-2026-03-16) |
| v1.6.1  | 2026-03-10   | chardet public API migration (Python 3.14 compat) / SmartTable custom field type cast fix | [v1.6.1](#v161-2026-03-10) |
| v1.6.0  | 2026-02-18   | **BREAKING**: Python 3.9 support dropped (minimum 3.10+) / direct `pytz` dependency removed / `gen-invoice` command added / AI agent guide embedded / Agent Skills added | [v1.6.0](#v160-2026-02-18) |
| v1.5.3  | 2026-02-03   | SmartTable sample.ownerId auto-assignment / Missing rawfile error improvement / invoicefile.py bug fixes | [v1.5.3](#v153-2026-02-03) |
| v1.5.2  | 2026-01-27   | CLI validate exit codes / metadata-def validation fix / Config error messages / Python 3.9 deprecation / PBT infrastructure | [v1.5.2](#v152-2026-01-27) |
| v1.5.1  | 2026-01-21   | SmartTable row data direct access / Variable array feature support in description | [v1.5.1](#v151-2026-01-21) |
| v1.5.0  | 2026-01-09   | Result type / Typer CLI + validate / Timestamped logs / Lazy imports / Python 3.14 | [v1.5.0](#v150-2026-01-09) |
| v1.4.3  | 2025-12-25   | SmartTable data integrity fixes / csv2graph HTML destination + legend/log-scale tweaks | [v1.4.3](#v143-2025-12-25) |
| v1.4.2  | 2025-12-18   | Invoice overwrite validation / Excel invoice consolidation / csv2graph auto single-series / MultiDataTile empty input | [v1.4.2](#v142-2025-12-18) |
| v1.4.1  | 2025-11-05   | SmartTable rowfile accessor / legacy fallback warnings | [v1.4.1](#v141-2025-11-05) |
| v1.4.0  | 2025-10-24   | SmartTable `metadata.json` auto-generation / LLM-friendly traceback / CSV visualization utility / `gen-config` | [v1.4.0](#v140-2025-10-24) |
| v1.3.4  | 2025-08-21   | Stable SmartTable validation | [v1.3.4](#v134-2025-08-21) |
| v1.3.3  | 2025-07-29   | Fixed `ValidationError` handling / Added `sampleWhenRestructured` schema | [v1.3.3](#v133-2025-07-29) |
| v1.3.2  | 2025-07-22   | Strengthened SmartTable required-field validation | [v1.3.2](#v132-2025-07-22) |
| v1.3.1  | 2025-07-14   | Excel invoice empty-sheet fix / Stricter `extended_mode` validation | [v1.3.1](#v131-2025-07-14) |
| v1.2.0  | 2025-04-14   | MinIO integration / Archive generation / Report tooling | [v1.2.0](#v120-2025-04-14) |

# Release Details

## v1.7.2 (unreleased)

!!! info "References"
    - Key issues: [#622](https://github.com/nims-mdpf/rdetoolkit/issues/622), [#787](https://github.com/nims-mdpf/rdetoolkit/issues/787), [#789](https://github.com/nims-mdpf/rdetoolkit/issues/789)
    - Pull requests: [#650](https://github.com/nims-mdpf/rdetoolkit/pull/650),
      [#551](https://github.com/nims-mdpf/rdetoolkit/pull/551),
      [#544](https://github.com/nims-mdpf/rdetoolkit/pull/544),
      [#530](https://github.com/nims-mdpf/rdetoolkit/pull/530),
      [#552](https://github.com/nims-mdpf/rdetoolkit/pull/552),
      [#795](https://github.com/nims-mdpf/rdetoolkit/pull/795)

#### Highlights

- The SmartTable `inputdataN` columns can name a folder in the ZIP. Every file
  in the folder, subfolders included, is registered in one data tile
- String fields with `format: "uri"`, `"uuid"` or `"markdown"` no longer fail
  in Excel invoice, SmartTable `custom/` and `meta/` columns, and metadata-def
  values; the value is kept as given
- The default csv2graph axis formatting no longer replaces the tick labels of
  string (categorical) and datetime axes with numbers
- `rdetoolkit artifact` without `--exclude` no longer writes an empty ZIP
- `polars` is capped below 2.0, because `make-excelinvoice` fails in an
  environment that has polars 2.x
- `charset-normalizer` is capped below 3.5
- Wheels for 32-bit Linux (glibc, manylinux i686) are no longer provided

### New Features

#### Folder Paths in SmartTable `inputdataN` (Issue #789)

**Background**: The `inputdataN` columns accepted only files in the ZIP. A
folder failed with `SmartTable row N references missing file in uploaded zip`,
so registering a folder written by an instrument as one data tile meant listing
each of its files in its own column.

**Changes**:

- An `inputdataN` value is still matched against files first. Only a value
  that matches no file is matched against the folders of the ZIP, so inputs
  that succeed today give the same result
- A matching folder puts every file below it, subfolders included, at the
  position of its cell, in path order. `rawfiles` holds files only
- Folders are matched by whole path components (`folder1` matches
  `wrap/folder1` but not `xfolder1`). `/` and `\` around the value are ignored
- A name found at two or more folders is a new error,
  `SmartTable row N references folder that matches multiple folders in uploaded zip`.
  Writing the parent folder too resolves it
- A folder without files, and a value that matches neither a file nor a folder,
  keep the existing error message
- A folder that holds several files with the same name is accepted. Files are
  saved to the `raw` and `nonshared_raw` folders under their file name only, so
  of files with the same name only the last one in path order remains there
  (as in ExcelInvoice folder mode)

### Documentation

- The File Mode and Folder Mode page now matches the implementation: the header
  of column A in the ExcelInvoice (`data_file_names/name` or anything else)
  selects the mode, not the structure of the ZIP
- The SmartTable `inputdataN` description now states the ZIP path that
  `data1/file1.txt` requires

### Bug Fixes

#### Do Not Parse Non-Date String Formats as Dates (Issue #622)

**Problem**: `castval(value, "string", fmt)` passed every non-empty `fmt` to the
date conversion, which only knows `date`, `date-time` and `time`. A string field
with `format: "uri"`, `"uuid"` or `"markdown"` (all valid in
`invoice.schema.json`) therefore failed with `Unknown string format: ...`, or
with `ERROR: unknown format in metaDef` when the value happened to parse as a
date (for example `"12"` in a markdown field).

**Changes**:

- Convert a string value only when its format is `date`, `date-time` or `time`;
  any other format returns the value unchanged, as `format` absent already did
- The fix applies to every caller of `castval`: Excel invoice custom columns,
  SmartTable `custom/` and `meta/` columns, and `Meta.assign_vals`

#### Stop `artifact` from Writing an Empty ZIP by Default (Issue #787)

**Problem**: The built-in exclusion `.*` was compiled as a regular expression
and searched against absolute paths, so it matched every file. Without
`--exclude`, `rdetoolkit artifact` exited successfully with an empty ZIP.

**Changes**:

- Without `--exclude`, leave out only path components inside the source
  directory that start with `.` or are named `venv` or `site-packages`
- Search explicit `--exclude` regular expressions against the path relative to
  the source directory, so a hidden parent directory such as `.checkout/` no
  longer matches. Explicit patterns still replace the default
- Patterns that start with a separator, such as `/tests/`, still match
  top-level entries. A pattern that names directories above the source
  directory (for example `^/home/...`) no longer matches anything
- Skip file links whose target is outside the source directory, with a warning,
  instead of adding the target's contents
- Leave out the output ZIP and its report when they are written inside the
  source directory

#### Keep Categorical and Datetime Tick Labels Under the Default csv2graph Axis Formatting (PR #551)

**Problem**: Since v1.7.0 (Issue #483), the default `tick_format="auto"` applied
the numeric formatter and locator (`ScalarFormatter` and `MaxNLocator`) to every
non-log axis. This replaced the ticks that Matplotlib sets up for string
(categorical) and datetime data: an X column of sample names was drawn as
`0.0, 0.4, ... 2.0`, and a date column as offset floats.

**Changes**:

- `auto` applies the numeric formatting only to numeric axes; categorical and
  datetime axes keep the formatter and locator that Matplotlib set
- An explicit `plain`, `sci` or `eng` still applies to every non-log axis
- The Plotly renderer applies no default tick formatting and is not affected

### Dependencies

#### Cap `polars` Below 2.0 (PR #544)

**Problem**: polars 2.0.0 changed how a DataFrame is built from a sequence of
rows. The Excel invoice template generator relies on the polars 1.x behaviour,
so `make-excelinvoice` failed with
`row at index 1 has length 14 (expected 13)` in an environment that has
polars 2.x. Up to v1.7.1 the dependency was `polars>=1.9.0` with no upper
bound, so a new installation resolves to 2.x.

**Changes**:

- The dependency is now `polars>=1.9.0,<2`
- On v1.7.1 or earlier, `pip install "polars<2"` gives the same state

#### Cap `charset-normalizer` Below 3.5 (PR #530)

- The dependency is now `charset-normalizer>=3.2.0,<3.5`
- Encoding detection changed in the charset-normalizer 3.5 series: with the
  earlier implementation, a UTF-8 ZIP entry name was detected as a different
  encoding. The cap keeps the 3.4 series that the detection paths were
  verified with
- Since v1.7.1, ZIP entry names that carry the UTF-8 flag do not go through
  encoding detection, so that case itself no longer occurs. The cap is a
  precaution for the remaining paths that use detection

### Migration / Compatibility

- **Wheels for 32-bit Linux (glibc) are no longer provided (PR #552)**: the
  `manylinux2014_i686` build image can no longer reach its package
  repositories and has no successor image, so the manylinux i686 wheel was
  removed from the build. On such an environment pip builds from the sdist.
  The other Linux wheels (x86_64, aarch64 and so on), the musllinux i686
  wheel, and the macOS and Windows wheels are unchanged

### Testing

- The lazy proxy through which the CLI exposes `rdetoolkit.workflows` is now
  restored correctly after `monkeypatch.setattr` under pytest 9.2 or later
  (port of PR #557 from the v2 line). Under pytest 9.2.0 the patch could not
  be undone, and the stub stayed in place for later tests

## v1.7.1 (2026-07-29)

!!! info "References"
    - Key issue: [#515](https://github.com/nims-mdpf/rdetoolkit/issues/515)
    - Pull request: [#518](https://github.com/nims-mdpf/rdetoolkit/pull/518)

#### Highlights

- Fixed garbled filenames when extracting ZIP archives created on Japanese
  Windows with cp932-encoded entry names and no UTF-8 language-encoding flag
- Applied the filename recovery consistently across SmartTable, RDEFormat,
  MultiFile, and ExcelInvoice file/folder extraction paths
- Preserved UTF-8 and ASCII filenames, including archives that mix flagged
  UTF-8 entries with unflagged cp932 entries
- Added path validation to ZIP extraction; entries that resolve outside the
  destination directory are logged and skipped to prevent path traversal

### Bug Fixes

#### Decode cp932 ZIP Filenames Correctly (Issue #515)

**Problem**: Python's `zipfile` decodes entry names as cp437 when the ZIP
language-encoding flag is absent. ZIP archives created on Japanese Windows may
store those names as cp932 without setting the flag, causing SmartTable file
references containing Japanese or multibyte characters to become garbled and
fail validation.

**Changes**:

- Recover the original filename bytes from `zipfile`'s cp437 representation
  and decode them as cp932
- Fall back to encoding detection only when cp932 decoding fails
- Use one shared extraction helper for every affected input mode
- Verify each resolved entry remains inside the extraction directory before
  writing it

## v1.7.0 (2026-07-13)

!!! warning "Breaking Changes"
    In SmartTable invoice mode, `paths.rawfiles` no longer contains the
    auto-generated row CSV, and the `smarttable_rowfile` accessor is
    renamed to `smarttable_rawfile`. `smarttable.save_table_file: true`
    also changes the original table file's registration position.

!!! info "References"
    - Key issues: [#503](https://github.com/nims-mdpf/rdetoolkit/issues/503), [#497](https://github.com/nims-mdpf/rdetoolkit/issues/497), [#496](https://github.com/nims-mdpf/rdetoolkit/issues/496), [#483](https://github.com/nims-mdpf/rdetoolkit/issues/483), [#491](https://github.com/nims-mdpf/rdetoolkit/issues/491)
    - Pull requests: [#507](https://github.com/nims-mdpf/rdetoolkit/pull/507), [#499](https://github.com/nims-mdpf/rdetoolkit/pull/499), [#505](https://github.com/nims-mdpf/rdetoolkit/pull/505), [#506](https://github.com/nims-mdpf/rdetoolkit/pull/506), [#498](https://github.com/nims-mdpf/rdetoolkit/pull/498)

#### Highlights
- `paths.rawfiles` in SmartTable invoice mode now contains only the user's
  data files, never the auto-generated row CSV (`fsmarttable_*.csv`), so
  invoice-mode structured-processing templates run unmodified under
  SmartTable mode
- `smarttable_rowfile` is renamed to `smarttable_rawfile` (typo fix); the
  `rawfiles[0]` fallback heuristic is removed
- With `smarttable.save_table_file: true`, the original table file now
  registers at `divided/0001` (first) instead of the `data/` root (last)
- `rdetoolkit gen-config smarttable` now defaults `save_table_file` to
  `false`
- SmartTable `meta/<key>` columns now require `tasksupport/metadata-def.json`
  to exist; a missing file raises `StructuredError` instead of silently
  skipping the column
- Added a `legend_policy` option to `csv2graph()` for flexible legend
  placement (`auto` / `inside` / `outside_right` / `outside_bottom` / `hide`)
  without shrinking the plot area
- Added a `tick_format` option to `csv2graph()` for more readable axis tick
  labels on large/small value ranges

### Breaking Changes

#### SmartTable Row CSV Excluded from `rawfiles` (Issue #503)

**Problem**: The auto-generated row CSV (`fsmarttable_*.csv`) was injected
as an element of `paths.rawfiles`, so structured-processing programs
written for Invoice mode (which iterate `rawfiles` by extension, count, or
`rawfiles[0]`) could not be reused for SmartTable mode without modification.

**Changes**:

- `SmartTableChecker.parse()` no longer folds the row CSV into `rawfiles`.
  `paths.rawfiles` now contains only the user's data files in every mode.
- To retrieve the row CSV itself, use the new `paths.smarttable_rawfile`
  accessor (`Path | None`).
- The row CSV is never copied to `raw` / `nonshared_raw`, regardless of
  `system.save_raw` / `save_nonshared_raw`.

#### `smarttable_rowfile` Renamed to `smarttable_rawfile` (Issue #503)

**Problem**: The accessor name `smarttable_rowfile` contained a typo, and
its fallback heuristic (using `rawfiles[0]` when the row CSV was not set)
was made obsolete by the change above.

**Changes**:

- `RdeOutputResourcePath.smarttable_rowfile`,
  `RdeDatasetPaths.smarttable_rowfile`, and
  `ProcessingContext.smarttable_rowfile` are renamed to
  `smarttable_rawfile`.
- The old `smarttable_rowfile` name remains available on all three classes
  as a deprecated alias (getter/setter) emitting `DeprecationWarning`;
  removal is planned for v2.0.
- The `rawfiles[0]` fallback heuristic is removed entirely; the accessor
  now only reflects the actual row CSV path (or `None`).

#### `save_table_file: true` Registers the Original File at `divided/0001` (Issue #503)

**Problem**: When `smarttable.save_table_file: true` was set, the original
SmartTable file was registered at the `data/` root (last), and data rows
occupied `divided/0001` onward.

**Changes**:

- The original SmartTable file now registers at `divided/0001` (first).
- Data rows shift to `divided/0002` onward, with the last data row
  registered at the `data/` root; row ordering among data rows is
  unchanged.
- `save_table_file: false` (default) behavior is unchanged: the last data
  row registers at the `data/` root, earlier rows at `divided/0001+`.

#### SmartTable meta/ Column Now Requires metadata-def.json (Issue #496)

**Problem**: In SmartTableInvoice mode, specifying a `meta/<key>` column
silently skipped writing to `metadata.json` when
`tasksupport/metadata-def.json` did not exist, which could mask a template
author forgetting to place the file.

**Changes**:

- A missing `tasksupport/metadata-def.json` now raises `StructuredError`
  when a `meta/<key>` column is used, consistent with the existing
  "key not defined in metadata-def.json" error path.
- Templates that do not use `meta/` columns are unaffected.

### Added

#### csv2graph Legend Placement Policy (Issue #497)

**Problem**: `csv2graph()` had no way to control legend placement, and
`tight_layout` shrank the plot area to make room for legends with many
series (e.g. a 30-series plot's axes compressed to 5.05×0.91 in out of
8.85×8 in with an outside-right legend).

**Changes**:

- Added `legend_policy` (`legacy` / `auto` / `inside` / `outside_right` /
  `outside_bottom` / `hide`), `legend_outside_threshold`,
  `legend_bottom_threshold`, and `legend_ncol` options to `csv2graph()`,
  `plot_from_dataframe()`, `Csv2GraphCommand`, and the CLI
  (`--legend-policy`, `--legend-outside-threshold`,
  `--legend-bottom-threshold`, `--legend-ncol`).
- `auto` resolves placement by legend item count: up to
  `legend_outside_threshold` (default 8) uses `inside`, above it uses
  `outside_right`, at or above `legend_bottom_threshold` (default 21,
  `None` disables) uses `outside_bottom`, and above `max_legend_items`
  hides the legend.
- Outside legends no longer shrink the plot area: the renderer finalizes
  the axes geometry, measures the legend overflow, and enlarges the figure
  canvas by that amount instead of letting `tight_layout` compress the
  axes.
- The Plotly HTML renderer now honors `legend_policy` through a shared
  `rdetoolkit.graph.legend_policy` resolver module used by both renderers.
- Invalid `legend_policy` values raise `ValueError` at runtime across the
  Python API, builder, and CLI paths.

#### csv2graph Axis Tick Label Formatting (Issue #483)

**Problem**: Matplotlib PNG output rendered very large or very small axis
values in cramped `1e-5`-style tick labels, and did not visually align with
the Plotly HTML output, which already used scientific offset notation.

**Changes**:

- Added `_apply_linear_axis_formatting()` using `ScalarFormatter` (with
  `set_powerlimits((-3, 4))`) and `MaxNLocator(nbins=6)` for linear-scale
  axes, rendering out-of-range magnitudes as mathtext `×10ⁿ` offset
  notation while keeping normal-range values (e.g. 0–100) unchanged.
- Added `tick_format: Literal["auto", "plain", "sci", "eng"] = "auto"` and
  `scilimits: tuple[int, int] = (-3, 4)` to `AxisConfig`, with `plain` as a
  legacy escape hatch, `sci` for always-scientific offset notation, and
  `eng` for engineering notation (e.g. `3.6 M`).
- Threaded `x_tick_format` / `y_tick_format` through `csv2graph()` /
  `plot_from_dataframe()` and the CLI (`--x-tick-format` /
  `--y-tick-format`, with invalid values rejected).
- Axis labels now automatically append the configured unit
  (`f"{label} ({unit})"`) when the label does not already contain it.

### Changed

- `rdetoolkit gen-config smarttable` now defaults `save_table_file` to
  `false`, matching the Pydantic model default and interactive-mode
  default (non-breaking: only affects newly generated config files).

### Fixed

#### csv2graph Plotly Legend Item Counting (Issue #483)

**Problem**: The Plotly renderer counted legend items incorrectly, which
could show or hide the legend inconsistently with the configured
`legend_policy` threshold.

**Changes**:

- Fixed legend item counting in `plotly_renderer.py` so legend visibility
  matches the resolved `legend_policy`.

#### Magic Variable Documentation Examples (Issue #491)

**Problem**: The `${filename}` example in the magic variable documentation
was incorrect, and the Japanese description of the auto-completed target
was unclear.

**Changes**:

- Corrected the `${filename}` example in `magic_variable.en.md` and
  `magic_variable.ja.md`.
- Clarified the Japanese description of the auto-completed target from
  dataset name to data name, noting the data tile name for extended mode.

#### `divided/0001` Tile Missing `invoice.json` When `save_table_file: true` (Issue #503)

**Problem**: With `smarttable.save_table_file: true`, the `divided/0001`
tile (the original SmartTable file, relocated there by the change above)
had no `invoice.json`, since it never passes through
`SmartTableInvoiceInitializer`. `SmartTableEarlyExitProcessor` then tried
to update `dataName` on a nonexistent file, raising `FileNotFoundError`
and aborting the whole workflow run.

**Changes**:

- `SmartTableEarlyExitProcessor._seed_tile_invoice()` now seeds the tile's
  `invoice.json` from `invoice_org` before `_update_invoice_data_name()`
  updates `dataName` to the original file name.

### Migration Guide

SmartTable-mode templates that scanned `rawfiles` for the row CSV, or
relied on `rawfiles[0]`, must switch to `paths.smarttable_rawfile`:

```python
# Before (v1.6.x): scanning rawfiles for the row CSV
def custom_module(srcpaths, resource_paths):
    csv_file = next(f for f in resource_paths.rawfiles if f.name.startswith("fsmarttable_"))
    ...

# After (v1.7.0+): use the dedicated accessor
def custom_module(srcpaths, resource_paths):
    csv_file = resource_paths.smarttable_rawfile
    ...
```

If you rely on `smarttable.save_table_file: true`, review any logic that
assumed the original table file's tile index: it now registers at
`divided/0001` (first) instead of the `data/` root (last), and data rows
shift to `divided/0002` onward. Invoice-mode and Excel-invoice-mode
templates are unaffected by any of the changes in this release.

### Testing

- `tests/test_smarttable_workflow_integration.py` (new): end-to-end
  `rdetoolkit.workflows.run()` tests exercising an unmodified invoice-mode
  style `custom_dataset_function` under SmartTable mode, verifying
  registration order, absence of the row CSV from `rawfiles`, and that the
  row CSV is never copied to `raw` / `nonshared_raw`
- `tests/test_smarttable_rawfile_deprecation.py` (new): regression tests
  for the `smarttable_rowfile` deprecated alias and removal of the
  `rawfiles[0]` fallback
- `tests/test_smarttable_checker.py`, `tests/test_generate_folder_paths_iterator.py`,
  `tests/test_smarttable_file_copier.py`, and related processor/context
  tests updated for the new `rawfiles` / `smarttable_rawfile` structure
- `tests/test_invoice_metadata.py`, `tests/test_invoice.py`, and
  `tests/test_invoice_smarttable.py` updated for the `metadata-def.json`
  required-file behavior
- `tests/graph/test_renderer_linear_formatting.py`,
  `tests/graph/test_models.py`, `tests/graph/test_renderer_tick_format.py`,
  `tests/graph/test_csv2graph_helpers.py`, `tests/test_cli.py`, and
  `tests/test_csv2graph_unit.py`: tick-format value ranges, formatter type
  selection, offset font size, tick count limits, plain-notation
  regression, unit composition, API pass-through, and CLI validation
- `tests/graph/test_matplotlib_renderer.py`,
  `tests/graph/test_graph_legend_policy.py` (property-based),
  `tests/graph/test_config.py`, `tests/graph/test_renderers.py`, and
  `tests/test_cli.py`: legend policy resolution boundaries, plot-area
  preservation, `legend_ncol`, Plotly legend behavior, and CLI validation

---

## v1.6.4 (2026-06-03)

!!! info "References"
    - Key issues: [#479](https://github.com/nims-mdpf/rdetoolkit/issues/479), [#484](https://github.com/nims-mdpf/rdetoolkit/issues/484)
    - Pull requests: [#485](https://github.com/nims-mdpf/rdetoolkit/pull/485), [#486](https://github.com/nims-mdpf/rdetoolkit/pull/486)

#### Highlights
- Fixed SmartTable data registration order so that RDE registers tiles in table row order (`data/divided/0001..N` first, `data/` root last)
- Removed all direct `click` imports from CLI modules and tests, eliminating an implicit dependency that caused `ModuleNotFoundError` in minimal environments

### Bug Fixes

#### SmartTable Data Registration Order Fix (Issue #479)

**Problem**: `SmartTableChecker.parse()` assembled `raw_files` in an incorrect order, causing RDE to register data tiles out of table row sequence.

**Changes**:

- Fixed `raw_files` ordering in `src/rdetoolkit/impl/input_controller.py` to match RDE registration order: `data/divided/0001..N` first, `data/` root (index 0) last
- `save_table_file=True`: SmartTable file is placed at `data/` root (registered last), row data in `data/divided/0001+` in table order
- `save_table_file=False` (default): last data row is placed at `data/` root, earlier rows in `data/divided/0001+`, so all rows register in table order
- Added detailed docstring explaining registration order and index mapping

#### CLI Direct click Dependency Removal (Issue #484)

**Problem**: CLI modules directly imported `click`, creating a hard dependency not declared in `pyproject.toml`. In minimal environments this caused `ModuleNotFoundError: No module named 'click'`. Additionally, internal exception details were inadvertently leaked to users in error output.

**Changes**:

- Removed all `import click` from `src/rdetoolkit/cli/app.py` and `src/rdetoolkit/cli/__init__.py`
- Replaced `click.ClickException` with `typer.BadParameter` / `typer.Exit(code=1)`
- Removed `click.Group` isinstance check (replaced with `Any`)
- Updated tests: replaced `click.Abort` with `typer.Abort`, `click.termui.strip_ansi` with `re.sub`, and `runner.isolated_filesystem()` with `tempfile.TemporaryDirectory()`
- Fixed CLI run error output to avoid leaking internal exception messages to users

### Testing

- `tests/test_smarttable_checker.py`: Updated all ordering assertions and added new parametrized tests for both `save_table_file` modes and edge cases
- `tests/cmd/test_run.py`: Removed click dependency; normalised error output assertions with `re.sub`
- `tests/test_cli.py`: Removed all click imports; use `typer.Abort` and `tempfile.TemporaryDirectory`

### Migration / Compatibility

- No breaking changes. The SmartTable registration order fix restores previously-correct behavior; workflows relying on the incorrect order should be re-verified
- CLI error messages for internal failures are now sanitized; the full exception detail is no longer shown to end users (it remains in logs)

---

## v1.6.3 (2026-04-13)

!!! info "References"
    - Key issues: [#470](https://github.com/nims-mdpf/rdetoolkit/issues/470), [#473](https://github.com/nims-mdpf/rdetoolkit/issues/473)
    - Pull requests: [#474](https://github.com/nims-mdpf/rdetoolkit/pull/474), [#475](https://github.com/nims-mdpf/rdetoolkit/pull/475)

#### Highlights
- Fixed SmartTable new sample registration setting `sampleId` to empty string instead of `None`, which caused a server-side "non-existent sample ID" error
- Fixed uppercase image file extensions (`.JPG`, `.JPEG`, `.PNG`) not being copied to the thumbnail folder on case-sensitive file systems

### Bug Fixes

#### SmartTable New Sample Registration sampleId Fix (Issue #470)

**Problem**: When registering a new sample via SmartTable, `_clear_sample_for_new_registration()` set `sampleId` to an empty string `""`. The server interpreted this as a reference to a non-existent sample, resulting in the error "存在しない試料IDが指定されました" (non-existent sample ID specified).

**Changes**:

- Changed `_clear_sample_for_new_registration()` to set `sampleId = None` instead of `sampleId = ""` in `src/rdetoolkit/processing/processors/invoice.py`
- Updated docstring to clarify that `None` indicates new sample registration and empty string causes server-side error
- Updated existing test assertions from `== ""` to `is None`
- Added regression test `test_new_sample_sampleid_is_none_not_empty_string__issue_470`

#### Support Uppercase Image Extensions in Thumbnail Copy (Issue #473)

**Problem**: Image files with uppercase extensions (`.JPG`, `.JPEG`, `.PNG`) were not copied to the `data/thumbnail` folder. Python's `glob.glob()` depends on the OS file system's case-sensitivity. On Linux (ext4) and Docker containers (case-sensitive), uppercase extensions did not match the lowercase-only extension list. macOS (APFS, case-insensitive by default) did not exhibit this issue, making it harder to detect during development.

**Changes**:

- Refactored `copy_images_to_thumbnail` (`src/rdetoolkit/img2thumb.py`) to use a single directory scan with case-insensitive extension matching
- Added `.tif`/`.tiff` support, which was previously missing from the image extension list
- Added 4 test cases in `tests/test_thumbnail.py` to verify uppercase extension handling
- Fixed an unrelated mypy type error in `src/rdetoolkit/graph/renderers/plotly_renderer.py`

### Testing

- `tests/processing/processors/test_invoice_smarttable.py`: Updated assertions and added regression test for Issue #470
- `tests/test_smarttable_invoice_initializer.py`: Updated assertions from `== ""` to `is None`
- `tests/test_thumbnail.py`: Added 4 new test cases for uppercase extension handling

### Migration / Compatibility

- If your workflow relies on `sampleId` being an empty string `""` after `_clear_sample_for_new_registration()`, it is now `None`. This is the correct behavior for new sample registration on the RDE server
- Thumbnail copy now supports uppercase image extensions (`.JPG`, `.JPEG`, `.PNG`, etc.) and `.tif`/`.tiff` formats, which were previously ignored on case-sensitive file systems. No user action required

---

## v1.6.2 (2026-03-16)

!!! info "References"
    - Key issues: [#455](https://github.com/nims-mdpf/rdetoolkit/issues/455), [#462](https://github.com/nims-mdpf/rdetoolkit/issues/462)
    - Pull requests: [#457](https://github.com/nims-mdpf/rdetoolkit/pull/457), [#465](https://github.com/nims-mdpf/rdetoolkit/pull/465)

#### Highlights
- Fixed a bug where dummy sample `sampleId` from the original invoice.json was silently inherited when a SmartTable row specified `sample/names` without `sample/sampleId`
- Improved error reporting when SmartTable `inputdata` column references files missing from the uploaded zip, now showing specific row number, column name, and file basename instead of a generic error

### Bug Fixes

#### Prevent Silent Inheritance of Dummy sampleId in SmartTable (Issue #455)

**Problem**: When a SmartTable row specified `sample/names` without `sample/sampleId`, the dummy reference sample's `sampleId` from `invoice.json` was silently carried over into the output. Users intended to register a new sample, but the result appeared as a reference to the existing dummy sample.

**Changes**:

- Refactored `SmartTableInvoiceInitializer._apply_smarttable_row()` to a two-pass approach: the first pass scans CSV columns to detect whether `sample/names` is present and whether `sample/sampleId` has a value
- When the condition is met, `_clear_sample_for_new_registration()` is called before applying CSV values, clearing dummy sample fields
- Cleared fields:
    - `sample.sampleId` → empty string
    - `sample.description` / `sample.composition` / `sample.referenceUrl` → null
    - `sample.generalAttributes[*].value` / `sample.specificAttributes[*].value` → null (structure preserved)
- `sample.ownerId` continues to follow the Issue #389 rule (inheriting from `basic.dataOwnerId`) and is not affected by this change

#### Improve SmartTable Missing File Error Messages (Issue #462)

**Problem**: When a file specified in the SmartTable `inputdata` column did not exist in the uploaded zip, the system showed a generic "Error: ERROR: failed in data processing" message, making it impossible for users to identify which file was missing.

**Changes**:

- Modified `SmartTableFile.generate_row_csvs_with_file_mapping()` to validate all `inputdata...` column file references across all rows
- When a missing reference is detected, raises `StructuredError` with a specific message including SmartTable row number, column name, and file basename
- `job.failed` contains a short single-line message with the first representative example (basename only); full details of all missing files are output to the logger
- Prevents `StructuredError` from being re-wrapped with a generic message, ensuring users receive the specific cause

**Error message examples**:

`job.failed`:
```text
ErrorCode=1
ErrorMessage=SmartTable row 3 references missing file in zip: inputdata1=doc1.txt
```

Log output (multiple mismatches):
```text
SmartTable references files missing from the uploaded zip:
row 3: inputdata1=doc1.txt
row 4: inputdata1=doc2.txt
row 5: inputdata1=doc3.txt
```

### Testing

- `tests/test_smarttable_invoice_initializer.py`: Added TC-EP-005 through TC-EP-009 and TC-BV-004/005
- `tests/processing/processors/test_invoice_smarttable.py`: Added 4 integration regression tests
- `tests/test_smarttable_file.py`: Added regression tests for single/multiple missing file `StructuredError`, SmartTable row number conversion, and control character escaping

### Documentation

- Added sample field auto-clearing rules to SmartTable documentation (Japanese and English)

### Migration / Compatibility

- If your workflow previously relied on the implicit inheritance of `sampleId` from the original invoice.json, behavior changes in v1.6.2. Rows specifying only `sample/names` will now have dummy sample fields cleared and be treated as new sample registrations
- Rows with an explicit `sample/sampleId` value continue to work as before
- The `sample.ownerId` auto-assignment from `basic.dataOwnerId` introduced in Issue #389 is not affected
- When SmartTable `inputdata` columns reference files missing from the uploaded zip, a specific error with row number, column name, and file basename is now shown instead of the generic processing error. No changes to error handling are required

---

## v1.6.1 (2026-03-10)

!!! info "References"
    - Key issues: [#427](https://github.com/nims-mdpf/rdetoolkit/issues/427), [#429](https://github.com/nims-mdpf/rdetoolkit/issues/429)
    - Pull request: [#433](https://github.com/nims-mdpf/rdetoolkit/pull/433)

#### Highlights
- Removed dependency on `chardet.universaldetector` internal module path, migrated to public API for Python 3.14 + chardet>=7.0 compatibility
- Fixed SmartTable custom field type casting that silently fell back to string for schema-undefined fields

### Bug Fixes

#### chardet Public API Migration (Issue #427)

**Problem**: On Python 3.14 with chardet>=7.0, the internal module path `chardet.universaldetector.UniversalDetector` became unavailable, causing import errors.

**Changes**:

- Removed `_ensure_universal_detector()` function that depended on `chardet.universaldetector.UniversalDetector` internal module path
- Rewrote `CharDecEncoding.__detect()` to use `chardet.detect(bytes)` public API instead of `UniversalDetector` line-by-line feeding
- Reused already-read bytes in `__detect` to avoid double file I/O
- Added `test_detect_encoding_none_from_chardet` test to cover the `encoding=None` branch

#### SmartTable Schema Cast Error Tightening (Issue #429)

**Problem**: SmartTable custom fields with undefined schema entries or missing type information silently fell back to string type without raising errors.

**Changes**:

- Tightened `custom/...` field schema resolution in `SmartTableInvoiceInitializer` to search `custom` section exclusively
- Raised `StructuredError` immediately when a `custom` field is undefined in schema or type info is missing (instead of silently falling back to string)
- Improved cast error messages to indicate source schema file:
    - `custom` fields: `"...does not match the type defined in invoice.schema.json (expected: number)."`
    - `meta` fields: `"...does not match the type defined in metadata-def.json (expected: string)."`
- Aligned `invoicefile._invoice` cast failure messages to the same format
- Added comprehensive regression tests and property-based tests

### Testing

- `test_detect_encoding_none_from_chardet`: Coverage for chardet returning `encoding=None`
- `tests/test_smarttable_invoice_initializer_issue_429.py`: SmartTable custom field type cast regression tests
- `tests/property/test_smarttable_invoice_initializer_issue_429.py`: Property-based tests

---

## v1.6.0 (2026-02-18)

!!! warning "Breaking Changes"
    This release drops Python 3.9 support. Minimum Python version is now **3.10+**.

!!! info "References"
    - Key issues: [#351](https://github.com/nims-mdpf/rdetoolkit/issues/351), [#363](https://github.com/nims-mdpf/rdetoolkit/issues/363), [#371](https://github.com/nims-mdpf/rdetoolkit/issues/371), [#380](https://github.com/nims-mdpf/rdetoolkit/issues/380)

### Breaking Changes: Python 3.9 Support Dropped

#### Overview
Python 3.9 support has been removed from rdetoolkit v1.6.0. The minimum supported Python version is now **3.10**.

#### Rationale
- **End of Life**: Python 3.9 reached end-of-life on **October 31, 2025**
- **Security**: Continuing support increases maintenance and security risks
- **Modernization**: Python 3.10+ provides improved typing features, better performance, and language enhancements

#### Impact
- **Users on Python 3.9**: `pip install rdetoolkit` will automatically resolve to the last version compatible with Python 3.9 (currently **v1.5.3**)
- **CI/CD Pipelines**: GitHub Actions and tox configurations no longer test Python 3.9
- **PyPI Metadata**: Python 3.9 classifier removed from package metadata

#### Migration Options

**Option 1: Upgrade Python (Recommended)**
```bash
# Install Python 3.10 or higher
# Then reinstall rdetoolkit
pip install --upgrade rdetoolkit
```

Supported versions: Python 3.10, 3.11, 3.12, 3.13, 3.14

**Option 2: Pin to Last Compatible Version**
```bash
# Stay on the last version compatible with Python 3.9 (currently v1.5.3)
pip install "rdetoolkit<1.6.0"
```

!!! warning
    Pinning to the last version compatible with Python 3.9 (currently v1.5.3) means you will not receive new features, bug fixes, or security updates from v1.6.0+.

For more information on Python version support lifecycle, see: [https://endoflife.date/python](https://endoflife.date/python)

---

### Technical Changes

#### Package Metadata
- Updated `requires-python` to `>=3.10` in `pyproject.toml`
- Removed `Programming Language :: Python :: 3.9` classifier
- Updated ruff configuration to target Python 3.10 (`target-version = "py310"`)

#### CI/CD Pipelines
- Removed Python 3.9 from GitHub Actions workflows (`pypi-release.yml`, `docs-ci.yml`)
- Updated tox configuration to test only Python 3.10-3.14 environments
- Removed all `py39-*` test environment sections from `tox.ini`

#### Code Cleanup
- Removed Python 3.9 compatibility code and version branches:
  - `sys.version_info` checks in `__init__.py`, `result.py`, `command.py`
  - Version-specific dataclass parameter handling (`_DATACLASS_KWARGS`)
  - Conditional `slots=True` logic (now always enabled)
- Optimized typing imports to use Python 3.10+ built-ins:
  - `Never`, `ParamSpec`, `TypeAlias` from `typing` module (instead of `typing_extensions`)
  - Simplified type annotations using native union syntax (`X | Y`)

#### Documentation
- Updated installation documentation (English and Japanese) to reflect Python 3.10+ requirement
- Updated usage documentation (CLI, quickstart, validation, object storage) to specify Python 3.10+
- Updated development documentation to remove Python 3.9 references
- Adjusted deprecation notices in README.md to reflect v1.6.0 removal

#### Dependencies
- Regenerated lock files (`uv.lock`, `requirements.lock`, `requirements-dev.lock`) with Python 3.10+ constraints
- Removed 2,986 lines of Python 3.9-specific package wheels and markers
- Removed direct `pytz` and `types-pytz` dependencies from `rdetoolkit`; migrated all timezone handling to `datetime.timezone.utc` ([#375](https://github.com/nims-mdpf/rdetoolkit/issues/375))

---

### New Features

#### invoice.json Generation Feature (Issue #371)

Added API and CLI functionality to generate invoice.json directly from invoice.schema.json definitions.

**API Usage**
```python
from rdetoolkit.invoice_generator import generate_invoice_from_schema

# Generate with all fields and defaults, write to file
invoice_data = generate_invoice_from_schema(
    schema_path="tasksupport/invoice.schema.json",
    output_path="invoice/invoice.json",
    fill_defaults=True,
    required_only=False,
)

# Generate required fields only, return dict without file
invoice_data = generate_invoice_from_schema(
    schema_path="tasksupport/invoice.schema.json",
    fill_defaults=False,
    required_only=True,
)
```

**CLI Usage**
```bash
# Basic usage - generates invoice.json in current directory
rdetoolkit gen-invoice tasksupport/invoice.schema.json

# Specify output path
rdetoolkit gen-invoice tasksupport/invoice.schema.json -o container/data/invoice/invoice.json

# Generate required fields only
rdetoolkit gen-invoice tasksupport/invoice.schema.json --required-only

# Generate with compact formatting
rdetoolkit gen-invoice tasksupport/invoice.schema.json --format compact
```

**Default Value Priority**
1. Schema `default` field
2. First item from schema `examples`
3. Type-based defaults: string→"", number→0.0, integer→0, boolean→false

---

#### Result Type Extension: unwrap_or_else Method (Issue #363)

Added `unwrap_or_else` method to the Result type. On failure, it calls a default value generator function that receives the error as an argument.

```python
from rdetoolkit.result import Success, Failure

# Success: returns the value directly (default_fn is not called)
result = Success(42)
value = result.unwrap_or_else(lambda e: 0)  # 42

# Failure: calls default_fn
result = Failure(ValueError("error"))
value = result.unwrap_or_else(lambda e: -1)  # -1
```

---

#### AI Coding Assistant Agent Guide (Issue #380)

Added embedded guide for AI coding assistants (Claude Code, GitHub Copilot, Cursor, etc.).

**Features**
- `rdetoolkit.agent_guide()`: Function to retrieve guide text
- `rdetoolkit agent-guide`: CLI command to display the guide

**Usage Examples**
```python
import rdetoolkit

# Get the agent guide
guide = rdetoolkit.agent_guide()
print(guide)
```

```bash
# Display guide from CLI
rdetoolkit agent-guide
```

---

#### Agent Skills for AI Coding Assistants

Added Agent Skills (`.agents/SKILL.md`) to provide contextual guidance for AI coding assistants (Claude Code, etc.) when developing RDE structured programs.

**Difference from existing Agent Guide (`_agent/`)**

| Aspect | Agent Guide (`_agent/`) | Agent Skills (`.agents/`) |
|--------|-------------------------|---------------------------|
| Distribution | Bundled in package (available after pip install) | In source repository (auto-detected during development) |
| Access | `rdetoolkit.agent_guide()` API / CLI | Auto-discovered and applied by Claude Code |
| Purpose | General-purpose agent guide | Contextual guidance during development sessions |

**Structure**

```
.agents/
├── SKILL.md                    # Entry point (activation trigger definitions)
└── references/
    ├── preferred-apis.md       # fileops / csv2graph API details
    ├── cli-workflow.md         # CLI execution order guide
    ├── config.md               # Configuration file spec (YAML/TOML)
    └── modes.md                # 5-mode detailed reference
```

**Key Features**

- Encoding-safe file I/O (`rdetoolkit.fileops`) mandatory usage guidance
- Processing mode selection flowchart for 5 modes (Invoice / ExcelInvoice / SmartTableInvoice / MultiDataTile / RDEFormat)
- Correct execution order guide for CLI template editing and validation
- `rdeconfig.yaml` / `pyproject.toml` configuration file spec reference
- Common mistakes and fixes troubleshooting table

---

#### csv2graph Module Refactoring

Significantly refactored the csv2graph module for improved modularity and testability.

- Extracted dataclasses (`MatplotlibArtifact`, `NormalizedColumns`, `RenderCollections`) to `models.py`
- Moved internal helper functions to appropriate modules (`config.py`, `normalizers.py`, etc.)
- Created `strategies/render_coordinator.py` as rendering coordination layer
- Reduced csv2graph.py from 662 to 512 lines (22.7% reduction)
- Maintained 100% API backward compatibility

---

#### Dataclass Memory Efficiency Improvements

With Python 3.9 support dropped, enabled `slots=True` on all 13 dataclasses in `rde2types.py`. This reduces memory usage per instance and improves attribute access performance.

---

### Testing
All core tests pass successfully under Python 3.10-3.14:
- **Unit tests**: 1,603 passed
- **Quality checks**: ruff, mypy, pytest all pass
- **Integration tests**: All workflows validated

---

## v1.5.3 (2026-02-03)

!!! info "References"
    - Key issues: [#389](https://github.com/nims-mdpf/rdetoolkit/issues/389), [#398](https://github.com/nims-mdpf/rdetoolkit/issues/398), [#399](https://github.com/nims-mdpf/rdetoolkit/issues/399)

#### Highlights
- Fixed SmartTable sample registration to automatically set `sample.ownerId` to `basic.dataOwnerId`. CSV-specified values take precedence when explicitly provided
- Improved `check_exist_rawfiles` error message to report all missing raw files in alphabetical order
- Quality improvements to `invoicefile.py`: removed stale TODO comment, fixed `mapping_rules` parameter being ignored, fixed docstring typo

---

### SmartTable sample.ownerId Auto-Assignment (Issue #389)

#### Bug Fix
- **Problem**: When registering samples in SmartTable mode, `sample.ownerId` retained the sample owner ID from the temporary sample selected in the invoice screen instead of being updated to the data registrant's ID. This caused:
  - The sample owner to be different from the data registrant for new sample registration
  - Registration errors when the sample owner was not a member of the research team

- **Solution**: Added automatic `sample.ownerId` assignment in `SmartTableInvoiceInitializer._apply_smarttable_row` method

#### Priority Rules

| Case | Behavior |
|------|----------|
| SmartTable CSV specifies `sample/ownerId` | Use CSV value (respect user intent) |
| SmartTable CSV does not specify `sample/ownerId` | Use `basic.dataOwnerId` |
| `basic.dataOwnerId` is missing/empty | Log warning, preserve original value |

#### Implementation Details
- Added `_set_sample_owner_id` helper method
- Added `csv_has_sample_owner_id` flag to track explicit CSV specification
- Added new test cases (edge cases and precedence verification)

---

### check_exist_rawfiles Error Message Improvement (Issue #398)

#### Bug Fix
- **Problem**: The `check_exist_rawfiles` function used `.pop()` to report only one missing file. This caused:
  - When multiple raw files were missing, users had to run repeatedly to discover all missing file names
  - Error messages varied between runs due to set order dependency, making log comparison and snapshot tests unreliable

- **Solution**: Changed from `.pop()` to `sorted()` + `', '.join()` to report all missing files in alphabetical order

#### Error Message Example

```
# Before: Reports only one file (non-deterministic)
ERROR: raw file not found: file_b.dat

# After: Reports all files in alphabetical order
ERROR: raw file not found: file_a.dat, file_b.dat, file_c.dat
```

---

### invoicefile.py Quality Improvements (Issue #399)

#### Bug Fixes
- **Stale TODO Comment Removal**: Removed obsolete `# [TODO] Correction of type definitions in version 0.1.6` comment from v0.1.6 era
- **mapping_rules Parameter Bug Fix**: Fixed bug in `get_apply_rules_obj` method where `mapping_rules` parameter was ignored and `self.rules` was always used instead
- **Docstring Typo Fix**: Corrected `tructuredError` to `StructuredError` in `check_exist_rawfiles` function's Raises section

---

### Migration / Compatibility

#### SmartTable sample.ownerId
- **Backward Compatible**: Workflows not specifying `sample/ownerId` in CSV will automatically use `basic.dataOwnerId`
- **Explicit Specification**: If CSV specified `sample/ownerId`, that value continues to take precedence
- **Link Registration**: `sample.ownerId` is set but not used for link registration (set as a safe default)

#### Error Messages
- **Error String Change**: The `check_exist_rawfiles` error message format has changed. Update any string comparison tests accordingly
- **Functional Compatibility**: Behavior is backward compatible

#### invoicefile.py
- **Backward Compatible**: Changes are internal quality improvements with no API compatibility impact

---

#### Known Issues
- None reported at this time.

---

## v1.5.2 (2026-01-27)

!!! info "References"
    - Key issues: [#358](https://github.com/nims-mdpf/rdetoolkit/issues/358), [#359](https://github.com/nims-mdpf/rdetoolkit/issues/359), [#360](https://github.com/nims-mdpf/rdetoolkit/issues/360), [#361](https://github.com/nims-mdpf/rdetoolkit/issues/361), [#362](https://github.com/nims-mdpf/rdetoolkit/issues/362), [#370](https://github.com/nims-mdpf/rdetoolkit/issues/370), [#372](https://github.com/nims-mdpf/rdetoolkit/issues/372), [#373](https://github.com/nims-mdpf/rdetoolkit/issues/373), [#381](https://github.com/nims-mdpf/rdetoolkit/issues/381), [#382](https://github.com/nims-mdpf/rdetoolkit/issues/382)

#### Highlights
- Standardized CLI `validate` command exit codes (0/1/2) for CI/CD pipeline integration
- Fixed `metadata-def.json` validation to use correct Pydantic model (`MetadataDefinitionValidator`)
- Improved configuration error messages with detailed context (file path, line/column info, documentation links)
- Added Python 3.9 deprecation warning with v2.0 removal timeline
- Introduced Hypothesis Property-Based Testing (PBT) infrastructure with 75 tests across 5 modules

---

### CLI Validate Exit Code Standardization (Issue #362, #381)

#### Enhancements
- **Standardized Exit Codes**: Implemented consistent exit codes for CI/CD integration:
  - Exit code 0: All validations passed (success)
  - Exit code 1: Validation failures (data/schema issues)
  - Exit code 2: Usage/configuration errors (invalid arguments, missing files)
- **Bug Fix**: Fixed `typer.Exit` being incorrectly caught by generic `except Exception` handler, which caused spurious "Internal error during validation:" messages
- **CLI Help Update**: Added exit code documentation to all validate subcommand docstrings
- **User Documentation**: Added CI/CD integration examples for GitHub Actions, GitLab CI, and shell scripts

#### Usage Examples

```bash
# CI/CD pipeline example
rdetoolkit validate --all ./data

if [ $? -eq 0 ]; then
    echo "Validation passed"
elif [ $? -eq 1 ]; then
    echo "Validation failed - check output for details"
    exit 1
elif [ $? -eq 2 ]; then
    echo "Command error - check arguments"
    exit 2
fi
```

---

### Metadata Definition Validation Fix (Issue #382)

#### Enhancements
- **New Pydantic Models**: Added `MetadataDefEntry` and `MetadataDefinition` models for proper `metadata-def.json` schema validation
  - Required fields: `name.ja`, `name.en`, `schema.type`
  - Optional fields: `unit`, `description`, `uri`, `mode`, `order`, `originalName`
  - `extra="allow"` to ignore undefined fields (e.g., `variable`)
- **New Validator**: Added `MetadataDefinitionValidator` class for metadata definition file validation
- **CLI Fix**: Updated `MetadataDefCommand` to use `MetadataDefinitionValidator` instead of the incorrect `MetadataValidator`

---

### Configuration Error Message Improvements (Issue #361)

#### Enhancements
- **ConfigError Exception**: New custom exception class with comprehensive error information:
  - File path that failed to load
  - Line/column information for parse errors (when available)
  - Field name and validation reason for schema errors
  - Documentation link for resolution guidance
- **File Not Found**: Clear error messages with `gen-config` command guidance
- **Parse Errors**: YAML/TOML syntax errors now include line/column information
- **Validation Errors**: Pydantic validation errors show specific field names and valid values

#### Example Error Messages

```python
# File not found
ConfigError: Configuration file not found: '/path/to/rdeconfig.yaml'.
Create a configuration file or use 'rdetoolkit gen-config' to generate one.
See: https://nims-mdpf.github.io/rdetoolkit/usage/config/config/

# Parse error with line info
ConfigError: Failed to parse '/path/to/rdeconfig.yaml': invalid YAML syntax at line 15.

# Schema validation error
ConfigError: Invalid configuration in '/path/to/rdeconfig.yaml':
'extended_mode' must be one of ['MultiDataTile', 'RDEFormat'].
```

---

### Python 3.9 Deprecation Warning (Issue #360)

#### Enhancements
- **DeprecationWarning**: Added warning when rdetoolkit is imported under Python 3.9
- **Clear Timeline**: Warning message indicates support removal in v2.0
- **Session-Safe**: Warning appears only once per session to avoid noise
- **Documentation**: Updated README, CHANGELOG, and installation docs (English/Japanese) with deprecation notices

#### Warning Message

```
DeprecationWarning: Python 3.9 support is deprecated and will be removed in rdetoolkit v2.0.
Please upgrade to Python 3.10 or later.
```

---

### Property-Based Testing Infrastructure (Issue #372)

#### Enhancements
- **Hypothesis Library**: Added `hypothesis>=6.102.0` to dev dependencies
- **Test Directory**: Created `tests/property/` with shared strategies and profile configuration
- **75 PBT Tests** across 5 modules:
  - `graph.normalizers` (14 tests): Column normalization and validation
  - `graph.textutils` (20 tests): Filename sanitization, text transformations
  - `graph.io.path_validator` (13 tests): Path safety validation
  - `rde2util.castval` (15 tests): Type casting and error handling
  - `validation` (10 tests): Invoice validation invariants
- **CI Integration**: Added `HYPOTHESIS_PROFILE: ci` environment variable for optimized CI execution
- **Tox Integration**: Added `passenv = HYPOTHESIS_PROFILE` to all tox environments

#### Running PBT Tests

```bash
# Run all tests (example-based + property-based)
tox -e py312-module

# Run only property-based tests
pytest tests/property/ -v -m property

# Run with CI profile (faster, fewer examples)
HYPOTHESIS_PROFILE=ci pytest tests/property/ -v -m property
```

---

### Workflow Documentation Alignment (Issue #370)

#### Enhancements
- **Docstring Update**: Aligned `workflows.run` Note section with actual implementation
- **Mode Selection**: Documented real mode precedence and allowed `extended_mode` values
- **New Tests**: Added EP/BV tables and unit tests for `_process_mode` covering priority order and failure handling

---

### Documentation Fixes (Issue #358, #359)

#### Fixes
- **Badge URLs**: Updated README badges (release, license, issue tracking, workflow) from `nims-dpfc` to `nims-mdpf` organization
- **Typo Fix**: Corrected `display_messsage` to `display_message` in README and Japanese documentation

---

### Dependency Fix (Issue #373)

#### Fixes
- **pytz Dependency**: Added `pytz>=2024.1` to runtime dependencies to fix CI failures
  - Root cause: pandas 2.2 removed its pytz dependency, but `archive.py` and tests still import pytz directly
  - Resolution: Explicit pytz dependency in `pyproject.toml` and regenerated lock files

---

### Migration / Compatibility

#### CLI Validate Exit Codes
- **Exit code change**: Internal errors now return exit code 2 (was 3) for consistency
- **CI scripts**: Update any scripts checking for exit code 3 to check for exit code 2

#### Metadata Definition Validation
- **Backward Compatible**: Existing valid `metadata-def.json` files will now validate correctly
- **Error messages**: More accurate error messages for invalid metadata definitions

#### Python 3.9
- **Deprecation only**: Python 3.9 continues to work but shows deprecation warning
- **Action required**: Plan upgrade to Python 3.10+ before rdetoolkit v2.0

#### Configuration Errors
- **Backward Compatible**: ConfigError is a new exception type; existing error handling continues to work
- **Enhanced debugging**: More informative error messages for configuration issues

---

#### Known Issues
- None reported at this time.

---

## v1.5.1 (2026-01-21)

!!! info "References"
    - Key issues: [#207](https://github.com/nims-mdpf/rdetoolkit/issues/207), [#210](https://github.com/nims-mdpf/rdetoolkit/issues/210)

#### Highlights
- Added `smarttable_row_data` property to `RdeDatasetPaths` for direct row data access in SmartTable mode, eliminating the need for users to manually read and parse CSV files
- Feature-flagged items from `variable` array in `metadata.json` are now transcribed to description in array format (`[A,B,C]`)
- Added `feature_description` configuration flag to enable/disable automatic feature transcription to description

---

### SmartTable Row Data Direct Access (Issue #207)

#### Enhancements
- **New Attribute**: Added `smarttable_row_data: dict[str, Any] | None` to `RdeOutputResourcePath` dataclass
- **New Property**: Added `smarttable_row_data` property to `RdeDatasetPaths` for user callback access
- **Processor Update**: Modified `SmartTableInvoiceInitializer` to parse CSV and store row data in context
- **Type Stubs**: Updated `.pyi` files for IDE autocomplete support
- **Comprehensive Tests**: Added unit tests and integration tests covering new and legacy signatures

#### Usage Examples

**Before (existing method still works):**
```python
def custom_dataset(paths: RdeDatasetPaths):
    csv_path = paths.smarttable_rowfile
    if csv_path:
        df = pd.read_csv(csv_path)
        sample_name = df.iloc[0]["sample/name"]
```

**After (new improved API):**
```python
def custom_dataset(paths: RdeDatasetPaths):
    row_data = paths.smarttable_row_data  # dict[str, Any] | None
    if row_data:
        sample_name = row_data.get("sample/name")
```

---

### Variable Array Feature Support in Description (Issue #210)

#### Enhancements
- **New Helper Function**: `__collect_values_from_variable` collects all values for a specified key from the `variable` array
- **New Helper Function**: `__format_description_entry` centralizes formatting logic (DRY principle)
- **Extended Function**: `update_description_with_features` now supports variable array lookup
  - `constant` values take priority over `variable` values (backward compatible)
  - Multiple values formatted as `[A,B,C]`, single value remains unchanged
- **New Config Flag**: Added `feature_description` boolean to `SystemSettings`
  - Default: `True` (backward compatible)
  - Controls automatic feature transcription to description
  - Configurable via `rdeconfig.yaml` or `pyproject.toml`

#### Configuration Examples

**rdeconfig.yaml:**
```yaml
system:
  feature_description: false  # Disable auto-transfer to description
```

**pyproject.toml:**
```toml
[tool.rdetoolkit.system]
feature_description = false
```

---

### Migration / Compatibility

#### SmartTable Row Data Access
- **Backward Compatible**: Existing `smarttable_rowfile` path access continues to work
- **Gradual Migration**: Both old (file path) and new (dict) approaches can coexist
- **Non-SmartTable Modes**: `smarttable_row_data` returns `None` in non-SmartTable modes

#### Variable Array Feature Support
- **Backward Compatible**: Existing constant-only feature behavior unchanged
- **Priority Rules**: `constant` values always take precedence over `variable` values
- **Config Default**: `feature_description` defaults to `True`, preserving existing behavior
- **Opt-out Available**: Set `feature_description: false` to disable automatic transcription

---

#### Known Issues
- None reported at this time.

---

## v1.5.0 (2026-01-09)

!!! info "References"
    - Key issues: [#3](https://github.com/nims-mdpf/rdetoolkit/issues/3), [#247](https://github.com/nims-mdpf/rdetoolkit/issues/247), [#249](https://github.com/nims-mdpf/rdetoolkit/issues/249), [#262](https://github.com/nims-mdpf/rdetoolkit/issues/262), [#301](https://github.com/nims-mdpf/rdetoolkit/issues/301), [#323](https://github.com/nims-mdpf/rdetoolkit/issues/323), [#324](https://github.com/nims-mdpf/rdetoolkit/issues/324), [#325](https://github.com/nims-mdpf/rdetoolkit/issues/325), [#326](https://github.com/nims-mdpf/rdetoolkit/issues/326), [#327](https://github.com/nims-mdpf/rdetoolkit/issues/327), [#328](https://github.com/nims-mdpf/rdetoolkit/issues/328), [#329](https://github.com/nims-mdpf/rdetoolkit/issues/329), [#330](https://github.com/nims-mdpf/rdetoolkit/issues/330), [#333](https://github.com/nims-mdpf/rdetoolkit/issues/333), [#334](https://github.com/nims-mdpf/rdetoolkit/issues/334), [#335](https://github.com/nims-mdpf/rdetoolkit/issues/335), [#336](https://github.com/nims-mdpf/rdetoolkit/issues/336), [#337](https://github.com/nims-mdpf/rdetoolkit/issues/337), [#338](https://github.com/nims-mdpf/rdetoolkit/issues/338), [#341](https://github.com/nims-mdpf/rdetoolkit/issues/341)

#### Highlights
- Introduced Result type pattern (`Result[T, E]`) for explicit, type-safe error handling without exceptions
- System logs now use timestamped filenames (`rdesys_YYYYMMDD_HHMMSS.log`) instead of static `rdesys.log`, enabling per-run log management and preventing log collision in concurrent or successive executions
- CLI modernized with Typer, adding `validate` subcommands, `rdetoolkit run`, and init template path options while preserving `python -m rdetoolkit` compatibility
- Lazy imports across core, workflow, CLI, and graph stacks reduce startup overhead and defer heavy dependencies until needed
- Added optional structured `invoice.json` export, expanded Magic Variables, and official Python 3.14 support

---

### Result Type Pattern (Issue #334)

#### Enhancements
- **New Result Module** (`rdetoolkit.result`):
  - `Success[T]`: Immutable frozen dataclass for successful results with value
  - `Failure[E]`: Immutable frozen dataclass for failed results with error
  - `Result[T, E]`: Type alias for `Success[T] | Failure[E]`
  - `try_result` decorator: Converts exception-based functions to Result-returning functions
  - Full generic type support with `TypeVar` and `ParamSpec` for type safety
  - Functional methods: `is_success()`, `map()`, `unwrap()`
- **Result-based Workflow Functions**:
  - `check_files_result()`: File classification with explicit Result type
  - Returns `Result[tuple[RawFiles, Path | None, Path | None], StructuredError]`
- **Result-based Mode Processing Functions**:
  - `invoice_mode_process_result()`: Invoice processing with Result type
  - Returns `Result[WorkflowExecutionStatus, Exception]`
- **Type Stubs**: Complete `.pyi` files for IDE autocomplete and type checking
- **Documentation**: Comprehensive API docs in English and Japanese (`docs/api/result.en.md`, `docs/api/result.ja.md`)
- **Public API**: Result types exported from `rdetoolkit.__init__.py` for easy import
- **100% Test Coverage**: 40 comprehensive unit tests for Result module

#### Usage Examples

**Result-based error handling:**
```python
from rdetoolkit.workflows import check_files_result

result = check_files_result(srcpaths, mode="invoice")
if result.is_success():
    raw_files, excel_path, smarttable_path = result.unwrap()
    # Process files
else:
    error = result.error
    print(f"Error {error.ecode}: {error.emsg}")
```

**Traditional exception-based (still works):**
```python
from rdetoolkit.workflows import check_files

try:
    raw_files, excel_path, smarttable_path = check_files(srcpaths, mode="invoice")
except StructuredError as e:
    print(f"Error {e.ecode}: {e.emsg}")
```

---

### Timestamped Log Filenames (Issue #341)

#### Enhancements
- Added `generate_log_timestamp()` utility function to create filesystem-safe timestamp strings
- Modified `workflows.run()` to generate unique timestamped log files for each workflow execution
- Fixed P2 bug: Handler accumulation when `run()` called multiple times in the same process
  - Root cause: Logger singleton retained old LazyFileHandlers with different filenames
  - Solution: Clear existing LazyFileHandlers before adding new ones
  - Impact: Ensures 1 execution = 1 log file, preventing log cross-contamination
- Replaced custom `LazyFileHandler` with standard `logging.FileHandler(delay=True)` for better maintainability
- Updated all documentation to reference the new timestamped log filename pattern

#### Benefits
- **Per-run isolation**: Each workflow execution creates a separate log file, preventing log mixing
- **Concurrent execution**: No log collision when running multiple workflows simultaneously
- **Easy comparison**: Compare logs from different runs without manual separation
- **Simplified auditing**: Collect and archive logs per execution for debugging and compliance
- **Better maintainability**: Standard library FileHandler is well-tested and widely understood

---

### CLI Modernization and Validation (Issues #247, #262, #337, #338)

#### Enhancements
- Migrated CLI to Typer with lazy imports; preserved `python -m rdetoolkit` invocation and command names (`init`, `version`, `gen-config`, `make-excelinvoice`, `artifact`, `csv2graph`)
- Added `rdetoolkit run <module_or_file::attr>` to load a function dynamically, reject classes/callables, and ensure the function accepts two positional arguments
- Added `rdetoolkit validate` commands (`invoice-schema`, `invoice`, `metadata-def`, `metadata`, `all`) with `--format text|json`, `--quiet`, `--strict/--no-strict`, and CI-friendly exit codes (0/1/2/3)
- Added init template path options (`--entry-point`, `--modules`, `--tasksupport`, `--inputdata`, `--other`) and persist them to `pyproject.toml` / `rdeconfig.yaml`

#### Init Template Path Options Details (Issue #262)

Added template path options to `rdetoolkit init` command, enabling project initialization from custom templates.

**Use Cases**:

- Initialize with commonly used utility files pre-placed in `modules/` folder
- Customize `main.py` to preferred format
- Include frequently used config files as templates
- Specify custom object-oriented script templates

**Added Options**:

- `--entry-point`: Place entry point (.py file) in container/ directory
- `--modules`: Place modules in container/modules/ directory (folder specification includes subdirectories)
- `--tasksupport`: Place config files in tasksupport/ directory (folder specification includes subdirectories)
- `--inputdata`: Place input data in container/data/inputdata/ directory (folder specification includes subdirectories)
- `--other`: Place other files in container/ directory (folder specification includes subdirectories)

**Config Persistence**:

- CLI-specified paths are automatically saved to `pyproject.toml` or `rdeconfig.yaml(yml)`
- Auto-generates `pyproject.toml` if no config file exists
- Overwrites existing settings when present

**Safety Measures**:

- Self-copy (same path) detection and skip
- Invalid path and empty string validation with error reporting

**Config File Example** (`pyproject.toml`):
```toml
[tool.rdetoolkit.init]
entry_point = "path/to/your/template/main.py"
modules = "path/to/your/template/modules/"
tasksupport = "path/to/your/template/config/"
inputdata = "path/to/your/template/inputdata/"
other = [
    "path/to/your/template/file1.txt",
    "path/to/your/template/dir2/"
]
```

**Config File Example** (`rdeconfig.yaml`):
```yaml
init:
  entry_point: "path/to/your/template/main.py"
  modules: "path/to/your/template/modules/"
  tasksupport: "path/to/your/template/config/"
  inputdata: "path/to/your/template/inputdata/"
  other:
    - "path/to/your/template/file1.txt"
    - "path/to/your/template/dir2/"
```

---

### Startup Performance Improvements (Issues #323-330)

#### Enhancements
- Implemented lazy exports in `rdetoolkit` and `rdetoolkit.graph` to avoid importing heavy submodules until needed
- Deferred heavy dependencies in invoice/validation/encoding, core utilities, workflows, CLI commands, and graph renderers
- Updated Ruff per-file ignores to allow intentional `PLC0415` in lazy-import modules

---

### Type Safety and Refactors (Issues #333, #335, #336)

#### Enhancements
- Replaced `models.rde2types` aliases with NewType definitions and validated path classes; added `FileGroup` / `ProcessedFileGroup` for safer file grouping
- Broadened read-only inputs to `Mapping` and mutable inputs to `MutableMapping`, including `Validator.validate()` accepting `Mapping` and normalizing to `dict`
- Replaced if/elif chains with dispatch tables for `rde2util.castval`, invoice sheet processing, and archive format selection, preserving behavior with new tests

---

### Workflow and Config Enhancements (Issues #3, #301)

#### Enhancements
- Added `system.save_invoice_to_structured` (default `false`) and `StructuredInvoiceSaver` to optionally copy `invoice.json` into the `structured` directory after thumbnail generation
- Expanded Magic Variable patterns: `${invoice:basic:*}`, `${invoice:custom:*}`, `${invoice:sample:names:*}`, `${metadata:constant:*}`, with warnings on skipped values and strict validation for missing fields

---

### Tooling and Platform Support (Issue #249)

#### Enhancements
- Added official Python 3.14 support across classifiers, tox environments, and CI build/test matrices

---

### Migration / Compatibility

#### Result Type Pattern
- **Backward Compatible**: All original exception-based functions remain unchanged
- **Gradual Migration**: Both patterns (exception-based and Result-based) can coexist
- **Delegation Pattern**: Original functions delegate to `*_result()` versions internally
- **Type Safety**: Use `isinstance(result, Failure)` for type-safe error checking
- **Error Preservation**: All error information (StructuredError attributes, Exception details) preserved in Failure

#### Timestamped Log Filenames
- **Log file naming change**: System logs are now written to `data/logs/rdesys_YYYYMMDD_HHMMSS.log` instead of `data/logs/rdesys.log`
- **Finding logs**: Use wildcard patterns to find logs: `ls -t data/logs/rdesys_*.log | head -1` for the latest log
- **Scripts and tools**: Update any scripts or monitoring tools that directly reference `rdesys.log` to use pattern matching with `rdesys_*.log`
- **Log collection**: Automated log collection systems should be updated to handle multiple timestamped files instead of a single static file
- **Old log files**: Existing `rdesys.log` files from previous versions will remain in place and are not automatically removed
- **No configuration needed**: The new behavior is automatic; no configuration changes are required

#### CLI (Typer Migration and New Commands)
- **Invocation unchanged**: `python -m rdetoolkit ...` continues to work; command names and options are preserved
- **Dependency update**: Click is removed in favor of Typer; avoid importing Click-specific objects from `rdetoolkit.cli`
- **Validation commands**: New `rdetoolkit validate` subcommands return exit codes 0/1/2/3 for CI automation

#### Init Template Paths
- **Config persistence**: Template paths are stored in `pyproject.toml` / `rdeconfig.yaml` when provided; existing configs remain valid

#### Structured Invoice Export
- **Opt-in behavior**: `system.save_invoice_to_structured` defaults to `false`; enabling it creates `structured/invoice.json` after thumbnail generation

#### Magic Variables
- **Expanded patterns**: `${invoice:basic:*}`, `${invoice:custom:*}`, `${invoice:sample:names:*}`, `${metadata:constant:*}` are now supported
- **Error handling**: Missing required fields raise errors; empty segments are skipped with warnings to avoid double underscores

#### Mapping Type Hints
- **Type-only change**: `Mapping` / `MutableMapping` widen input types without changing runtime behavior
- **Validation inputs**: `Validator.validate(obj=...)` now copies mappings into a `dict` at the boundary

#### Python 3.14 Support
- **Compatibility**: Python 3.14 is now a supported runtime with CI and packaging updates

---

#### Known Issues
- Only `invoice_mode_process` has Result-based version; other mode processors will be migrated in future releases

---

## v1.4.3 (2025-12-25)

!!! info "References"
    - Key issues: [#292](https://github.com/nims-mdpf/rdetoolkit/issues/292), [#310](https://github.com/nims-mdpf/rdetoolkit/issues/310), [#311](https://github.com/nims-mdpf/rdetoolkit/issues/311), [#302](https://github.com/nims-mdpf/rdetoolkit/issues/302), [#304](https://github.com/nims-mdpf/rdetoolkit/issues/304)

#### Highlights
- SmartTable split processing now preserves `sample.ownerId`, respects boolean columns, and prevents empty cells from inheriting values from previous rows, restoring per-row data integrity.
- csv2graph defaults HTML artifacts to the CSV directory (structured) and adds `html_output_dir` for overrides, while aligning Plotly/Matplotlib legend text and log-scale tick formatting for consistent outputs.

#### Enhancements
- Cache the base invoice once in SmartTable processing and pass deep copies per row so divided invoices retain `sample.ownerId`.
- Detect empty SmartTable cells and clear mapped basic/custom/sample fields instead of reusing prior-row values.
- Cast `"TRUE"` / `"FALSE"` (case-insensitive) according to schema boolean types so Excel-derived strings convert correctly during SmartTable writes.
- Added `html_output_dir` / `--html-output-dir` to csv2graph, defaulting HTML saves to the CSV directory, and refreshed English/Japanese docs and samples.
- Standardized Plotly legend labels to series names (trimmed before `:`) and enforced decade-only log ticks with 10^ notation across Plotly and Matplotlib.
- Added EP/BV-backed regression tests for SmartTable ownerId inheritance, empty-cell clearing, boolean casting, csv2graph HTML destinations, and renderer legend/log formatting.

#### Fixes
- Resolved loss of `sample.ownerId` on SmartTable rows after the first split.
- Prevented empty SmartTable cells from carrying forward prior-row values into basic/description and sample/composition/description fields.
- Fixed boolean casting that treated `"FALSE"` as truthy; schema-driven conversion now produces correct booleans.
- Corrected csv2graph HTML placement when `output_dir` pointed to `other_image`, defaulting HTML to the CSV/structured directory unless overridden.
- Normalized Plotly legends that previously showed full headers (e.g., `total:intensity`) and removed 2/5 minor log ticks while enforcing exponential labels.

#### Migration / Compatibility
- csv2graph now saves HTML alongside the CSV by default (typically `data/structured`). Use `html_output_dir` (API) or `--html-output-dir` (CLI) to target a different directory.
- SmartTable no longer reuses prior-row values for empty cells; provide explicit values on each row where inheritance was previously relied upon.
- String booleans `"TRUE"` / `"FALSE"` are force-cast to real booleans. Review workflows that accidentally depended on non-empty strings always evaluating to `True`.
- No other compatibility changes.

#### Known Issues
- None reported at this time.

---

## v1.4.2 (2025-12-18)

!!! info "References"
    - Key issues: [#30](https://github.com/nims-mdpf/rdetoolkit/issues/30), [#36](https://github.com/nims-mdpf/rdetoolkit/issues/36), [#246](https://github.com/nims-mdpf/rdetoolkit/issues/246), [#293](https://github.com/nims-mdpf/rdetoolkit/issues/293)

#### Highlights
- `InvoiceFile.overwrite()` now accepts dictionaries, validates them through `InvoiceValidator`, and can fall back to the existing `invoice_path`.
- Excel invoice reading is centralized inside `ExcelInvoiceFile`, with `read_excelinvoice()` acting as a warning-backed compatibility wrapper slated for v1.5.0 removal.
- `csv2graph` detects when a single series is requested and suppresses per-series plots unless the CLI flag explicitly demands them, keeping CLI and API defaults in sync.
- MultiDataTile pipelines continue to run—and therefore validate datasets—even when the input directory only contains Excel invoices or is empty.

#### Enhancements
- Updated `InvoiceFile.overwrite()` to accept mapping objects, apply schema validation through `InvoiceValidator`, and default the destination path to the instance’s `invoice_path`; refreshed docstrings and `docs/rdetoolkit/invoicefile.md` to describe the new API.
- Converted `read_excelinvoice()` into a wrapper that emits a deprecation warning and delegates to `ExcelInvoiceFile.read()`, updated `src/rdetoolkit/impl/input_controller.py` to use the class API directly, and clarified docstrings/type hints so `df_general` / `df_specific` may be `None`.
- Adjusted `Csv2GraphCommand` so `no_individual` is typed as `bool | None`, added CLI plumbing that inspects `ctx.get_parameter_source()` to detect explicit user input, and documented the overlay-only default in `docs/rdetoolkit/csv2graph.md`.
- Added `assert_optional_frame_equal` and new regression tests that cover csv2graph CLI/API flows plus MultiFileChecker behaviors for Excel-only, empty, single-file, and multi-file directories.

#### Fixes
- Auto-detecting single-series requests avoids generating empty per-series artifacts and aligns CLI defaults with the Python API.
- `_process_invoice_sheet()`, `_process_general_term_sheet()`, and `_process_specific_term_sheet()` now correctly return `pd.DataFrame` objects, avoiding attribute errors in callers that expect frame operations.
- `MultiFileChecker.parse()` returns `[()]` when no payload files are detected so MultiDataTile validation runs even on empty input directories, matching Invoice mode semantics.

#### Migration / Compatibility
- Code calling `InvoiceFile.overwrite()` can now supply dictionaries directly; omit the destination argument to write to the instance path, and expect schema validation errors when invalid structures are provided.
- `read_excelinvoice()` is officially deprecated and scheduled for removal in v1.5.0—migrate to `ExcelInvoiceFile().read()` or `ExcelInvoiceFile.read()` helpers.
- `csv2graph` now generates only the overlay/summary graph when `--no-individual` is not specified and there is one (or zero) value columns; pass `--no-individual=false` to force legacy per-series output or `--no-individual` to always skip them.
- MultiDataTile runs on empty directories no longer short-circuit; expect validation failures to surface when required payload files are absent.

#### Known Issues
- None reported at this time.

---

## v1.4.1 (2025-11-05)

!!! info "References"
    - Key issues: [#204](https://github.com/nims-mdpf/rdetoolkit/issues/204), [#272](https://github.com/nims-mdpf/rdetoolkit/issues/272), [#273](https://github.com/nims-mdpf/rdetoolkit/issues/273), [#278](https://github.com/nims-mdpf/rdetoolkit/issues/278)

#### Highlights
- Dedicated SmartTable row CSV accessors replace ad-hoc `rawfiles[0]` lookups without breaking existing callbacks.
- MultiDataTile workflows now guarantee a returned status and surface the failing mode instead of producing silent job artifacts.
- CSV parsing tolerates metadata comments and empty data windows, removing spurious parser exceptions.
- Graph helpers (`csv2graph`, `plot_from_dataframe`) are now exported directly via `rdetoolkit.graph` for simpler imports.

#### Enhancements
- Introduced the `smarttable_rowfile` field on `RdeOutputResourcePath` and exposed it via `ProcessingContext.smarttable_rowfile` and `RdeDatasetPaths`.
- SmartTable processors populate the new field automatically; when fallbacks hit `rawfiles[0]` a `FutureWarning` is emitted to prompt migration while preserving backward compatibility.
- Refreshed developer guidance so SmartTable callbacks expect the dedicated row-file accessor.
- Re-exported `csv2graph` and `plot_from_dataframe` from `rdetoolkit.graph`, aligning documentation and samples with the simplified import path.

#### Fixes
- Ensured MultiDataTile mode always returns a `WorkflowExecutionStatus` and raises a `StructuredError` that names the failing mode if the pipeline fails to report back.
- Updated `CSVParser._parse_meta_block()` and `_parse_no_header()` to ignore `#`-prefixed metadata rows and return an empty `DataFrame` when no data remains, eliminating `ParserError` / `EmptyDataError`.

#### Migration / Compatibility
- Existing callbacks using `resource_paths.rawfiles[0]` continue to work, but now emit a `FutureWarning`; migrate to `smarttable_rowfile` to silence it.
- The `rawfiles` tuple itself remains the primary list of user-supplied files—only the assumption that its first entry is always the SmartTable row CSV is being phased out.
- No configuration changes are required for CSV ingestion; the parser improvements are backward compatible.
- Prefer `from rdetoolkit.graph import csv2graph, plot_from_dataframe`; the previous `rdetoolkit.graph.api` path remains available for now.

#### Known Issues
- None reported at this time.

---

## v1.4.0 (2025-10-24)

!!! info "References"
    - Key issues: [#144](https://github.com/nims-mdpf/rdetoolkit/issues/144), [#188](https://github.com/nims-mdpf/rdetoolkit/issues/188), [#197](https://github.com/nims-mdpf/rdetoolkit/issues/197), [#205](https://github.com/nims-mdpf/rdetoolkit/issues/205), [#236](https://github.com/nims-mdpf/rdetoolkit/issues/236)

#### Highlights
- SmartTableInvoice automatically writes `meta/` columns to `metadata.json`
- Compact AI/LLM-friendly traceback output (duplex mode)
- CSV visualization utility `csv2graph`
- Configuration scaffold generator `gen-config`

#### Enhancements
- Added the `csv2graph` API with multi-format CSV support, direction filters, Plotly HTML export, and 220+ tests.
- Added the `gen-config` CLI with template presets, bilingual interactive mode, and `--overwrite` safeguards.
- SmartTableInvoice now maps `meta/` prefixed columns—converted via `metadata-def.json`—into the `constant` section of `metadata.json`, preserving existing values and skipping if definitions are missing.
- Introduced selectable traceback formats (`compact`, `python`, `duplex`) with sensitive-data masking and local-variable truncation.
- Consolidated RDE dataset callbacks around a single `RdeDatasetPaths` argument while emitting deprecation warnings for legacy signatures.

#### Fixes
- Resolved a MultiDataTile issue where `StructuredError` failed to stop execution when `ignore_errors=True`.
- Cleaned up SmartTable error handling and annotations for more predictable failure behavior.

#### Migration / Compatibility
- Legacy two-argument callbacks continue to work but should migrate to the single-argument `RdeDatasetPaths` form.
- Projects using SmartTable `meta/` columns should ensure `metadata-def.json` is present for automatic mapping.
- Traceback format configuration is optional; defaults remain unchanged.

#### Known Issues
- None reported at this time.

---

## v1.3.4 (2025-08-21)

!!! info "References"
    - Key issue: [#217](https://github.com/nims-mdpf/rdetoolkit/issues/217) (SmartTable/Invoice validation reliability)

#### Highlights
- Stabilized SmartTable/Invoice validation flow.

#### Enhancements
- Reworked validation and initialization to block stray fields and improve exception messaging.

#### Fixes
- Addressed SmartTableInvoice validation edge cases causing improper exception propagation or typing mismatches.

#### Migration / Compatibility
- No breaking changes.

#### Known Issues
- None reported at this time.

---

## v1.3.3 (2025-07-29)

!!! info "References"
    - Key issue: [#201](https://github.com/nims-mdpf/rdetoolkit/issues/201)

#### Highlights
- Fixed `ValidationError` construction and stabilized Invoice processing.
- Added `sampleWhenRestructured` schema for copy-restructure workflows.

#### Enhancements
- Introduced the `sampleWhenRestructured` pattern so copy-restructured `invoice.json` files requiring only `sampleId` validate correctly.
- Expanded coverage across all sample-validation patterns to preserve backward compatibility.

#### Fixes
- Replaced the faulty `ValidationError.__new__()` usage with `SchemaValidationError` during `_validate_required_fields_only` checks.
- Clarified optional fields for `InvoiceSchemaJson` and `Properties`, fixing CI/CD mypy failures.

#### Migration / Compatibility
- No configuration changes required; existing `invoice.json` files remain compatible.

#### Known Issues
- None reported at this time.

---

## v1.3.2 (2025-07-22)

!!! info "References"
    - Key issue: [#193](https://github.com/nims-mdpf/rdetoolkit/issues/193)

#### Highlights
- Strengthened required-field validation for SmartTableInvoice.

#### Enhancements
- Added schema enforcement to restrict `invoice.json` to required fields, preventing unnecessary defaults.
- Ensured validation runs even when pipelines terminate early.

#### Fixes
- Tidied exception handling and annotations within SmartTable validation.

#### Migration / Compatibility
- Backward compatible, though workflows adding extraneous `invoice.json` fields should remove them.

#### Known Issues
- None reported at this time.

---

## v1.3.1 (2025-07-14)

!!! info "References"
    - Key issues: [#144](https://github.com/nims-mdpf/rdetoolkit/issues/144), [#161](https://github.com/nims-mdpf/rdetoolkit/issues/161), [#163](https://github.com/nims-mdpf/rdetoolkit/issues/163), [#168](https://github.com/nims-mdpf/rdetoolkit/issues/168), [#169](https://github.com/nims-mdpf/rdetoolkit/issues/169), [#173](https://github.com/nims-mdpf/rdetoolkit/issues/173), [#174](https://github.com/nims-mdpf/rdetoolkit/issues/174), [#177](https://github.com/nims-mdpf/rdetoolkit/issues/177), [#185](https://github.com/nims-mdpf/rdetoolkit/issues/185)

#### Highlights
- Fixed empty-sheet exports in Excel invoice templates.
- Enforced stricter validation for `extended_mode`.

#### Enhancements
- Added `serialization_alias` to `invoice_schema.py`, ensuring `$schema` and `$id` serialize correctly in `invoice.schema.json`.
- Restricted `extended_mode` in `models/config.py` to approved values and broadened tests for `save_raw` / `save_nonshared_raw` behavior.
- Introduced `save_table_file` and `SkipRemainingProcessorsError` to SmartTable for finer pipeline control.
- Updated `models/rde2types.py` typing and suppressed future DataFrame warnings.
- Refreshed Rust string formatting, `build.rs`, and CI workflows for reliability.

#### Fixes
- Added raw-directory existence checks to prevent copy failures.
- Ensured `generalTerm` / `specificTerm` sheets appear even when attributes are empty and corrected variable naming errors.
- Specified `orient` in `FixedHeaders` to silence future warnings.

#### Migration / Compatibility
- Invalid `extended_mode` values now raise errors; normalize configuration accordingly.
- Review SmartTable defaults if relying on prior `save_table_file` behavior.
- `tqdm` dependency removal may require adjustments in external tooling.

#### Known Issues
- None reported at this time.

---

## v1.2.0 (2025-04-14)

!!! info "References"
    - Key issue: [#157](https://github.com/nims-mdpf/rdetoolkit/issues/157)

#### Highlights
- Introduced MinIO storage integration.
- Delivered artifact archiving and report-generation workflows.

#### Enhancements
- Implemented the `MinIOStorage` class for object storage access.
- Added commands for archive creation (ZIP / tar.gz) and report generation.
- Expanded documentation covering object-storage usage and reporting APIs.

#### Fixes
- Updated dependencies and modernized CI configurations.

#### Migration / Compatibility
- Fully backward compatible; enable optional dependencies when using MinIO.

#### Known Issues
- None reported at this time.
