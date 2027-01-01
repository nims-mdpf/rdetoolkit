---
title: Core API
slug: rdetoolkit/core
---

## Purpose

This module provides core functionality for RDEToolKit. It is currently under development and will eventually implement the central features of the framework.

## Key Features

### Development Features
- Core framework functionality
- Foundation utilities
- Common interfaces

---

## `core` [#src.rdetoolkit.core]

### `__all__` [#src.rdetoolkit.core.__all__]

```python
__all__ = ['resize_image_aspect_ratio', 'detect_encoding', 'read_file_with_encoding', 'ManagedDirectory', 'DirectoryOps']
```

Built-in mutable sequence.

If no argument is given, the constructor creates a new empty list.
The argument must be an iterable if specified.

### `__doc__` [#src.rdetoolkit.core.__doc__]

```python
__doc__ = ''
```

str(object='') -\> str
str(bytes_or_buffer[, encoding[, errors]]) -\> str

Create a new string object from the given object. If encoding or
errors is specified, then the object must expose a data buffer
that will be decoded using the given encoding and error handler.
Otherwise, returns the result of object.__str__() (if defined)
or repr(object).
encoding defaults to 'utf-8'.
errors defaults to 'strict'.

### `__file__` [#src.rdetoolkit.core.__file__]

```python
__file__ = '.../site-packages/rdetoolkit/core.cpython-313-darwin.so'
```

str(object='') -\> str
str(bytes_or_buffer[, encoding[, errors]]) -\> str

Create a new string object from the given object. If encoding or
errors is specified, then the object must expose a data buffer
that will be decoded using the given encoding and error handler.
Otherwise, returns the result of object.__str__() (if defined)
or repr(object).
encoding defaults to 'utf-8'.
errors defaults to 'strict'.

### `__name__` [#src.rdetoolkit.core.__name__]

```python
__name__ = 'rdetoolkit.core'
```

str(object='') -\> str
str(bytes_or_buffer[, encoding[, errors]]) -\> str

Create a new string object from the given object. If encoding or
errors is specified, then the object must expose a data buffer
that will be decoded using the given encoding and error handler.
Otherwise, returns the result of object.__str__() (if defined)
or repr(object).
encoding defaults to 'utf-8'.
errors defaults to 'strict'.

### `__package__` [#src.rdetoolkit.core.__package__]

```python
__package__ = 'rdetoolkit'
```

str(object='') -\> str
str(bytes_or_buffer[, encoding[, errors]]) -\> str

Create a new string object from the given object. If encoding or
errors is specified, then the object must expose a data buffer
that will be decoded using the given encoding and error handler.
Otherwise, returns the result of object.__str__() (if defined)
or repr(object).
encoding defaults to 'utf-8'.
errors defaults to 'strict'.

### `DirectoryOps` [#src.rdetoolkit.core.DirectoryOps]

```python
class DirectoryOps(base_dir: str, n_digit: Optional[int] = None)
```

This class provides functionality to:
- Create and manage base directories
- Create indexed subdirectories under a "divided" folder
- Access directories via attribute-style notation

#### `__doc__` [#src.rdetoolkit.core.DirectoryOps.__doc__]

```python
__doc__ = '\nThis class provides functionality to:\n- Create and manage base directories\n- Create indexed subdirectories under a "divided" folder\n- Access dir ...
```

str(object='') -\> str
str(bytes_or_buffer[, encoding[, errors]]) -\> str

Create a new string object from the given object. If encoding or
errors is specified, then the object must expose a data buffer
that will be decoded using the given encoding and error handler.
Otherwise, returns the result of object.__str__() (if defined)
or repr(object).
encoding defaults to 'utf-8'.
errors defaults to 'strict'.

#### `__module__` [#src.rdetoolkit.core.DirectoryOps.__module__]

```python
__module__ = 'rdetoolkit.core'
```

str(object='') -\> str
str(bytes_or_buffer[, encoding[, errors]]) -\> str

Create a new string object from the given object. If encoding or
errors is specified, then the object must expose a data buffer
that will be decoded using the given encoding and error handler.
Otherwise, returns the result of object.__str__() (if defined)
or repr(object).
encoding defaults to 'utf-8'.
errors defaults to 'strict'.

#### `__getattr__` [#src.rdetoolkit.core.DirectoryOps.__getattr__]

```python
def __getattr__(self, name: str) -> ManagedDirectory
```

#### `__getattribute__` [#src.rdetoolkit.core.DirectoryOps.__getattribute__]

```python
def __getattribute__(self, name)
```

Return getattr(self, name).

#### `__new__` [#src.rdetoolkit.core.DirectoryOps.__new__]

```python
def __new__(*args, **kwargs)
```

Create and return a new object.  See help(type) for accurate signature.

#### `__repr__` [#src.rdetoolkit.core.DirectoryOps.__repr__]

```python
def __repr__(self)
```

Return repr(self).

#### `all` [#src.rdetoolkit.core.DirectoryOps.all]

```python
def all(self, idx: Optional[int] = None) -> list[str]
```

Create all supported directories and optionally their indexed subdirectories.

When `idx` is specified, creates indexed subdirectories under the "divided" folder
for each supported directory.

# Arguments
- `idx`: Optional index specifying how many subdirectories to create.

# Returns
A list of created directory paths as strings.

# Errors
Returns an error if any directory creation fails.

### `ManagedDirectory` [#src.rdetoolkit.core.ManagedDirectory]

```python
class ManagedDirectory(
    base_dir: str,
    dirname: str,
    n_digit: Optional[int] = None,
    idx: Optional[int] = None,
)
```

A directory manager that handles index-based subdirectories.

This class manages a directory structure that can include indexed subdirectories
under a "divided" folder. The directory path is constructed as:

- For `idx=0`: `{base_dir}/{dirname}`
- For `idx>0`: `{base_dir}/divided/{idx:0{n_digit}d}/{dirname}`

```

#### `__doc__` [#src.rdetoolkit.core.ManagedDirectory.__doc__]

```python
__doc__ = 'A directory manager that handles index-based subdirectories.\n\nThis class manages a directory structure that can include indexed subdirectories\nund ...
```

str(object='') -\> str
str(bytes_or_buffer[, encoding[, errors]]) -\> str

Create a new string object from the given object. If encoding or
errors is specified, then the object must expose a data buffer
that will be decoded using the given encoding and error handler.
Otherwise, returns the result of object.__str__() (if defined)
or repr(object).
encoding defaults to 'utf-8'.
errors defaults to 'strict'.

#### `__module__` [#src.rdetoolkit.core.ManagedDirectory.__module__]

```python
__module__ = 'rdetoolkit.core'
```

str(object='') -\> str
str(bytes_or_buffer[, encoding[, errors]]) -\> str

Create a new string object from the given object. If encoding or
errors is specified, then the object must expose a data buffer
that will be decoded using the given encoding and error handler.
Otherwise, returns the result of object.__str__() (if defined)
or repr(object).
encoding defaults to 'utf-8'.
errors defaults to 'strict'.

#### `idx` *property* [#src.rdetoolkit.core.ManagedDirectory.idx]

```python
idx: int
```

#### `path` *property* [#src.rdetoolkit.core.ManagedDirectory.path]

```python
path: str
```

Get the full path of the managed directory without creating it.

# Returns
A string representing the full path to this directory.

# Errors
No errors will be raised here; this is purely a getter.

#### `__call__` [#src.rdetoolkit.core.ManagedDirectory.__call__]

```python
def __call__(self, *args, **kwargs) -> ManagedDirectory
```

Call self as a function.

#### `__new__` [#src.rdetoolkit.core.ManagedDirectory.__new__]

```python
def __new__(*args, **kwargs)
```

Create and return a new object.  See help(type) for accurate signature.

#### `__repr__` [#src.rdetoolkit.core.ManagedDirectory.__repr__]

```python
def __repr__(self)
```

Return repr(self).

#### `__str__` [#src.rdetoolkit.core.ManagedDirectory.__str__]

```python
def __str__(self)
```

Return str(self).

#### `create` [#src.rdetoolkit.core.ManagedDirectory.create]

```python
def create(self) -> None
```

Create the managed directory if it doesn't exist.

# Errors
Returns an error if directory creation fails.

#### `list` [#src.rdetoolkit.core.ManagedDirectory.list]

```python
def list(self) -> list[str]
```

List all files and directories in the managed directory.

# Returns
A list of strings representing file and directory paths inside this directory.

# Errors
Returns an error if the directory does not exist or if reading the directory fails.

### `detect_encoding` [#src.rdetoolkit.core.detect_encoding]

```python
def detect_encoding(path: str) -> str
```

### `read_file_with_encoding` [#src.rdetoolkit.core.read_file_with_encoding]

```python
def read_file_with_encoding(file_path)
```

### `read_from_json_file` [#src.rdetoolkit.core.read_from_json_file]

```python
def read_from_json_file(path: str) -> str
```

### `resize_image_aspect_ratio` [#src.rdetoolkit.core.resize_image_aspect_ratio]

```python
def resize_image_aspect_ratio(
    input_path: str,
    output_path: str,
    width: int,
    height: int,
) -> None
```

---

## Practical Usage

### Basic Usage

```python title="core_usage.py"
from rdetoolkit import core

# Core functionality usage examples will be provided after development completion
print("Core module is under development")
```

:::note[Development Status]
This module is currently under development. API documentation will be updated as features are implemented.
:::

### Available Classes

The core module provides the following main classes:

- **ManagedDirectory**: Directory management functionality
- **DirectoryOps**: Directory operations and utilities
