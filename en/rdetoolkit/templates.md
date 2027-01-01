---
title: rdetoolkit.templates
slug: rdetoolkit/templates
---

`rdetoolkit.templates` provides `ProcessingTemplate` and `@slot` for building processing skeletons. In a processing skeleton, a domain package owns the frame of the processing, and you write only the methods that fill its holes (slots). The CLI calls it a skeleton: `rdetoolkit skeletons list` / `rdetoolkit skeletons show` list skeletons and show their details, and `rdetoolkit new processing` creates starter code.

For usage, see [Use and create processing skeletons](/rdetoolkit/en/usage/processing-templates). For the concepts, see [Processing skeletons and writing in stages](/rdetoolkit/en/concepts/templates).

rdetoolkit itself ships no registered processing skeletons. Install a package that provides skeletons, or pass a module that declares your own with `--module`.

---

## `ProcessingTemplate` [#src.rdetoolkit.templates.ProcessingTemplate]

```python
class ProcessingTemplate()
```

Base class for one-level domain processing template skeletons.

### `__init_subclass__` [#src.rdetoolkit.templates.ProcessingTemplate.__init_subclass__]

```python
def __init_subclass__(cls, **kwargs: Any = {}) -> None
```

Validate and register template subclasses at definition time.

---

## `slot` [#src.rdetoolkit.templates.slot]

```python
def slot(func: F) -> F
```

Mark a skeleton method as a required template slot.

The marker deliberately does not register a node. Concrete overrides are
registered only when a depth-2 user class is defined.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `func` | `F` | Required slot declaration on a template skeleton. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `F` | The declaration unchanged apart from private marker metadata. |
