---
title: rdetoolkit.domain.magic
slug: rdetoolkit/domain/magic
search:
  boost: 0.5
---

`rdetoolkit.domain.magic` is the API for expanding and checking the magic variables written in an invoice (expressions such as `${filename}` and `${invoice:custom:batch}`) without writing any file. Use it when you want to check, before you run a flow, how an expression expands and which expressions fail. For how to write magic variables, see [Magic variables](/rdetoolkit/en/usage/config/magic_variable).

You use the following four names.

| Name | Role |
| --- | --- |
| `ResolutionContext` | Holds the sources for one tile (the original invoice, the current invoice, metadata, and input files) as an immutable snapshot. Create it with `ResolutionContext.from_sources(...)` |
| `MagicOptions` | The expansion policy (`policy`: `auto`, `enabled`, `disabled`) and how to treat a missing value (`missing`: `error`, `omit`) |
| `resolve_invoice` | Returns the expanded invoice as a new dict. It does not change the original data. On failure, it raises `RdeValidationError` (4009 and others) |
| `preview_invoice` | Returns a diagnostic for each expression (`ResolutionPreview`) instead of values. A failed expression is also returned as a diagnostic, not raised as an exception. With `deferred_scopes`, you can postpone scopes whose sources are not available yet |

{/* no-test: reference page; not run by the executed-example tests */}
```python
from rdetoolkit.domain.magic import ResolutionContext, preview_invoice, resolve_invoice

context = ResolutionContext.from_sources(
    original_invoice={"custom": {"batch": "B-1"}},
    current_invoice={"basic": {"dataName": "${invoice:custom:batch}"}},
)
resolve_invoice(context)["basic"]["dataName"]  # 'B-1'
preview_invoice(context).diagnostics[0].status  # 'resolved'
```

The `magic_preview` that `rdetoolkit run REF --validate-only --explain` shows is also this preview, applied by the same evaluator to each planned tile.

---

## `ResolutionContext` *dataclass* [#src.rdetoolkit.domain.magic.ResolutionContext]

```python
class ResolutionContext(
    _original_json: str,
    _current_json: str,
    _metadata_json: str | None,
    rawfiles: tuple[Path, ...] = (),
    iteration_index: int = 0,
    mode: str = 'invoice',
)
```

Independent immutable JSON snapshots for one tile's interpolation.

Construct with :meth:`from_sources`. Snapshot properties return detached
mappings, so neither callers nor earlier tiles can modify retained data.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `rawfiles` | `tuple[Path, ...]` | Explicit selected inputs; filename requires exactly one. |
| `iteration_index` | `int` | Zero-based tile index used in diagnostics. |
| `mode` | `str` | Registration mode, including RDEFormat's omitted magic stage. |
| `schema_version` | `str` | Context contract version. |

### `current_invoice` *property* [#src.rdetoolkit.domain.magic.ResolutionContext.current_invoice]

```python
current_invoice: dict[str, Any]
```

Return an independent copy of the current tile invoice.

### `iteration_index` [#src.rdetoolkit.domain.magic.ResolutionContext.iteration_index]

```python
iteration_index: int = 0
```

### `metadata` *property* [#src.rdetoolkit.domain.magic.ResolutionContext.metadata]

```python
metadata: dict[str, Any] | None
```

Return an independent metadata copy, or None for an absent source.

### `mode` [#src.rdetoolkit.domain.magic.ResolutionContext.mode]

```python
mode: str = 'invoice'
```

### `original_invoice` *property* [#src.rdetoolkit.domain.magic.ResolutionContext.original_invoice]

```python
original_invoice: dict[str, Any]
```

Return an independent copy of the run-start invoice.

### `rawfiles` [#src.rdetoolkit.domain.magic.ResolutionContext.rawfiles]

```python
rawfiles: tuple[Path, ...] = field(default=(), repr=False)
```

### `schema_version` [#src.rdetoolkit.domain.magic.ResolutionContext.schema_version]

```python
schema_version: str = field(init=False, default='1')
```

### `from_sources` *classmethod* [#src.rdetoolkit.domain.magic.ResolutionContext.from_sources]

```python
def from_sources(
    cls,
    *,
    original_invoice: Mapping[str, Any],
    current_invoice: Mapping[str, Any],
    metadata: Mapping[str, Any] | None = None,
    rawfiles: tuple[Path, ...] = (),
    iteration_index: int = 0,
    mode: str = 'invoice',
) -> ResolutionContext
```

Capture source values without retaining caller-owned containers.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `original_invoice` | `Mapping[str, Any]` | Run-start invoice values. | *required* |
| `current_invoice` | `Mapping[str, Any]` | Current tile invoice immediately before expansion. | *required* |
| `metadata` | `Mapping[str, Any] \| None` | Current tile metadata, if available. | `None` |
| `rawfiles` | `tuple[Path, ...]` | Selected raw inputs, excluding generated row tables. | `()` |
| `iteration_index` | `int` | Zero-based tile index. | `0` |
| `mode` | `str` | Effective registration mode. | `'invoice'` |

**Returns:**

| Type | Description |
| --- | --- |
| `ResolutionContext` | A context whose nested source values cannot be mutated. |

**Raises:**

| Type | Description |
| --- | --- |
| `RdeValidationError` | Code 4010 for non-JSON source material. |

---

## `MagicOptions` *dataclass* [#src.rdetoolkit.domain.magic.MagicOptions]

```python
class MagicOptions(
    policy: Literal['auto', 'enabled', 'disabled'] = 'auto',
    missing: Literal['error', 'omit'] = 'error',
)
```

Version 1 interpolation and missing-value policy.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `policy` | `Literal['auto', 'enabled', 'disabled']` | Auto detects syntax; enabled resolves it; disabled preserves it. |
| `missing` | `Literal['error', 'omit']` | Error rejects missing values; omit removes them explicitly. |

### `missing` [#src.rdetoolkit.domain.magic.MagicOptions.missing]

```python
missing: Literal['error', 'omit'] = 'error'
```

### `policy` [#src.rdetoolkit.domain.magic.MagicOptions.policy]

```python
policy: Literal['auto', 'enabled', 'disabled'] = 'auto'
```

### `__post_init__` [#src.rdetoolkit.domain.magic.MagicOptions.__post_init__]

```python
def __post_init__(self) -> None
```

---

## `resolve_invoice` [#src.rdetoolkit.domain.magic.resolve_invoice]

```python
def resolve_invoice(
    context: ResolutionContext,
    *,
    options: MagicOptions = _DEFAULT_OPTIONS,
    schema: Mapping[str, Any] | None = None,
) -> dict[str, Any]
```

Resolve a complete invoice candidate without mutating any source.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `context` | `ResolutionContext` | Immutable run-original and current-tile source snapshots. | *required* |
| `options` | `MagicOptions` | Explicit interpolation and missing-value policies. | `_DEFAULT_OPTIONS` |
| `schema` | `Mapping[str, Any] \| None` | Optional destination invoice schema with local references only. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | An independent invoice mapping after all requested checks pass. |

**Raises:**

| Type | Description |
| --- | --- |
| `RdeValidationError` | 4009 for syntax, 4010 for unavailable/invalid source values, or 4007 for invalid destination names or schema failures. |

---

## `preview_invoice` [#src.rdetoolkit.domain.magic.preview_invoice]

```python
def preview_invoice(
    context: ResolutionContext,
    *,
    options: MagicOptions = _DEFAULT_OPTIONS,
    schema: Mapping[str, Any] | None = None,
    deferred_scopes: frozenset[str] = _NO_DEFERRAL,
) -> ResolutionPreview
```

Inspect interpolation with the same evaluator used by actual resolution.

This operation performs no filesystem access and exposes no invoice
candidate, source values, or resolved values. Failed expressions become
diagnostics instead of being raised.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `context` | `ResolutionContext` | Immutable source snapshots available to the preview. | *required* |
| `options` | `MagicOptions` | Explicit interpolation and missing-value policies. | `_DEFAULT_OPTIONS` |
| `schema` | `Mapping[str, Any] \| None` | Optional destination invoice schema with local references only. Schema validation is skipped when any expression is deferred, because the candidate is then incomplete. | `None` |
| `deferred_scopes` | `frozenset[str]` | Expression scopes (``invoice``, ``invoice-original``, ``invoice-current``, ``metadata``, ``filename``) whose source is not yet available. A token in a deferred scope yields a ``deferred`` diagnostic and its source is never read. A destination containing such a token skips the output checks, since its value is unknown. ``resolve_invoice`` never defers. | `_NO_DEFERRAL` |

**Returns:**

| Type | Description |
| --- | --- |
| `ResolutionPreview` | Ordered redacted diagnostics; preview contract version 1. |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If ``deferred_scopes`` names an unknown expression scope. |

---

## `ResolutionPreview` *dataclass* [#src.rdetoolkit.domain.magic.ResolutionPreview]

```python
class ResolutionPreview(diagnostics: tuple[ResolutionDiagnostic, ...])
```

Deterministic diagnostics without an invoice candidate or data values.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `diagnostics` | `tuple[ResolutionDiagnostic, ...]` | Ordered records for expressions and field-level failures. |
| `schema_version` | `str` | Preview contract version, independent of RunReport. |

### `diagnostics` [#src.rdetoolkit.domain.magic.ResolutionPreview.diagnostics]

```python
diagnostics: tuple[ResolutionDiagnostic, ...]
```

### `schema_version` [#src.rdetoolkit.domain.magic.ResolutionPreview.schema_version]

```python
schema_version: str = field(init=False, default='1')
```

### `to_dict` [#src.rdetoolkit.domain.magic.ResolutionPreview.to_dict]

```python
def to_dict(self) -> dict[str, Any]
```

Return a JSON-compatible preview with no resolved values.

---

## `ResolutionDiagnostic` *dataclass* [#src.rdetoolkit.domain.magic.ResolutionDiagnostic]

```python
class ResolutionDiagnostic(
    destination: str,
    expression: str,
    offset: int,
    source_scope: str,
    source_path: str,
    iteration_index: int,
    status: str,
    reason: str,
    code: int | None,
    message: str,
    remediation: str,
)
```

A value-free record of one expression or destination validation.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `destination` | `str` | Dotted destination field. |
| `expression` | `str` | Validated expression text, without surrounding literals. |
| `offset` | `int` | Character offset of the expression or field-level error. |
| `source_scope` | `str` | Explicit source kind. |
| `source_path` | `str` | Logical source path, never the source value. |
| `iteration_index` | `int` | Zero-based tile index. |
| `status` | `str` | Resolution, omission, explicit disable or error outcome. |
| `reason` | `str` | Stable reason distinguishing missing source/key/null/empty/type. |
| `code` | `int \| None` | Catalogued integer error code, or None for successful outcomes. |
| `message` | `str` | Redacted explanation identifying field and source. |
| `remediation` | `str` | A concrete correction without source data. |

### `code` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.code]

```python
code: int | None
```

### `destination` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.destination]

```python
destination: str
```

### `expression` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.expression]

```python
expression: str
```

### `iteration_index` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.iteration_index]

```python
iteration_index: int
```

### `message` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.message]

```python
message: str
```

### `offset` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.offset]

```python
offset: int
```

### `reason` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.reason]

```python
reason: str
```

### `remediation` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.remediation]

```python
remediation: str
```

### `source_path` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.source_path]

```python
source_path: str
```

### `source_scope` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.source_scope]

```python
source_scope: str
```

### `status` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.status]

```python
status: str
```

### `to_dict` [#src.rdetoolkit.domain.magic.ResolutionDiagnostic.to_dict]

```python
def to_dict(self) -> dict[str, Any]
```

Return this value-free diagnostic as JSON-compatible data.
