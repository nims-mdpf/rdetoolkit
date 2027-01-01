---
title: rdetoolkit.result
slug: api/result
---

`rdetoolkit.result` provides the `Result` type, which returns either a success value or a failure value instead of raising an exception. `Result` is a type alias for `Success` and `Failure`. Functions whose names end in `_result`, such as `rdetoolkit.workflows.check_files_result()`, return this type.

The four names can be imported from the top level, as in `from rdetoolkit import Result, Success, Failure, try_result`.

---

## `Result` [#src.rdetoolkit.result.Result]

```python
Result: TypeAlias = Union[Success[T], Failure[E]]
```

---

## `Success` [#src.rdetoolkit.result.Success]

```python
class Success()
```

Represents successful result containing a value.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` |  | The successful result value | *required* |

**Example:**

\>\>\> result = Success(42)
\>\>\> result.value
42
\>\>\> result.is_success()
True

### `value` [#src.rdetoolkit.result.Success.value]

```python
value: T
```

### `is_failure` [#src.rdetoolkit.result.Success.is_failure]

```python
def is_failure(self) -> bool
```

Check if result is a failure.

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | Always False for Success instances |

### `is_success` [#src.rdetoolkit.result.Success.is_success]

```python
def is_success(self) -> bool
```

Check if result is successful.

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | Always True for Success instances |

### `map` [#src.rdetoolkit.result.Success.map]

```python
def map(self, f: Callable[[T], U]) -> Success[U]
```

Transform the success value using provided function.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `f` | `Callable[[T], U]` | Function to transform the value | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Success[U]` | Success with transformed value |

**Example:**

\>\>\> Success(5).map(lambda x: x * 2)
Success(value=10)

### `unwrap` [#src.rdetoolkit.result.Success.unwrap]

```python
def unwrap(self) -> T
```

Extract the success value.

**Returns:**

| Type | Description |
| --- | --- |
| `T` | The wrapped value |

**Example:**

\>\>\> Success(42).unwrap()
42

### `unwrap_or_else` [#src.rdetoolkit.result.Success.unwrap_or_else]

```python
def unwrap_or_else(self, default_fn: Callable[[E], T]) -> T
```

Returns the contained success value, ignoring the default function.

For Success instances, returns the wrapped value without calling default_fn.
This enables lazy evaluation of defaults - the default computation is
skipped entirely when the result is successful.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `default_fn` | `Callable[[E], T]` | A callable that would compute a default value from an error. Not called for Success instances. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `T` | The wrapped success value. |

**Example:**

\>\>\> result = Success(42)
\>\>\> result.unwrap_or_else(lambda e: 0)
42

\>\>\> result = Success("hello")
\>\>\> result.unwrap_or_else(lambda e: "default")
'hello'

---

## `Failure` [#src.rdetoolkit.result.Failure]

```python
class Failure()
```

Represents failure result containing an error.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `error` |  | The error value (typically an Exception) | *required* |

**Example:**

\>\>\> result = Failure(ValueError("Invalid input"))
\>\>\> result.error
ValueError('Invalid input')
\>\>\> result.is_success()
False

### `error` [#src.rdetoolkit.result.Failure.error]

```python
error: E
```

### `is_failure` [#src.rdetoolkit.result.Failure.is_failure]

```python
def is_failure(self) -> bool
```

Check if result is a failure.

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | Always True for Failure instances |

### `is_success` [#src.rdetoolkit.result.Failure.is_success]

```python
def is_success(self) -> bool
```

Check if result is successful.

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | Always False for Failure instances |

### `map` [#src.rdetoolkit.result.Failure.map]

```python
def map(self, f: Callable[[Any], Any]) -> Failure[E]
```

Mapping over a Failure returns the same Failure.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `f` | `Callable[[Any], Any]` | Function (ignored for Failure) | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Failure[E]` | Self (unchanged Failure) |

**Example:**

\>\>\> Failure(ValueError()).map(lambda x: x * 2)
Failure(error=ValueError())

### `unwrap` [#src.rdetoolkit.result.Failure.unwrap]

```python
def unwrap(self) -> Never
```

Attempt to extract value from Failure raises exception.

**Example:**

\>\>\> Failure(ValueError("test")).unwrap()
Traceback (most recent call last):
ValueError: test

### `unwrap_or_else` [#src.rdetoolkit.result.Failure.unwrap_or_else]

```python
def unwrap_or_else(self, default_fn: Callable[[E], T]) -> T
```

Computes a default value from the error using the provided function.

For Failure instances, calls default_fn with the contained error and
returns the result. This enables error-dependent default value computation.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `default_fn` | `Callable[[E], T]` | A callable that takes the error and returns a default value. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `T` | The result of calling default_fn with the contained error. |

**Example:**

\>\>\> result: Result[int, str] = Failure("not found")
\>\>\> result.unwrap_or_else(lambda e: len(e))
9

\>\>\> result = Failure(ValueError("invalid"))
\>\>\> result.unwrap_or_else(lambda e: 0)
0

\>\>\> result = Failure("error")
\>\>\> result.unwrap_or_else(lambda e: f"default: \{e\}")
'default: error'

---

## `try_result` [#src.rdetoolkit.result.try_result]

```python
def try_result(func: Callable[P, T]) -> Callable[P, Result[T, Exception]]
```

Decorator to convert exception-based function to Result-returning function.

Wraps a function that may raise exceptions, converting it to return a Result type.
Successful execution returns Success with the return value.
Any exception raised returns Failure with the exception.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `func` | `Callable[P, T]` | Function that may raise exceptions | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Callable[P, Result[T, Exception]]` | Wrapped function returning Result[T, Exception] |

**Example:**

\>\>\> @try_result
... def divide(a: int, b: int) -\> float:
...     return a / b
...
\>\>\> result = divide(10, 2)
\>\>\> result.unwrap()
5.0
\>\>\> result = divide(10, 0)
\>\>\> isinstance(result.error, ZeroDivisionError)
True

**Type Safety:**

The decorator preserves function signatures and provides full type inference:

\>\>\> @try_result
... def parse_int(s: str) -\> int:
...     return int(s)
...
\>\>\> result: Result[int, Exception] = parse_int("42")
