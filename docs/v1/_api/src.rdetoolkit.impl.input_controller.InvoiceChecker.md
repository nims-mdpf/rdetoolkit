## `InvoiceChecker` [#src.rdetoolkit.impl.input_controller.InvoiceChecker]

```python
class InvoiceChecker(unpacked_dir_basename: Path)
```

A checker class to determine and parse the invoice mode.

This class groups and checks invoice files, specifically identifying zip files, Excel invoice files,
and other types of files.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `out_dir_temp` | `Path` | Temporary directory for the unpacked content. |

**Note:**

For the purpose of this checker, notable files are primarily Excel invoices with a specific naming convention.

### `checker_type` *property* [#src.rdetoolkit.impl.input_controller.InvoiceChecker.checker_type]

```python
checker_type: str
```

Return the type identifier for this checker.

### `out_dir_temp` [#src.rdetoolkit.impl.input_controller.InvoiceChecker.out_dir_temp]

```python
out_dir_temp = unpacked_dir_basename
```

### `parse` [#src.rdetoolkit.impl.input_controller.InvoiceChecker.parse]

```python
def parse(self, src_dir_input: Path) -> tuple[RawFiles, Path | None]
```

Parses the source input directory, grouping files based on their type.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_dir_input` | `Path` | Source directory containing the input files. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `tuple[RawFiles, Path \| None]` | tuple[RawFiles, Optional[Path]]: - RawFiles: A list of tuples where each tuple contains file paths grouped as 'other files'. - Optional[Path]: This is always None for this implementation. |

**Note:**

This method uses legacy InputFilesGroup for backward compatibility.
New implementations should consider FileGroup for enhanced type safety.
Migration path: RawFiles -\> list[FileGroup] in future version.
