---
title: rdetoolkit.fileops
slug: rdetoolkit/fileops
---

`rdetoolkit.fileops` provides `readf_json`, which reads a JSON file after detecting its character encoding, and `writef_json`, which writes a JSON file. In a flow, you can also use the built-in nodes `read_json` / `save_json` ([rdetoolkit.nodes](</rdetoolkit/en/rdetoolkit/nodes>)).

---

## `readf_json` [#src.rdetoolkit.fileops.readf_json]

```python
def readf_json(path: str | Path) -> dict[str, Any]
```

A function that reads a JSON file and returns the JSON object.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str \| Path` | The path to the JSON file. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The parsed json object. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If an error occurs while processing the file. |

---

## `writef_json` [#src.rdetoolkit.fileops.writef_json]

```python
def writef_json(
    path: str | Path,
    obj: dict[str, Any],
    *,
    enc: str = 'utf_8',
) -> dict[str, Any]
```

Writes an content to a JSON file.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str \| Path` | Path to the destination JSON file. | *required* |
| `obj` | `dict[str, Any]` | Invoice object to be serialized and written. | *required* |
| `enc` | `str` | Encoding to use when writing the file. Defaults to "utf_8". | `'utf_8'` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The parsed json object. |
