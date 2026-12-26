## `log_decorator` [#src.rdetoolkit.rdelogger.log_decorator]

```python
def log_decorator() -> Callable
```

A decorator function that logs the start and end of a decorated function.

**Returns:**

| Type | Description |
| --- | --- |
| `Callable` | The decorated function. |

**Example:**

```python
@log_decorator()
def my_function():
    print("Hello, World!")
my_function()
# Output:
# my_function     --> Start
# Hello, World!
# my_function     <-- End
```
