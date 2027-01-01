---
title: Configuration file
slug: user-guide/config
sidebar:
  label: Configuration file
---

This page explains how to change the behavior of a structuring process with a configuration file. You can configure copying of raw data, thumbnail creation, the data registration mode, whether to continue when a tile fails, and more. v2 has two kinds of configuration file: the v1 format, placed in `data/tasksupport/` as in v1, and the v2 format, placed at the project root. Inside the Runner, both are converted to the same `RdeConfig`, which is passed to the flow as `config: RdeConfig`.

## The two formats

| | v1 format | v2 format |
|---|---|---|
| Location | `data/tasksupport/` | Project root (the directory where you run `main.py`) |
| File name | `rdeconfig.yaml`, `rdeconfig.yml`, `[tool.rdetoolkit]` in `pyproject.toml` | `rdeconfig.yaml`, `[tool.rdetoolkit]` in `pyproject.toml` |
| Allowed sections | `system`, `multidata_tile`, `smarttable`, `traceback`, `custom` | `system`, `execution`, `provenance`, `custom`, `smarttable`, `multidata_tile` (`order` only) |
| Unknown top-level sections | Moved under `custom`. A `UserWarning` is issued when the name is a spelling close to a v1 section name (such as `sytem:`) | Error (1002 `ConfigLoadFailed`) |
| Default of `on_iteration_error` | `fail_fast` | `continue` |
| How it is loaded | Read by the v1 loader and converted to `RdeConfig` | Validated directly as `RdeConfig` |

For a structuring process submitted to RDE, the basic choice is the v1 format in `data/tasksupport/rdeconfig.yaml`, the same as in v1. Use the v2 format when you need `execution` or `provenance` settings.

## Search order

When you call `run(flow=...)` without `config`, the Runner looks for a configuration file in the following order and uses only the first one it finds. It does not merge the contents of several files.

1. `rdeconfig.yaml` at the project root (v2 format)
2. `[tool.rdetoolkit]` in `pyproject.toml` at the project root (v2 format)
3. `data/tasksupport/rdeconfig.yaml` (v1 format)
4. `data/tasksupport/rdeconfig.yml` (v1 format)
5. `[tool.rdetoolkit]` in `data/tasksupport/pyproject.toml` (v1 format)
6. If none is found, the defaults

If `pyproject.toml` at the project root has no `[tool.rdetoolkit]`, that file is skipped and the search continues. `rdeconfig.yml` at the project root is not searched.

:::warning[A configuration file at the project root takes precedence]
If `rdeconfig.yaml` exists at the project root, `data/tasksupport/rdeconfig.yaml` is not read. When you run a v1 structuring process on v2 and the settings in `data/tasksupport/` seem to have no effect, check whether there is a configuration file at the project root.
:::

## The system section

The `system` section has the same keys in both formats, and the defaults are the same as in v1. The example below copies input files to `raw/` instead of `nonshared_raw/` and creates thumbnails. It does not show the defaults; see the table below the example for those.

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: null
  save_raw: true
  save_nonshared_raw: false
  save_thumbnail_image: true
  magic_variable: false
  save_invoice_to_structured: false
  feature_description: true
```

| Key | Type | Default | Meaning |
|---|---|---|---|
| `extended_mode` | string | Not set | The data registration mode. For the allowed values, see the [next section](#extended_mode) |
| `save_raw` | boolean | `false` | Copy input files to `raw/` |
| `save_nonshared_raw` | boolean | `true` | Copy input files to `nonshared_raw/` |
| `save_thumbnail_image` | boolean | `false` | Create a thumbnail from the image in `main_image/` |
| `magic_variable` | boolean | Not set | Replace magic variables (such as `${filename}`) in the invoice's data name and other fields. The behavior when not set depends on the entry point (see below) |
| `save_invoice_to_structured` | boolean | `false` | Also save `invoice.json` to `structured/` |
| `feature_description` | boolean | `true` | Copy metadata values marked with `_feature` into the description field |

If you set both `save_raw` and `save_nonshared_raw` to `true`, input files are copied to both `raw/` and `nonshared_raw/`. Set only one of them to `true`.

The Runner copies input files before it calls the flow, and creates thumbnails, replaces magic variables, and copies values into the description field after the flow succeeds. You do not need to write these steps in the flow. For details on each feature, see [What is the magic variable feature](/rdetoolkit/en/usage/config/magic_variable) and [What is automatic transcription to the data tile description?](/rdetoolkit/en/usage/structured_process/feature_description).

If you do not write `magic_variable`, the v1 entry point (`run(custom_dataset_function=...)`) treats it as `false`, as in v1. The flow entry point (`run(flow=...)`) treats it as `auto` and replaces values only when `basic.dataName` or `basic.description` contains `${...}`. If you write `true`, values are always replaced; if you write `false`, they are not. For the replacement rules and errors at the flow entry point, see [What is the magic variable feature](/rdetoolkit/en/usage/config/magic_variable).

### extended_mode

`extended_mode` sets which data registration mode processes the input. The values you can write depend on the configuration file format.

| Value | Mode | v1 format | v2 format |
|---|---|---|---|
| Not set or `null` | Chosen automatically from the input (see below) | Allowed | Allowed |
| `MultiDataTile` | MultiDataTile | Allowed | Allowed |
| `rdeformat` | RDEFormat | Allowed | Allowed |
| `invoice`, `excelinvoice`, `multidatatile`, `smarttable` | The corresponding mode | Not allowed (1002) | Allowed |
| `Invoice`, `ExcelInvoice`, `SmartTableInvoice`, `RDEFormat` | The corresponding mode (legacy spelling) | Not allowed (1002) | Allowed |

Values are case-sensitive, and only exact matches are accepted. In the v1 format, as in v1, you can write only `MultiDataTile` and `rdeformat`. In the v2 format, you can write the canonical names (`invoice`, `excelinvoice`, `multidatatile`, `smarttable`, `rdeformat`) and the legacy spellings. Any other value is an error (1002) when the settings are loaded, in either format.

```text
[ConfigLoadFailed] Invalid system.extended_mode. Valid names: invoice, excelinvoice, multidatatile, smarttable, rdeformat. Legacy aliases: Invoice, MultiDataTile, SmartTableInvoice, ExcelInvoice, RDEFormat.
```

If you do not write `extended_mode` (or set it to `null`), the mode is chosen from the input files. If `inputdata/` contains `smarttable_*.xlsx` (or `.csv`, `.tsv`), the mode is SmartTable. If it contains `*_excel_invoice.xlsx` (or `.xls`), the mode is ExcelInvoice. Otherwise, it is invoice mode.

When you write `extended_mode`, how it is handled depends on the entry point. It is decided by which entry point you run, not by the configuration file format.

| Entry point | When the mode you wrote and the input files disagree |
|---|---|
| The flow entry point (`run(flow=...)`, `rdetoolkit run REF`) | Error (1005 `ModeInputConflict`). For example, when you write `invoice` or `MultiDataTile` but there is a `smarttable_*.csv` |
| The v1 entry point (`run(custom_dataset_function=...)`) | As in v1, detection from the input files takes precedence, and warning W1001 (`ModeOverriddenByFileDetection`) is issued |

The flow entry point also raises an error in these cases: 1007 (`AmbiguousModeInput`) when there are two or more files in special formats, and 1008 (`ModeInputMissing`) when you write `smarttable`, `excelinvoice`, or `rdeformat` but the matching input is missing. If you want the mode chosen automatically, do not write `extended_mode`. Writing `invoice` means "do not choose automatically; process in invoice mode."

If one template has to accept more than one mode, write a `registration` section instead of `extended_mode` (it can go in both the v1 format and the v2 format). Writing both `registration` and `extended_mode` fails with 1002. For how to write it, see the [configuration reference](/rdetoolkit/en/reference/config#registration) and [Registration modes](/rdetoolkit/en/concepts/registration-modes#multi-mode-templates).

For details on each mode, see [What are data registration modes](/rdetoolkit/en/usage/mode/mode).

## Continuing when a tile fails

In modes that register several data tiles, `execution.on_iteration_error` decides whether to continue with the remaining tiles or stop when one tile's flow fails.

| Value | Behavior |
|---|---|
| `continue` | Continue with the remaining tiles. If only some tiles fail, the run status is `partial` |
| `fail_fast` | Stop at the first tile that fails |

The default depends on the configuration file format.

- With no configuration file, or with the v2 format, it is `continue`.
- With the v1 format (a configuration file in `data/tasksupport/`), it is `fail_fast`. It becomes `continue` only when `multidata_tile.ignore_errors: true`.

You cannot write the `execution` section in the v1 format. If you write `execution:` in `data/tasksupport/rdeconfig.yaml`, it is only moved to `custom.execution`, like any other custom section, and the setting has no effect. Note that no warning is issued either. To continue with the remaining tiles in the v1 format, use `multidata_tile.ignore_errors: true`.

```yaml title="data/tasksupport/rdeconfig.yaml (v1 format)"
system:
  extended_mode: "MultiDataTile"

multidata_tile:
  ignore_errors: true
```

```yaml title="rdeconfig.yaml (v2 format, at the project root)"
system:
  extended_mode: "MultiDataTile"

execution:
  on_iteration_error: fail_fast
```

The v1 entry point (`run(custom_dataset_function=...)`) follows the same rules as v1 with either format. For how failures are handled and for exit codes, see [How to handle errors](/rdetoolkit/en/usage/structured_process/errorhandling).

## Tile order

In MultiDataTile mode, `multidata_tile.order` decides the order in which input files are assigned to data tiles (`data/`, `divided/0001`, ...). You can write it in both the v1 and v2 formats.

| Value | Behavior |
|---|---|
| `name` (default) | Sort by path string. The same as v1 MultiDataTile. `10.txt` comes before `2.txt` |
| `filesystem` | Assign in the order that `Path.glob("*")` lists `inputdata` |

`filesystem` exists to reproduce the order of v1 structuring processes that listed the input itself and built tiles, as in `for f in inputdata.glob("*")`. The listing order depends on the file system and is not guaranteed to be the same on another machine. Any value other than `name` or `filesystem` is a configuration error (1002) with the flow entry point, and the same configuration file error as v1 (999) with the v1 entry point.

```yaml title="data/tasksupport/rdeconfig.yaml (v1 format)"
system:
  extended_mode: "MultiDataTile"

multidata_tile:
  order: filesystem
```

In the v2 format, `order` is the only key you can write under `multidata_tile`. Writing the v1-format `multidata_tile.ignore_errors` in the v2 format is an error (1002). Use `execution.on_iteration_error` instead.

## Sections only in the v2 format

### execution

| Key | Values | Default | Meaning |
|---|---|---|---|
| `on_iteration_error` | `continue`, `fail_fast` | `continue` | Whether to continue with the rest when a tile fails |
| `type_check` | `off`, `warn`, `strict` | `off` | Whether to check the arguments and return values of `@node` against type annotations. `warn` issues a warning; `strict` fails the run (3002). Any other value (including ones with uppercase letters, such as `Strict`) is an error (1002) when the settings are loaded |

### provenance

Decides whether the run record (call log) keeps the beginning of the values of node inputs and outputs.

| Key | Values | Default | Meaning |
|---|---|---|---|
| `repr_head` | `on`, `off` | `on` | Whether to record the beginning of each value's string representation |
| `repr_head_len` | Integer | `80` | Number of characters to record |

### smarttable

| Key | Values | Default | Meaning |
|---|---|---|---|
| `save_table_file` | boolean | `false` | Register the original SmartTable file as a data tile |

You can also write `smarttable.save_table_file` in the v1 format. For how the registration destinations change when it is `true`, see [What is SmartTableInvoice mode](/rdetoolkit/en/usage/mode/mode_smarttableinvoice).

```yaml title="rdeconfig.yaml (full v2-format example)"
system:
  save_raw: true
  save_nonshared_raw: false
  save_thumbnail_image: true

execution:
  on_iteration_error: continue
  type_check: "off"

provenance:
  repr_head: "on"
  repr_head_len: 80

smarttable:
  save_table_file: false

custom:
  threshold: 0.5
```

YAML can interpret `off` and `on` as booleans, so put the values of `type_check` and `repr_head` in quotes.

## Mapping from v1-format keys

| v1-format key | v2 `RdeConfig` | Notes |
|---|---|---|
| `system.*` | `system.*` | Same keys, same defaults |
| `multidata_tile.ignore_errors` | `execution.on_iteration_error` | `true` is `continue`; `false` and not set are `fail_fast` |
| `multidata_tile.order` | `multidata_tile.order` | Same key, same default (`name`) |
| `smarttable.save_table_file` | `smarttable.save_table_file` | |
| `custom` | `custom` | |
| `traceback.*` | None | Ignored without a warning at the flow entry point. Used as in v1 at the v1 entry point |
| Other top-level sections (such as `sem:` or `xps:`) | `custom.<section name>` | No warning is issued. A `UserWarning` is issued for a spelling close to a v1 section name (such as `sytem:`) and for a value that is not a mapping (such as `threshold: 0.5`) |

`traceback:` can be written only in the v1 format. Writing it in a v2-format `rdeconfig.yaml` is an error (1002). For traceback settings, see [The legacy traceback feature](/rdetoolkit/en/usage/structured_process/traceback).

## Reading settings inside a flow

If you write `config: RdeConfig` as a flow argument, you receive the settings the Runner is actually using. You can read the values of the `custom` section as a dictionary.

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_thumbnail_image: true

custom:
  thumbnail_image_name: "inputdata/sample_image.png"
  analysis_parameters:
    threshold: 0.5
    iterations: 100
```

```python title="modules/process.py"
from rdetoolkit import flow
from rdetoolkit.types import RdeConfig


@flow
def pipeline(config: RdeConfig) -> None:
    print(config.system.extended_mode)
    print(config.system.save_raw)

    params = config.custom.get("analysis_parameters", {})
    threshold = params.get("threshold", 0.5)
    print(threshold)
```

`custom` is an empty dictionary by default. Use `get()` with a default value in case a key is missing.

```yaml title="YAML format"
custom:
  image_quality: 85
  analysis_parameters:
    threshold: 0.5
    iterations: 100
```

```toml title="TOML format"
[tool.rdetoolkit.custom]
image_quality = 85

[tool.rdetoolkit.custom.analysis_parameters]
threshold = 0.5
iterations = 100
```

## Passing settings from main.py

What you pass as `config` to `workflows.run(flow=..., config=...)` changes how configuration files are handled.

| What you pass as `config` | Behavior |
|---|---|
| Nothing (`None`) | Search for a configuration file and use it |
| A dictionary | Recursively override the contents of the configuration file found with the dictionary's values |
| `RdeConfig` | Use only that object as the settings. No configuration file is read |
| A v1 `Config` | Convert it as the v1 format and use only that object. No configuration file is read |

```python title="main.py"
from rdetoolkit import workflows

from modules.process import pipeline

if __name__ == "__main__":
    workflows.run(flow=pipeline, config={"system": {"save_raw": True}}, exit_on_failure=True)
```

### Loading settings with load_run_config

`rdetoolkit.runner.load_run_config(root=None, *, overrides=None)` loads the settings using the same search as the Runner and returns an `RdeConfig`. `root` is the project directory or the `data` directory; if omitted, it is the current directory. `overrides` is applied recursively on top of the settings found. If you pass the return value to `run(flow=..., config=...)`, its contents become the settings as is.

```python title="main.py"
from rdetoolkit import flow, workflows
from rdetoolkit.runner import load_run_config
from rdetoolkit.types import RdeConfig


@flow
def pipeline(config: RdeConfig) -> None:
    print(config.system.extended_mode)


config = load_run_config(overrides={"system": {"extended_mode": "MultiDataTile"}})
report = workflows.run(flow=pipeline, config=config)
if report.status != "success":
    raise SystemExit(1)
```

If you set `"extended_mode": None` in `overrides`, you can cancel the mode set in the configuration file and return it to not set.

### Overriding settings from the CLI

If you pass a YAML file to `--config` of `rdetoolkit run`, its contents override the configuration file found. `--config` works only with the flow entry point.

```bash
rdetoolkit run modules.process:pipeline --config override.yaml
```

## Creating a configuration file template

`rdetoolkit new config` creates a v1-format `rdeconfig.yaml` template. For `--preset`, you can specify `minimal` (default), `full`, `multitile`, `rdeformat`, `smarttable`, or `interactive` (create it by answering questions; `--lang ja` for Japanese). Specify the output destination with `-o`; if omitted, it is the current directory. If a file with the same name exists, it is overwritten only when you confirm or pass `--force`.

```bash
rdetoolkit new config -o data/tasksupport
rdetoolkit new config --preset multitile -o data/tasksupport
```

The following file is created with `--preset minimal`.

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_raw: false
  save_nonshared_raw: true
  magic_variable: false
  save_thumbnail_image: true
  save_invoice_to_structured: false
  extended_mode: null

traceback: # custom traceback settings
  enabled: false
```

:::warning
The file that `new config` creates includes a `traceback:` section. If you put it at the project root, it is read as the v2 format and causes an error (1002). Specify `data/tasksupport` as the output destination.
:::

## Configuration examples

### Standard settings (invoice mode)

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_raw: true
  save_nonshared_raw: false
  magic_variable: false
  save_thumbnail_image: true
```

### Registering raw data in the non-shared directory

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_raw: false
  save_nonshared_raw: true
  save_thumbnail_image: true
```

### Registering multiple data (MultiDataTile)

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  save_raw: true
  magic_variable: true
  save_thumbnail_image: true
  extended_mode: "MultiDataTile"
```

### Integration between systems (RDEFormat mode)

```yaml title="data/tasksupport/rdeconfig.yaml"
system:
  extended_mode: "rdeformat"
  save_raw: false
  save_nonshared_raw: false
```

## Troubleshooting

### Error 1002 ConfigLoadFailed

The configuration file cannot be loaded, or its contents are invalid. `data/job.failed` and the error in the RunReport show the key that caused it and how to fix it (`Remediation:`). The following is the `job.failed` written when `traceback:` appears in a v2-format file.

```text title="data/job.failed"
ErrorCode=1002
ErrorMessage=Failed to load RDE configuration: invalid fields: traceback (extra_forbidden) Remediation: Fix the reported issue in rdeconfig.yaml (or [tool.rdetoolkit] in pyproject.toml). Unknown keys are rejected: check for typos and remove settings this version does not support.
```

- Check that a v2-format file (at the project root) has no keys that v2 lacks (such as `traceback` or `multidata_tile.ignore_errors`) and no misspelled keys.
- Check the value of `extended_mode`. In the v1 format, you can write only `MultiDataTile` and `rdeformat`. In the v2 format, you can write only the values in the [table above](#extended_mode).
- Write `execution.type_check` in lowercase as one of `off`, `warn`, or `strict`.
- Check the YAML indentation.

```yaml
# Correct
system:
  extended_mode: "MultiDataTile"
  save_raw: true

# Incorrect (no indentation)
system:
extended_mode: "MultiDataTile"
save_raw: true
```

### Settings have no effect

1. Check whether there is an `rdeconfig.yaml`, or a `pyproject.toml` with `[tool.rdetoolkit]`, at the project root. If there is, the settings in `data/tasksupport/` are not read.
2. Check the file name and location. `rdeconfig.yml` at the project root is not read.
3. Check that you have not written `execution` or `provenance` in a v1-format file. These are moved to `custom` without a warning and have no effect.
4. Check that you have not misspelled a v1-format section name. A spelling such as `sytem:` is moved to `custom`, and a `UserWarning` (`Legacy configuration key 'sytem' is preserved under custom and its settings are not applied ...`) is issued.
5. In a flow that takes `config: RdeConfig`, run `print(config)` and check the values actually in use.

## Next steps

- [Configuration file specification](/rdetoolkit/en/reference/config): every field of `RdeConfig`
- [The Runner and the run flow](/rdetoolkit/en/concepts/runner): the flow from loading settings to the report
- [What are data registration modes](/rdetoolkit/en/usage/mode/mode)
- [How to handle errors](/rdetoolkit/en/usage/structured_process/errorhandling)
