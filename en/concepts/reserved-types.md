---
title: Reserved types and dependency injection
slug: concepts/reserved-types
---

The only values a flow can receive from the Runner are the 5 reserved types. When you write a reserved-type annotation on an argument, the Runner passes that value for each tile (dependency injection, DI). This page explains the injection rules and the information each reserved type holds.

## The 5 reserved types

All reserved types are in `rdetoolkit.types`.

| Type | Recommended argument name | Contents |
|----|----------------|------|
| `InputPaths` | `paths` | Input paths of the current tile |
| `OutputContext` | `out` | Output directories of the current tile |
| `RdeConfig` | `config` | The normalized configuration |
| `InvoiceData` | `invoice` | The invoice of the current tile |
| `IterationInfo` | `iteration` | Which tile this is, and how many tiles there are in total |

```python title="main.py"
from rdetoolkit import flow
from rdetoolkit.types import InputPaths, InvoiceData, IterationInfo, OutputContext, RdeConfig


@flow
def pipeline(
    paths: InputPaths,
    out: OutputContext,
    config: RdeConfig,
    invoice: InvoiceData,
    iteration: IterationInfo,
) -> None:
    ...
```

You do not need to receive all 5. Write only the arguments you use.

## Injection rules

Injection happens at the flow boundary, once per tile. The Runner decides each flow argument in this order:

1. If the type annotation is one of the 5 reserved types, it passes that value. The argument name is not used in the decision.
2. Otherwise, if the argument has a default value, it passes nothing (the default value is used).
3. If neither applies, the result is [E2003](/rdetoolkit/en/reference/error-catalog#e2003) (`UnresolvableFlowParam`).

Argument names are up to you. `input_paths: InputPaths` is injected too. The recommended names (`paths`, `out`, `config`, `invoice`, `iteration`) are a convention to keep the documentation and scaffolds consistent.

Write the reserved type itself as the type annotation. `InputPaths | None` and `Optional[InputPaths]` are not treated as reserved types, so without a default value they cause E2003. If you give a default value to an argument annotated with a reserved type, rule 1 takes priority and the value is injected. `*args` and `**kwargs` are not considered.

Writing the same reserved type on 2 or more arguments causes [E2006](/rdetoolkit/en/reference/error-catalog#e2006) (`DuplicateReservedTypeAnnotation`). `rdetoolkit nodes lint` can also detect it in advance. You can check the injection of flow arguments before a run with `rdetoolkit doctor --ref <module>:<function>`.

E2003 and E2006 are checked for each tile just before the flow is called. In this case, the flow is never called, every tile is recorded as failed, and the whole run is `failed`.

## No injection into `@node`

Injection happens only for flow arguments. When a node needs something like `OutputContext`, pass it from the flow as an argument. This keeps every handoff of values visible in the code.

```python
from pathlib import Path

from rdetoolkit import flow, node
from rdetoolkit.types import InputPaths, OutputContext


@node
def write_count(n: int, out: OutputContext) -> Path:
    return out.write_bytes("struct", "count.txt", str(n).encode())


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    write_count(len(paths.rawfiles), out)   # pass out explicitly
```

## `InputPaths`

The input paths of the current tile.

| Field | Type | Contents |
|------------|----|------|
| `inputdata` | `Path` | Directory of the input data |
| `invoice` | `Path` | Directory of the invoice |
| `tasksupport` | `Path` | Directory of tasksupport |
| `raw` | `Path \| None` | Directory of raw input used in per-tile modes |
| `rawfiles` | `tuple[Path, ...]` | Input files of this tile |
| `smarttable_rawfile` | `Path \| None` | In SmartTable mode, the CSV generated from this tile's row. `None` in other modes and in the tile that keeps the original table |
| `invoice_org` | `Path \| None` | The file the Runner chose as the source of this run's invoice. It is a read-only input shared by all tiles, and writing to it during processing is not supported |

Paths passed to a flow are relative to the working directory, the same as in v1 (for example, `data/inputdata/sample.csv`).

What goes into `rawfiles` depends on the mode. For example, in invoice mode it holds all input files, and in MultiDataTile mode it holds one file. In SmartTable mode, it holds only the files that the row references, and not the CSV generated from the row (you receive the row's CSV through `smarttable_rawfile`). For how each mode splits tiles, see [How registration modes work](/rdetoolkit/en/concepts/registration-modes).

## `OutputContext`

The output directories of the current tile. It has the following 10 directories as fields:

`struct`, `meta`, `main_image`, `other_image`, `thumbnail`, `attachment`, `nonshared_raw`, `raw`, `invoice`, `logs`

To save structured data, metadata, and images, use the built-in nodes (`save_csv`, `save_meta`, `save_main_image`, and so on). When you save through built-in nodes, the creation of the outputs is left in the call log. For the list, see [Built-in nodes](/rdetoolkit/en/usage/builtin-nodes).

Use the following 2 low-level methods only when writing a format that no built-in node supports:

- `out.path_for(kind, filename)`: returns the path of `filename` in the `kind` directory. It does not create the file.
- `out.write_bytes(kind, filename, content)`: writes the bytes as `filename` in the `kind` directory and returns its path.

Pass one of the 10 names above as a string for `kind`. `filename` must be a file name without a directory. Passing `sub/a.txt` or `..` raises `ValueError`.

The `temp/` and `invoice_patch/` directories from v1's output layout are created by the Runner for each tile, but they are not part of `OutputContext`. When you need temporary files, use Python's standard `tempfile`.

You cannot create an `OutputContext` directly (it raises `TypeError`). When you need one in a test, use `rdetoolkit.testing.make_output_context(tmp_path)`. To create one from v1's `RdeOutputResourcePath`, use `OutputContext.from_resource_paths()`.

## `RdeConfig`

The configuration as normalized by the Runner. It has the following sections:

| Section | Contents |
|------------|------|
| `system` | Settings for the mode, saving raw, thumbnails, magic variables, and so on |
| `execution` | `on_iteration_error`, `type_check` |
| `provenance` | Whether to keep the `repr` of values in the call log (`repr_head`, `repr_head_len`) |
| `custom` | Values for the user's own use |
| `smarttable` | SmartTable settings (`save_table_file`) |
| `multidata_tile` | The order in which MultiDataTile tiles are processed (`order`) |
| `registration` | The policy for accepted registration modes (`selection`, `mode`, `supported_modes`, `fallback_mode`); `None` when not set |

`RdeConfig` and the models under it do not accept unknown keys. A misspelled key causes an error when the configuration is loaded. Put flow-specific parameters in `config.custom` and read them like `config.custom.get("normalize", True)`. For how to write the configuration file, see [Configuration file](/rdetoolkit/en/user-guide/config).

## `InvoiceData`

The parsed invoice of the current tile.

- `raw`: the contents of the invoice (a dictionary)
- `mode`: the name of the decided mode (`invoice`, `excelinvoice`, `multidatatile`, `smarttable`, `rdeformat`)
- `schema`: the invoice schema (`None` if there is none)
- `get_field(key, default=None)`: returns a top-level item of the invoice.
- `get_custom_fields()`: returns the `custom` section of the invoice as a dictionary. Returns an empty dictionary if `custom` is not an object.

## `IterationInfo`

The position of the current tile.

- `index`: the tile number, starting from 0
- `total`: the number of tiles in this run
- `mode`: the name of the decided mode

A flow normally does not need to know which tile it is on. Write an `IterationInfo` argument only when you want to change processing by tile number.

## `Metadata` (not a reserved type)

`rdetoolkit.types.Metadata` is not an injected type, but you use it to build metadata and pass it to `save_meta`.

```python
from rdetoolkit import flow
from rdetoolkit.nodes import save_meta
from rdetoolkit.types import Metadata, OutputContext


@flow
def pipeline(out: OutputContext) -> None:
    meta = Metadata()
    meta.set("wavelength", 1.5406)
    save_meta(meta, out)
```

- `custom`: a dictionary of values. Set with `set(key, value)` and read with `get(key, default=None)`.
- `basic`: basic information. `save_meta` does not write it to `metadata.json`.
- `units`: the units of values. Set them with the `unit` argument of `set(key, value, unit=...)`.
- `variable`: rows of repeated values.

## Runtime type checking

With the setting `execution.type_check`, you can check the arguments and return values of `@node` against their type annotations.

```yaml
execution:
  type_check: strict   # off (default) | warn | strict
```

- `off`: no checking.
- `warn`: on a mismatch, emits a Python `UserWarning` and continues.
- `strict`: on a mismatch, fails with [E3002](/rdetoolkit/en/reference/error-catalog#e3002) (`NodeTypeMismatch`). When an argument does not match, the node id, the argument name, the expected type, and the actual type name go into the `detail` of the error and into the failure diagnostics file (with phase `node_argument_validation`), and `node.argument_rejected` is written to the event log. The value itself is not recorded.

The check is a shallow `isinstance` check. For `list[int]`, it looks only at whether the value is a `list`, not at its elements. When an argument does not match, the node body is not run, so nothing is recorded in the call log either. When the return value does not match, that node call is recorded as `failed`. Only nodes called during a Runner run are checked, and flow arguments are not checked.

The default is `off` because with eager execution, passing the wrong value to a node often surfaces on the spot as `AttributeError` or a similar error.

## What to read next

- [The Runner and the execution flow](/rdetoolkit/en/concepts/runner)
- [Built-in nodes](/rdetoolkit/en/usage/builtin-nodes)
- [Configuration file](/rdetoolkit/en/user-guide/config)
