---
title: rdetoolkit.cmd.validate
slug: rdetoolkit/cmd/validate
---

`rdetoolkit.cmd.validate` implements the subcommands of the CLI command `validate`. The exit code is 0 when validation passes, 1 when there are validation errors, and 2 for usage errors such as a file that cannot be found.

---

## `InvoiceSchemaCommand` [#src.rdetoolkit.cmd.validate.InvoiceSchemaCommand]

```python
class InvoiceSchemaCommand(schema_path: Union[str, Path])
```

Command to validate invoice schema JSON files.

This command validates the structure and content of invoice.schema.json
files using the InvoiceValidator's pre-validation logic.

### `schema_path` [#src.rdetoolkit.cmd.validate.InvoiceSchemaCommand.schema_path]

```python
schema_path: Path = Path(schema_path) if isinstance(schema_path, str) else schema_path
```

### `execute` [#src.rdetoolkit.cmd.validate.InvoiceSchemaCommand.execute]

```python
def execute(self) -> ValidationResult
```

Execute invoice schema validation.

**Returns:**

| Type | Description |
| --- | --- |
| `ValidationResult` | ValidationResult with validation outcome |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If schema file does not exist |

---

## `MetadataDefCommand` [#src.rdetoolkit.cmd.validate.MetadataDefCommand]

```python
class MetadataDefCommand(metadata_def_path: Union[str, Path])
```

Command to validate metadata definition JSON files.

This command validates metadata definition files using the
MetadataDefinitionValidator (for metadata-def.json structure).

**Note:**

This is separate from MetadataCommand which validates metadata.json
data files against metadata definition schemas.

### `metadata_def_path` [#src.rdetoolkit.cmd.validate.MetadataDefCommand.metadata_def_path]

```python
metadata_def_path: Path = Path(metadata_def_path) if isinstance(metadata_def_path, str) else metadata_def_path
```

### `execute` [#src.rdetoolkit.cmd.validate.MetadataDefCommand.execute]

```python
def execute(self) -> ValidationResult
```

Execute metadata definition validation.

**Returns:**

| Type | Description |
| --- | --- |
| `ValidationResult` | ValidationResult with validation outcome |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If metadata definition file does not exist |

---

## `InvoiceCommand` [#src.rdetoolkit.cmd.validate.InvoiceCommand]

```python
class InvoiceCommand(
    invoice_path: Union[str, Path],
    schema_path: Union[str, Path],
)
```

Command to validate invoice data files against schema.

This command validates invoice.json files using the InvoiceValidator
to ensure data conforms to the invoice schema.

### `invoice_path` [#src.rdetoolkit.cmd.validate.InvoiceCommand.invoice_path]

```python
invoice_path: Path = Path(invoice_path) if isinstance(invoice_path, str) else invoice_path
```

### `schema_path` [#src.rdetoolkit.cmd.validate.InvoiceCommand.schema_path]

```python
schema_path: Path = Path(schema_path) if isinstance(schema_path, str) else schema_path
```

### `execute` [#src.rdetoolkit.cmd.validate.InvoiceCommand.execute]

```python
def execute(self) -> ValidationResult
```

Execute invoice validation.

**Returns:**

| Type | Description |
| --- | --- |
| `ValidationResult` | ValidationResult with validation outcome |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If invoice or schema file does not exist |

---

## `MetadataCommand` [#src.rdetoolkit.cmd.validate.MetadataCommand]

```python
class MetadataCommand(
    metadata_path: Union[str, Path],
    schema_path: Union[str, Path],
)
```

Command to validate metadata data files against definition schema.

This command validates metadata.json files using the MetadataValidator
to ensure data conforms to the metadata definition.

### `metadata_path` [#src.rdetoolkit.cmd.validate.MetadataCommand.metadata_path]

```python
metadata_path: Path = Path(metadata_path) if isinstance(metadata_path, str) else metadata_path
```

### `schema_path` [#src.rdetoolkit.cmd.validate.MetadataCommand.schema_path]

```python
schema_path: Path = Path(schema_path) if isinstance(schema_path, str) else schema_path
```

### `execute` [#src.rdetoolkit.cmd.validate.MetadataCommand.execute]

```python
def execute(self) -> ValidationResult
```

Execute metadata validation.

**Returns:**

| Type | Description |
| --- | --- |
| `ValidationResult` | ValidationResult with validation outcome |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If metadata or schema file does not exist |

---

## `ValidateAllCommand` [#src.rdetoolkit.cmd.validate.ValidateAllCommand]

```python
class ValidateAllCommand(project_dir: str | Optional[Path] = None)
```

Command to discover and validate all standard RDE files in a project.

This command implements automatic discovery of RDE files based on the
standard project layout created by the 'init' command, then validates
each discovered file.

Standard RDE project structure:
- container/data/tasksupport/invoice.schema.json
- container/data/tasksupport/metadata-def.json
- template/tasksupport/invoice.schema.json
- template/tasksupport/metadata-def.json
- input/invoice/invoice.json (with schema discovery)
- input/metadata/metadata.json (with schema discovery, optional)

A project created by v1 has templates/tasksupport/ instead of
template/tasksupport/. When template/tasksupport/ does not exist, the old
directory is read and a deprecation warning is reported (#615).

### `project_dir` [#src.rdetoolkit.cmd.validate.ValidateAllCommand.project_dir]

```python
project_dir: Path = Path.cwd() if project_dir is None else Path(project_dir)
```

### `execute` [#src.rdetoolkit.cmd.validate.ValidateAllCommand.execute]

```python
def execute(self) -> list[ValidationResult]
```

Execute validation for all discovered files.

**Returns:**

| Type | Description |
| --- | --- |
| `list[ValidationResult]` | List of ValidationResult objects for all validations |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If project directory does not exist |

---

## `ValidationResult` *dataclass* [#src.rdetoolkit.cmd.validate.ValidationResult]

```python
class ValidationResult(
    target: str,
    is_valid: bool,
    errors: list[ValidationError],
    warnings: list[ValidationWarning],
)
```

Unified validation result structure.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `target` | `str` | Path or identifier being validated |
| `is_valid` | `bool` | Whether validation passed |
| `errors` | `list[ValidationError]` | List of validation errors |
| `warnings` | `list[ValidationWarning]` | List of validation warnings |

### `errors` [#src.rdetoolkit.cmd.validate.ValidationResult.errors]

```python
errors: list[ValidationError]
```

### `has_errors` *property* [#src.rdetoolkit.cmd.validate.ValidationResult.has_errors]

```python
has_errors: bool
```

Check if result has errors.

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | True if there are any errors, False otherwise |

### `has_warnings` *property* [#src.rdetoolkit.cmd.validate.ValidationResult.has_warnings]

```python
has_warnings: bool
```

Check if result has warnings.

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | True if there are any warnings, False otherwise |

### `is_valid` [#src.rdetoolkit.cmd.validate.ValidationResult.is_valid]

```python
is_valid: bool
```

### `target` [#src.rdetoolkit.cmd.validate.ValidationResult.target]

```python
target: str
```

### `warnings` [#src.rdetoolkit.cmd.validate.ValidationResult.warnings]

```python
warnings: list[ValidationWarning]
```

---

## `determine_exit_code` [#src.rdetoolkit.cmd.validate.determine_exit_code]

```python
def determine_exit_code(result: ValidationResult, strict: bool = False) -> int
```

Determine CLI exit code from validation result.

Exit codes:
- 0: Validation passed
- 1: Validation failed (errors or warnings in strict mode)
- 2: Usage/argument errors (handled by CLI layer)

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `result` | `ValidationResult` | Validation result | *required* |
| `strict` | `bool` | If True, treat warnings as failures | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `int` | Exit code (0 or 1) |
