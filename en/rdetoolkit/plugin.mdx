---
title: rdetoolkit.plugin
slug: rdetoolkit/plugin
---

`rdetoolkit.plugin` discovers the nodes, templates, and file format handlers that installed packages publish through the `rdetoolkit.plugins` entry point. `rdetoolkit nodes list --plugin` and `rdetoolkit formats list` show what it discovers.

---

## `discover_plugins` [#src.rdetoolkit.plugin.discover_plugins]

```python
def discover_plugins() -> tuple[DiscoveredPlugin, ...]
```

Load and describe installed ``rdetoolkit.plugins`` entry points.

A failing or contract-incompatible third-party entry is reported to stderr
and skipped so inspection commands remain usable.

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[DiscoveredPlugin, ...]` | Successfully discovered plugins in entry-point order. |

---

## `DiscoveredPlugin` *dataclass* [#src.rdetoolkit.plugin.DiscoveredPlugin]

```python
class DiscoveredPlugin(
    name: str,
    node_ids: tuple[str, ...],
    template_ids: tuple[str, ...],
    format_handlers: tuple[FormatHandler, ...],
)
```

Registry provenance and format declarations for one loaded plugin.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `name` | `str` | Entry-point name. |
| `node_ids` | `tuple[str, ...]` | Node identifiers registered while loading the plugin. |
| `template_ids` | `tuple[str, ...]` | Template identifiers registered while loading the plugin. |
| `format_handlers` | `tuple[FormatHandler, ...]` | Declarative format handlers supplied by the plugin. |

### `format_handlers` [#src.rdetoolkit.plugin.DiscoveredPlugin.format_handlers]

```python
format_handlers: tuple[FormatHandler, ...]
```

### `name` [#src.rdetoolkit.plugin.DiscoveredPlugin.name]

```python
name: str
```

### `node_ids` [#src.rdetoolkit.plugin.DiscoveredPlugin.node_ids]

```python
node_ids: tuple[str, ...]
```

### `template_ids` [#src.rdetoolkit.plugin.DiscoveredPlugin.template_ids]

```python
template_ids: tuple[str, ...]
```

---

## `FormatHandler` *dataclass* [#src.rdetoolkit.plugin.FormatHandler]

```python
class FormatHandler(name: str, extensions: tuple[str, ...], target: str)
```

Declarative description of one plugin-provided file format.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `name` | `str` | Human-readable format name. |
| `extensions` | `tuple[str, ...]` | Supported filename extensions, including leading dots. |
| `target` | `str` | Qualified ``pkg.mod:attr`` reference shown to users. |

### `extensions` [#src.rdetoolkit.plugin.FormatHandler.extensions]

```python
extensions: tuple[str, ...]
```

### `name` [#src.rdetoolkit.plugin.FormatHandler.name]

```python
name: str
```

### `target` [#src.rdetoolkit.plugin.FormatHandler.target]

```python
target: str
```
