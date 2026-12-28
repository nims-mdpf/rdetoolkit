## `selected_input_checker` [#src.rdetoolkit.modeproc.selected_input_checker]

```python
def selected_input_checker(
    src_paths: RdeInputDirPaths,
    unpacked_dir_path: Path,
    mode: str | None,
    config: Config | None = None,
) -> IInputFileChecker
```

Determine the appropriate input file checker based on the provided format flags and source paths.

The function scans the source paths to identify the type of input files present. Based on the file type
and format flags provided, it instantiates and returns the appropriate checker.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_paths` | `RdeInputDirPaths` | Paths for the source input files. | *required* |
| `unpacked_dir_path` | `Path` | Directory path for unpacked files. | *required* |
| `mode` | `str \| None` | Format flags indicating which checker mode is enabled. Expected values include "rdeformat", "multidatatile", or None. | *required* |
| `config` | `Config \| None` | Configuration instance for structuring processing execution. Defaults to None. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `IInputFileChecker` | An instance of the appropriate input file checker based on the provided criteria. |

**Note:**

The concrete checker constructors may raise exceptions if their
initialization requirements are not met; those exceptions are not
intercepted here.
