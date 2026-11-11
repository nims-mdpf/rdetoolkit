## `format_simplified_traceback` [#src.rdetoolkit.errors.format_simplified_traceback]

```python
def format_simplified_traceback(tb_list: list[traceback.FrameSummary]) -> str
```

Formats a simplified version of the traceback information.

This function takes a list of traceback frame summaries and constructs a formatted string representing the call stack.
The formatted string includes indentation and node characters to indicate the call path,
highlighting the file, line number, and function name. The final line of the traceback is marked with a fire emoji.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `tb_list` | `list[traceback.FrameSummary]` | A list of traceback frame summaries to format. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | A formatted string representing the simplified traceback information. |
