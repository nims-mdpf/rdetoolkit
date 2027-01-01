---
title: rdetoolkit.core
slug: rdetoolkit/core
---

`rdetoolkit.core` is where `@node` and `@flow` are defined. You normally import them from the top level, as in `from rdetoolkit import node, flow`. For the concepts, see [`@node` and `@flow`](/rdetoolkit/en/concepts/node-and-flow).

`@flow` takes four arguments: `id`, `error_code`, `error_message`, and `prepare`. When you pass `prepare=fn`, the Runner calls `fn(inputdata, config)` after it loads the configuration and before it decides the registration mode. Use it for preparation such as extracting or reordering input files. If you give the same flow id to another flow, the decorator raises 2007 `DuplicateFlowId` when it is evaluated.

This package also re-exports the functions and classes of the Rust extension that was named `rdetoolkit.core` in v1 (`DirectoryOps`, `ManagedDirectory`, `detect_encoding`, `read_file_with_encoding`, `resize_image_aspect_ratio`). In v2 the extension module was renamed `rdetoolkit._core`, but you can still import them as in v1, with `from rdetoolkit.core import DirectoryOps`.

---

## `node` [#src.rdetoolkit.core.node.node]

```python
def node(
    func: F | None = None,
    *,
    id: str | None = None,
    tags: list[str] | None = None,
    version: str = '0.0.0',
    idempotent: bool = False,
) -> F | Callable[[F], F]
```

Decorate a plain function as a registered, optionally recorded node.

The decorated function stays a plain function: calling it runs the body
immediately and returns its result. Inside a running ``@flow`` each call
is also appended to the call log (``NodeCallRecord``); outside a flow,
nothing is recorded. Use it bare (``@node``) or with keyword arguments.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `func` | `F \| None` | The function to decorate when ``@node`` is used without parentheses. | `None` |
| `id` | `str \| None` | Node id in the registry and the call log. Defaults to ``"<module>.<qualname>"``. Pass one for functions defined inside another function, whose qualname contains ``<locals>`` and is reported by ``rdetoolkit nodes lint`` as E2005 (UnstableNodeId). | `None` |
| `tags` | `list[str] \| None` | Classification tags shown by ``rdetoolkit nodes show``. | `None` |
| `version` | `str` | Version string of the node, kept in its ``NodeSpec``. | `'0.0.0'` |
| `idempotent` | `bool` | Whether calling the node again with the same arguments gives the same result. Kept in its ``NodeSpec`` as metadata. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `F \| Callable[[F], F]` | The decorated function (same signature, with its ``NodeSpec`` as ``__node_spec__``), or a decorator when ``func`` is omitted. |

**Raises:**

| Type | Description |
| --- | --- |
| `RdeRegistryError` | E2001 (DuplicateNodeId) when another node is already registered under the same id. |

**Examples:**

```python
>>> from rdetoolkit import node
>>> @node(tags=["math"], version="1.0.0")
... def scale(values: list[float], factor: float = 2.0) -> list[float]:
...     return [value * factor for value in values]
>>> scale([1.0, 2.5])
[2.0, 5.0]
```

---

## `flow` [#src.rdetoolkit.core.flow.flow]

```python
def flow(
    func: F | None = None,
    *,
    id: str | None = None,
    error_code: int | None = None,
    error_message: str | None = None,
    prepare: PrepareFn | None = None,
) -> F | Callable[[F], F]
```

Decorate a plain Python function as a registered eager flow.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `func` | `F \| None` | Function supplied by the bare decorator form. | `None` |
| `id` | `str \| None` | Optional stable flow identifier. | `None` |
| `error_code` | `int \| None` | User error code applied by the Runner to exceptions raised by the body or by ``prepare``. With only a message supplied, the default code is 3001. A ``StructuredError`` keeps its own code and message. v1 ``catch_exception_with_message`` used code 1, so a rewrite of it passes ``error_code=1`` explicitly (see the migration guide). | `None` |
| `error_message` | `str \| None` | Runner failure message. ``{error}`` is replaced by the body exception's text and ``{error_type}`` by its class name; all other text, including other braces, is kept verbatim. With only a code supplied, the original exception's message is retained. | `None` |
| `prepare` | `PrepareFn \| None` | Optional run-level input preparation, called by the Runner as ``prepare(inputdata, config)`` once per run, after the config is loaded and before the mode is resolved -- so files it writes to ``inputdata`` (a split instrument file, a SmartTable CSV and its zip) decide the mode and the tiles. Both v2 entries (``workflows.run(flow=...)`` and ``rdetoolkit run REF``) run it, ``--validate-only`` included, and it is recorded as ``prepare.*`` run events. ``--validate-only`` therefore may modify ``inputdata``, and a re-run (or ``rdetoolkit repro``) sees the already-prepared inputs, so it must be idempotent. ``config`` is a copy: changing it does not change the run. The error options apply to its failures as to the body's; without them an ordinary exception fails the run with 3001 before any tile. Only the flow the Runner executes is prepared: ``prepare`` on a flow called from inside another flow is not run. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `F \| Callable[[F], F]` | A transparent decorated function, or its decorator. Direct calls retain |
| `F \| Callable[[F], F]` | ordinary exception semantics, including when error options are set, |
| `F \| Callable[[F], F]` | and never run ``prepare``. |

**Raises:**

| Type | Description |
| --- | --- |
| `TypeError` | If ``prepare`` is given and is not callable. |

---

## `DirectoryOps` [#src.rdetoolkit.core.DirectoryOps]

```python
class DirectoryOps(base_dir: str, n_digit: Optional[int] = None)
```

Utility class for managing multiple directories with support for indexed subdirectories.

This class provides functionality to:
- Create and manage base directories
- Create indexed subdirectories under a 'divided' folder
- Access directories via attribute-style notation

**Example:**

\>\>\> ops = DirectoryOps("/path/to/base")
\>\>\> ops.invoice  # Creates "/path/to/base/invoice"
\>\>\> ops.all(2)   # Creates base dirs and divided/0001, divided/0002 subdirs

### `__getattr__` [#src.rdetoolkit.core.DirectoryOps.__getattr__]

```python
def __getattr__(self, name: str) -> ManagedDirectory
```

### `all` [#src.rdetoolkit.core.DirectoryOps.all]

```python
def all(self, idx: Optional[int] = None) -> list[str]
```

Create all supported directories and optionally their indexed subdirectories.

When idx is specified, creates indexed subdirectories under 'divided' folder
for supported directory types.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `idx` | `Optional[int]` | Maximum index for divided subdirectories | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `list[str]` | List[str]: List of created directory paths |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If idx is negative |
| `OSError` | If directory creation fails |

---

## `ManagedDirectory` [#src.rdetoolkit.core.ManagedDirectory]

```python
class ManagedDirectory(
    base_dir: str,
    dirname: str,
    n_digit: Optional[int] = None,
    idx: Optional[int] = None,
)
```

Directory manager that handles index-based subdirectories.

This class manages a directory structure that can include indexed subdirectories
under a 'divided' folder. The directory path is constructed as:
- For idx=0: \{base_dir\}/\{dirname\}
- For idx\>0: \{base_dir\}/divided/\{idx:0\{n_digit\}d\}/\{dirname\}

**Example:**

\>\>\> dir = ManagedDirectory("/path/to/base", "docs")
\>\>\> dir.path  # "/path/to/base/docs"
\>\>\> dir2 = dir(1)  # Creates "/path/to/base/divided/0001/docs"

### `idx` [#src.rdetoolkit.core.ManagedDirectory.idx]

```python
idx: int
```

### `path` [#src.rdetoolkit.core.ManagedDirectory.path]

```python
path: str
```

### `__call__` [#src.rdetoolkit.core.ManagedDirectory.__call__]

```python
def __call__(self, idx: int) -> ManagedDirectory
```

Create a new ManagedDirectory instance with the specified index.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `idx` | `int` | Index for the new directory | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `ManagedDirectory` | New instance with the specified index |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If idx is negative |
| `OSError` | If directory creation fails |

### `create` [#src.rdetoolkit.core.ManagedDirectory.create]

```python
def create(self) -> None
```

Create the managed directory if it doesn't exist.

**Raises:**

| Type | Description |
| --- | --- |
| `OSError` | If directory creation fails |

### `list` [#src.rdetoolkit.core.ManagedDirectory.list]

```python
def list(self) -> list[str]
```

List all files and directories in the managed directory.

**Returns:**

| Type | Description |
| --- | --- |
| `list[str]` | List[str]: List of paths as strings |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If the directory does not exist |
| `OSError` | If reading the directory fails |

---

## `detect_encoding` [#src.rdetoolkit.core.detect_encoding]

```python
def detect_encoding(path: str) -> str
```

---

## `read_file_with_encoding` [#src.rdetoolkit.core.read_file_with_encoding]

```python
def read_file_with_encoding(file_path: str) -> str
```

---

## `resize_image_aspect_ratio` [#src.rdetoolkit.core.resize_image_aspect_ratio]

```python
def resize_image_aspect_ratio(
    input_path: str,
    output_path: str,
    width: int,
    height: int,
) -> None
```
