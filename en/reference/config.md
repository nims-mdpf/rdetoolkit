---
title: Configuration file specification
slug: reference/config
search:
  keywords: ["rdeconfig.yaml", "pyproject.toml", "configuration file", "on_iteration_error"]
---

This page covers the configuration that RDEToolKit reads: the file search order, the type, default, and allowed values of every field, the validation rules, and the rules for converting the v1 format to the v2 format. For the steps to write a configuration, see [Configuration file](/rdetoolkit/en/user-guide/config).

## Two formats and their locations

A configuration is in either the v2 format or the v1 format. Files in both formats have the same names, such as `rdeconfig.yaml`, so the location decides the format.

| | v2 format | v1 format |
| --- | --- | --- |
| Model | `rdetoolkit.types.RdeConfig` | `rdetoolkit.models.config.Config` |
| Location | `rdeconfig.yaml` at the project root (the run directory), `[tool.rdetoolkit]` in `pyproject.toml` | `rdeconfig.yaml`, `rdeconfig.yml`, or `[tool.rdetoolkit]` in `pyproject.toml`, in `data/tasksupport/` |
| Unknown keys | Rejected (1002 `ConfigLoadFailed`) | Unknown top-level keys are moved to `custom` (see [the conversion rules](#converting-the-v1-format-to-the-v2-format)) |
| Default for iteration errors | `execution.on_iteration_error: continue` | `multidata_tile.ignore_errors: false` (converted to `fail_fast`) |

When the Runner reads a v1-format configuration, it converts it to `RdeConfig` before use. The model APIs are in [rdetoolkit.types](/rdetoolkit/en/rdetoolkit/types) and [rdetoolkit.models.config](/rdetoolkit/en/rdetoolkit/models/config).

The `rdeconfig.yaml` that `rdetoolkit new config` writes is in the v1 format. Place it in `data/tasksupport/`.

## The order in which configuration files are searched

### The flow entry point

`run(flow=...)` and `rdetoolkit run REF` treat the current directory as the project root, search in the following order, and use only the first one found. They never merge several files.

1. `<root>/rdeconfig.yaml` (v2 format)
2. `[tool.rdetoolkit]` in `<root>/pyproject.toml` (v2 format). Skipped if the file exists but has no such table
3. `rdeconfig.yaml`, `rdeconfig.yml`, and `pyproject.toml` in `<data root>/tasksupport/`, in that order (v1 format; read with the v1 loader and converted to `RdeConfig`)
4. If none of these exist, the defaults of `RdeConfig()`

The data root is the root itself if the root is named `data`; otherwise `<root>/data` if it exists; otherwise the root if it directly contains any of `inputdata/`, `invoice/`, and `tasksupport/`; and otherwise `<root>/data`.

`rdeconfig.yml` (with the `.yml` extension) directly under the root is not searched.

### The v1 entry point

When `config` is omitted, `run(custom_dataset_function=...)` searches `<data root>/tasksupport/` with the v1 loader `rdetoolkit.config.load_config`. It tries YAML (`rdeconfig.yaml`, `rdeconfig.yml`) first, then `pyproject.toml`, and if none exist it reads `pyproject.toml` in the current directory. The `Config` it reads is converted to `RdeConfig` as a v1-format configuration. The v1 entry point does not read a v2-format configuration directly under the root.

### Explicit configuration and overrides

The `config` argument of `run()` and the CLI's `--config` are handled as follows.

- A mapping (dict) and the `--config` YAML are merged recursively into the configuration found by the search. Values from the mapping take precedence.
- A configuration object (`Config` or `RdeConfig`) is used as is, as the whole configuration, without reading any configuration file.

`rdetoolkit.runner.load_run_config(root, overrides=...)` does the same search and merge as the flow entry point and returns the `RdeConfig` that a run would use.

## v2 format (RdeConfig)

`RdeConfig` and all its child models reject unknown keys (`extra="forbid"`). Misspelled keys, keys that exist only in v1 (such as `traceback:`), and wrong types or values cause 1002 `ConfigLoadFailed` when the configuration is loaded. The message names the field and the reason, as in `invalid fields: system.save_rwa (extra_forbidden)`.

```yaml title="rdeconfig.yaml (project root, v2 format)"
system:
  extended_mode: multidatatile
  save_thumbnail_image: true
execution:
  on_iteration_error: fail_fast
  type_check: "warn"
custom:
  sample_rate: 100
```

### system

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `extended_mode` | str | Omitted (the mode is chosen automatically) | The data registration mode. For the values you can write, see the table below. `null` is the same as omitting it |
| `save_raw` | bool | `false` | Saves the input files to `raw/` |
| `save_nonshared_raw` | bool | `true` | Saves the input files to `nonshared_raw/` |
| `save_thumbnail_image` | bool | `false` | Creates a thumbnail image from the representative image |
| `magic_variable` | bool | Omitted (`auto` with the flow entry point) | Whether to expand `${...}` written in `basic.dataName` and `basic.description` of the invoice. See [Magic variable (interpolation) settings](#magic-variable-interpolation-settings) |
| `save_invoice_to_structured` | bool | `false` | Also saves the processed `invoice.json` to `structured/` |
| `feature_description` | bool | `true` | Copies items marked `_feature` in the metadata definition into the invoice description field |

#### Values for extended_mode

Write one of the following canonical names or legacy names in `extended_mode`, with exact case. Any other value (such as `multitile` or `Smarttable`) causes 1002 `ConfigLoadFailed`, and the message lists the canonical and legacy names.

| Mode | Canonical name | Legacy name (accepted on an exact match) |
| --- | --- | --- |
| Invoice mode | `invoice` | `Invoice` |
| Excel invoice mode | `excelinvoice` | `ExcelInvoice` |
| MultiDataTile | `multidatatile` | `MultiDataTile` |
| SmartTable | `smarttable` | `SmartTableInvoice` |
| RDE format | `rdeformat` | `RDEFormat` |

Only the legacy name `RDEFormat` is handled differently. The flow entry point treats it as `rdeformat`, but the v1 callback entry point treats it as invoice (to keep the v1 behavior). The configuration digest (`config_digest`) also differs between `RDEFormat` and `rdeformat`.

#### How the mode is decided

With the flow entry point, if you set `extended_mode` explicitly, the run uses that mode. If the input files point to a different mode, the run stops with an error instead of overriding the setting.

| Situation | Result with the flow entry point |
| --- | --- |
| `extended_mode` is omitted, and `inputdata/` has one `smarttable_*.csv` / `.tsv` / `.xlsx` or `*_excel_invoice.xlsx` / `.xls` file | The mode that file points to (`smarttable` or `excelinvoice`) |
| `extended_mode` is omitted, and there is no such file | `invoice` |
| The explicit mode differs from the mode the input files point to (including an explicit `invoice`) | 1005 `ModeInputConflict` |
| `smarttable` or `excelinvoice` is set explicitly but the matching file is missing, or `rdeformat` is set explicitly but there is no ZIP | 1008 `ModeInputMissing` |
| There are two or more SmartTable and ExcelInvoice inputs in total, two or more ZIPs, or the ZIP member names are ambiguous | 1007 `AmbiguousModeInput` |

The v1 callback entry point `run(custom_dataset_function=...)` keeps the v1 priority. SmartTable and ExcelInvoice files take precedence over the configuration. If `extended_mode` is set explicitly and the result is a different mode, it issues warning W1001 `ModeOverriddenByFileDetection` and continues. For the ideas behind modes, see [Registration modes](/rdetoolkit/en/concepts/registration-modes).

### execution

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `on_iteration_error` | `continue` \| `fail_fast` | `"continue"` | When a tile fails, whether to continue with the remaining tiles (`continue`) or stop there (`fail_fast`). The default differs for a configuration converted from the v1 format ([table below](#the-actual-default-of-on_iteration_error)) |
| `type_check` | `off` \| `warn` \| `strict` | `"off"` | Whether to check node arguments and return values against their type annotations. `off` does not check. `warn` issues a `UserWarning` on a mismatch. `strict` raises 3002 `NodeTypeMismatch` on a mismatch and fails that call |

`type_check` accepts only the three values above. A different case such as `Strict`, or a misspelling, causes 1002 `ConfigLoadFailed` (`execution.type_check (literal_error; expected 'off', 'warn' or 'strict')`) when the configuration is loaded.

### provenance

Settings for the record of node calls (the call log). The key is named `provenance`, but what is recorded is the order, duration, and outcome of each call and a summary of its input and output types. The lineage of values is not recorded.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `repr_head` | `on` \| `off` | `"on"` | Whether the type summary of inputs and outputs includes the start of the value's `repr()` |
| `repr_head_len` | int | `80` | The number of characters to keep from the start of `repr()` |

:::warning[Quote `on` / `off`]
In YAML, unquoted `on` / `off` are read as booleans. Writing `repr_head: off` or `type_check: off` sets the value to `false`, and loading the configuration fails with 1002 `ConfigLoadFailed`. Quote the value, as in `repr_head: "off"`.
:::

### smarttable

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `save_table_file` | bool | `false` | Saves the original SmartTable file to `raw/` / `nonshared_raw/`. When enabled, the original file is registered in `divided/0001`, and the data rows start at `divided/0002` |

### multidata_tile

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `order` | `name` \| `filesystem` | `"name"` | The order in which MultiDataTile assigns tiles. `name` is the order of the input file names (the same as v1 MultiDataTile). `filesystem` is the order in which `Path.glob("*")` lists `inputdata/`. That order depends on the file system and is not guaranteed to be the same across machines |

In the v2 format, `multidata_tile` accepts only `order`. Set how tile failures are handled with `execution.on_iteration_error`.

### registration

How the registration mode is selected when one template accepts more than one mode. When it is omitted, the mode is selected from `system.extended_mode` and the input files, as before. Writing both `registration` and `system.extended_mode` fails with 1002. The rules and the table of mode combinations are in [Registration modes](/rdetoolkit/en/concepts/registration-modes#multi-mode-templates).

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `selection` | `auto` \| `fixed` | (required) | `auto` selects from the input files and uses `fallback_mode` when there is none. `fixed` requests only `mode` |
| `mode` | mode name | `null` | The mode requested with `selection: fixed`. Not allowed with `auto` |
| `supported_modes` | list of mode names | `null` | The modes accepted with `selection: auto`. It must not be empty or list a mode twice. Not allowed with `fixed` |
| `fallback_mode` | mode name | `null` | The mode used with `selection: auto` when there is no special input file. It must be in `supported_modes` and must not be `smarttable` or `excelinvoice`. Not allowed with `fixed` |

Only the canonical mode names (`invoice`, `multidatatile`, `smarttable`, `excelinvoice`, `rdeformat`) are accepted.

### custom

`custom` is a mapping that can hold any keys and values (empty by default). It is passed to the flow as `config.custom` of the reserved type `RdeConfig`. Only `custom.interpolation` is read by rdetoolkit (see the next section).

## Magic variable (interpolation) settings

Magic variables let you write expressions such as `${filename}` in invoice strings and replace them with values at run time. The flow entry point applies version 1 of the interpolation specification, and the v1 callback entry point keeps the previous behavior. For the expressions you can write and the expansion rules, see [Magic variables](/rdetoolkit/en/usage/config/magic_variable).

With the flow entry point, the behavior depends on the combination of `system.magic_variable` and `custom.interpolation`.

| Setting | Interpolation policy |
| --- | --- |
| `system.magic_variable` omitted | `auto`. A string in a target field is parsed strictly and expanded only when it contains `${...}`. Strings without it are not changed |
| `system.magic_variable: true` | `enabled`. Expressions are expanded |
| `system.magic_variable: false` | `disabled`. Expressions are not expanded and are left as they are. If an expression remains in a target field, a diagnostic is issued |

```yaml title="Set custom.interpolation explicitly"
custom:
  interpolation:
    policy: auto
    missing: error
```

| Key | Values | Default | Description |
| --- | --- | --- | --- |
| `policy` | `auto` \| `enabled` \| `disabled` | Decided by `system.magic_variable` (`auto` if omitted) | The interpolation policy |
| `missing` | `error` \| `omit` | `error` | What to do when the source is missing, the key is missing, or the value is null, an empty string, or an empty list. `error` raises an error, and `omit` leaves the value out |

If `custom.interpolation` has a key other than `policy` and `missing`, if a value is not one of the candidates above, or if `system.magic_variable` is set explicitly and `policy` contradicts it, the result is 4009 `InvalidMagicExpression`.

With the v1 callback entry point, the default of `system.magic_variable` is `false`, and `${filename}` and similar expressions are replaced only when it is `true`. `custom.interpolation` is not used.

The configuration digest distinguishes an omitted `magic_variable` from an explicit `false`.

## v1 format (Config)

This is the configuration placed in `data/tasksupport/`. The top-level `Config` accepts unknown keys (`extra="allow"`).

### system (v1)

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `extended_mode` | str \| null | `null` | `rdeformat` or `MultiDataTile` (the case must match too). Any other value is a loading error, which is 1002 with the flow entry point. `null` means the mode is not set |
| `save_raw` | bool | `false` | Same as the v2 format |
| `save_nonshared_raw` | bool | `true` | Same as the v2 format |
| `save_thumbnail_image` | bool | `false` | Same as the v2 format |
| `magic_variable` | bool | `false` | When `true`, replaces `${filename}` and similar expressions |
| `save_invoice_to_structured` | bool | `false` | Same as the v2 format |
| `feature_description` | bool | `true` | Same as the v2 format |

In the v1 format, you do not write SmartTable or ExcelInvoice in `extended_mode`. They are determined from the names of the input files.

### multidata_tile (v1)

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `ignore_errors` | bool | `false` | When `true`, tile failures are ignored and processing continues |
| `order` | `name` \| `filesystem` | `"name"` | Same as the v2 format |

### smarttable (v1)

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `save_table_file` | bool | `false` | Same as the v2 format |

### traceback (v1)

Settings for formatting the traceback written to standard error on failure. Only the v1 entry point `run(custom_dataset_function=...)` uses them.

| Key | Type | Default | Description |
| --- | --- | --- | --- |
| `enabled` | bool | `false` | Enables the formatted traceback |
| `format` | str | `"duplex"` | One of `compact`, `python`, and `duplex` |
| `include_context` | bool | `false` | Includes the surrounding source code |
| `include_locals` | bool | `false` | Includes local variables |
| `include_env` | bool | `false` | Includes environment information |
| `max_locals_size` | int | `512` | The size limit for the representation of local variables (in UTF-8 bytes). 1 or more |
| `sensitive_patterns` | list[str] | `[]` | Adds patterns of sensitive information to mask |

The `TracebackSettings` docstring says the default of `include_context` is `True`, but the actual default is `false`.

## Converting the v1 format to the v2 format

These are the rules the Runner follows when it converts a v1-format configuration to `RdeConfig`.

| v1 key | v2 key | Conversion |
| --- | --- | --- |
| `system.extended_mode` | `system.extended_mode` | The value is copied as is. When it is `null`, the key is omitted and the mode is treated as not set |
| `system.save_raw` and the other `system.*` keys (6 in total) | The `system.*` key of the same name | The value is copied as is. `magic_variable` is copied only when it is written on the v1 side |
| `multidata_tile.ignore_errors` | `execution.on_iteration_error` | `true` becomes `continue`, `false` becomes `fail_fast` |
| (no `multidata_tile.ignore_errors`) | `execution.on_iteration_error` | `fail_fast` |
| `multidata_tile.order` | `multidata_tile.order` | The value is copied as is |
| `registration` (a section with `selection`) | `registration` | The value is copied as is. A `registration:` section without `selection` goes into `custom.registration` by the "any other top-level section" rule below |
| `smarttable.save_table_file` | `smarttable.save_table_file` | The value is copied as is |
| `traceback.*` | None | Not included in the Runner configuration, and no warning is issued. Used only for traceback formatting by the v1 entry point |
| `custom` | `custom` | The value is copied as is |
| Any other top-level section (a mapping) | `custom.<key>` | A custom section such as `sem:` or `xps:` can be read as `config.custom["sem"]` without a warning |
| A section whose name looks like a v1 section name (such as `sytem:`) | `custom.<key>` | Moved to `custom`, but its settings are not applied. A `UserWarning` (`Legacy configuration key 'sytem' is preserved under custom and its settings are not applied; 'sytem' looks like the v1 section 'system'. ...`) is issued |
| Any other top-level key (a value that is not a mapping) | `custom.<key>` | Moved to `custom`, with a `UserWarning` that asks you to move it under `custom:` |

`execution.*` and `provenance.*` have no v1 counterpart. If you write an `execution:` section in a v1-format file, the rules above only put it in `custom.execution`; it is not used as `type_check` or other settings. A configuration converted from the v1 format always uses their defaults (only `on_iteration_error` is decided by the rules above).

## The actual default of on_iteration_error

The default of `execution.on_iteration_error` is `continue`, but when a v1-format configuration is read, the conversion starts from `fail_fast`. So the actual default depends on where the configuration is.

| Configuration | Actual value |
| --- | --- |
| No configuration file | `continue` |
| v2-format `rdeconfig.yaml` at the project root (no `execution` set) | `continue` |
| `data/tasksupport/rdeconfig.yaml` (no `multidata_tile.ignore_errors` set) | `fail_fast` |
| `multidata_tile.ignore_errors: true` in `data/tasksupport/rdeconfig.yaml` | `continue` |

A v1-format configuration belongs in `data/tasksupport/`, so existing structuring processes run through the flow entry point usually run with `fail_fast`. To continue with the remaining tiles through the flow entry point, write `execution.on_iteration_error: continue` in a v2-format configuration at the project root, or override it with `--config`.

With `continue`, if only some tiles fail, the RunReport `status` is `partial`. Through the flow entry point, if every tile fails, it is `failed`. The v1 entry point keeps the v1 contract and treats the run as `partial` even when every tile fails with `continue`.
