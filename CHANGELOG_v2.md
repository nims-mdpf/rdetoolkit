# rdetoolkit v2 changelog

<!-- New entries go in changelog.d/ (see changelog.d/README.md), not in this
     file. `towncrier build` inserts them below this marker at release. -->

<!-- towncrier release notes start -->

## 2.0.1 — 2026-12-29

First general availability release of v2. The version number 2.0.0 is
skipped because it is unusable on PyPI. Run reports written by 2.0.0rc1 are
rejected by `rdetoolkit repro export` because the `config_digest` calculation
changed; rerun the job with 2.0.1 to recreate them.

### Added

- Input helpers: new `read_lines(path, *, encoding=None, keepends=False)`
  returns the lines of a text file decoded like `read_text`; new
  `list_excel_sheets(path)` returns the worksheet names in workbook order; new
  `detect_encoding(path)` returns the canonical name of the codec the builtin
  readers detect. `unzip_inputs` also extracts tar archives, uncompressed or
  compressed with gzip, bzip2 or xz, chosen by content rather than suffix; tar
  members outside the destination, links and special files are skipped with a
  warning. Its documentation now states that ZIP member names without the UTF-8
  flag are restored as CP932, unlike v1 code that called `ZipFile.extractall`
  (part of #599).
- Output options for builtin writers: `save_csv` takes keyword-only `encoding`,
  `quoting` (`QUOTE_MINIMAL`, `QUOTE_ALL`, `QUOTE_NONNUMERIC` or `QUOTE_NONE`)
  and `lineterminator` (applied to row preambles and the table alike, with the
  file encoded once so `utf-8-sig` writes a single BOM); `save_json`
  takes `indent` (`None` for one-line output) and `ensure_ascii`; `save_invoice`
  takes `indent` and `drop_none`, which omits `None` values and list items
  recursively without modifying the input. Default calls write the same bytes
  as before. Invalid options and serialization or encoding failures are raised
  before any file is written (part of #599).
- New `describe_features(invoice, metadata, metadef_path)` returns a copy of the
  invoice whose `basic.description` has the `_feature` metadata lines appended
  with the formatting of the Runner's `feature_description` step, for programs
  that write the description themselves. Set `system.feature_description: false`
  when a flow saves the result, so the Runner does not append the lines again
  (part of #599).
- Input options for builtin readers: `read_text` takes a keyword-only
  `encoding`; `read_csv_with_header` takes keyword-only `encoding`, `skiprows`
  and `header` (default `"infer"`, so `names=` without `header` reads every row
  as data, as in pandas) and passes further `pandas.read_csv` options such as
  `sep`, `dtype=str` and `keep_default_na=False` through. An explicit encoding
  is applied strictly: a decoding error is raised, never answered by another
  codec; without it the existing detection is unchanged. `iterator` and
  `chunksize` are refused with `ValueError`, since the node always returns a
  DataFrame. `read_excel` formally supports `sheet_name=None` and lists of sheet
  names and positions, returning a dict keyed like pandas, and its overloaded
  signature types a single sheet as a DataFrame and `None` or a list as a dict.
  Default calls behave as before (part of #599).
- Image output options: `to_png` and `to_jpeg` take a keyword-only `kind`
  (`other_image` by default, or `main_image` / `thumbnail`), so a TIF upload can
  become the main image. New `copy_file(source_path, out, filename, *, kind)`
  copies a file byte for byte into any output directory, and new
  `save_image(image, out, filename, *, kind="other_image", channel_order="rgb")`
  saves a NumPy array or Pillow image in the format of the filename suffix;
  `channel_order="bgr"` writes OpenCV BGR / BGRA arrays like `cv2.imwrite`.
  Invalid kinds, filenames, suffixes and channel orders raise before anything is
  written (part of #599).
- The builtin nodes `remove_raw_copy` and `replace_raw_copy` remove or replace
  the Runner's `raw/` / `nonshared_raw/` copy of an input from inside a flow,
  for example to store the members of an uploaded archive instead of the
  archive, or to drop an input that becomes `meta/metadata.json`. They act on
  the kinds enabled by `system.save_raw` / `system.save_nonshared_raw` only,
  are recorded in the call log, and change nothing when the copy is missing,
  two members share a name, or a member would overwrite another input's copy.
  The migration guides document that the Runner makes these copies before the
  flow runs (#623).
- Five canonical v2 Agent Skills under the repository-root `.agents/skills/`
  cover flow authoring, metadata, debugging, testing and v1 migration. They
  replace the package-embedded guide removed in #644. Each GitHub release
  attaches a version-matched offline Skills pack
  (`rdetoolkit-skills-<version>.zip` + `.sha256`), separate from the wheel and
  sdist, with a copy-based installer for Codex and Claude Code that refuses
  conflicts and keeps locally edited Skills on uninstall. CI executes the exact
  shipped Python and CLI examples (including a failure/repair run and a v1
  migration fixture) and rejects wheels or sdists that carry agent
  instructions (#664, #665, #666; part of #662).
- The diagnostics envelope states its provenance and bounds its contents
  (#670, part of #678). Every document carries `format:
  "rdetoolkit.diagnostics"`, `producer` (`name`, `version`) and `truncated`;
  `report diagnose` adds `source` (`format`, `schema_version` of the report).
  `diagnostics`, `failures` and `evidence.iterations` keep at most 200
  entries. A `node_id` or `call_id` read from a report that rdetoolkit could
  not have written is printed as `null` and named in the failure's new
  `redacted` list. `doctor` never prints an absolute path. The diagnostics
  page documents these limits and that leaving out free text is not
  anonymisation, so output must be reviewed before it is shared.
- `repro export --manifest-only` writes a metadata-only zip (#671): one
  `repro_manifest.json` with `schema_version: "2"`, `archive_kind:
  "manifest-only"` and `replayable: false`, holding file counts, sizes and
  SHA-256 digests without file names, the `config_digest`, and the
  `report diagnose` envelope. It contains no input bytes, invoice or config
  values, and `repro import` refuses it.
- The `rdetoolkit-v1-migration` Skill now carries a tested check → preview →
  explicit `-o` apply → compare → accept/revert workflow (#672). Its
  `scripts/compare_artifacts.py` compares two preserved data roots: invoice and
  metadata JSON by value (scalar types, units and variable-row order kept),
  every other file by bytes, empty directories included, and only the Runner's
  `logs/` contents excluded; missing, symlinked or malformed evidence is
  refused. `scripts/exercise_migration.py` converts a shipped callback, runs it
  through the v1 entry and both the converted and an artifact-node flow on a
  valid and a failing input, and requires equal artifacts and outcomes.
  `scripts/check_mode_parity.py` replays 24 frozen v1 contract cases over the
  five modes and fails on any skip or xfail. The Skill lists the dynamic
  constructs that need manual review and keeps `custom_dataset_function` as a
  supported compatibility target. CI executes the exact commands.
- A coding-agent readiness gate now runs the documented agent loop on all five
  modes (#676). For each of Invoice, ExcelInvoice, MultiDataTile, RDEFormat and
  SmartTable, `tests/v2/acceptance/` builds a project with `new config`,
  `new invoice` and `new excelinvoice`. It then runs, in separate processes, the
  Skills' exact `nodes lint`, discovery, `doctor`, `run`, `report diagnose` and
  `report explain` commands on a failing input, repairs the input and reruns
  the same project. It checks the reported tile, call and code, the event log,
  each tile's artifacts (metadata units and variable rows included), the JSON
  schemas, and the old report's evidence flags after the rerun. A fake secret
  that reaches `job.failed` must not appear in any agent-facing JSON. The gate
  also checks `continue`/partial exit codes, `run --legacy` parity with the v2
  flow, and the migration Skill's worked example. `scripts/agent_readiness_gate.py`
  runs it against an installed wheel and a pack installed with its bundled
  installer. The `agent-readiness` job of v2 CI is required by the `test`
  check, and every leg of the native build matrix runs the same gate.
  See `docs/development/agent-readiness-gate.md`.
- Machine-readable diagnostics for scripts and coding agents (#677). Three
  commands print one versioned JSON envelope (`schema_version: "1"`,
  `command`, `status`, `diagnostics` of `code`/`severity`/`name`/`message`/
  `remediation`/`subject`), published as JSON Schema with
  `docs/usage/diagnostics`. No field copies exception text, tracebacks,
  argument previews, input values or config values.
  - `nodes lint --json` (#667). Text output and exit codes are unchanged
    (findings, warnings included, and import failures exit 3); an import
    failure is a `ModuleImportFailed` finding.
  - `rdetoolkit doctor [PROJECT_DIR] [--ref pkg.mod:callable] [--format text|json]`
    (#668), in the Validate panel: required inputs, effective config, invoice
    and metadata definitions, and `Runner.run(validate_only=True)` on a
    temporary copy of the inputs, so the mode and W1001 match a real run.
    It never calls the flow or its `prepare=` hook and writes nothing into the
    project. Exit codes: 0 passed, 1 a check failed, 3 invalid input.
  - `report diagnose RUN_REPORT [--json] [--fail-on-error]` (#669): each
    recorded failure with its iteration, node id, call id, catalog code and
    remediation, plus flags for the supporting iteration details and event log.
    Exit 0 when the report was diagnosed (also for a failed run), 1 with
    `--fail-on-error` for a recorded failure, 3 for an unusable report.
  - `logs/iterations/iteration_<index>.json` now carries
    `schema_version: "1"` and `run_id`, so `report diagnose` never attributes
    a later run's detail (the files are reused by index) to an older report;
    a detail without them is reported as unverified. The run report
    (`schema_version: "2"`), event and call-record formats are unchanged.
- A failed run now writes `logs/diagnostics_<run_id>.json` next to its run
  report: a separately versioned document (`schema_version: "1"`, format
  `rdetoolkit.failure-diagnostics`) that records, for every failure, the
  lifecycle phase (`config_load`, `mode_resolution`, `pre_validate`,
  `tile_prepare`, `node_execution`, `node_argument_validation`,
  `artifact_publish`, `post_validate`, `finalize`), the published code, the
  exception and its `__cause__`/`__context__` chain, the originating source
  location, and the tile, node, call and artifact when known. Frames are
  file, line and function only; no local variables, argument values or
  environment variables are written. The run report schema, `job.failed` and
  all error codes are unchanged, and a sidecar that cannot be written never
  changes the run's outcome (#686).
  A frame in a file outside both the project and every `sys.path` entry is
  recorded as `<external>/<file name>` with its line and function, so the
  sidecar never records an absolute path for a frame.
- New `rdetoolkit report explain RUN_REPORT [--format text|json] [--iteration N]
  [--full-traceback]` says why a run failed. It shows the lifecycle phase, the
  tile and its input, the node and `call_id`, the catalog code, the exception
  class, the source `file:line`, the underlying reason and the remediation. It
  joins the run report with the failure diagnostics file
  `diagnostics_<run_id>.json`, the iteration details and the event log, all
  found next to the report by run id. Failed, partial and successful runs are
  told apart, and a successful run is not given a cause. A report without a
  matching diagnostics file, such as one from an earlier release, still gets an
  explanation from the report alone, with a notice that the diagnostics are
  unavailable. `--format json` prints the versioned diagnostics envelope
  (`command: "report explain"`) and copies no runtime text; `--full-traceback`
  adds the recorded frames (file, line, function). `report show`,
  `report trace`, `report diagnose` and the run report format are unchanged
  (#687).
- A node argument rejected by `execution.type_check: strict` is now attributed
  to its node: the 3002 error carries a structured `detail` (node id,
  parameter, expected annotation, actual type name, iteration), the failure
  diagnostics file records it with phase `node_argument_validation`, and the
  event log gets an additive `node.argument_rejected` event. The value itself
  is never recorded, and no call is invented for the rejected node: the call
  log, `seq` and `call_id` are unchanged. `warn` and `off` behave as before (#688).
- The event log now records node invocations while they run. Right before a
  node body starts, an additive `node.invocation_started` event (node id,
  iteration, a run-unique `invocation_id`, the enclosing invocation for nested
  calls) is written and flushed; when the body returns or raises, a matching
  `node.invocation_finished` event names the outcome and the recorded `call_id`.
  A process killed inside a long-running node therefore leaves the node it was
  running in `events_<run_id>.jsonl`. The existing `node.started` /
  `node.completed` / `node.failed` events, the call log, `seq` and `call_id`
  are unchanged, and the event schema version stays `"1"` (#689).
- `rde_runner` pytest fixture and `rdetoolkit.testing.RdeTestRunner` /
  `RdeTestResult` / `RdeIterationSummary` (#690, part of #682).
  `rde_runner.run(flow=..., project=..., config=None)` copies the project
  (nested `<project>/data` or alias-flat) below the test's `tmp_path` and runs
  it through the real Runner exactly like `workflows.run(flow=...)`, so the
  source fixture is never modified and every run gets its own root. A failed
  run is returned, not raised: the result exposes the `RunReport`, the staged
  `project_root` / `data_root`, per-tile summaries, the run report, event log,
  diagnostics sidecar (`logs/diagnostics_<run_id>.json`, `None` when absent)
  and `job.failed` paths, and `assert_success()` explains a failure with the
  catalog codes, messages and artifact locations. Importing
  `rdetoolkit.testing` still does not import pytest; `run_flow` is unchanged.
  See `docs/usage/testing`.
- Opt-in `rdetoolkit.testing.rde_case(...)` marker for declarative RDE
  integration tests, executed by the new `rde_run` fixture (#691, part of
  #682). The marker declares the flow, the project, the expected status
  (`success` / `partial` / `failed`), expected artifacts relative to the
  isolated data root, and optionally the expected error code and diagnostic
  phase. Nothing runs at import or collection time (`pytest --collect-only` has
  no side effects); the case runs at fixture setup and a violated expectation
  fails the test with an explanation. Misconfigured markers (unknown or
  positional parameters, missing project, absolute or `..` expected paths) and
  a marked test that does not request `rde_run` are setup errors with a clear
  message. The `rde_case` marker is registered by the existing pytest plugin;
  it works with `pytest.mark.parametrize` and `pytest.param(..., marks=...)`.
  The `node` and `flow` decorators are unchanged.
  `expect_phase` is checked against the `diagnostics[*].phase` values of the
  run's `rdetoolkit.failure-diagnostics` sidecar (schema `"1"`) only; any other
  file, or a `phase` key elsewhere in it, does not satisfy the expectation.
- RDE artifact assertions and opt-in golden snapshots on `RdeTestResult`
  (#692, part of #682): `assert_status`, `assert_error_code`,
  `assert_artifact(exists=...)`, `assert_tree`, `assert_json_subset` /
  `assert_json_equal` (differences by JSON pointer, strict JSON types),
  `assert_csv_columns` / `assert_csv_rows`, `assert_metadata_valid`,
  `assert_invoice_valid`, and bounded readers `read_bytes` / `read_text` /
  `read_json` / `read_csv` / `iter_csv` (also as functions in
  `rdetoolkit.testing.assertions`). Every failure names the artifact, the
  difference and the retained data root and run report.
  `assert_snapshot(artifact, golden, ...)` compares a file or directory with
  approved golden files (JSON by pointer, CSV by cell, text by line diff,
  binary by sha256), normalizing only explicitly listed `ignore_fields` /
  `ignore_columns` / `ignore_files`. Golden files change only with the new
  pytest option `--rde-update-snapshots`, which is refused
  when `CI` is set; updated files are listed in the terminal summary. Raw
  input directories, symlinks and files above `max_bytes` are refused.
  See `docs/usage/testing`.
  Approval is flag-only: `assert_snapshot` takes no argument that approves a
  change, and golden files, golden directories or any directory inside them
  that are symlinks are refused for both comparison and update, so nothing is
  ever written through a link.
- Reusable, opt-in output checks for RDE pytest cases (#693, part of #682):
  `rdetoolkit.testing.rde_check(id=...)` attaches a rule ID to a check function
  and returns the same function; `rde_case(..., checks=(...))` and
  `RdeTestResult.assert_checks(...)` run decorated or plain checks on the
  finished run. Checks are never registered or run by production code, do not
  change `RunReport.status` or `job.failed`, and every failing check is
  reported as `output contract failed` with its rule ID, the dataset, the
  artifacts it read (with tile and datatile) and the assertion. When the
  processing outcome is not the expected one, the case says the checks were
  not run. A check that returns a value instead of raising fails.
  See `docs/usage/testing`.
- `rdetoolkit test [PATH] [PYTEST_ARGS]...` (#694, part of #682): a thin
  wrapper that runs `python -m pytest` with every argument forwarded unchanged
  and exits with pytest's exit code; plain `pytest` stays fully equivalent and
  recommended for CI. pytest is now available as the optional extra
  `rdetoolkit[testing]` and is still not a runtime dependency; without it the
  command prints an installation hint and exits 2. The rdetoolkit pytest plugin
  adds an `rdetoolkit: retained runs` section (data root, run report, diagnostics
  sidecar, `job.failed`) to the report of a failing test that used
  `rde_runner` or `rde_run`.
- `rdetoolkit validate all --require-files` fails (exit 1) when no standard RDE
  file was found to validate, so a CI job cannot pass after validating nothing
  because of a wrong path or an incomplete checkout. The failure has the error
  type `no_target_files` in both text and JSON output (one more entry in the
  usual JSON array) and lists the searched directories with a remediation. A
  deprecation notice for the v1 `templates/` layout does not count as a
  validated file. Without the flag, finding nothing still exits 0, and
  `--strict` alone still only makes warnings fail. The documented CI form is
  `rdetoolkit validate all --strict --require-files` (#696).
- `rdetoolkit doctor` gains `--strict` (warnings fail with exit 1) and a
  repeatable `--module NAME`, which imports a project module and reports the
  `rdetoolkit nodes lint` findings under the check `nodes.lint` (for example
  E2001 for a duplicate node id, or `ModuleImportFailed`). An `inputdata/`
  without any file is now the warning `NoInputFiles` (check `inputs.files`),
  consistent with `validate all --require-files`; missing required inputs still
  fail. Doctor states that it ran static checks only: the text output says the
  flow was not executed, and the JSON adds `"flow_executed": false` and
  `"strict"`. Modules are imported only when `--ref` or `--module` names them;
  `nodes lint`, `validate all` and `run --validate-only` are unchanged (#697).
- A GA release gate for cross-mode diagnostics: `tests/v2/ga/` runs both
  entries (v2 flow and v1 dataset callback) on all five modes for success,
  pre-/post-validation failure, `StructuredError`, plain exceptions, strict
  argument rejection, publication failure, error policy, in-flight events,
  the pytest helpers and state isolation across runs, against the frozen v1
  observations. `tests/v2/ga/matrix.yaml` lists every entry x mode x outcome
  cell as covered by named tests or excluded with a rationale, and a test
  fails on any gap; `docs/ga_debuggability_contract.md` documents the
  contract, the intentional v1 differences and the executed mutation probes
  (#698).
- `repro export` archives now carry provenance and per-file checksums, and the new `repro inspect ARCHIVE [--format text|json]` reports what an archive records for reproduction without extracting it (#699).

  - `repro_manifest.json` moves to `schema_version: "3"` for both archive kinds. A full archive lists every member's `path`, `byte_count` and `sha256`, taken from the bytes written into the zip.
  - Both kinds record export-time `provenance`, each attribute with `status` `known`, `unavailable` (with a `reason`) or `not_included`: rdetoolkit, Python and platform versions, the git commit and tracked-file `dirty` state when the project is a git checkout (queried locally; a missing or failing git never fails the export), and the digest of a supported lockfile (`uv.lock`, `poetry.lock`, `pdm.lock`, `Pipfile.lock`, `pylock.toml`). Source code is never archived. No host name, user name, path, remote or branch is recorded.
  - `repro import` refuses a member that is missing, unlisted, resized or changed relative to a `"3"` manifest, naming it, before the target appears. `"1"` archives are still imported, with a "provenance unavailable" notice on stderr. The manifest size limit rises from 1 MiB to 64 MiB so that a listing of the maximum member count fits.
  - `repro inspect` separates verified inputs, known provenance and unknown or unavailable attributes. `--format json` uses the diagnostics envelope with symbolic findings (`ReproChecksumMismatch`, `ReproProvenanceUnavailable`, `ReproInputsUnverifiable`, `ReproInputsNotIncluded`, `ReproSourceNotIncluded`; `code: null`). It exits 3 on a checksum mismatch and 0 when provenance is only unavailable.
  - Matching digests do not make a rerun deterministic: interpreter, dependencies, platform and flow source can still differ.
- New `rdetoolkit repro to-pytest ARCHIVE --ref pkg.mod:callable -o FILE (--project DIR | --stage-inputs DIR) [--expect-status STATUS] [--force]` writes an editable pytest regression test for the run in a full `repro export` archive, as an `rde_case` run by the `rde_run` fixture (#700).

  - The flow is never inferred from the archived `flow_id`: `--ref` is required, must consist of Python identifiers, and is imported (not called, no bytecode written) to validate it.
  - The archive is checked like `repro inspect`; unsafe member names, a member that differs from `repro_manifest.json`, a `--manifest-only` archive, or a missing run report stop the command with exit 3 and nothing written.
  - `--project DIR` references an existing project (for example from `repro import`) whose inputs and effective config must match the archive's SHA-256 digests and `config_digest`. Raw inputs are copied only with the explicit `--stage-inputs DIR`, which extracts the archive with the `repro import` checks.
  - The generated test expects `"success"`, the behaviour after the fix; the archived failure becomes the expectation only with an explicit `--expect-status`. The project path is written relative to the test file; only the run id, status, error code and provenance (as comments) are taken from the archive, and environment differences are warned on stderr.
  - An existing output is replaced only with `--force`. The source compiles, is `ruff format`-clean and collects under `pytest --collect-only` without running the flow.
- A Graph Engine guide (Japanese and English) describes `render_graph`, `GraphSpec`, `OutputSpec`, table readers and format detection, renderers, unit policies, file naming and the artifact manifest, and two executed example scripts show a custom `TableReader` and a custom `GraphRenderer` plugged in through `ReaderRegistry` and `RendererRegistry` without changing rdetoolkit. The csv2graph user guide, API reference and CLI reference document `--csv-format auto`, `--detect`, `--xmin`/`--xmax`/`--ymin`/`--ymax` and one-sided `xlim`/`ylim` (#703).
- V2 flows validate registration mode names and preserve explicit mode intent through normalization and reproduction. Conflicting or ambiguous special inputs fail before registration; callback runs retain historical mode precedence and W1001. Add read-only mode, tile, and artifact-stage explanation with structured SmartTable diagnostics. (#705)
- New spec-first graph API in `rdetoolkit.graph`: `render_graph(frames, GraphSpec(...), output=OutputSpec(DirectorySink(...)))`.
  A versioned, backend-neutral `GraphSpec` (with `SeriesSpec`, `AxisSpec`, `LegendSpec` and
  `StyleSpec`) replaces competing keyword switches (for example `layout` instead of `mode`
  plus `no_individual`); `build_plot_plan` resolves it into an immutable `PlotPlan` that
  records columns, labels, units, figures, reserved file names and where each decision came
  from, and snapshots deterministically with `to_dict()`. `render_graph` returns a
  `GraphResult` whose every `Artifact` carries a file path or an in-memory figure, its
  format, series ids, labels and diagnostics, plus a machine-independent manifest.
  `csv2graph` and `plot_from_dataframe` keep their signatures and return values (#709).
- Table readers for the graph engine in `rdetoolkit.graph`: a small `TableReader` protocol
  (`reader_id`, `extensions`, `read(path) -> TableData`) lets an instrument format be plotted
  without editing `ParserFactory`. Readers come from a caller-owned `ReaderRegistry`, the
  builtin readers (`standard`, `transpose`, `noheader`, `meta_block`) or the new
  `rdetoolkit.graph.readers` entry-point group, in that fixed order; `render_graph` and
  `read_table` accept a path with `reader=` (an id, `"auto"` for the reader claiming the file
  suffix, or an instance) and `readers=`, and `GraphResult.detection` records which reader was
  selected and why. Duplicate ids fail with `DuplicateReaderError` naming both targets, an
  unknown id with `UnknownReaderError` listing the available ids, and a plugin that cannot be
  loaded with `ReaderPluginError` only when it is requested. Nothing is registered at import
  time. `csv2graph(csv_format=...)` and `rdetoolkit plot --csv-format` also accept `auto` and
  any registered reader id; their default stays `standard` (#710).
- Explainable table-format detection in `rdetoolkit.graph`: `detect_table_format(path)` reads
  a bounded, read-only sample (at most 64 KiB and 50 rows; files over 1 GiB are rejected
  before reading) and returns a `DetectionDecision` with the detected encoding (UTF-8 BOM,
  UTF-8, Shift-JIS/cp932), delimiter (comma, tab, semicolon; quotes honoured), every
  candidate reader with its confidence and evidence, and the column names and row count
  the selected reader produces. `reader="auto"` / `csv_format="auto"` use it when no reader
  claims the file suffix and read with the detected encoding and delimiter; an unclear file
  (numeric first row, mixed first row, label column under a numeric header, two possible
  delimiters) raises `AmbiguousFormatError` naming the candidates and the remedy
  (`--csv-format <id>`, `csv_format=<id>`, `reader=<id>`) instead of being guessed.
  `rdetoolkit plot --detect` prints the decision and exits without plotting. The legacy
  parsers accept keyword-only `encoding` and `delimiter` options (#711).
- Graph renderers are injectable: `render_graph(..., renderers=RendererRegistry([...]))`
  selects, for every artifact, the first registered renderer whose declared
  `RendererCapabilities` (formats, figure kinds, optional modules, install hint) cover
  its format and figure kind. A renderer is any object implementing the
  `GraphRenderer` protocol (`capabilities`, `render`, `export`, `close`), so a custom
  engine can be supplied without patching rdetoolkit; `MatplotlibRenderer` (PNG, SVG,
  PDF) and `PlotlyRenderer` (overlay HTML) implement it. `builtin_renderers()` returns a
  new registry with new renderer instances on every call and nothing is registered at
  import time. `render_graph` now writes overlay HTML through Plotly. An unsupported
  format, HTML for individual figures, or a missing Plotly raises
  `UnsupportedFormatError` or `RendererUnavailableError` (an `ImportError` naming
  `pip install "rdetoolkit[plotly]"`) before any file or directory is created; with
  `html=True`, `csv2graph` and `plot_from_dataframe` check Plotly before drawing
  anything. Explicit `StyleSpec.rc_params` that the HTML renderer cannot apply are
  reported as a `style_ignored` diagnostic on the HTML artifact (#713).
- `render_graph` writes into an RDE `OutputContext` through the new
  `OutputContextSink` (overlay images to `main_image`, individual images to
  `other_image`, HTML to `struct`; configurable per role), next to `DirectorySink`.
  Both are exported from `rdetoolkit.graph` with `ArtifactSink`, `OutputPathError`
  and `ArtifactCollisionError`. Images (PNG, SVG, PDF) are produced for overlay and
  individual figures and HTML for overlay figures; every other combination, and HTML
  without Plotly, is rejected before any file is written. `GraphResult.manifest()`
  lists every artifact in plan order by file name and records the table-format
  detection as a structured object; the manifest and the HTML bytes are identical for
  the same request in different directories (the Plotly div id is derived from the
  figure content). HTML now applies the axis limits of the plan, including one-sided
  limits and log axes. `IndividualStrategy` writes every non-HTML format of
  `OutputConfig.formats` instead of PNG only; the default stays PNG (#720).
- **`rdetoolkit run --explain` previews magic variable resolution (#727).** The
  `magic_preview` section now reports, per planned tile, the syntax, source
  resolution, normalization and output-limit diagnostics of `${...}` templates
  against the pre-flow invoice snapshot. Metadata expressions are `deferred`
  because the flow produces `metadata.json`, and tiles whose invoice is built from
  a table row (SmartTable, ExcelInvoice) are `deferred`, as is the summary for
  those modes. The default text output shows each diagnostic's field, code and
  remedy. Source values are never
  emitted. The preview does not check the invoice schema, `InvoiceValidator`
  checks, or anything the flow changes, so a resolved preview does not guarantee
  successful registration. `preview_invoice` gains `deferred_scopes` for callers
  whose sources are not yet available.
- **`rdetoolkit run --explain` previews graph inputs (#735).** The
  `graph_preview` section, a placeholder until now, reports for every `.csv` and
  `.tsv` input of every planned tile how the Graph Engine's builtin table
  detection would read it: the selected reader, or `ambiguous` with every
  candidate, its confidence and its evidence (reason `sample_not_parseable`
  when the bounded sample does not parse, so one such file never aborts the
  explanation), or `unreadable`; plus the encoding,
  delimiter, column count and data-row count. Detection reads a bounded sample
  through a read-only handle. Column names and cell values are never emitted.
  Archive members that are extracted only at run time are `skipped`, and the
  section is `deferred` when nothing else is tabular. Reader plugins are not
  loaded, and the flow's plot settings and rendering are not checked. The
  explain schema (`schema_version` `"1"`) gains the optional `checks`,
  `not_checked` and `tiles` fields under `graph_preview`; earlier payloads still
  validate. The default text output adds a graph section with the remedy for an
  ambiguous file, and the CLI reference now documents `--explain` and
  `--format`.
- A release gate for rendering resources and multi-tile throughput. `scripts/bench_ga.py`
  benchmarks 1, 10, 100 and 1000 Y-series renders, repeated renders, CSV detection and
  parsing, and tile planning and runs over large SmartTable, ExcelInvoice and
  MultiDataTile batches. It runs each case in its own process and records the hardware,
  Python and dependency versions, data sizes, commands and results (time, peak RSS,
  figures left alive, image and tile counts, artifact manifest digest). The new
  `v2 GA benchmark` workflow runs it against a clean wheel installation and fails when a
  metric exceeds its threshold against `scripts/bench_ga_baseline.json`, or when a render
  leaves a figure alive. Fast smoke tests in `tests/v2/perf/` check that repeated renders
  release every figure, that the artifact manifest is deterministic, and that a 100-row
  SmartTable run keeps the continue and fail_fast contracts and cleans up after an
  interruption. All inputs are synthetic (#739).

- `save_csv` accepts `preamble=` and `blank_line_after_preamble=` to write a
  block of lines before the table, such as the `#title` / `#legend` metadata
  header that `rdetoolkit.graph` parses. Rows may have different numbers of
  fields and use the table's CSV dialect and line ending; a str is written
  verbatim. The default `preamble=None` keeps the current bytes (#628).
- The builtin `read_key_values(path, *, key="key", value="value",
  encoding=None, missing_ok=False)` node reads a two-column CSV such as
  `tasksupport/default_value.csv` into a `dict[str, str]`. With the default
  options the result equals v1 `rde2util.get_default_values`, and it appears
  in the call log and `rdetoolkit nodes list`. A missing column or a row
  without its cell raises `ValueError` (#629).
- Builtin node `save_html_figure(fig, out, filename, *, kind="struct",
  include_plotlyjs="cdn", full_html=True, div_id=None)` writes a plotly figure
  (or its dict form) as interactive HTML with `plotly.io.to_html`. Without
  `div_id` the chart `<div>` id is derived from the filename
  (`plotly-<stem>-<8 hex digits of its SHA-256>`) instead of plotly's random
  one, so the artifact is identical on every run and fragments of different
  files keep distinct ids on one page.
  plotly is imported only when the node runs and a missing `rdetoolkit[plotly]`
  extra raises an `ImportError` naming it (#625).
- `rdetoolkit.nodes.artifact_logger(out, filename, *, name=None, kind="struct",
  fmt=..., level=logging.DEBUG, mode="a", encoding="utf-8")` declares a log
  file that a logger streams into during a tile, the v2 counterpart of v1
  `rdelogger.get_logger(name, file_path=...)`. Use the returned
  `ArtifactLogger` as a context manager: it attaches a `logging.FileHandler`
  for `out.<kind>/<filename>` to the logger for the block and removes it when
  the block ends, also on error, so a logger shared by every tile writes each
  tile's records into that tile's file only. Records logged in the block's
  context go to that block's file only, so concurrent in-process runs on one
  logger do not mix their lines; records from other processes, including
  workers forked inside the block, are never written. Lines use the v1 format
  by default, an existing file is appended to, and no file is created when
  nothing is logged. The call is a builtin node call, so it appears in the
  call log and in the RunReport `node_calls` (#631).
- `multidata_tile.order` (`name` | `filesystem`, default `name`) selects how
  MultiDataTile numbers its tiles, in both the v1 `rdeconfig.yaml` and the v2
  configuration. `filesystem` keeps the order `Path.glob("*")` lists
  `inputdata/` in, so a rewrite of a v1 program that listed its inputs itself
  can reproduce that program's `data/` / `divided/NNNN` layout. The default
  keeps the name order and the v1 configuration dump unchanged. Adding the
  section to `RdeConfig` changes `RunReport.config_digest` for every
  configuration (#597).
- The builtin node `run_program` runs an external converter from a flow and
  returns a `CompletedProgram` (command line, exit code, output streams, run
  time). A non-zero exit, a program that cannot start, or a timeout raises
  `StructuredError` with the caller's `error_code` (default 1) instead of
  surfacing as ErrorCode 3001; the default message names the command line, the
  exit code and the end of stderr. `wine="auto"` runs a Windows program with
  `wine` outside Windows and converts `Path` arguments, and `to_wine_path`
  converts paths embedded in option strings (#630).
- Builtin node `render_png(source_path, out, filename, *, kind="main_image",
  page=1, dpi=350)` renders an image, a PDF page or an SVG drawing to PNG under
  `main_image` (or `other_image` / `thumbnail`). PDF pages are rendered with
  pypdfium2 and SVG drawings with cairosvg, both from the new optional extra
  `rdetoolkit[render]`; SVG also needs the Cairo system library. A missing
  backend raises an `ImportError` that names the extra and the library. Other
  files are converted with Pillow like `to_png` (#627).
- `plot_lines` accepts `xlim` / `ylim` (`(lower, upper)`, a `None` bound keeps
  matplotlib's automatic limit, so `ylim=(0, None)` starts the axis at 0) and
  `xscale`, so a fixed axis range no longer needs an own figure and
  `save_figure`. It also takes a sequence of data frames: the `x` / `y` or
  `pairs` selection applies to each frame, each frame keeps its own x values and
  length, and `labels` name the series in frame order. With several frames the
  default y axis label names a repeated y column once. Defaults keep the
  current output (#626).
- `@flow(prepare=fn)` declares run-level input preparation,
  `fn(inputdata: Path, config: RdeConfig) -> None`, that the Runner calls after
  config load and before mode resolution, so `workflows.run(flow=...)` and
  `rdetoolkit run <pkg.mod:flow>` (including `--validate-only`) resolve the mode and
  tiles from the prepared inputs. It is recorded as `prepare.started` /
  `prepare.completed` / `prepare.failed` events. `--validate-only` runs it
  too, so the pre-flight checks the same mode as the real run and may modify
  `inputdata/`; the preparation must be idempotent. A failure is published
  like a body failure: the flow's `error_code` / `error_message` declaration
  maps it, a `StructuredError` keeps its own code, and otherwise an ordinary
  exception fails the run with 3001 (naming the preparation) before any tile.
  Only the flow the Runner executes is prepared, and direct calls of the flow
  do not run it (#573).
- `rdetoolkit.exceptions.ProcessingError(message, *, remediation=None)`
  reports a processing failure without an error code. It is an
  `RdeExecutionError` with the new catalog entry 3007 `ProcessingFailed`. Every
  entry point (`@flow` body or `prepare`, and the v1 callback) publishes it as
  3007 in `RunReport.error`, the iteration log and `job.failed`. The message is
  followed by `Remediation: <remediation>`, and `remediation` defaults to the
  catalog guidance. `@flow(error_code=..., error_message=...)` does not remap
  it. A non-str or blank `message` / `remediation` raises `TypeError` /
  `ValueError`. Ordinary exceptions stay 3001 and `StructuredError` keeps its
  `ecode`/`emsg` (#634).


### Changed

- The `system.extended_mode` contract is documented and tested: the validated
  value is always a `str`; `None` / YAML `null` in mapping input means "not set",
  while typed Python code omits the argument (`V2SystemSettings(extended_mode=None)`
  stays a type error, and the stub keeps `str`). An unset mode and an explicit
  `"invoice"` stay distinct through normalization, `config_digest`, and `repro`
  export → import → run (#609).
- `set_custom_fields` no longer applies an empty or whitespace-only string: the
  key keeps its current value in `invoice.custom` (or stays absent), as
  `build_meta` omits empty strings. A blank cell read as `""` therefore no longer
  fails an `integer` / `number` / `boolean` or date field. The new
  `keep_empty_strings=True` restores the previous cast: `""` is stored for a
  `string` field without a date format and is a type mismatch otherwise. The
  docstring and the migration guides also state that a `string` field without
  format keeps non-string values unconverted (#619).
- The Runner now loads `tasksupport/invoice.schema.json` into the injected
  `InvoiceData` in every mode. Before, only ExcelInvoice and SmartTable row tiles
  carried it, so `set_custom_fields(invoice, updates)` raised
  `ValueError: No invoice schema` in invoice, MultiDataTile and RDEformat mode
  unless the flow passed `schema=`. The default now works in all modes; pass
  `schema=` only to cast with a different schema (#620).
- `set_custom_fields` and `resolve_custom_key` report schema mismatches with their
  own error-catalog codes instead of code 1: 4011 `InvoiceCustomKeyUndefined` (key
  not under `properties.custom.properties`), 4012 `InvoiceCustomLabelUnknown` (no
  field has the label) and 4013 `InvoiceCustomLabelAmbiguous` (more than one field
  has it). They are still raised as `StructuredError`, so code that catches it keeps
  working, `@flow(error_code=...)` does not remap them, and `job.failed` shows the
  code with the catalog remediation. An uncastable value stays code 1 with v1's
  message (#621).
- A top-level mapping section of a v1 `tasksupport/rdeconfig.yaml` that is not
  a v1 section, such as a template's own `sem:` or `xps:` settings, is read as
  `config.custom["<section>"]` without a `UserWarning` (#624). Before, every run
  of an unchanged template warned `Legacy configuration key '<section>' is
  preserved under custom.` An unknown top-level value that is not a mapping
  still warns, and the message now says to move it under `custom:`. A section
  named like a v1 section, such as `sytem:`, keeps warning and names the section
  it resembles, because its settings are not applied. A v2-form
  `rdeconfig.yaml` or `[tool.rdetoolkit]` still rejects unknown sections
  (E1002); write template settings there as `custom: {<section>: {...}}`.
- `rdetoolkit.graph` has one documented export inventory (CSV to Graph API →
  Package Export Inventory). `__all__`, `dir()` and the package stub list only
  the supported and compatibility exports. Twelve internal helpers
  (`RenderResult`, `MatplotlibArtifact`, `NormalizedColumns`,
  `RenderCollections`, `normalize_direction_filter`, `build_direction_config`,
  `resolve_column_index`, `determine_titles`, `determine_formats`,
  `normalize_axis_limits`, `collect_render_results`,
  `build_matplotlib_artifacts`) are no longer exported from the package root;
  they still resolve at runtime but are private, so import them from their
  defining submodules if needed (#639).
- Registering a flow under an id that another flow already owns raises
  `RdeRegistryError` code 2007 (`DuplicateFlowId`) at decoration time, naming
  the id and both source locations, instead of silently keeping the first
  registration. Re-registering the same callable object is a no-op. Reloading
  a module that defines a flow, or re-running a notebook cell that defines
  one, also raises 2007; restart the interpreter instead. Tests that define a
  flow inside a parametrized test function need a unique `id=` per case
  (#640).
- `AGENTS.md` and `CLAUDE.md` now point contributors to the checked-in
  `docs/v2_architecture.md` summary instead of untracked local design notes,
  and the Agent Skills guide (`docs/usage/agent_skills.*.md`) documents the
  separately distributed Skills pack (#663, #665).
- `repro export` warns that a full archive may contain confidential data
  and prints the files and bytes per directory to stderr before writing it.
  It no longer replaces an existing `-o` file, and refuses inputs that are
  symbolic links or special files, and unreadable directories, instead of
  following or skipping them (#671). The full manifest stays
  `schema_version: "1"`.
- The legacy traceback page is now a compatibility matrix (#673):
  `handle_exception`, `CompactTraceFormatter`, `SecretsSanitizer`,
  `TracebackSettings` and `TRACE_*` are kept unchanged without new warnings,
  and `report diagnose --json` replaces `<STACKTRACE>` as the recommended
  format for coding agents. The debugging Skill says which output can be
  shared after review and never to share a full `repro export` zip without it.
- V2 flows interpolate eligible invoice fields automatically unless explicitly disabled. The versioned strict contract adds independent filename/invoice/metadata sources, immutable original/current scopes, explicit missing-value behavior, transactional schema validation, and redacted pure previews. Legacy callbacks retain their existing interpolation behavior. Complete SmartTable preview integration remains dependent on #734 and does not close #727 or #704. (#721, #722, #724, #725, #726)
- `ParserFactory.auto_detect` no longer guesses: it uses the new detector, so a headered
  file whose first data row is numeric is read with its header (it was read as headerless),
  transposed, tab-separated, Shift-JIS and metadata-block files get a matching parser, and
  an ambiguous, empty or undecodable file raises `AmbiguousFormatError` or
  `InvalidCSVFormatError` instead of returning `NoHeaderParser`. The default of
  `csv2graph(csv_format=...)` and `rdetoolkit plot --csv-format` stays `standard` (#711).
- Matplotlib and Plotly graphs are now drawn from one resolved series plan: column
  positions, x/y pairing, direction splits and filters, legend entries and series
  colours are decided once by the planner, and both renderers only draw that plan
  (`MatplotlibRenderer.render` / `PlotlyRenderer.render`). An invalid column selection
  fails before any figure exists. Duplicate column headers plot when addressed by
  position or by the default selection, a direct `PlotlyRenderer.render_html` call pads
  a short `direction_cols` list instead of raising, and series with equal legend labels
  are listed once with position-based colours in images and HTML alike. Legend labels
  keep their v1 form per backend (#712).
- The `plot_lines` and `plot_scatter` nodes now share the Graph Engine: the planner
  resolves their columns, pairs, frames and series labels, the shared limit validator
  checks `xlim`/`ylim`, and the same Matplotlib series primitive as `render_graph`
  draws them. Equivalent requests therefore select the same series with the same
  labels and data through both APIs. Node ids, signatures, call-log records, output
  kinds and images are unchanged, and the nodes still use plain Matplotlib defaults
  instead of the csv2graph style. An unknown column now raises `PlotRequestError`
  (`reason="unknown_column"`, a `ValueError`) instead of `KeyError`, a column name
  carried by several columns raises `reason="ambiguous_column"`, and invalid limits,
  including a bound `<= 0` on a `"log"` axis, raise `reason="invalid_axis_limits"`
  before any figure exists. `save_figure` keeps saving caller-owned figures without
  closing or restyling them. `new_figure(tight_layout=False)` in the Matplotlib
  runtime no longer selects the tight layout (#714).
- Graph overlays are unit aware. Units from column headers (`voltage (V)`) or
  `SeriesSpec.unit` are compared as normalized text and never converted (`mV` and
  `V` differ; spellings of arbitrary units such as `arb. units` count as `a.u.`); a
  column without a unit is assumed compatible and reported with a `unit_unknown`
  diagnostic. `GraphSpec.unit_policy` decides what an overlay with several known
  units does: `error` (default) raises `PlotRequestError(reason="unit_mismatch")`
  listing the unit groups, `split` plans one overlay per unit (`overlay_g0`,
  `overlay_g1`, stems `{base}_{unit}`), `warn` and `allow` keep one overlay labelled
  with every unit. `PlotPlan.unit_groups` and `SeriesPlan.unit_group` record the
  grouping. `csv2graph`, `plot_from_dataframe` and `rdetoolkit plot` keep their
  artifacts but warn with `GraphUserWarning` about a mixed-unit overlay, label its y
  axis with every unit (`Voltage (V) / Current (A)`) and label each individual figure
  after its own column; an explicit `y_label` is still used everywhere (#717).
- Consolidate develop/v2 pull-request CI into one complete Python 3.12 suite with overall and Phase H coverage gates, Rust checks and clean-wheel validation; reduce ordinary v2 push builds while retaining the full main-bound matrix and existing required check names. (#748)
- Split the develop/v2 pull-request test suite into four isolated path shards on separate runners, with a final shard that runs every directory the others do not name, so a new test directory is always selected. The `Code Coverage with pytest` check now proves that the shards together selected exactly the complete collection, combines their coverage, and applies the unchanged overall 80% and six Phase H 95% gates to the combined data; a failed, missing or empty shard fails it. (#748)
- Make `uv.lock` the single source of development tool versions: tox installs from the lock (tox-uv `uv-venv-lock-runner`), develop/v2 CI runs `uv sync --locked` without a hand-pinned mypy, pre-commit runs the locked ruff, and CI fails when `requirements.lock` / `requirements-dev.lock` drift from `uv.lock` (regenerate them with `scripts/export_requirements_locks.sh`). ruff is now 0.17.1 and mypy 2.4.0 everywhere. (#752)
- Document how ExcelInvoice assigns archive folders to workbook rows when identifiers are unique, unmatched, duplicated, or name an ancestor folder. The positional fallback shared with v1 is kept, and v2 matches archive-relative paths only, not the extraction directory. Tests compare the legacy checker, the `--explain` preview, and execution for each case. (#760)
- On the v1 callback entry, a plain exception raised by the dataset callback
  outside any node call still writes `ErrorCode=3001`, but the message now
  names the callback instead of a node call:
  `Dataset callback <module>.<qualname> failed (<ExceptionType>): <message> Remediation: ...`.
  Before, it read `Node execution failed for call unknown: ...` and pointed at a
  call-log entry the callback does not have. A `StructuredError` keeps its own
  code and message, and a failure inside a node the callback calls still names
  that call's id (#783).
- The coding-agent readiness gate also runs on Windows for develop/v2 pull
  requests, and the development wheel build uploads the gate's evidence when it
  fails.

- **The CLI uses `rdetoolkit <noun> <verb>` commands (#616).** Every command's
  `--help` now lists its inputs, outputs and side effects, at least two
  examples, its exit codes, and related commands, and the root `--help`
  groups commands by workflow phase (Scaffold / Generate / Validate / Run /
  Inspect / Package / Migrate / Info). Renamed commands:

  | Before | Now | Old name in v2.0.x |
  |---|---|---|
  | `gen-config [DIR] [--template X] [--overwrite]` | `new config [-o DIR] [--preset X] [--force]` | deprecated alias, removed in v2.1 |
  | `gen-invoice` | `new invoice` | deprecated alias, removed in v2.1 |
  | `make-excelinvoice` | `new excelinvoice` | deprecated alias, removed in v2.1 |
  | `csv2graph` | `plot` | deprecated alias, removed in v2.1 |
  | `artifact --output-archive` | `package -o/--output` | deprecated alias, removed in v2.1 |
  | `run module::attr` | `run --legacy module::attr` | still accepted; `--legacy` becomes required in v2.1 |
  | `init --processing-template X` | `new processing X` | removed (v2 release candidates only) |
  | `run --flow X` | `run X` | removed (v2 release candidates only) |
  | `graph REPORT` | `report trace REPORT` | removed (v2 release candidates only) |
  | `templates list` / `templates describe` | `skeletons list` / `skeletons show` | removed (v2 release candidates only) |
  | `nodes describe` / `flows describe` | `nodes show` / `flows show` | removed (v2 release candidates only) |
  | `migrate apply --out DIR` | `migrate apply -o/--output DIR` | removed (v2 release candidates only) |

  A deprecated alias runs the same code as its replacement after printing a
  warning with a `Remediation:` line on stderr; its options and exit codes are
  unchanged. The v1.7 Python names in `rdetoolkit.cli.app` (`gen_invoice`,
  `make_excelinvoice`, `csv2graph`, `gen_config`, `artifact`) stay importable
  with their v1 keyword arguments and emit a `DeprecationWarning` naming the
  replacement (removed in v2.1); `run(target=...)` keeps its v1 keyword.
  `rdetoolkit migrate check` reports the old
  names in Python string literals and argv lists (also when other arguments
  are variables) and in shell, CI and container files (`*.sh`, `*.yml`,
  `*.yaml`, `*.toml`, `*.cfg`, `Makefile`, `Dockerfile`; a command continued
  with a trailing `\` is read as one line). Usage errors of the
  v2 commands now end with a `Remediation:` line, and the remediation of
  error 2102 (`TemplateSlotSignatureMismatch`) names
  `rdetoolkit skeletons show <name>`.
- `rdetoolkit run --legacy module_or_file::attr` reports a target that
  cannot be loaded (missing file, attribute, or a non-function) with exit
  code 3, like every other `run` usage error, instead of Click's exit code 2,
  which `run` uses for a partial run.

- `rdetoolkit init` generates `template/tasksupport/` instead of
  `templates/tasksupport/`, matching the singular `container/` and `input/`
  directories. In a directory that already has `templates/tasksupport/`, init
  creates no `template/`, prints a warning, and points to
  `rdetoolkit migrate apply`. `validate all` reads `templates/tasksupport/`
  when `template/tasksupport/` does not exist and reports a
  `deprecated_layout` warning, which fails only under `--strict`.
  `migrate check` reports the old directory, and `migrate apply` previews the
  rename and writes `template/` into its output directory; it exits 3 when
  both directories exist (#615).


### Deprecated

- `rdetoolkit.errors.catch_exception_with_message` emits a
  `DeprecationWarning` when it is applied; raise `ProcessingError` instead. It
  keeps its v1 behavior and is not removed in v2, except that a
  `ProcessingError` now propagates unchanged instead of being converted to a
  `StructuredError`. rdetoolkit's own use of the decorator in `img2thumb` does
  not warn (#634).


### Removed

- The package-embedded AI-agent guide is retired before GA: the
  `rdetoolkit.get_agent_guide()` function, the `rdetoolkit agent-guide`
  command, the private `rdetoolkit._agent` module with its bundled Markdown
  guides, and the package-local `src/rdetoolkit/.agents/` guidance (whose
  `preferred-apis.md` recommended `rdetoolkit.fileops` imports that do not
  exist). The wheel and sdist no longer carry agent Markdown; `py.typed` and
  the `.pyi` stubs still ship. This is an intentional pre-GA API removal with
  no replacement in the package (#644).
- The pre-GA draft error taxonomy of the retired Trace/Compile design is
  removed from `rdetoolkit.errors` (and its stub): the string `ErrorCode` enum
  (`E001`-`E025`), `RdeGraphError`, `RdeCompileError`, `RdeIOError`,
  `UnconnectedInputError`, and the `E_CYCLE` / `E_UNCONNECTED_INPUT` /
  `E_DUPLICATE_ID` / `E_AMBIGUOUS_DEPENDENCY` constants. None of them was in a
  v1 release or raised by any v2 code path. Raise the canonical `RdeError`
  subclasses with an int code from `ERROR_CATALOG` instead. The removed
  identifiers are never reused for a new meaning. `RdeError.__init__` /
  `to_dict` and `RdeExecutionError.__init__` are now defined in their classes
  with unchanged behaviour, and the stub types `code` / `name` / `message` /
  `detail` precisely (#646).
- The Qodo PR-Agent integration is removed (#674): #654 deleted its workflow
  and this change deletes the remaining `.pr_agent.toml`. The job used the moving
  `qodo-ai/pr-agent@main` ref, ran on PR and unfiltered issue-comment events
  with `OPENAI_KEY` and issue/PR write permissions, and had no recorded
  provider authorization. `docs/development/tooling-policy.md` records the
  audit and the conditions for any future opt-in integration; no CI job needs
  external AI credentials. Revoking the old key and reviewing historical logs
  are administrator actions outside this change.
- The generated code index `docs/search/rdetoolkit_code_index.jsonl`, its
  generator `tools/build_index.py` and the `build-index.yml` workflow that
  pushed it back to the branch are removed (#675). No documentation, command,
  test, agent instruction or release job read the index; MkDocs' native search
  is unchanged. Tests keep the retired files and references from returning.
- Dual-axis plotting is no longer advertised as a graph mode: it was never usable, and rendering a legacy `PlotConfig` with `PlotMode.DUAL_AXIS` or a `y2_axis` now raises `PlotRequestError` (`reason="dual_axis_unsupported"`) before any figure or file exists, instead of silently drawing individual figures or ignoring the secondary axis. The message names the alternatives (`GraphSpec(unit_policy="split")`, `mode="individual"`, or a Matplotlib `twinx` figure saved with the `save_figure` node). `PlotMode.DUAL_AXIS`, `PlotConfigBuilder.set_y2_axis`, `PlotConfig.y2_axis`, `DualAxisStrategy` and `DualAxisError` stay importable for compatibility; `DualAxisStrategy` leaves `rdetoolkit.graph.strategies.__all__`, and the `rdetoolkit plot --mode` help says dual-axis is not supported (#718).


### Fixed

- SmartTable runs back the original invoice up to `data/logs/invoice_org.json`
  and pass that file as `invoice_org` to flows (`paths.invoice_org`) and to v1
  callbacks (`resource_paths.invoice_org`). Before, `invoice_org` was
  `data/invoice/invoice.json`, which tile 0 overwrites with its row-merged
  invoice, so the original invoice could not be read from any tile processed
  after that, and `${invoice:...}` magic variables resolved against tile 0's row.
  The backup is kept out of `data/temp`, where SmartTable extracts the uploaded
  ZIP, so an archive member named `invoice_org.json` is never overwritten. This
  changes the v1 SmartTable contract on purpose: v1.7.1 passed
  `data/invoice/invoice.json` and created no backup (#525).
- `node` and `flow` are listed in `rdetoolkit.__all__`, and `__init__.pyi`
  types every lazy top-level export, including `Result`, `Success`,
  `Failure`, `try_result`, `DirectoryOps`, `ManagedDirectory`,
  `detect_encoding` and the `storage`, `traceback`, `invoice` and `models`
  modules. A test keeps the runtime exports, `__all__`, `dir()`, the stub and
  the docs in sync. No top-level export was removed (#637).
- The stubs declare `Success.is_failure()` and `Failure.is_failure()` and type
  both result classes as frozen dataclasses, matching the runtime. The
  `OutputContext` stub is factory-only: direct construction and
  `dataclasses.replace()` are type errors, and
  `OutputContext.from_resource_paths()` and its methods type-check. The stub no
  longer declares `OutputContext` as a dataclass, so `dataclasses.fields()` /
  `asdict()` on it are rejected by type checkers. Runtime behavior is unchanged
  (#638).
- The Runner summarizes tile outputs with the call log's implementation, so a
  value's recorded type name no longer depends on the recording path (a flow
  returning a `Path` is recorded as `pathlib.PosixPath`, not
  `pathlib._local.PosixPath`, on Python 3.13). JSON shapes and schema versions
  are unchanged (#641).
- Removed the module-level stubs `rdetoolkit/cli.pyi`, `graph.pyi` and
  `invoicefile.pyi`, which type checkers never selected over the packages and
  which held stale declarations. The new `rdetoolkit/cli/__init__.pyi` types
  the CLI command exports as `typer.core.TyperCommand` instead of `Any`. The
  `rdetoolkit.graph.api.csv2graph` stub declared `csv2graph` twice and mypy
  used the stale first declaration, which rejected `html_output_dir=`; it now
  has one declaration matching the runtime signature (#639, #642).
- A failed v2 run writes `<data_root>/job.failed` directly instead of going
  through v1 `write_job_errorlog_file`, so v2 finalization no longer calls the
  deprecated `StorageDir.get_datadir` or suppresses its `DeprecationWarning`.
  The file content (`ErrorCode=<int>` and `ErrorMessage=<text>` lines, UTF-8, text mode), error-code
  selection and `StructuredError` passthrough are unchanged, and
  `write_job_errorlog_file` keeps its signature, cwd-relative `data/` location
  and contents for v1 callers (#645).
- An uploaded `invoice.json` whose required fields are filled by the
  ExcelInvoice / SmartTable rows, or by a v1 callback, no longer fails with
  4001 before the rows are applied or the callback runs. `Runner.pre_validate`
  skips the source invoice's content in ExcelInvoice / SmartTable mode on both
  entries and in every mode on the v1 callback entry; the final invoices are
  still validated (4001). The file checks (4003) and the check of
  `invoice.schema.json` itself (4001) still run first, and a flow in invoice /
  MultiDataTile / RDEformat mode keeps the early source-invoice check. The
  `pre_validate(config)` signature is unchanged (#647).
- `repro import` checks every member before extracting anything (#671): it
  accepts only the export layout and refuses absolute, `..` and
  NUL-shortened names, backslashes and control characters, links and special
  entries, encrypted or non-stored/deflate entries, names that differ only in
  case or Unicode normalisation, more than 100,000 entries or 16 GiB, and
  archives that expand beyond what deflate can (zip bombs); on Windows also
  drive, stream and device names. It extracts into a staging directory next
  to the target and renames it into place only after the archived config
  reloads to the manifest's and the report's `config_digest`, so a failed
  import leaves the target as it was. A matching digest shows consistency,
  not authenticity.
- A run that fails in post-validation (an invalid tile `metadata.json` or
  invoice, 4001/4002/4003) no longer drops its executed tiles from the run
  report. The report is `failed` with the validation error, keeps every tile
  and node call summary with the status it ran with, and `report show` and
  `report trace` can still read them. `job.failed`, the run report schema and
  the shape of pre-validation, tile-failure, partial and successful runs are
  unchanged (#685).
- `execution.type_check` now accepts exactly `off`, `warn` or `strict`
  (default `off`). Before, the setting was a free string, so a typo such as
  `strcit` or a wrong-case `Strict` loaded silently and was treated like
  `strict` at runtime. Any other value — including `null`, a list, a number or
  a padded string — is now rejected when the configuration is loaded, through
  the existing `ConfigLoadFailed` (1002) error, whose message names
  `execution.type_check` and the valid options. This applies to an explicit
  `RdeConfig`, discovered `rdeconfig.yaml` / `[tool.rdetoolkit]`, mapping and
  `--config` overrides, and `rdetoolkit run REF --validate-only`, which now
  fails without calling the flow. Valid values and v1-origin defaults behave
  exactly as before (#695).
- Combine strict interpolation with mode planning while preserving mode and interpolation intent in repro settings, original invoice snapshots, and frozen artifact stages. Preserve omitted interpolation settings when converting legacy Config models for flows. Pure preview and resolution apply the same schema format checks as invoice publication. Explain uses strict flow interpolation policy and checks eligible template syntax without writes. Interpolation syntax/source codes are 4009/4010, preserving the existing SmartTable/input-planning codes 4005/4006 and interpolation output code 4007. (#704)
- Preserve referenced underscores during omission, enforce expanded-length limits after literal normalization, defer direct template-value schema constraints until publication, and retain redacted publication errors when temporary cleanup fails. Legacy validation timing and strict final invoice validation are preserved. (#704)
- Keep ExcelInvoice parent-folder files paired with their workbook invoices in nested archives. Preserve the compatibility meaning of `RDEFormat` through config loading and reproduction, with a distinct digest from `rdeformat`. (#705)
- On the v1 callback entry, the `title` of a successful status returned by
  `workflows.run(custom_dataset_function=...)` is again the `basic.dataName`
  saved in that tile's own `invoice.json`, as in v1.7.1. Before, it was the name
  the invoice had before the callback ran, so a rename made by the callback or by
  magic-variable expansion was missing. The same title appears in the run report
  of a callback run. Failed status titles and native flow report titles are
  unchanged. `RunReport.to_legacy_statuses()` now preserves an empty title even
  for flow reports, where it previously substituted the tile ID (#706).
- `csv2graph`, `plot_from_dataframe` and `rdetoolkit plot` reject an unsupported
  `mode` with `PlotRequestError` (a `PlotConfigError` that is also a `ValueError`,
  `reason="invalid_mode"`) instead of silently plotting individual figures, and
  reject `mode="individual"` combined with `no_individual=True` (CLI:
  `--mode individual --no-individual`, exit code 2) instead of finishing without
  output. Both fail before any file or directory is created (#707).
- `csv2graph`, `plot_from_dataframe` and `rdetoolkit plot` no longer let two series
  overwrite each other's individual figure. File names are reserved for every series
  before the first figure is rendered; names that collide case-insensitively (for
  example `Voltage` and `voltage`, or `A B` and `A_B`) all get the stable series id
  appended (`plot_voltage_s000.png`, `plot_voltage_s001.png`) and a `GraphUserWarning`
  is emitted. `/`, `\` and `..` in a header or base name are sanitized instead of
  failing after the overlay image was written. Names that do not collide are
  unchanged (#708).
- `csv2graph`, `plot_from_dataframe`, `rdetoolkit plot` and `render_graph` no longer
  change the process-wide Matplotlib `rcParams`: the graph style is applied only while
  a figure is drawn and saved, so later plots in the same process keep their own style.
  Figures that are only saved are closed after saving, also when writing fails, so long
  batch jobs no longer accumulate open figures. Figures returned with `return_fig=True`
  stay open, belong to the caller and have their layout frozen, so saving them later at
  300 dpi gives the same image as before. `render_graph` figures are not registered with
  pyplot at all. Rendering never switches the Matplotlib backend. Call
  `apply_matplotlib_config()` yourself if you relied on the old global style; a direct
  `MatplotlibRenderer.render_overlay` or `render_individual` call still applies it
  globally (#715).
- `PlotConfigBuilder.set_figure_size` and `set_matplotlib_params` now take effect:
  the built `PlotConfig` carries them as `PlotConfig.style` (a `StyleSpec`, `None` when
  neither setter was called), and `MatplotlibRenderer` draws the figure at that size
  with those rcParams. `GraphSpec.style` does the same for `render_graph`. Explicit
  style is applied over the graph house style, key by key, and only to the figures of
  that call: `rcParams` are the same afterwards as after a call without style, and a
  returned figure keeps the style when it is saved later. HTML output gets the figure
  size (inches x 100 pixels) only when a size was set explicitly. A figure size that is
  not a pair of finite numbers greater than zero, an unknown or backend-related rcParam
  (`backend`, `backend_fallback`, `interactive`, `toolbar`), or a value an rcParam
  rejects raises `PlotRequestError` (`reason="invalid_figure_size"` or
  `"invalid_rc_param"`) before any figure is created; the builder setters themselves
  still accept any value. Without these settings the output is unchanged (#716).
- `csv2graph`, `plot_from_dataframe`, `rdetoolkit plot` and `render_graph` apply
  one-sided axis limits: `xlim=(0, None)` fixes only the lower bound and
  `ylim=(None, 10)` only the upper bound, while the other side keeps Matplotlib's
  automatic limit, matching the `plot_lines` node. Previously a one-sided limit was
  silently dropped. The CLI gains `--xmin`, `--xmax`, `--ymin` and `--ymax`. Every
  entry point validates limits with the same rule: a non-finite bound, equal bounds,
  or a bound `<= 0` on a log axis raise `PlotRequestError`
  (`reason="invalid_axis_limits"`, exit code 2 on the CLI) before anything is
  written; reversed bounds still invert the axis. `normalize_axis_limits` is
  unchanged (#719).
- Add a bounded strict parser for v2 invoice expressions with exact source arity,
  literal dollar escaping, immutable tokens, and privacy-safe position diagnostics.
  The v1 magic-variable parser and supported public signatures remain unchanged.
- `RuleBasedReplacer.get_apply_rules_obj` honors explicit `mapping_rules`, including an empty mapping. Invalid paths and overlapping destinations fail before source mutation; successful calls retain the legacy mutation contract and public imports. (#728)
- Fixed type stubs that disagreed with the runtime. `rdetoolkit.domain.magic`
  declared `schema_version` with a default that failed type checking, so the
  stub was broken for checkers that read it. The stubs for `OutputLayout` and
  `TileOutputPaths` now declare them as the frozen dataclasses they are, and the
  stubs for `rdetoolkit.runner` and `rdetoolkit.runner.mode_resolver` now declare
  `__all__`. Removed the stubs `rdetoolkit.pyi` and `graph/{api,io,parsers,renderers,strategies}.pyi`
  and the module `graph/parsers.py`. Each one had a package directory of the same
  name, so type checkers and the import system never used it. A stubtest drift
  check over `rdetoolkit.graph`, `domain`, `runner` and `modes` now runs in the
  test suite, and the built wheels are type-checked in CI (#736).
- A run now owns its data root until its report is written. A second run started
  on the same data root while the first is still running, in the same process or
  another one, is refused at once with `ErrorCode=3008` (`RunRootBusy`) and writes
  nothing to that root. Before, the two runs interleaved their writes of the
  shared tile invoices: in MultiDataTile, RDEFormat and SmartTable mode one of
  them could read an invoice the other was rewriting and fail with 4010, 4003 or 1.
  Both the `run(flow=...)` and the v1 `run(custom_dataset_function=...)` entries
  are affected; runs on different data roots are not (#737).
- The `rdetoolkit` CLI works with typer 0.26 and later, which ship a vendored
  copy of click as `typer._click` and no longer depend on the `click` package.
  `rdetoolkit.cli.app` no longer imports `click`, so the CLI no longer fails
  with `ModuleNotFoundError: No module named 'click'` where only typer is
  installed, and its command classes type check against both typer lines (#740).
- `rdetoolkit.config` now always means the `rdetoolkit.config` package, whatever
  was imported first. Before, the lazy top-level export resolved it to
  `rdetoolkit.models.config` until something imported the `rdetoolkit.config`
  package, which then replaced it. The top-level stub declares the same package.
  The package re-exports `Config`, `SystemSettings`, `MultiDataTileSettings`,
  `SmartTableSettings`, `TracebackSettings` and the `MultiDataTileOrder` type
  alias from `rdetoolkit.models.config`, so `rdetoolkit.config.Config` and the
  other names still resolve to the same objects. Code that relies on `rdetoolkit.config is rdetoolkit.models.config`
  should import `rdetoolkit.models.config` directly (#745).
- `rdetoolkit package` (and the deprecated `rdetoolkit artifact` alias) no
  longer writes an empty submission ZIP when run without `--exclude`. The
  built-in exclusion `.*` was compiled as a regular expression and searched
  against absolute paths, so it matched every file. The default now leaves out
  only path components inside the source directory that start with `.` (such as
  `.git`, `.env`, `.venv`) or are named `venv` or `site-packages`. Explicit
  `--exclude` values stay regular expressions and still replace the default, but
  are now searched against each path relative to the source directory, so a
  hidden parent directory such as `.checkout/` no longer matches. Patterns that
  start with a separator, such as `/tests/`, still match top-level entries. A
  pattern that names directories above the source directory (for example
  `^/home/...`) no longer matches anything. File
  links whose target is outside the source directory are now skipped with a
  warning instead of adding the target's contents, and the output ZIP and its
  report are left out when they are written inside the source directory (#787).
- RDEFormat tiles are split by the archive's own numbered directories in the v1
  callback entry (`workflows.run(custom_dataset_function=...)` and
  `run --legacy`). On Windows, and on any platform when a directory above the
  project had a four-digit name such as `/srv/2026/`, every file was put into one
  tile and the run still succeeded. v2 flows were not affected.

- A run interrupted by SIGTERM (3004) inside a v1 utility now ends `failed`
  with 3004 in the `RunReport` and in `job.failed`. These utilities caught every
  exception and translated it (`StructuredError`, `ValueError`,
  `DataRetrievalError`, a `Failure` value) or logged and skipped it, so the
  interruption was reported with another code: `SmartTableFile.read_table` /
  `generate_row_csvs_with_file_mapping`, `fileops.readf_json`,
  `SystemFilesCleaner.clean_directory`, `img2thumb.resize_image`,
  `ExcelInvoiceFile.save`, `invoice_generator.generate_invoice_from_schema`,
  `Meta`, `SpecificTermRegistry.search`, `try_result` and
  `workflows.check_files_result`. Only the interruption passes through;
  every other exception keeps its v1 translation and `__cause__` (#635).
- `rde2util.castval` converts a `string` value only for the date formats
  `date` / `date-time` / `time`. Any other `format` (`uri`, `uuid`,
  `markdown`, ...) keeps the value unchanged instead of failing in the date
  parser, as `set_custom_fields` already did. This fixes ExcelInvoice custom
  columns, SmartTable `custom/` and `meta/` columns, and metadata-def values
  with such a format. Date formats are converted as before (#622).
- The type stubs of `RdeConfig` and its `V2*Settings` sections, and of
  `MultiDataTileSettings`, now declare `model_config` as a `ClassVar` and mark
  defaulted fields, so `RdeConfig()` and `V2MultiDataTileSettings()` type check
  for consumers as they already ran (#597).
- `rdetoolkit nodes lint` no longer reports a node parameter annotated as
  `typing.Any` (bare, qualified or as a string) as `Missing type annotation`;
  only parameters with no annotation are reported. The NodeSpec
  `input_schema` is unchanged (#601).
- The v1 callback entry (`run(custom_dataset_function=...)`) again exposes a
  `custom:` configuration section as `srcpaths.config.custom`, with the same
  `Config` extras v1.7.1 built from the file; flows keep the flat
  `RdeConfig.custom` from #566 (#586).
- `system.extended_mode=None` (including YAML `null`) now means an unset
  mode in `RdeConfig`, using the invoice default without a false W1001 when
  SmartTable or ExcelInvoice input is detected (#600).
- Added `rdetoolkit.runner.load_run_config(root=None, *, overrides=None)`
  to load the Runner's effective configuration, including legacy tasksupport
  discovery and recursive overrides, before calling `run(flow=..., config=...)`
  (#600).
- `@node` no longer fails, and no longer breaks the import of the defining
  module, when a parameter default's `__repr__` raises: the NodeSpec records a
  `<module.Class object>` placeholder for that default instead.
- The v1 callback entry (`run(custom_dataset_function=...)`) writes the v1.7.1
  stderr traceback for failures outside a tile as well (configuration, mode
  resolution, invoice and output validation), for the error `job.failed`
  reports and in the configured v1 format. `job.failed`, exit codes and the
  flow entry are unchanged.
- An `RdeConfig` object passed as the run config (`run(flow=..., config=RdeConfig(...))`,
  `RunRequest(config_source=...)`) is used as the whole configuration, like a v1
  `Config` object: config files are no longer merged in, and only the fields the
  object set count as explicit. A plain `RdeConfig()` with SmartTable or
  ExcelInvoice input no longer publishes a false W1001. Mappings are still merged
  over the discovered files.
- `RunReport.config_digest` no longer depends on key order: it is sha256 over
  key-sorted, compact UTF-8 JSON of the effective config, so reordering keys in
  `rdeconfig.yaml` or building `custom` in another order no longer makes
  `repro export` reject the run. List order and value types still count.
  **Incompatible with 2.0.0rc1 reports:** digests recorded by 2.0.0rc1 do not
  match the new ones, so `rdetoolkit repro export` rejects a run report written
  by 2.0.0rc1 (exit 3) even when the configuration is unchanged. Re-run the job
  with this version to get an exportable report.
- `build_meta` accepts a definition Mapping, including a filtered definition,
  without temporary files. `match="key"` / `"original_name"` select explicit
  source rules; the default `"both"` retains definition-key precedence. Empty
  and whitespace-only strings are consistently omitted after trimming, or
  retained with `keep_empty_strings=True` when the schema allows them (#598).
  Missing or null `originalName` falls back to the definition key; explicit
  empty aliases remain supported. Blank number, integer and boolean values
  are omitted by default and raise conversion errors when retention is enabled.
- `testing.make_input_paths(files=...)` now fills `rawfiles` with the requested
  files in iterable order. Absolute paths, directory names and paths escaping
  `inputdata` (including outward symlinks) fail with error 1003 before any
  fixture files or directories are created; external files are not touched.
  File/directory conflicts in either input order and symlinks replacing
  `inputdata` itself are also rejected before writes; duplicates stay allowed (#602).
- Builtin nodes close the remaining v1 byte-parity gaps. `plot_lines` and
  `save_figure` accept `bbox_inches`/`pad_inches` (`bbox_inches=None` writes the
  full canvas like `fig.savefig(path)`). `plot_lines` adds `(x, y, label)` pairs,
  `labels=`, `grid` and `label_fontsize`; label sizes follow rcParams by default.
  `save_meta` writes v1 four-space JSON and accepts `indent`. The new
  `read_excel_fills` node reads fill colours aligned with `read_excel` rows, and
  `unzip_inputs(include_dirs=True)` returns directory entries. The `build_meta`
  originalName fallback and its v1 precedence are documented; temporary files use
  `tempfile`. `@flow(error_message=)` supports `{error}`/`{error_type}`.
  `testing.run_flow(flow, data_root=...)` runs a real RDE tree in place and keeps
  it, `make_input_paths` defaults `invoice_org` like the Runner, writing
  `job.failed` no longer emits rdetoolkit's own `get_datadir` DeprecationWarning,
  and `rdetoolkit.nodes.cast` is no longer exported (#590).
- The public `set_custom_fields` node returns an invoice whose `custom` values are
  cast by `invoice.schema.json` `type` / `format` (v1 `castval` semantics, dates
  normalized; `None`, NaN, NaT and `pd.NA` in any pandas / NumPy form are stored as
  `None`, and NumPy scalars as their Python value), so rewrites no longer port their
  own cast function. Undeclared keys
  and uncastable values raise `StructuredError` (code 1). `resolve_custom_key` maps a
  ja / en label to its key and rejects unknown or ambiguous labels. Writing the
  run-level `invoice_org` so that later tiles inherit a value is documented as an
  unsupported, intentional difference (#603).
- `@flow(error_code=..., error_message=...)` no longer overrides a
  `StructuredError` raised in the flow body: its own code and message reach
  `RunReport.error` and `job.failed`, matching v1 `catch_exception_with_message`.
  Ordinary exceptions are still mapped by the declaration (#589).
- The migration guide maps v1 `catch_exception_with_message` to the flow
  decorator with an explicit `error_code=1` (and the v1 `Error: ` message
  prefix): a message-only `@flow(error_message=...)` keeps the default code
  3001, so a literal rewrite would change the `job.failed` `ErrorCode` from 1.
  Behaviour is unchanged (#596).
- Python flow entries can opt into finalized process exits with
  `run(flow=..., exit_on_failure=True)` (failed 1, partial 2). The public
  `RunReport.exit_code` shares the CLI mapping without changing JSON schemas,
  and generated template entries use it. Default report returns and the v1
  traceback/exit contract remain unchanged (#572).
- Template diagnostics show expected and actual slot signatures; project root
  and `modules/` skeletons are discoverable without `--module`. Descriptions
  include documentation and domain types, and init wires a guarded main entry (#579).
- Unsupported cross-module migration entries and unrelated helpers remain
  byte-identical with an explicit manual diagnostic. Supported callback edits
  preserve comments, encoding semantics and neighboring main-guard logic (#562).
- `migrate apply .` and the omitted path derive their external destination from
  the resolved source directory, retaining dry-run and overwrite protections (#561).
- Legacy tasksupport `custom` values are normalized into the same flat namespace
  as explicit configuration, without warning about the supported section (#566).
- Unrelated project TOML files no longer shadow tasksupport configuration;
  an explicitly present empty `[tool.rdetoolkit]` table still takes priority (#565).
- Both shipped agent guides document the v2 public entry, reserved types,
  builtin nodes, ProcessingTemplate, testing and migration behavior, with an
  executed flow example and the v1 frozen compatibility entry retained (#580).
- Builtin nodes expose Excel/CSV/plot options and output kinds, and add
  `read_json`, `save_text`, `save_invoice` and `save_figure`. Text decoding uses
  the v1 encoding preference. `unzip_inputs` returns extracted file paths in
  archive order, excluding directories and unsafe members (#576).
- `@flow(error_code=..., error_message=...)` declares a Runner-only body failure
  policy, with partial declarations supported and direct calls unchanged.
  SIGTERM retains the Runner's 3004 interruption and stops further tiles (#577).
- Header-only Excel invoices fail during input iteration: the v1 callback entry
  retains 999 and its generic message; v2 flows report the input-specific
  `EmptyExcelInvoice` validation error, 4004 (#568).
- An Excel invoice without data rows is diagnosed before the
  `invoice/invoice.json` pre-check. A blank form uploaded on its own, such as a
  template whose rows hold only formulas evaluating to `""`, now reports
  999 (v1 entry) / 4004 (flows) instead of 4003 RequiredArtifactMissing (#588).
  Invalid extra files and multiple ZIPs retain the checker's existing input
  errors; the empty-form preflight shares its file-layout validation (#593).
- Flow input paths are relative to cwd, preserving v1 path spellings in
  user-generated `job.failed` messages without changing internal root resolution (#567).
- The public `build_meta` node constructs typed metadata from metadata-def.json,
  including filtering, definition order, referenced units and repeated values.
  `parse_invoice_meta` uses the same conversion and serialization rules (#575).
- `Metadata.units`, `Metadata.variable` and `Metadata.set(..., unit=...)` retain
  constant units and repeated cells when `save_meta` writes metadata.json (#563).
- `rde2util.Meta.assign_vals` excludes `None` values before conversion and unit
  reference registration, as documented. The 1.7 line has the same bug; no 1.7.x
  release carries the fix yet (#570).
- The migration guide lists the `Meta.assign_vals` `None` change as an intentional
  difference from 1.7.1 on the v1 callback entry, in both languages (#587).
- The injected `InvoiceData.mode` reflects the resolved mode on every tile (#574).
- Flows receive the planner's mode-dependent run-level invoice source as
  `InputPaths.invoice_org`, shared by every tile (#569).
- `InvoiceData.get_custom_fields()` reads the invoice's nested `custom` object.
  `testing.make_invoice` places bare measurement overrides in that object while
  continuing to accept explicit invoice sections (#564).
- StructuredError messages are converted to strings before aggregation, preserving
  user error codes and messages in reports and `job.failed` on both entries (#571).


### Security

- The graph `PathValidator` decides containment on path components
  (`Path.relative_to`) instead of a string prefix, so a symlink inside the output
  directory that points into a sibling directory sharing the prefix (for example
  `out2` next to `out`) is rejected with the existing "Security violation" message.
  `render_graph` sinks use the same rule, and the legacy csv2graph saver checks every
  destination before it writes the first file (#720).


### Session RC1-INT-CORE (rc1 review: runtime)

#### Fixed

- A SIGTERM now stops the run with 3004 in every stage. These steps used to swallow the interruption:
  - thumbnail generation;
  - the invoice description update;
  - a diagnostic write to stderr (such as the W1001 notice);
  - closing an event log whose header failed;
  - building a SmartTable row's invoice;
  - copying RDE-format raw files.

  The run either went on and reported success, or recorded the stopped tile as an ordinary failure, which the continue policy skipped past. An interruption during raw-file copy or validation is now reported as 3004 instead of 3005 or 4003. Every other failure in these steps is tolerated or wrapped exactly as before.
- `ProcessingTemplate` subclasses of one skeleton no longer share a hook's annotations. Registering a concrete class used to write `self: <that class>` into the skeleton's own function object, so the second sibling's node spec named the first sibling's class, and `type_check: strict` rejected its default hook with 3002. Each concrete class now gets its own copy of the inherited hook, and the skeleton is not modified.
- `type_check: warn|strict` now checks parametrized generics shallowly up to their origin, as the design specifies.
  - `list[int]` rejects a `dict`, and `Sequence[int]` rejects a `dict`.
  - A union accepts a value that matches any of its members.
  - `*args` and `**kwargs` annotations are checked against each element and value, not against the whole tuple or dict.

  Previously every parametrized annotation was accepted. `Literal`, `TypeVar`, `NewType`, and Protocols that are not runtime-checkable are still accepted unchecked. With `type_check: off` nothing is resolved or checked, as before.
- A node whose return value fails `type_check: strict` is recorded as a failed call before 3002 is raised, so the report error carries the node's real `call_id` (not `unknown`) and a node-failure event is emitted. A node whose arguments fail the check is still not recorded, because its body never ran.
- W1001 (mode overridden by file detection) is emitted only when the configuration sets `extended_mode` explicitly. Before this fix, the config loader marked the default mode as explicit, so a run without a config file, or with a v1 `Config()` that never set the mode, warned on every SmartTable or ExcelInvoice input. The resolved mode is unchanged.


### Session RC1-INT-CLI (rc1 review: CLI)

#### Added

- `rdetoolkit repro export --config <yaml>` takes the same override file as `run --config`, so a run configured by an override can be exported.
- The repro archive manifest records `config_digest`; `config_included` is now always true.
- `templates describe --json` adds the `kind`, `default` and `default_literal` fields to each parameter (additive).

#### Changed

- `rdetoolkit repro export` exits 3 without writing an archive when the run's configuration came from an override that no file holds (`run --config`, or a `Config` passed through the Python API). Pass the same override with `export --config`. Before this change, such an export succeeded but archived the wrong configuration.

#### Fixed

- The installed `rdetoolkit` console script imports project modules from the current directory, as `python -m rdetoolkit` already did. Affected: `run --flow demo_flow:pipeline`, every `--module` option, `nodes lint --module`, and the v1 `run module::attr` form. Before this fix, they failed with `No module named ...` unless `PYTHONPATH` was set.
- `rdetoolkit init --processing-template` reproduces each slot's signature exactly, including parameter kinds (`/`, `*`, `*args`, `**kwargs`) and defaults. A slot such as `read(self, *, value: int = 3)` no longer produces a module that fails with 2102 on import. A non-literal default resolves to the skeleton's own default object.
- `rdetoolkit migrate apply` maps v1 output-path attributes to the v2 objects:
  - `resource_paths.<struct|meta|main_image|...>` becomes `out.<same>`;
  - `resource_paths.rawfiles` and `resource_paths.smarttable_rawfile` become `paths.<same>`.

  Attributes without a v2 equivalent (`invoice_org`, `temp`, ...) are left unchanged and marked with a `TODO(rdetoolkit-migrate)` line, and so is passing the whole object to a helper. Before this fix, `resource_paths.rawfiles` became `out.rawfiles`, which does not exist.
- `rdetoolkit repro export` archives the effective configuration of the run as one v2 `rdeconfig.yaml`, so an imported archive re-runs with the same configuration and the same `config_digest`. The configuration may come from root YAML or `pyproject.toml`, data-root YAML, tasksupport files, or the v1 loader used by `run(custom_dataset_function=...)`. Before this fix, only `<data root>/../rdeconfig.yaml` was archived.
- The builtin `unzip_inputs` node skips archive members whose destination resolves outside the extraction directory through an existing symlink, and logs a warning. Before this fix, such a member was written outside the directory.


### Session RC1-INT-F03 (rc1 review: v1 traceback settings)

#### Fixed

- `run(custom_dataset_function=...)` honours the v1 traceback settings again. When a tile fails, stderr carries the traceback that 1.7.1 printed, written by the same v1 formatter.
  - The settings come from, in order: `Config(traceback=TracebackSettings(...))`; else the `traceback` section of the v1 `rdeconfig.yaml`; else the `TRACE_*` environment variables; else the plain Python traceback.
  - It honours the compact, python and duplex formats, as well as `include_locals`, `include_env` and `sensitive_patterns` masking.
  - It is written between the existing "N iteration(s) failed" line and the final notice.
  - For a callback that raises a plain exception, the outermost exception is the Runner's 3001 wrapper, matching `job.failed`; its cause is the callback's exception.
  - `job.failed`, the exit status and the directory tree are unchanged.
  - Not yet covered: a failure outside a tile, such as a configuration or validation error, prints no traceback.
- The `traceback.*` configuration keys no longer emit a DeprecationWarning. Per the design, v2.0 emits none. The settings are used by the v1 entry point and are not part of the v2 `RdeConfig`.

## 2.0.0rc1 — 2026-10-19

First release candidate of the unified runtime. The version number 2.0.0 is
skipped (it is unusable on PyPI); general availability will be 2.0.1.

Highlights since 2.0.0a1:

- One Runner behind every entry point. `run(custom_dataset_function=...)`
  keeps the v1 return value, exit status, fail-fast policy, directory tree,
  `data/job.failed` and `rdesys_<ts>.log`; its behaviour is pinned by a frozen
  corpus observed from the v1 code path (61 contract runs, 5 real-data canary
  runs, 71 SmartTable builder cases).
- The v1 orchestration is removed: `rdetoolkit.modeproc`, `rdetoolkit.processing`
  and the mode shims of `rdetoolkit.workflows` no longer exist; `impl` and
  `interfaces` are internal. The installed package proves this in its own test
  suite and in a CI job that installs the built wheel into a clean environment.
- The v1.7 line is merged in: the SmartTable raw-file contract (#503), the
  metadata-definition requirement for `meta/` columns (#496), cp932 archive
  names (#515), and the csv2graph additions, including the fix that keeps
  categorical and datetime tick labels under the default axis formatting
  (#551).
- Wheels: the manylinux i686 wheel is no longer built (its CentOS 7 build
  image can no longer reach its package repositories and pypa publishes no
  newer glibc image for i686, #552). 32-bit x86 Linux keeps the musllinux
  i686 wheel and the sdist; every other wheel target is unchanged.
- Every run writes `data/logs/events_<run_id>.jsonl` (64 MiB soft cap, warning
  W1002), run reports are written atomically, per-iteration summaries are
  cleared at the start of a run, and a 1000-tile run is part of the test suite.
- Migration guide (Japanese and English) with the intentional behaviour
  differences D1–D9, deprecated helpers, rollback to 1.7.1, and the release plan.

Rollback: pin `rdetoolkit==1.7.1`. The `v2.0.0a1` git tag remains a source-only
reference for the dual-path build.

The sections below are the per-session records folded into this release.

### Session K4-F7 (release PR #553 CI: pytest 9.2)

#### Fixed

- The CLI's lazily imported `workflows` module proxy now exposes the real module's namespace, so patching it with pytest 9.2's `monkeypatch` is undone correctly. pytest 9.2.0 changed how `monkeypatch.setattr` is reverted (it consults the target's `__dict__`); the previous proxy made the revert fail and left a test stub installed for the rest of the session, which failed 55 unrelated tests on CI.

### Session K4-F6 (release PR #553 review)

#### Fixed

- The builtin `save_meta` node writes the RDE `metadata.json` contract the Runner validates (`{"constant": {key: {"value": ...}}, "variable": []}`, the shape v1 `Meta.writefile` produced), so a flow that saves its metadata with it no longer fails with 4002. `Metadata.basic` is not written: `metadata.json` has no slot for invoice basic information.
- Call-log numbering is run-global again: `seq` keeps increasing across tiles and `call_id` is unique within a run, on both the flow entry and `run(custom_dataset_function=...)`. Before, every tile restarted at 1, so a MultiDataTile or ExcelInvoice run repeated `call_id`s such as `read#1`.
- `rdetoolkit init --processing-template` generates a `processing.py` that imports: `None` return annotations are written as `None` (not `NoneType`), and the annotation types used by the slots are imported from their modules.
- `rdetoolkit migrate apply` removes a top-level `run(custom_dataset_function=...)` call that is not under an `if __name__ == "__main__":` guard. Before, the call survived while the callback was renamed to `pipeline`, so the migrated module failed with `NameError` on import.
- `rdetoolkit templates describe` and `rdetoolkit init --processing-template` load installed plugins the same way `templates list` does, so a plugin-provided template that `list` shows is no longer reported as unknown by the other two commands.
- Template slot type names use the public module of a class (`pathlib.Path`, not the `pathlib._local.Path` Python 3.13 reports), so a processing template generated on one interpreter imports on every other.
- Union and generic slot annotations (`Path | None`, `Optional[Path]`, `list[InputPaths]`) render correctly in generated processing templates: the registry names them structurally and the renderer imports only the classes they reference, instead of emitting `from pathlib import Path | None`. A concrete implementation may spell an equivalent type differently (`Path | None` for a skeleton's `Optional[Path]`): slot signatures are now compared as resolved types, not as annotation text.
- `rdetoolkit migrate apply` keeps a wrapper such as `def main(): run(custom_dataset_function=...)` syntactically valid after removing the call (the emptied body gets `pass`) instead of producing an IndentationError.

### Session K4-F5 (release PR #553 CI: Python 3.10)

#### Fixed

- The package imports again on Python 3.10, which `requires-python` still declares: the call log used `datetime.UTC` and `typing.Self`, four CLI commands used `typing.Never`, and the config loader used `tomllib` — all 3.11-only. They now fall back to `typing_extensions` and `tomli` below 3.11 (`tomli` is a new conditional dependency). The v2 test matrix had only run on 3.12 and 3.13 before the branch was opened against `main`.
- Type names in node specs and call-log records no longer depend on the interpreter: a class exported from a private stdlib submodule is named by its public module (`pathlib.Path`, not the `pathlib._local.Path` Python 3.13 reports). This covers bare class annotations and recorded values; generic and union annotations (`list[Path]`, `Path | None`) are still rendered from `str()` and keep the interpreter's spelling. Recording a value's type never evaluates the class's `repr()`.
- CI: the develop build test no longer builds the manylinux i686 wheel (same cause as #552).

### Session K4-F4 (CI on ubuntu-26.04)

#### Fixed

- Archive extraction in ExcelInvoice mode no longer depends on the filesystem's directory-listing order: the archive parsers sort the extracted files (and, for folder archives, the folders), so a tile's first raw file — what `${filename}` expands to — is the same on every machine. The order was inherited from v1 and surfaced when the GitHub runner image moved from ubuntu-24.04 to ubuntu-26.04 and the frozen v1 oracle no longer matched.

### Session K4-F3 (PR #550 re-review)

#### Fixed

- Event-log and diagnostic stderr failures no longer change a run's outcome: a failing event write is reported as one stderr line and the rest of that run's events are skipped (a node's own error, its call log and `job.failed` are kept), an events file that cannot be created or whose header cannot be written means "no event log for this run" (the handle is closed and the run continues), and every Runner stderr notice (including W1001, W1002 and "N iteration(s) failed") is best-effort; the only event-log failure that still fails a run is the end-of-run shutdown described under K4-F2 (so a disk that fills up mid-run still surfaces as 5001 at shutdown, after the report and `job.failed` were written).

### Session K4-F2 (PR #550 review F2)

#### Fixed

- A failure while closing the run's events file (flush or fsync) no longer escapes the Runner untranslated: the file is always closed, the failure is raised as internal error 5001 after the run report and `job.failed` were written, and it never masks an error that is already propagating (that case is reported as one stderr line).

### Session K4-impl (Phase K: rc1 preparation)

#### Changed

- The bare `rdetoolkit init` golden comparison normalizes the generated
  `rdetoolkit==<version>` pin on both sides and checks the generated pin against
  the runtime `__version__` exactly, so a version bump no longer turns the
  golden RED. The frozen golden file is unchanged.
- CI: new `wheel-install-gate` job builds the wheel, installs it into a clean
  venv and runs the unreachability, Tier-1 surface, package-data and
  wheel-layout tests against the installed package. Existing jobs unchanged.

#### Docs

- `docs/migration_v1_to_v2.md`: the provisional v1 compatibility section is
  final for 2.0.0rc1 — what is kept, what was removed, deprecated helpers,
  behaviour changes (v1.7 #503/#496, the default events log and its 64 MiB cap,
  `logs/iterations/` clearing), the intentional differences from v1, rollback
  targets (`2.0.0a1`, `1.7.1`) and the schedule (`2.0.0rc1` → GA `2.0.1`).
- New English twin `docs/migration_v1_to_v2.en.md`, linked from the English
  navigation. Both languages run the same executed examples.

### Session K3 (Phase K / I10: non-functional hardening)

#### Added

- Every Runner run now records its events to
  `<data_root>/logs/events_<run_id>.jsonl` by default (`FileEventSink`). This
  covers `rdetoolkit run --flow` (including `--validate-only`, so the W1001
  mode-override warning is now visible on disk), `workflows.run(flow=...)`, the
  v1 callback entry `workflows.run(custom_dataset_function=...)` and a
  `Runner` built directly. An injected `event_sink=` still replaces the file.
  `data/logs/**` is not part of the v1 artifact contract.
- Events-log size cap: `FileEventSink(max_bytes=...)`, default
  `DEFAULT_EVENTS_MAX_BYTES` = 64 MiB. The first node-level event that would
  cross it is replaced by one `warning` event with the new code **W1002**
  `EventsLogTruncated` and one stderr line; later `node.*` events of that run
  are dropped while `run.*`, `iteration.*` and `warning` events continue. No
  new event name, RunReport schema stays "2".
- `rdetoolkit.runner.finalize.atomic_write_text` (same-directory temporary file
  + `os.replace`).
- `scripts/bench_runner.py`: non-gating wall-clock baseline (five canary cases
  through the public entry, one 1000-tile MultiDataTile run). The CI coverage
  job prints `--durations=25`.

#### Changed

- The run report and `logs/iterations/iteration_{i}.json` are written
  atomically; an interrupted write leaves the previous file intact. The events
  file is flushed per line and fsynced on close, so after SIGTERM it is a
  prefix of complete JSON lines ending in `run.completed`. `job.failed` is
  still written by v1's `write_job_errorlog_file`.
- `<data_root>/logs/iterations/` is emptied when tile iteration starts, so a
  shorter re-run no longer leaves a longer run's high-index files behind.
  `job.failed`, `run_report_*` and `events_*` are kept across runs, as before.
- A value in an event payload that is not JSON is written as its `str()`
  instead of failing the run.

### Session K2 (Phase K / I9: the v1 orchestration is removed)

#### Removed

- `rdetoolkit.workflows`: the v1 iteration loop (`_run_legacy`), `_process_mode`,
  `_create_error_status` and the five `*_mode_process` shims. `run()` keeps its
  signature and its v1 contract; every entry point runs through the unified
  Runner, whose behaviour is pinned by the frozen v1.7.1 contract snapshots.
- The contract fixture generator's v1 oracle worker. `_generate.py --check`
  still verifies provenance, static-input drift, registry records and snapshot
  structure; write mode refuses and points at the re-freeze procedure, which
  runs on the v1 maintenance line.
- `rdetoolkit.modeproc` and the `rdetoolkit.processing` package (pipeline,
  factories, context and the v1 processors). Their behaviour survives in the
  unified Runner's domain services and mode handlers, pinned by the frozen
  v1.7.1 contract corpus and by the SmartTable builder snapshots. The
  `rdetoolkit.impl` and `rdetoolkit.interfaces` modules remain in the package
  as internals and are no longer exported from `rdetoolkit`.
- The SmartTable builder freezer's v1 runner; its `--check` validates the
  frozen corpus like the contract generator does.
- Deprecated, kept for the append-only error contract: `errors.handle_and_exit_on_structured_error`
  and `models.result.WorkflowResultManager` have no caller left in the package.
- The v1 test tree loses the tests whose only subject was the removed
  pipeline (about 340 tests, listed with their v2 coverage in
  `local/develop/v2/merge_v1/deletion_coverage.md`); the contract tests and
  every test of a surviving function stay.

#### Changed

- `selected_input_checker` moved from `domain/mode.py` to
  `domain/input_checker.py` (same body, same detection order); the Runner no
  longer imports the legacy mode module.

### Session K2-0 (the SmartTable initializer oracle is frozen)

Test-suite only; no library code changed. The last v2 test module that ran a
v1 processor as a live oracle — the SmartTable invoice builder comparisons
against v1's `SmartTableInvoiceInitializer` — now compares the v2
`SmartTableInvoiceBuilder` against frozen v1 observations, so deleting
`rdetoolkit.processing` in K2 removes no coverage.

#### Changed

- New unit-level oracle corpus `tests/v2/modes/fixtures/smarttable_builder/`:
  71 frozen cases (47 merge-rule / rejection cases from the former live
  comparisons and the newly pinned gaps, 24 ported from the v1 initializer
  tests under their original ids), written by `_freeze.py` with one
  subprocess per case and recorded provenance. Each snapshot holds the
  written tile invoice, the written metadata, the row dictionary or the
  normalized error, and the source invoice.
- The v1 initializer tests (`tests/test_smarttable_invoice_initializer.py`,
  `..._issue_429.py`, 25 ids) are ported onto the v2 builder in
  `tests/v2/modes/test_smarttable_builder_contract_k2.py`, keeping their ids
  and literal expectations.
- Previously unpinned rules now have v2 tests: boolean casing and padding,
  blank `sampleId`, missing `dataOwnerId`, null attribute containers,
  multi-class specific attributes, integer fields rejecting decimals,
  metadata key overwrite, original-table detection (CSV, TSV, upper-case
  `.XLSX`; three new frozen runs), row data for the unified callback
  signature, magic-variable rawfile edge cases, and SmartTable precedence
  over an Excel invoice.
- The pydantic version inside error URLs is normalized
  (`errors.pydantic.dev/<ver>/`) on both sides of the builder comparison.
- Only `_freeze.py` imports `rdetoolkit.processing` under `tests/v2`
  (enforced by an AST check). The pending-freeze window opened for this
  ritual is closed again: a missing run or builder snapshot fails.

Contract record: `local/develop/v2/merge_v1/contracts.md` §K2-0.

### Session K1 (the v1 oracle becomes a frozen corpus)

Test-suite only; no library code changed. Every v2 test that used to execute
the v1 orchestration loop (`workflows._run_legacy`) as a live oracle now
compares the unified Runner against a frozen v1.7.1 observation, so deleting
the v1 loop in K2 removes no coverage.

#### Changed

- The contract fixture generator (`tests/v2/contract/fixtures/_generate.py`)
  declares every frozen v1 observation as a registered `OracleCase`: 58
  synthetic cases (16 pre-existing + 42 new: error policies, artifact-stage
  failures, SmartTable `save_table_file` / metadata / encoding variants,
  ExcelInvoice and MultiDataTile input layouts, configuration extras, a
  plain-exception callback) and 5 real canaries. Snapshot paths and the
  inventory derive from the registry.
- New observation extras `callback_rows`, `callback_paths` and
  `callback_config_extras` on the cases that need them; the eleven base keys
  and every previously frozen value are unchanged.
- Tests read the corpus through `tests/v2/contract/frozen.py`; a missing
  snapshot or observation key is a failure (the K1-a "pending freeze" skip
  window is closed).
- The 15 v1-versus-v1 callback cells of the unified matrix and the golden
  ExcelInvoice stub are removed; the v1 loop now runs only inside the
  generator's worker chain (write mode and `--check`).

Contract record: `local/develop/v2/merge_v1/contracts.md` §K1.

### Session K0-iii (v1.7.1 SmartTable contract on the unified Runner)

The unified Runner now follows the SmartTable contract of rdetoolkit v1.7.0 /
v1.7.1 (#503, #496, #515) on both entry points. Verified against the live
v1.7.1 code path (`workflows._run_legacy`) and the re-frozen
`expected/v1/smarttable/ok.json`.

#### Fixed

- SmartTable runs no longer fail with `ErrorCode=1002 ... 'tuple' object has no
  attribute 'relative_to'`: the Runner consumes v1.7's `(row_csv, user_files)`
  tile pairs.
- `rawfiles` (the v1 callback's `resource_paths.rawfiles` and a flow's
  `InputPaths.rawfiles`) holds only the user's data files a row references; the
  generated `fsmarttable_*.csv` row CSV is never part of it, so it is never
  `rawfiles[0]` and never copied to `raw/` or `nonshared_raw/`, whatever
  `save_raw` / `save_nonshared_raw` say.
- With `smarttable.save_table_file: true` the original table registers first,
  at `data/divided/0001` (its `invoice.json` seeded from `invoice_org` before
  `basic.dataName` is set), and the data rows keep their order around it; a
  table without data rows still occupies `data/` alone.
- A `meta/<key>` column without `tasksupport/metadata-def.json` fails the tile
  with v1.7's `StructuredError` (`metadata-def.json not found: ...`) instead of
  being skipped silently.
- A plain exception raised while tiles are discovered or executed (input
  checker, iterator, mode planner) is reported as `3001 NodeExecutionFailed`,
  no longer as `1002 ConfigLoadFailed`. `StructuredError` and catalogued errors
  keep their own codes.
- In the standard project layout (data root `<cwd>/data`) a v1 callback
  receives CWD-relative paths (`data/temp/...`, `data/divided/0001/raw`, ...),
  exactly as v1 handed them over; a completed tile without user files reports
  the legacy status `target` `""` as v1 does.

#### Added

- `InputPaths.smarttable_rawfile: Path | None` — the tile's generated SmartTable
  row CSV (`None` outside SmartTable mode and for the original-table tile). The
  v1 callback receives it as `resource_paths.smarttable_rawfile`; the unified
  path never uses the deprecated `smarttable_rowfile` name, so it emits no
  `DeprecationWarning`.

#### Unchanged

- cp932 file names inside SmartTable zips (#515) are decoded by the v1 helper
  the Runner already calls; pinned by `TC-K0-EP-013`.

Contract record: `local/develop/v2/merge_v1/contracts.md` §K0.

### Session J-REVIEW (PR #542 review response)

#### Fixed

- `workflows.run(custom_dataset_function=...)`: user-defined top-level keys of a
  v1 `Config` (explicit or from `data/tasksupport/rdeconfig.yaml`) reach the
  callback again as `srcpaths.config.<key>` — `to_legacy_config` restores
  `RdeConfig.custom` as v1 extra fields (keys named like v1 fields are skipped).
- With v1's continue policy (`multidata_tile.ignore_errors: true`), a callback
  run in which **every** tile failed is `partial` again, as in v1: the failed
  statuses are returned, no `job.failed` is written, the process does not exit;
  the CLI legacy target reports exit 2. `run(flow=...)` keeps Design §7.2
  (`continue` with every tile failed is `failed`).
- As in v1, `ignore_errors` only takes effect in MultiDataTile mode for a
  callback: in invoice, ExcelInvoice, RDEFormat and SmartTable mode the first
  failing tile ends the run (exit status 1, `job.failed`), whatever the
  configuration says. Previously such runs kept going and exited 0.
- Failed entries of a returned legacy statuses payload use v1's shape:
  `title` `Structured Process Failed: <mode>`, `error_message` `Error: <message>`,
  `target` the tile's raw files comma-joined.
- The `rdesys_<ts>.log` set-up no longer creates `<cwd>/data` for an alias-flat
  project (RDE directories directly below the CWD); the log goes below the
  resolved data root, so the callback runs against the right inputs.
- A malformed `data/tasksupport/rdeconfig.yaml` is reported as v1 did:
  `job.failed` `ErrorCode=999` with v1's generic message and exit status 1,
  instead of an uncaught `ConfigError`.

Contract record: `local/develop/v2/merge_v1/contracts.md` §J-REVIEW (D9).

### Session J2 (Phase J / I7: one Runner behind every entry point)

`rdetoolkit.workflows.run(custom_dataset_function=...)` — the call every existing
RDE structured program makes — now executes through the **single v2 Runner**.
Every v1 *observable* is preserved: the legacy `{"statuses": [...]}` JSON string,
`SystemExit(1)` after `data/job.failed` for a failed run, a normal return for a
partial one, the `data/logs/rdesys_<ts>.log` file logger, v1's fail-fast
iteration policy, and the configuration a program ships in
`data/tasksupport/rdeconfig.yaml`. `RunReport.schema_version` stays `"2"`.

#### Changed

- **`workflows.run(custom_dataset_function=...)` goes through the unified
  Runner** (`workflows._run_callback_entry`). The old v1 orchestration loop,
  `workflows._run_legacy`, is no longer reachable from any public entry point; it
  remains only as the subject the dynamic contract oracles compare against, and
  Phase K deletes it together with them. Verified by the 15
  `TC-UM-*-CB-ENTRY-*` cells, which run the public entry in a subprocess and
  compare the result with the frozen v1 observations — for success and for user
  errors, **every observed key matches**, `legacy_return` included. That last
  equality is the proof that `RunReport.to_legacy_statuses()` reproduces v1's
  `WorkflowResultManager.to_json()`.
- **`rdetoolkit run <module::attr>` (the legacy CLI target) uses the uniform
  exit codes**: 0 success, 1 failed, 2 partial, 3 usage error (Design §9.3). The
  entry point's `SystemExit(1)` is caught and mapped — it is a `BaseException`
  and previously escaped as a traceback — and "partial" is recovered from a
  returned payload containing a `failed` status. The v1 *Python* API keeps its
  own contract unchanged.
- **`rdetoolkit run --flow ... --validate-only` goes through
  `Runner.run(RunRequest(validate_only=True))`.** `RunRequest.validate_only` was
  defined but never consumed; the CLI drove `load_config` / `resolve_mode` /
  `pre_validate` by hand, before any run id existed, so `resolve_mode`'s **W1001**
  mode-override warning was emitted with an empty `run_id` and could not be
  published at all. One Runner call fixes that. The flow is still never called
  and validation failures still exit 1.
  - **A validate-only run never writes `data/job.failed`.** The RDE platform
    reads that file as the job-failure marker, and a pre-flight check must not
    claim the job failed — not even when it reports failure to its caller. The
    run report is still written, because it is a log rather than a marker.
  - **`--validate-only` with an unresolvable `--flow` is now a usage error
    (exit 3)** instead of a successful validation (exit 0). The flow reference is
    resolved before the validate-only branch so the request can name its target,
    and a bad reference is now reported the way every other `--flow` form
    already reports it.
- `rdetoolkit.cli.run_cmd.validate_only` now takes the resolved flow as its first
  argument, and `rdetoolkit.runner.finalize.write_run_report` is new (both
  internal APIs).

#### Added

- **`TC-UM-MDT-FLOW-SIGTERM` and `TC-UM-MDT-CB-ENTRY-SIGTERM`** — the last xfail
  seat of the unified matrix is now two real tests. A two-tile MultiDataTile run
  is terminated while tile 1 executes; both entry points flush
  `RunReport(status="failed", error.code=3004, error.name="RunInterrupted")`,
  write `job.failed` with `ErrorCode=3004`, emit `run.completed{failed}`, and
  keep tile 0's artifacts. v1 installed no handler at all, so a terminated v1 run
  left no `job.failed` and no record of its progress — this is an intentional
  improvement, not a parity claim.
- `tests/v2/contract/entry_observation.py` — the public-entry subprocess worker
  and its observation normalizers.

#### Intentional divergences from v1

| Case | v1 | Unified entry point |
|---|---|---|
| `invoice.schema.json` invalid **and** the callback also raises | the callback's `ErrorCode` (v1 validated only *after* the callback ran) | `ErrorCode=4001` with the schema reason; **the callback is never invoked** |
| invoice violates its schema | mode-specific code, callback already run in 3 of 5 modes, full tile tree on disk | `ErrorCode=4001`, callback never run, **nothing built** — the output tree is a strict subset of v1's |
| SIGTERM during a run | process dies; no `job.failed`, no report | `3004 RunInterrupted` flushed to `job.failed` and the RunReport; return code 0 from `Runner.run`, 1 from the public entry point |
| `rdetoolkit run <target>` exit code | no `run` CLI existed in v1 | uniform 0/1/2/3 |

The first two are the same front-loaded-validation decision contracts.md §I6-0
already recorded for the flow and `CB-V2` entry points; J2 extends it to the
public API. One `tests/` root cell pinned v1's stage order for that input and was
updated accordingly, under an explicit exception, to assert the published
contract instead (`ErrorCode=4001`, callback not invoked, `SystemExit(1)`).

Full contract text, including the authoritative D1–D8 divergence table and the
Phase K deletion list: `local/develop/v2/merge_v1/contracts.md` §J2.

### Session J1 (Phase J / I8: the v1 callback becomes observable)

Mostly an observability session: no artifact file changes, no exit code changes,
and `schema_version` stays `"2"`. **One published value does change** — a callback
that raises something other than `StructuredError` now reports catalog code
`3001`; see "Intentional divergence" below.

#### Added

- **A v1 dataset callback now produces the same execution history a `@flow`
  produces.** `LegacyCallbackInvoker.invoke` runs the callback inside the same
  `CallLogRecorder` context `run_tile` builds — with the callback's own flow id
  pushed on the flow stack — so every `@node` the callback calls is recorded in
  the tile's call log, bridged to `node.started`/`node.completed`/`node.failed`
  events, and carried on `ExecutionResult.call_records`. `rdetoolkit graph`,
  `report show` and `repro export` are therefore as useful to a v1 callback user
  as to a flow user (ADR-023 decision 5, Design §3.4 addendum). Work inside the
  callback that is not a `@node` call stays unrecorded, which is structural.
- **`rdetoolkit.core.flow.push_flow(flow_id)`** — the single context manager that
  writes the flow stack. `@flow` and the v1 callback adapter share it.
- **`rdetoolkit.core.flow.derive_flow_id(fn)`** and
  **`rdetoolkit.compat.v1.callback.callback_flow_id(callback)`** — the single
  derivation for a run's `flow_id`.

#### Changed

- **`RunReport.flow_id` honours an explicit `@flow(id=...)`.** It used to be
  recomputed as `module.qualname`, which disagreed with the `FlowSpec.id` that
  the flow stack records in `NodeCallRecord.parent_flow`. The contract is now
  stated as an invariant: **every record's `parent_flow` equals its run's
  `flow_id`**, on the flow *and* the callback entry point. A flow without an
  explicit id, a plain function and a template wrapper are unaffected —
  `module.qualname` is still what they report.
- **The callback-free sentinel is dotted**: `rdetoolkit.compat.v1.callback.none`
  (was the colon-separated spelling). Colon-separated names belong to
  `FlowSpec.source_location`, not to identifiers. Not pinned by any test before
  this session.
- **A failing callback tile keeps its call log.** The adapter now raises
  `TileExecutionError` carrying the records observed before the failure, exactly
  as `run_tile` does, instead of letting the exception propagate bare. The
  original exception remains the `__cause__`, so an interruption keeps catalog
  code `3004`. The failed iteration additionally gains `error.call_id` and a
  `stacktrace` — both additive inside schema `"2"`, and both closer to what v1
  recorded.
- **`LegacyCallbackInvoker.invoke` uses its `config` argument.** The recorder's
  `provenance.repr_head` / `repr_head_len` / `execution.type_check` now come from
  the effective run configuration; the parameter used to be discarded.

#### Intentional divergence — how a failing callback is reported

| Callback raises | Pre-J1 v2 | Post-J1 v2 | v1 (`workflows._run_legacy`) |
|---|---|---|---|
| `StructuredError(msg, ecode=999)` | `999` + `msg` verbatim | **unchanged**: `999` + `msg` verbatim | `999` + `msg` verbatim |
| `ValueError("boom")` | `3001` + `"boom"` (bare `str(exc)`) | **`3001` + the E3001 catalogue message**, which contains `"boom"`, plus `error.call_id` | `999` + `"Unexpected error in Invoice mode: boom"` |

- The `StructuredError` passthrough (§I6-0) is **untouched**: `ecode`/`emsg` still
  reach `job.failed`, `RunReport.error` and `to_legacy_statuses()` verbatim. All 15
  CB-V2 cells and the 5 USERERR cells stay GREEN unmodified.
- The plain-exception row is the one change, and it is deliberate: the callback
  path now fails through the same `TileExecutionError` → `_failed_error` route a
  `@flow` fails through, so the two entry points report an uncatalogued user
  exception identically. It matched neither pre-J1 v2 nor v1 before, and no frozen
  cell covered it. It is now pinned on both sides — `TC-J1-CBP-EV-010` (the v2
  contract) and `TC-J1-CBP-EV-011` (a live v1 oracle asserting the divergence
  exactly), so it is a checked contract rather than unnoticed drift. Session J2
  extends this table when the public `workflows.run` entry is unified.

#### Tests

- `TC-UM-{INV,XLS,MDT,RDF,SMT}-CB-OBS` are real parity cells (xfail **6 → 1**;
  only `TC-UM-MDT-FLOW-SIGTERM` remains, for Session J2). Each runs one mode
  fixture through both entry points and compares contract-matrix columns 6/7/8/12
  after normalization. A negative-control cell reinstates the pre-J1
  recorder-less invoker and proves the columns collapse without the change;
  removing the recorder from the production adapter was separately measured to
  turn all five cells RED.
- New: `tests/v2/core/test_flow_id_derivation_j1.py`,
  `tests/v2/compat/test_callback_provenance_j1.py`,
  `tests/v2/contract/provenance_parity.py` (normalizers, written for reuse by
  Session J2's CB-ENTRY cells) and
  `tests/v2/contract/test_provenance_parity_helpers_j1.py`, which pins what those
  normalizers do and do **not** drop — `report_shape` is a blacklist over
  `to_dict()`, so run-level `error` and per-iteration `error`/`stacktrace` are
  compared, which matters only once J2 reuses it on failure paths.
- `contract_matrix.md` open item **#3** (v1-path Events/Provenance expectations)
  is closed; see `merge_v1/contracts.md` §J1.

### Session J0 (Phase J groundwork: the legacy loop goes private)

Behaviour-preserving session. The public `workflows.run` contract is byte-for-byte
unchanged; Session J2 is what unifies it onto the Runner.

#### Changed

- **`workflows.run`'s v1 orchestration loop moved verbatim into the private
  `workflows._run_legacy(custom_dataset_function, config)`.** The public v1
  branch is now a single delegating call. This is a pure move: statement order,
  local names and the coverage pragma travel with the body, `_process_mode` and
  the five `*_mode_process` shims stay in place, and the entry point's return
  value, exceptions and absence of a DeprecationWarning are unchanged
  (`TC-DISPATCH-001..006` and the whole v1 test suite stay GREEN untouched).
  The v1 loop is kept alive on purpose: the dynamic oracles that still compare
  v2 against a real v1 run now reach it through `_run_legacy`, and Phase K
  deletes the function together with those oracles.
- **Every dynamic v1 oracle under `tests/v2/` calls `_run_legacy`** — the frozen
  fixture generator's worker, the directory-tree goldens, the e2e goldens and the
  rdeformat / smarttable / stage-order / EarlyExit workers. The switch is
  import-line-only, so observations are bit-identical and
  `tests/v2/contract/fixtures/_generate.py --check` stays clean. Calls that
  exercise the public entry as the *subject under test* are unchanged.
- **`Runner.run` creates `<data root>/temp` before it parses any input**, after
  `resolve_mode` and before `pre_validate`, mirroring v1's
  `check_files_result` (`StorageDir.get_specific_outputdir(True, "temp")` runs
  before any input checker). A run rejected before parsing therefore publishes
  the same directory tree v1 published: the Session I6-B seats
  `TC-I6-B-EV-025/026/027` and `TC-I6-B-EV-034` now assert a symmetric
  difference of `∅` instead of `{"data/temp/"}`. The directory follows the run's
  data root, so an alias-flat project gets `<root>/temp`. No frozen fixture
  changed — they already carried `data/temp/`.

#### Fixed

- **`Runner._apply_request_root` now drops the cached data root.** The
  one-run-one-data-root answer (§I-REVIEW-A ruling 1) was cached but survived a
  request-root rebase, so a Runner driven through the step-by-step API
  (`load_config`, then a root change, then `pre_validate`) kept resolving
  against the *previous* root. `Runner.run` re-resolved immediately after
  applying the request root, which is why no production path was affected.
  (`local/develop/v2/merge_v1/contracts.md` §I-REVIEW-A debt 4.)
- **A golden directory-tree test had stopped being a golden test.**
  `tests/v2/golden/test_dir_tree_parity.py`'s ExcelInvoice cell (TC-GOLD-002)
  replaces the module-global `v1_run` with a directory-contract stub and never
  restored it, so TC-GOLD-003 (MultiDataTile) ran that stub instead of v1 and
  passed while comparing v2 against v2. An autouse fixture now scopes the
  substitution to the cell that installs it, and TC-GOLD-003 executes the real v1
  loop again (verified: the MultiDataTile case produces
  `data/logs/rdesys_*.log` and per-tile `raw/` copies, neither of which the stub
  can create). Pre-existing since Session B2; tests only, no production code.

#### Note for maintainers

Reserved seats are unchanged at **6 xfail** (`TC-UM-MDT-FLOW-SIGTERM` plus the
five `TC-UM-*-CB-OBS`) and **5 skip**; RunReport `schema_version` stays `"2"`.
`_run_legacy` is private and must not be re-exported: after Session J2 it is
reachable only from the dynamic oracles, and Phase K removes both.

### Session I-REVIEW-B (PR #539 review response: contracts & tests)

Test-and-contract response to review findings F4, F5 and F7. No
`src/rdetoolkit` file changes in this session; the behavior described below
already existed and is now protected by tests that can fail.

#### Added

- **Artifact content is part of parity.** The contract observation gained an
  `artifact_sha256` key covering every run-produced non-raw file —
  `meta/`, `structured/`, `thumbnail/`, `main_image/`, `other_image/`,
  `attachment/`, `temp/` and `job.failed` — and it is the fourth
  `observe.PARITY_KEYS` entry. Writing `b"broken"` into a correctly named
  `data/thumbnail/1.jpg` passed "full artifact parity" before; it is now
  detected by **every comparison against a live v1 oracle** (the mode
  compatibility, RDEFormat invoice-stage, SmartTable `save_table_file` and all
  six multi-tile policy cells). The cells that compare against the **frozen**
  corpus start enforcing it when the snapshots are re-frozen — see the
  maintainers' note below.
- **`TC-UM-*-CB-V2-{OK,USERERR,VALERR}` (15 cells).** The v1 dataset callback is
  executed through `Runner.run(RunRequest(target=LegacyCallbackTarget(...)))` —
  i.e. the unified Runner driving `LegacyCallbackInvoker` — and compared with
  the same frozen v1 observation as the existing `CB` cells, which stay as pins
  of the oracle. Plus a dynamic SmartTable row-material comparison against a
  live v1 run, a unified-signature cell, and a cell proving that the v1 `Config`
  object (not a mapping of the same switches) is what seeds the fail-fast
  policy.
- **Six multi-tile error-policy cells** replace the `pytest.fail()` seats.
  Each runs a three-tile family whose tile 1 raises `StructuredError(999)`.
  The `FAIL-FAST` cells and the MultiDataTile `CONTINUE-PARTIAL` cell are
  compared against a live v1 oracle on tree, raw, artifact content, invoices
  and `job.failed`; ExcelInvoice and SmartTable `CONTINUE-PARTIAL` are stated as
  a v2-only contract because v1 honors `ignore_errors` in MultiDataTile alone.
  Reserved xfail seats drop from 12 to 6 (SIGTERM 1 + callback observability 5).

#### Changed

- Thumbnail and main-image **bytes** are now compared. The former exclusion
  assumed an image-library re-encode; both v1 `ThumbnailGenerator` and v2
  `ImageArtifactService` call `img2thumb.copy_images_to_thumbnail`, which is a
  `shutil.copy`, so the digests are environment-independent.
- Contract snapshot regeneration covers every mode again. Session H4 had
  narrowed write mode to the SmartTable subset for a PII re-freeze; the
  PII guarantee is enforced by the owner-value scan, not by that filter.
- `tests/v2/modes/canary_support.py` replaces the per-mode canary harness
  boilerplate (Session I-REVIEW-A debt 1).

#### Fixed

- **Observation classification no longer depends on where a run lives.** Both
  digest walkers tested the absolute path for `raw`/`logs`/`inputdata`
  components, so a project checked out below a directory with one of those
  names was observed incorrectly — and silently, because v1 and v2 agreed on
  the same wrong answer. Classification now looks only below the data root.
  This is the ancestor-sensitivity class reported as R1 for RDEFormat.
  The 21 frozen `raw_sha256` observations are unchanged by the fix.

#### Note for maintainers

The 21 snapshots under `tests/v2/contract/fixtures/expected/**` were re-frozen
on a clean tree in a separate commit (two-commit ritual, see
`merge_v1/contracts.md` §I-REVIEW-B); the only delta was the added
`artifact_sha256` key plus the provenance stamp. `observe.PENDING_FREEZE_KEYS`
is empty again, so every frozen cell -- not only the live-oracle cells --
now compares artifact contents. Keep the tuple empty unless a future session
adds another observation key; list the key there only between the generator
change and its re-freeze.

### Session I-REVIEW-A (PR #539 review response)

Core response to the two independent PR #539 reviews. Every item below is
backed by a regression test that reproduces the reviewers' counterexample.

#### Fixed

- **One data root per run.** `Runner.run` resolves the data root once, before
  anything is created, and every consumer (config discovery, tile iteration,
  invoice service, callback adapter, validation, aggregator, finalizer) uses
  that answer. An alias-flat root no longer splits a single run between
  `<root>/invoice` and `<root>/data/raw`.
- **SmartTable callback material is run-private.** The process-global row-data
  dictionary is removed; the row a v1 callback receives now travels by value
  from tile preparation to the invoker, so a second Runner on the same root
  cannot erase it.
- **A stale `data/temp/invoice_org.json` is ignored.** The run-level
  `invoice_org` is decided once, by v1's own mode rule, instead of by the
  presence of a backup file; the structured export, `${invoice:...}` resolution
  and the callback's `invoice_org` all follow that decision.
- **Configuration shipped in `data/tasksupport` is honored.** v2 discovery now
  falls back to `data/tasksupport/{rdeconfig.yaml,rdeconfig.yml,pyproject.toml}`,
  read through the v1 loader. A configuration discovered there also adopts v1's
  `fail_fast` error policy unless it sets `multidata_tile.ignore_errors`. All
  five real-canary families now reach full artifact parity through production
  discovery with no configuration overrides.
- **Mode-specific artifact order is preserved.** MultiDataTile and ExcelInvoice
  expand magic variables before the thumbnail and structured stages, as their v1
  pipelines do, so a tile whose magic expansion fails no longer leaves a
  `structured/invoice.json` v1 never wrote. The reverse direction is pinned as
  well: when the structured export fails after the flow, those modes already
  carry the expanded magic variable in the tile invoice, while invoice mode
  (structured first) still carries the template — both compared with a live v1 run.
- **SmartTable EarlyExit validates before completing.** A pre-completed tile is
  validated before it is recorded, so a broken tile invoice or metadata aborts a
  fail-fast run without executing any user flow, exactly as v1 does.
- **RDEFormat classifies inputs relative to the data root.** A project stored
  below a directory named `raw`, `meta`, `structured` or `main_image` no longer
  misplaces its structured and metadata artifacts; each layout is compared with
  a live v1 run on the same layout.
- **The public entry points follow the resolved data root.**
  `workflows.run(flow=...)` and `rdetoolkit run --validate-only` derived it from
  a hardcoded `<root>/data`. On an alias-flat project the flow entry therefore
  processed zero input files and still reported success, and `--validate-only`
  resolved the mode against a directory that does not exist. The v1
  `custom_dataset_function` path is unchanged.

#### Changed

- `ModeHandler` is now the minimum protocol (`kind`, `create_tiles`). The two
  artifact capabilities are separate, runtime-checkable protocols,
  `RawCopyStrategyProvider` and `ArtifactStageProvider`, exported from
  `rdetoolkit.modes`. A handler implementing only the minimum is accepted by
  both the runtime and a type checker.
- `ModeHandler.invoice_stage_steps` (a `frozenset`) is replaced by
  `artifact_stage_order`, which returns an ordered tuple.
- `InvoiceService.apply_config(steps=...)` is replaced by
  `InvoiceService.apply_step(step, ...)`; the caller owns the order.
- `RawCopyStrategy.copy` takes a `data_root` argument.
- `runner.finalize.finalize` and `RunFinalizer` take `data_root` instead of
  `root`; `runner.iterator.iterate_tiles` takes `data_root` as its fourth
  argument and derives the tile invoice/tasksupport inputs from it.

## 2.0.0a1 — 2026-07-14

This alpha is the Phase F feature baseline. It keeps the current dual-entry
runtime as a canary and rollback point while unified-runner work continues;
the public v2 result model is `RunReport`.

The release is identified by the git tag `v2.0.0a1`, while the in-code version
remains `2.0.0` for now because the v1 ExcelInvoice template embeds a version
whose format contract accepts only stable `X.Y.Z`. Relaxing that contract will
ship in an independent PR to `main` before the first release candidate.

### Added

- Eager `@node` and `@flow` execution with runtime call-log recording and
  post-run call-sequence reports.
- RDE Runner lifecycle, five registration modes, validation, iteration error
  policies, Events, `RunReport`, `job.failed`, report/graph/repro commands, and
  testing fixtures.
- Fifteen canonical builtin nodes for input, structured output, metadata,
  images, and plots.
- `ProcessingTemplate`, required slots, template discovery, `templates`
  commands, and `init --processing-template` skeleton generation.
- Declarative plugin discovery for node sets, format handlers, and processing
  templates; `formats list` and `nodes list --plugin`.
- Dry-run-first `migrate check` / `migrate apply` and the level-3
  `rdetoolkit.testing.run_flow` helper.
- Generated error-catalog documentation, an executed progressive tutorial,
  and a provisional v1-to-v2 migration guide.

### Compatibility notes

- v2 flow executions return `RunReport`.
- `on_iteration_error` defaults to `continue`; select `fail_fast` explicitly
  when immediate termination is required.
- Runtime unification and final compatibility commitments are scheduled after
  this alpha and before the release candidate.

### Changed — migration protocol alignment

The unreleased pre-v2.1 protocol surface was replaced by the migration-only
contracts in Design Appendix M:

- Removed `DataValidator`, `NodeRunner`, and `FormatHandler`.
- Changed `FileReader.read` from `read(path: str) -> bytes` to the canonical
  `InputPaths -> tuple[Metadata, DataFrame]` contract.
- Changed `MetadataExtractor.extract` from a bytes/dict placeholder to the
  canonical `(DataFrame, InvoiceData) -> Metadata` contract.
- Added `DataProcessor`, `ResultWriter`, and `Visualizer`.

These protocols are migration aids only. New code should use processing
templates (Design §5.2) or plain node/flow functions (Design §3).

### Added — plugin discovery and migration application

- Added declarative discovery for plugin-provided nodes, format handlers, and
  processing templates, with provenance-aware inspection commands and
  warn-and-skip handling for broken third-party entry points.
- Added `formats list`, `nodes list --plugin`, and automatic plugin discovery
  for `templates list`; Runner lifecycle extension points remain intentionally
  unavailable (Design §5.3).
- Completed the level-3 `testing.run_flow` contract for function and template
  targets, including recursive fixture trees (Design §13).
- Added dry-run-first `migrate apply`, external-only output, explicit TODO
  markers for unresolved constructs, and a five-template corpus demonstrating
  the ADR-021 80% executable-conversion condition.

### Fixed — Phase F review remediation

- Made rich-rendered `init --help` assertions robust to ANSI styling and line
  wrapping in color-enabled CI environments.
- Prevented `init --processing-template` from overwriting generated files
  unless the user explicitly supplies `--force`.
- Restricted template execution to registered depth-2 concrete classes and
  registered inherited default hooks under each concrete class's node id.
- Derived plugin node/template provenance from loaded provider objects so
  discovery remains correct after pre-import.
- Read `migrate apply` inputs with their PEP 263 declared encoding and report
  malformed files without aborting sibling conversions.

### Added — Phase G unified-runner contracts

- Added the seven v1 artifact-behavior settings to strict `RdeConfig` with
  v1-identical defaults, including a dedicated `smarttable` section.
- Added immutable `FlowTarget`, `LegacyCallbackTarget`, and `RunRequest`
  boundary types plus entry-point normalization using catalog error 1001.
- Fixed the Phase H contracts for legacy config normalization and explicit
  `RunReport.to_legacy_statuses()` conversion against frozen v1 fixtures.

### Fixed — Phase G contract review remediation

- Made flat-layout ExcelInvoice backup root-relative and independent of the
  process working directory, with the same parsed JSON content as its source.
- Recreated Git-unrepresentable empty staging directories during oracle-case
  materialization and covered fresh-checkout behavior with a regression test.
- Strengthened all 16 frozen v1 observations with parsed invoice-backup content
  and complete normalized `job.failed` text.
- Normalized the order-dependent RDEFormat status-target subdirectory while
  retaining each deterministic `data/temp/NNNN` tile prefix.

### Changed — Phase H Runner lifecycle completion

- Completed source invoice pre-validation and the completed-tile output sweep
  by delegating to the existing `invoice_validate` and `metadata_validate`
  domain functions. Missing metadata remains an optional, v1-compatible skip.
- Defined output-validation failures as run-level failures: an invalid
  completed invoice now produces catalog code 4001 and `job.failed`; artifacts
  left by failed iterations are excluded from the sweep.
- Split execution planning, tile execution, flow invocation, and finalization
  into `RunPlanner`, `TileExecutor`, `FlowInvoker`, and `RunFinalizer` while
  preserving the six public `Runner` lifecycle step methods.
- Recorded the executing `git describe --always --dirty` revision in generated
  snapshots and added non-failing provenance warnings plus deterministic input
  drift checks; XLSX drift is compared semantically because workbook metadata
  bytes are nondeterministic.

### Changed — Phase H cleanup

- Removed the unused `RunAggregator.record_failure()` method; Runner failure
  paths already record canonical failed `ExecutionResult` instances.

### Added — Phase H request and configuration normalization

- Relocated the unchanged v1 `rdetoolkit.config` module into a compatible
  package and added strict v1/v2 `ConfigNormalizer` conversion.
- Added the total `RunReport.to_legacy_statuses()` compatibility conversion,
  including a defined status representation for failed runs where v1 exited
  without returning a value.
- Routed v2 flow execution through `RunRequest`, moved ProcessingTemplate
  conversion to request normalization, and kept the v1 callback branch intact.

### Added — Phase H common domain services and concurrent Runner support

- Added path-based `InvoiceService`, `RawArtifactService`,
  `ImageArtifactService`, `OutputLayoutResolver`, `InputValidator`, and
  deterministic `IterationFactory` services, consuming all seven canonical v1
  artifact settings without routing through legacy mode processors.
- Replaced cwd-relative invoice backup with one explicit-root implementation
  and replaced process-wide SmartTable cache clearing with targeted per-root
  invalidation owned by the Runner's invoice service.
- Added two-thread, distinct-root acceptance coverage across all five modes;
  output snapshots, invoice content, and primary RunReport fields match an
  isolated execution.
- Deferred live per-tile wiring of `RawArtifactService` and
  `ImageArtifactService` to Phase I I5/I6 so Phase H does not change existing
  output trees or frozen contracts.

### Fixed — Phase H PR #521 blocker remediation

- Made failed-run finalization resolve both project-root and already-flat
  `data` layouts before writing the absolute `job.failed` path, while retaining
  the unchanged v1 writer and file format.
- Replaced identity serialization in `RunReport.to_legacy_statuses()` with a
  total conversion from primary `RunAggregator` iteration results. Tile
  results now retain title, target, and stacktrace at the execution boundary.
- Bumped `RunReport.schema_version` from `"1"` to `"2"` because the serialized
  iteration schema adds `title`, `target`, and `stacktrace`. Consumers that
  read only existing primary fields remain compatible; schema-aware consumers
  must accept version 2. `rdetoolkit report show` now reads the current schema
  constant instead of hardcoding an older version.
- Classified explicit v1 `Config` instances with `origin="v1"` and preserved
  catalogued `RdeConfigError(1002)` failures instead of exposing Pydantic
  `ValidationError` causes.
- Separated business-lifecycle failure handling from the exactly-once
  finalization boundary. Finalization I/O failures now surface as catalogued
  `RdeInternalError(5001)` and never trigger a second finalize attempt.
- Enabled branch coverage and added focused rejection, interruption, path,
  artifact-filter, directory-copy, copy-failure, and disabled-image tests for
  new Phase H modules.
- Corrected legacy status identities to the v1-observed four-digit tile index
  (`0000`, `0001`, ...), kept run-level UUIDs out of every compatibility
  status, and preserved those deterministic values during fixture freezing.
- Unified RunReport and `job.failed` placement through the four-tier data-root
  resolver: explicit `data`, existing nested `data`, marker-identified alias
  flat root, then a bare project root's future `data` child.
- Added CI enforcement for 95% branch coverage on the six reviewed Phase H
  modules at the end of the existing Python 3.12 module run. Focused tox
  invocations skip the scoped gates while retaining the global 80% policy.

### Changed — Phase I core mode seam

- Added the narrow `ModeHandler` planning protocol and mode registry. The
  planner delegates tile-plan creation to registered handlers while retaining
  its unchanged legacy iterator fallback until per-mode migration in I5/I6.
- Added optional, default-off per-tile `RawArtifactService` and
  `ImageArtifactService` injection to `TileExecutor`; injected services run
  only after completed tile execution, so existing output trees remain
  unchanged.
- Removed the test-only `backup_invoice_json_files` re-export from the planner
  and strengthened the ExcelInvoice backup guard at the direct
  `InvoiceService.backup` boundary.
- Kept RunReport data-root handling unchanged in this session because the
  I0.4 symmetry fix was already completed during Phase H review remediation.

### Added — Phase I walking skeleton (five modes, two entry points)

- Added thin `ModeHandler` implementations for invoice, ExcelInvoice,
  MultiDataTile, RDEFormat, and SmartTable, plus the explicit
  `modes.install.install_default_handlers()` registration the Runner performs
  while it is constructed. Registration is never an import side effect, so the
  planner fallback stays reachable. The handlers delegate to one shared tile
  builder, so the planned tiles are identical to the pre-handler Runner in
  every mode; mode-specific behavior arrives in I6.
- Added the minimal v1 callback adapter `compat/v1/callback.py`
  (`LegacyCallbackInvoker`, `to_legacy_dataset_paths`,
  `accepts_unified_argument`). It only converts arguments and calls the user
  callback, porting the v1 `DatasetRunner` signature rules including the
  guarded fallback for undecidable signatures. Call-log semantics for this
  entry point remain Session I8 work.
- Added the Runner-side `InvokerRegistry` that selects the flow or legacy
  adapter for a normalized target, and removed the placeholder `TypeError`
  that rejected `LegacyCallbackTarget` at the Runner entrance. `workflows.run`
  is unchanged: the public v1 entry point still uses the v1 code path.
- `Runner.iterate` now accepts a normalized execution target (a bare flow
  callable is still accepted and wrapped), and a callback-free legacy run
  reports the stable flow id `rdetoolkit.compat.v1.callback:none`.
- Added `modes.registry.clear()` so a caller can return to the
  pre-installation state without reaching into registry internals.

### Fixed — Phase I unified flow error translation

- Fixed the loss of raised error codes on the v2 Runner path. A
  `StructuredError` carries `emsg` / `ecode`, not `message` / `code`, so the
  tile, run-level, and finalize translators all silently rewrote it as 3001
  `NodeExecutionFailed`. Its `ecode` and `emsg` now reach `RunReport.error` and
  `job.failed` verbatim, restoring the v1 Tier 1 contract (Design §6.3).
  Catalog substitution still applies to everything else: a plain exception is
  3001, an `RdeError` keeps its own code, and an off-catalog code that is not a
  passthrough record is still replaced in `finalize`. No `RunReport.error`
  field was added, so `schema_version` remains `"2"`.
- Added `runner.finalize.structured_error_record()` as the single owner of that
  rule, used by the tile executor, the lifecycle failure path, and the
  `job.failed` writer. The passthrough covers every `StructuredError` a v2
  domain error has not already wrapped — framework-raised ones included, since
  v1 `catch_exception_with_message` publishes those verbatim as well — while
  validation stays 4001/4002/4003. At the tile boundary only
  `code`/`name`/`message`/`remediation` are replaced, so recorder context such
  as `call_id` still identifies the failing call.
- Contracted the v1-to-v2 error mapping for all five modes as
  `tests/v2/contract/flow_error_table.py` and contracts.md §I6-0. Validation
  failures keep the v2 catalog codes (4001 for every mode's invalid source
  invoice) rather than v1's mode-specific 999 / 1, because v2 validates the
  source invoice before the flow runs. The ten TC-UM FLOW-USERERR /
  FLOW-VALERR seats now assert that table instead of being placeholders;
  twelve Phase J seats (policy, SIGTERM, callback observability) stay xfail.

### Changed — Phase I artifact publication is wired

- The Runner now injects `RawArtifactService` and `ImageArtifactService` into
  its tile executor by default, so `save_raw`, `save_nonshared_raw`, and
  `save_thumbnail_image` finally take effect on the v2 path. The services read
  those settings themselves, so configuration — not construction — decides
  whether a completed tile publishes anything. Failed tiles publish nothing,
  and a caller-supplied executor is never overridden.

### Added — Phase I output-tree parity foundation (Session I6-1)

- Every tile now owns the same **twelve** directories as v1, adding `temp/` and
  `invoice_patch/`. `TileOutputPaths` carries them and the iterator creates
  them; `OutputContext` still exposes ten fields, so the directories are a
  contract while the public output API is unchanged (Design §6.3 addendum).
- The tile executor gained an artifact stage split around the flow, matching
  every v1 pipeline: the raw/nonshared copy runs **before** the flow (v1's
  FileCopier precedes DatasetRunner), while thumbnail,
  `structured/invoice.json`, magic variable and the feature description update
  run after it and only for completed tiles. Each step keeps its v1 config
  gate. `InvoiceService.apply_config` — previously never called — is now the
  production path for the last three, and it receives the whole v1
  `RdeDatasetPaths` bundle so `${invoice:...}` and `${metadata:...}` resolve
  the way v1's VariableApplier resolves them.
- A tile whose flow fails therefore keeps the raw copies v1 would have made,
  which is what the frozen `usererr` observations record.
- The run-level invoice backup now happens after the input checker has parsed,
  as in v1 (`backup_invoice_json_files` runs after `check_files`). With the
  unpack root at `data/temp`, backing up earlier made the RDEFormat checker
  ingest `data/temp/invoice_org.json` as raw data.
- The structured invoice copy now takes the run-level `invoice_org`, matching
  v1's `StructuredInvoiceSaver`. Copying the tile invoice would have published
  magic-variable substitutions that v1 never writes to `structured/`.
- Artifact stages run outside the flow invocation and are attributed
  separately: raw/nonshared and thumbnail failures are the new **3005
  `ArtifactPublicationFailed`**, invoice-stage failures are the new **3006
  `InvoiceArtifactFailed`**, and a `StructuredError` raised by the invoice
  stage keeps its v1 `ecode`/`emsg` (Session I6-0 passthrough). None of them is
  reported as 3001 `NodeExecutionFailed`, because the flow already succeeded.
  A failed post-invoke stage keeps the tile's call log and stack trace.
- `ModeHandler` gained two optional seams, `raw_copy_strategy(plan)` and
  `invoice_stage_steps(plan)`. All five built-in handlers return `None` from
  both; Session I6-A uses them for the RDEFormat copy semantics and for the
  fact that v1's RDEFormat pipeline runs neither StructuredInvoiceSaver nor
  VariableApplier.
- Installing the built-in mode handlers no longer overwrites a handler the
  caller registered before constructing a Runner.
- The tile iterator forwards the effective configuration to the legacy input
  checkers, so `smarttable.save_table_file` is reachable on the v2 path. The
  default (`False`) reproduces the previous tile layout exactly.
- v1 callbacks now receive real `temp`, `invoice_patch`, `smarttable_rowfile`
  and `smarttable_row_data` values (Session I5 left all four `None`), and
  `invoice_org` is resolved run-level so divided tiles stop looking for a
  backup inside `divided/NNNN/temp/`.
- `tests/v2/contract/observe.py` observes a v2 run through the frozen
  `_generate` walkers, and the `invoice`, `multidatatile`, `excelinvoice` and
  `smarttable` FLOW-OK matrix cells now compare the complete artifact
  observation — output tree (excluding the contents of `data/logs/`),
  `raw_sha256`, and written invoices — with the frozen v1 snapshot. Only
  `rdeformat` keeps the narrower comparison, until Session I6-A ports the
  RDEFormat copy semantics.

### Added — Phase H real-canary compatibility protection

- Added permanent import and minimal-behavior coverage for the maintained v1
  Tier 1 public API, including an explicit compatibility pin for
  `rdetoolkit.core.detect_encoding`.
- Imported representative real inputs for invoice, ExcelInvoice,
  MultiDataTile, RDEFormat, and SmartTable without copying canary program code
  or dependency environments.
- Added a repository-independent assembly helper for Phase K v1↔v2 canary
  comparisons. MultiDataTile combines the shared schema and metadata support
  with its mode-specific `rdeconfig.yaml` overlay.
- Added a deterministic canary-import sanitization boundary. ExcelInvoice user
  names become `RDE,User01` through `RDE,User04`; user IDs and invoice owner IDs
  become synthetic 56-digit values ending in `1` through `4`; sample owner IDs
  use the non-colliding value ending in `5`. The sanitizer edits OOXML members
  surgically to retain formulas and cached values, removes personal workbook
  metadata, and is byte-idempotent after the first import.
- Froze five additional OK-only v1 observations under `expected/canary` through
  the canonical normalization and provenance path. The G1 SmartTable input and
  affected observations use the same synthetic owner-ID policy; this is the
  sole intentional update to the original 16 synthetic G1 observations.

#### Existing-test UPDATE table

| Test seat | Previous expectation | Strengthened expectation and reason |
| --- | --- | --- |
| `test_finalize.py` TC-FIN-006 | v1 writer received only code/message | writer must also receive the resolved absolute root-owned filename (F1) |
| `test_legacy_statuses_contract.py` TC-EP-G2-301..315 | expected legacy payload was injected into `RunReport.iterations` | independent frozen invoices/output inventory produce real `ExecutionResult` → `RunAggregator` output before exact legacy comparison (F2; removes tautology) |
| `test_aggregator.py` TC-AGG-001 | five-field iteration summary | summary explicitly retains compatibility title/target/stacktrace (F2 schema 2) |
| `test_iteration_streaming.py` TC-D2R-F5 | five-field canonical summary | serialized iteration schema 2 includes the three explicit compatibility inputs (F2) |
| `test_execute.py` TC-EXEC-001 | six-field `ExecutionResult` | execution result explicitly carries title/target/stacktrace while they are available (F2) |
| `test_run_report.py` TC-EP-001/002 | schema version 1 | schema version 2 is asserted after the serialized iteration change (F2) |
| `test_run_flow.py` TC-E2E-004 | schema version 1 | end-to-end report asserts schema version 2 (F2) |
| `test_event_schema.py` TC-EVENT-022 helper/assertion | schema version 1 | schema-aware serialization seat asserts version 2 (F2) |
| `test_config_loader.py` TC-CFG-005/006 | raw Pydantic `ValidationError` | public `RdeConfigError` with integer code 1002 (F4 contract strengthening) |
| `test_rdeconfig_v1_keys.py` TC-EP-G2-005 | direct model `ValidationError` | public loader rejects every strict-section unknown key with `RdeConfigError(1002)` (F4) |
| `test_cli_report.py` TC-CLI-REPORT-EP-003 fixture | version-1 report was current | version-2 report is current and must not emit an unknown-schema warning (F2 consumer compatibility) |
| `test_legacy_statuses_contract.py` TC-EP-G2-301..315 | run-level placeholder could mask tile identity | fixed run UUID is deliberately distinct; frozen four-digit tile IDs must match and never expose the UUID (A/E) |
| `test_legacy_statuses_contract.py` TC-EP/BV-HR2-AE-001 | no production-path multi-tile identity regression | real `Runner.run` with two tiles yields `0000` and `0001` while retaining its separate UUID (A/E) |
| `test_fixture_generator.py` TC-HR2-E-001 | every `run_id` key normalized to one placeholder | deterministic legacy tile IDs survive normalization and regeneration (E) |
| `test_finalize.py` TC-EP/BV-HR2-B-001 | report path covered project roots only | flat `data` root writes directly to `logs` and never creates `data/data` (B) |
| `test_paths.py` TC-EP/BV-HR2-B-002/003 | project/flat fallback was ambiguous for bare and alias roots | four resolver priorities cover explicit, nested, marker-flat, and bare-project layouts (B) |
| `test_coverage_policy.py` TC-EP/BV-HR2-C-001/002 | branch measurement enabled without scoped enforcement | existing Python 3.12 CI run enforces six independent 95% module gates and preserves focused tox use (C) |

### Added — Phase I RDEFormat copy semantics and canary parity (Session I6-A)

- `modes/rdeformat.py` now owns RDEFormat raw publication through
  `RdeFormatRawCopyStrategy`, installed on the Session I6-1
  `ModeHandler.raw_copy_strategy` seam. It reproduces v1's
  `RDEFormatFileCopier`: each raw input is copied to the tile directory named
  by the **first** matching path component, in v1's own order (`raw`,
  `main_image`, `other_image`, `meta`, `structured`, `logs`, `nonshared_raw`),
  with no `save_raw` / `save_nonshared_raw` gate and no SmartTable filtering.
  An input naming no component is copied nowhere, and an input is never
  mirrored into a second directory — both differences from the generic
  `RawArtifactService`. Directory creation stays owned by the Runner, so a
  missing destination raises catalogued `RdeExecutionError` 3001 instead of
  being papered over.
- The same handler narrows `invoice_stage_steps` to the thumbnail and
  description steps, because v1's RDEFormat pipeline
  (`processing/factories.py::RDEFormatPipelineBuilder`) contains neither
  `StructuredInvoiceSaver` nor `VariableApplier`. Of the three invoice steps
  `InvoiceService.apply_config` understands, only `description` is selected.
  RDEFormat is now the single built-in handler that overrides either seam;
  the other four still resolve to the generic service and the full invoice
  stage (this supersedes the I6-1 note that all five return `None`).
- `TC-UM-RDF-FLOW-OK` joined `_FULL_PARITY_MODES`, so **all five** matrix
  FLOW-OK cells now compare the complete frozen artifact observation — output
  tree (excluding the contents of `data/logs/`), `raw_sha256`, and written
  invoices — instead of tile counts and invoice values alone.
- New `TC-UM-*-CANARY-FLOW-OK` matrix cells run the eager v2 Runner against the
  imported real RDE canary material and compare the same full parity view with
  `expected/canary/<mode>/ok.json`. Session I6-A enables `invoice` and
  `rdeformat`; the cell body is mode-agnostic, so a mode is added by one entry
  in `_CANARY_FLOW_MODES`. Because a v2 flow entry does not discover
  `data/tasksupport/rdeconfig.yaml`, each cell hands the frozen
  `case.effective_config` to the Runner as explicit overrides, projected by the
  production `ConfigNormalizer` (`origin="v1"`) so the harness cannot invent a
  mapping of its own.
- The RDEFormat canary is the only case in either family that produces
  thumbnails: it proves `data/temp/main_image/1.jpg` reaching
  `data/main_image/1.jpg` through the new strategy and then
  `data/thumbnail/1.jpg` through the config-gated image stage. The generic
  service would have collapsed both `1.jpg` inputs into `data/raw/` and
  produced no thumbnail at all.

#### Existing-test UPDATE table

| Test seat | Previous expectation | Strengthened expectation and reason |
| --- | --- | --- |
| `test_artifact_seam_i6_1.py` TC-I6-1-EP-031 | all five built-in handlers return `None` from `raw_copy_strategy` | the four non-RDEFormat handlers return `None` **and** RDEFormat returns an `RdeFormatRawCopyStrategy` — pins which single mode owns the seam instead of asserting nobody uses it (I6-A ruling #1) |
| `test_unified_matrix.py` `_FULL_PARITY_MODES` / TC-UM-RDF-FLOW-OK | rdeformat compared tile count and invoice values only | rdeformat compares the complete frozen artifact observation, like the other four modes |

### Added — Phase I ExcelInvoice / MultiDataTile compatibility pins (Session I6-B)

- The real-canary FLOW cells for `excelinvoice` and `multidatatile` are now
  compared against `expected/canary/<mode>/ok.json` with the same full parity
  view the FLOW-OK cells use (`TC-UM-XLS-CANARY-FLOW-OK`,
  `TC-UM-MDT-CANARY-FLOW-OK`, plus the mode-owned
  `tests/v2/modes/test_{excelinvoice,multidatatile}_canary_i6_b.py`). The
  canary's effective configuration is handed to the Runner as overrides,
  projected by the production `ConfigNormalizer` with `origin="v1"`, because v2
  discovery still ignores `data/tasksupport/rdeconfig.yaml`.
- Added mode-specific compatibility coverage that runs v1 itself as a dynamic
  oracle (the same isolated worker that froze the static fixtures) instead of
  restating expectations: ExcelInvoice archive-less runs, single-group
  broadcast, one-group-per-row, group/row count mismatch, intermittent blank
  rows, and the two ways a second workbook can reach `inputdata`;
  MultiDataTile empty-`inputdata` fallback, `divided/000N` numbering, and
  ExcelInvoice file detection outranking a configured `extended_mode`.
- Pinned the ExcelInvoice workbook-identity contract observationally: v2
  re-discovers the workbook by extension from `rawfiles + inputdata`, and a
  v1-valid run can never present a competing candidate — a second
  `*_excel_invoice.xlsx` and a stray `.xlsx` are both rejected by v1 before
  selection, and an `.xlsx` arriving through the raw archive does not displace
  the `inputdata` workbook.
- Pinned the `multidata_tile.ignore_errors` <-> `execution.on_iteration_error`
  projection in both directions. The default's correctness stays open for
  Session I7 and the multi-tile policy seats stay Phase J xfails.
- No ExcelInvoice or MultiDataTile production code changed: both handlers keep
  the generic raw-copy strategy and the full invoice stage, and full parity
  holds with the Session I6-1 wiring alone.

### Added — Phase I SmartTable invoice builder and run-owned base invoice (Session I6-C)

- `modes/smarttable.py` now owns `SmartTableInvoiceBuilder`, a port of the v1
  SmartTable invoice initializer (`processing/processors/invoice.py`). The v2
  path no longer constructs a throwaway `ProcessingContext` /
  `RdeOutputResourcePath` bundle to reach a v1 processor: the merge rules
  (`basic/`, typed `custom/`, `sample/names` new-sample clearing, general and
  specific attributes, empty-cell clearing, `sample.ownerId` inheritance),
  the strict SmartTable casting rules and the `meta/` to `metadata.json`
  emission are v2 code, pinned against the v1 processor used as a test-side
  oracle (`tests/v2/modes/test_smarttable_invoice_builder_i6_c.py`, 20 merge and
  rejection scenarios plus the real canary end to end).
- The base invoice is now **run-owned**. v1 kept it in a class attribute keyed
  by the resolved source path — necessary because SmartTable tile 0 writes its
  merged invoice back over `data/invoice/invoice.json`, so later tiles must not
  re-read it — and the Runner had to evict that key at every run boundary. The
  snapshot now lives on the run's `InvoiceService`, so two runs over one root
  never share or evict each other's base invoice, and a service reused for a
  second run always re-reads the source. `SmartTableInvoiceInitializer` and its
  `_BASE_INVOICE_CACHE` are no longer referenced anywhere under
  `domain/`, `modes/`, `runner/` or `compat/`; the v1 processor and v1's own
  process-wide clear in `workflows.py` are untouched.
- `TC-UM-SMT-CANARY-FLOW-OK` joined `_CANARY_FLOW_MODES`: the imported
  battery-electrolyte SmartTable canary now reproduces the frozen v1
  observation exactly through the v2 flow entry, which is the end-to-end proof
  that the ported builder writes v1's `invoice.json` for real input.

#### Added — `smarttable.save_table_file=True` (v1 EarlyExit parity)

- `TilePlan` gained one optional, mode-owned field, `precompleted` (default
  `False`, so every existing tile is unchanged). When a mode sets it,
  `TileExecutor` publishes the tile's raw inputs and then records the iteration
  as `completed` with an empty call log — **without invoking the flow** and
  without the post-invoke invoice stage. `Runner.post_validate` still validates
  the tile, which is v1's order: `SmartTableEarlyExitProcessor` validates before
  it raises `SkipRemainingProcessorsError`. `modes/protocol.py` is unchanged.
- `SmartTableModeHandler` marks the tile whose raw input is the original
  `inputdata/smarttable_*.{xlsx,csv,tsv}` and installs an EarlyExit
  `prepare_invoice` that writes `basic.dataName = <table filename>`. The table
  copy into `raw/` + `nonshared_raw/` needs no mode-specific strategy: with
  `save_table_file` on, the generic `RawArtifactService` already keeps the
  original table and honours `save_raw` / `save_nonshared_raw`, exactly like
  v1's EarlyExit copy.
- Contract: with N rows and `save_table_file=True`, `report.iterations` has
  N + 1 entries and the flow is invoked N times, matching the v1 tile count and
  `callback_count`. Verified by running **v1 itself** in an isolated worker
  (`tests/v2/modes/test_smarttable_early_exit_i6_c.py`) and comparing
  `output_tree` (logs excluded), `raw_sha256` and `invoices`;
  `fixtures/expected/**` and `_generate.py` are untouched.

#### Existing-test UPDATE table

| Test seat | Previous expectation | Strengthened expectation and reason |
| --- | --- | --- |
| `test_smarttable_cache_isolation.py` TC-G0-CACHE-001 | probe called `build_smarttable_tile_invoice` directly and reset the v1 class cache through a fixture | probe drives `InvoiceService.prepare_tile` (the production call site) with no v1 import, and additionally asserts that **one Runner reused for two runs** reloads a changed base invoice — the property the removed process-wide eviction used to provide |
| `test_unified_matrix.py` `_CANARY_FLOW_MODES` | smarttable had no canary FLOW cell | smarttable compares the full frozen canary observation (output tree, raw digests, invoices) |

### Fixed — Phase I I6-A audit follow-up (tests only)

- The RDEFormat invoice-stage narrowing had no behavioral test: `structured`
  and `magic` are double-gated by `save_invoice_to_structured` and
  `magic_variable`, and every frozen observation was generated with both
  `False`, so removing the override changed no frozen artifact and only the two
  self-referential seam asserts noticed. `test_rdeformat_invoice_stage_i6_a.py`
  now runs v1 itself as a **dynamic oracle** with both switches `True` and
  `basic.dataName` seeded as `${filename}`, and compares it with a v2 Runner run
  over the same input (output tree minus `data/logs/`, `raw_sha256`, invoices).
  Two explicit negatives pin the consequences — no `structured/invoice.json` in
  any tile, and the `${filename}` literal surviving in every written invoice —
  and a fourth cell asserts the same two facts about the **v1 oracle run
  itself**, so the expectation is v1's and not a v2 self-portrait. Restoring
  `invoice_stage_steps -> None` turns three of the four RED. The committed
  fixture inputs are untouched: the case is materialized into a temporary root
  by the shared `_generate` assembly and patched there.
