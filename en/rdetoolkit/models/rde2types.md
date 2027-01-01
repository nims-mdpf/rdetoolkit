---
title: rdetoolkit.models.rde2types
slug: rdetoolkit/models/rde2types
---

`rdetoolkit.models.rde2types` defines the path types that v1 callbacks receive. A callback for the v1 entry point `run(custom_dataset_function=...)` receives `(srcpaths: RdeInputDirPaths, resource_paths: RdeOutputResourcePath)`, or `RdeDatasetPaths`, which bundles the two. A v2 flow uses the reserved types `InputPaths` and `OutputContext` instead ([rdetoolkit.types](</rdetoolkit/en/rdetoolkit/types>)).

The `smarttable_rowfile=` argument of `RdeOutputResourcePath` is a deprecated alias of `smarttable_rawfile`.

---

## `RdeInputDirPaths` *dataclass* [#src.rdetoolkit.models.rde2types.RdeInputDirPaths]

```python
class RdeInputDirPaths(
    inputdata: Path,
    invoice: Path,
    tasksupport: Path,
    config: Config = ...,
)
```

Input directory paths for RDE workflow processing.

This class encapsulates the directory structure for input data in the RDE workflow.
It provides access to raw data files, invoice configuration, and task support files
that custom processing functions can read and utilize.

**The typical directory structure is:**

container/data/
    inputdata/        # Raw input data files (CSV, images, etc.)
    invoice/          # Invoice configuration (invoice.json)
    tasksupport/      # Task support files (config, schemas, templates)

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `inputdata` | `Path` | Path to the input data directory containing unprocessed input files. This is the primary location where custom processing functions read data from. Common file types: CSV, Excel, images (PNG/JPG), text files, ZIP archives. |
| `invoice` | `Path` | Path to the invoice directory containing invoice.json and related files. The invoice defines the dataset structure, metadata schema, and processing configuration. Custom functions typically read invoice.json for metadata definitions and validation rules. |
| `tasksupport` | `Path` | Path to the task support directory containing auxiliary files such as configuration files (config.toml), schema definitions, CSV templates (default_value.csv), and metadata definitions (metadata-def.json). |
| `config` | `Config` | Configuration object controlling workflow behavior. Contains system settings (extended_mode, save_raw, etc.), MultiDataTile settings, and SmartTable configuration. Custom functions can access this to adjust processing based on the current execution mode. |

**Properties:**

default_csv: Path to the 'default_value.csv' file in tasksupport directory.
    This CSV file provides default values for metadata fields when not
    explicitly specified in the input data.

**Examples:**

Accessing input data files:
    \>\>\> def process_data(srcpaths: RdeInputDirPaths, output):
    ...     # Iterate over all files in inputdata directory
    ...     for file_path in srcpaths.inputdata.glob("*.csv"):
    ...         df = pd.read_csv(file_path)
    ...         # Process dataframe
    ...         pass

Reading invoice configuration:
    \>\>\> def process_data(srcpaths: RdeInputDirPaths, output):
    ...     import json
    ...     invoice_file = srcpaths.invoice / "invoice.json"
    ...     with open(invoice_file) as f:
    ...         invoice_data = json.load(f)
    ...         # Use invoice metadata definitions
    ...         metadata = invoice_data.get("metadata", [])

Checking configuration mode:
    \>\>\> def process_data(srcpaths: RdeInputDirPaths, output):
    ...     if srcpaths.config.system.extended_mode == "MultiDataTile":
    ...         # Process for MultiDataTile mode
    ...         pass
    ...     elif srcpaths.config.system.extended_mode == "SmartTable":
    ...         # Process for SmartTable mode
    ...         pass

Using task support files:
    \>\>\> def process_data(srcpaths: RdeInputDirPaths, output):
    ...     # Read default values
    ...     default_csv = srcpaths.default_csv
    ...     if default_csv.exists():
    ...         defaults = pd.read_csv(default_csv)
    ...
    ...     # Read metadata definitions
    ...     metadata_def = srcpaths.tasksupport / "metadata-def.json"
    ...     if metadata_def.exists():
    ...         with open(metadata_def) as f:
    ...             metadata_schema = json.load(f)

**Notes:**

- All Path objects are pathlib.Path instances
- Use Path.exists() to check file/directory existence before access
- Path.glob() and Path.rglob() enable pattern-based file discovery
- config.system.extended_mode determines execution mode (None, "MultiDataTile", "SmartTable")
- Invoice directory structure depends on execution mode

**See Also:**

- RdeOutputResourcePath: Output path structure for processed data
- RdeDatasetPaths: Unified view of input and output paths
- workflows.run: Main workflow function that provides these paths

### `config` [#src.rdetoolkit.models.rde2types.RdeInputDirPaths.config]

```python
config: Config = field(default_factory=create_default_config)
```

### `default_csv` *property* [#src.rdetoolkit.models.rde2types.RdeInputDirPaths.default_csv]

```python
default_csv: Path
```

Returns the path to the 'default_value.csv' file.

If `tasksupport` is set, this path is used.
If not set, the default path under 'data/tasksupport' is used.

**Returns:**

| Type | Description |
| --- | --- |
| `Path` | Path to the 'default_value.csv' file. |

### `inputdata` [#src.rdetoolkit.models.rde2types.RdeInputDirPaths.inputdata]

```python
inputdata: Path
```

### `invoice` [#src.rdetoolkit.models.rde2types.RdeInputDirPaths.invoice]

```python
invoice: Path
```

### `tasksupport` [#src.rdetoolkit.models.rde2types.RdeInputDirPaths.tasksupport]

```python
tasksupport: Path
```

---

## `RdeOutputResourcePath` *dataclass* [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath]

```python
class RdeOutputResourcePath(
    raw: Path,
    nonshared_raw: Path,
    rawfiles: tuple[Path, ...],
    struct: Path,
    main_image: Path,
    other_image: Path,
    meta: Path,
    thumbnail: Path,
    logs: Path,
    invoice: Path,
    invoice_schema_json: Path,
    invoice_org: Path,
    smarttable_rawfile: Path | None = ...,
    smarttable_row_data: dict[str, Any] | None = ...,
    temp: Path | None = ...,
    invoice_patch: Path | None = ...,
    attachment: Path | None = ...,
    smarttable_rowfile: Path | None = ...,
)
```

Output resource paths for RDE workflow processing.

This class encapsulates the directory structure for output data in the RDE workflow.
Custom processing functions write their results to these directories, which are then
packaged into the final RDE dataset structure.

**The typical directory structure is:**

container/data/invoice/
    raw/              # Preserved raw input files
    nonshared_raw/    # Non-shared raw input files
    structured/       # Structured data outputs (CSV, Parquet, etc.)
    main_image/       # Primary visualization images
    other_image/      # Additional visualization images
    meta/             # Metadata JSON files
    thumbnail/        # Thumbnail preview images
    logs/             # Processing log files

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `raw` | `Path` | Path to the raw data directory for preserving original input files. Files copied here are included in the final dataset package for reproducibility. Controlled by config.system.save_raw setting. |
| `nonshared_raw` | `Path` | Path to the non-shared raw data directory. Similar to raw but for files that should not be shared externally. Controlled by config.system.save_nonshared_raw setting. |
| `rawfiles` | `tuple[Path, ...]` | Tuple of input file paths being processed in the current iteration. In standard mode, contains all input files. In MultiDataTile mode, contains files for the current tile. In SmartTable mode, contains the current row's associated files. Use this to identify which files triggered the current processing. |
| `struct` | `Path` | Path to the structured data directory for processed outputs. Save tabular data, analysis results, or transformed data here. Common formats: CSV, JSON, Parquet, Arrow. Files here are registered in the dataset metadata automatically. |
| `main_image` | `Path` | Path to the main image directory for primary visualizations. Save the most important plots, graphs, or representative images here. Common formats: PNG, JPG, SVG, PDF. Typically used for dataset preview images. |
| `other_image` | `Path` | Path to the other image directory for auxiliary visualizations. Save supplementary charts, diagnostic plots, or additional figures here. Same format support as main_image. |
| `meta` | `Path` | Path to the metadata directory for JSON metadata files. Save extracted metadata, processing parameters, or analysis summaries here. Format: JSON only. Files here are merged into dataset metadata. |
| `thumbnail` | `Path` | Path to the thumbnail directory for preview images. Thumbnail images are automatically generated for supported file types. Manual thumbnails can also be saved here for custom preview images. Controlled by config.system.save_thumbnail_image setting. |
| `logs` | `Path` | Path to the logs directory for processing logs and diagnostics. Save execution logs, error reports, or debugging information here. Helps track processing history and troubleshoot issues. |
| `invoice` | `Path` | Path to the invoice directory for dataset configuration. Contains invoice.json (dataset metadata) and invoice.schema.json. Custom functions can read but typically should not modify these directly. |
| `invoice_schema_json` | `Path` | Path to the invoice.schema.json file. Defines the JSON schema for validating invoice.json structure. Use this to understand expected metadata structure. |
| `invoice_org` | `Path` | Path to the original invoice.json backup. Preserved copy of the original invoice.json before processing. Useful for comparing changes or recovering original configuration. |
| `smarttable_rawfile` | `Path \| None` | Optional path to the SmartTable-generated row CSV file. Set only in SmartTable mode; ``None`` otherwise. Contains the current row being processed. File name format: fsmarttable_\<row_index\>.csv |
| `smarttable_row_data` | `dict[str, Any] \| None` | Optional dictionary of parsed SmartTable row data. Available only in SmartTable mode. Contains column names as keys. Use this to access row-specific metadata like sample names, parameters, etc. Example: row_data.get("sample/name", "") or row_data.get("basic/dataName", "") |
| `temp` | `Path \| None` | Optional path to the temporary directory for intermediate files. Use this for temporary processing files that should not be in the final dataset. Files here are typically cleaned up after processing. |
| `invoice_patch` | `Path \| None` | Optional path to the invoice patch directory. Used for storing invoice modification fragments that are merged later. Advanced feature for dynamic metadata updates. |
| `attachment` | `Path \| None` | Optional path to the attachment directory. Used for storing additional files that should be attached to the dataset but don't fit into the standard output categories. |

**Examples:**

Saving processed data:
    \>\>\> def process_data(srcpaths, resource_paths: RdeOutputResourcePath):
    ...     import pandas as pd
    ...
    ...     # Process and save structured data
    ...     result_df = pd.DataFrame(\{"col1": [1, 2, 3], "col2": [4, 5, 6]\})
    ...     output_file = resource_paths.struct / "processed_results.csv"
    ...     result_df.to_csv(output_file, index=False)
    ...
    ...     # Generate and save main visualization
    ...     import matplotlib.pyplot as plt
    ...     plt.figure()
    ...     plt.plot([1, 2, 3], [4, 5, 6])
    ...     figure_file = resource_paths.main_image / "plot.png"
    ...     plt.savefig(figure_file)
    ...     plt.close()

Creating subdirectories:
    \>\>\> def process_data(srcpaths, resource_paths: RdeOutputResourcePath):
    ...     # Organize outputs into subdirectories
    ...     analysis_dir = resource_paths.struct / "analysis"
    ...     analysis_dir.mkdir(exist_ok=True)
    ...
    ...     summary_file = analysis_dir / "summary.json"
    ...     with open(summary_file, "w") as f:
    ...         json.dump(\{"status": "complete"\}, f)

Preserving raw files:
    \>\>\> def process_data(srcpaths, resource_paths: RdeOutputResourcePath):
    ...     # Copy specific input files to raw directory
    ...     for raw_file in resource_paths.rawfiles:
    ...         if raw_file.suffix == ".csv":
    ...             import shutil
    ...             dest = resource_paths.raw / raw_file.name
    ...             shutil.copy2(raw_file, dest)

Saving metadata:
    \>\>\> def process_data(srcpaths, resource_paths: RdeOutputResourcePath):
    ...     import json
    ...
    ...     # Save processing metadata
    ...     metadata = \{
    ...         "processing_date": "2024-01-01",
    ...         "algorithm": "custom_analysis",
    ...         "parameters": \{"threshold": 0.5\}
    ...     \}
    ...     meta_file = resource_paths.meta / "processing_info.json"
    ...     with open(meta_file, "w") as f:
    ...         json.dump(metadata, f, indent=2)

Using SmartTable row data:
    \>\>\> def process_data(srcpaths, resource_paths: RdeOutputResourcePath):
    ...     # Access SmartTable row-specific data
    ...     if resource_paths.smarttable_row_data:
    ...         sample_name = resource_paths.smarttable_row_data.get("sample/name", "")
    ...         data_name = resource_paths.smarttable_row_data.get("basic/dataName", "")
    ...
    ...         # Use row data for file naming
    ...         output_file = resource_paths.struct / f"\{sample_name\}_results.csv"

Saving structured data formats:
    \>\>\> def process_data(srcpaths, resource_paths: RdeOutputResourcePath):
    ...     import polars as pl
    ...
    ...     # Save as Parquet for efficient storage
    ...     df = pl.DataFrame(\{"a": [1, 2, 3], "b": [4, 5, 6]\})
    ...     parquet_file = resource_paths.struct / "data.parquet"
    ...     df.write_parquet(parquet_file)

**Notes:**

- All output directories are automatically created by the workflow
- Use pathlib.Path methods for file operations (write_text, write_bytes, etc.)
- Create subdirectories as needed with Path.mkdir(exist_ok=True)
- Ensure file names are valid across platforms (avoid special characters: / \\ : * ? " \< \> |)
- Use appropriate file extensions for proper type detection (.csv, .json, .png, etc.)
- Files in struct/ and meta/ are automatically registered in dataset metadata
- SmartTable mode provides row-specific data via smarttable_row_data
- Check Path.exists() and handle None for optional paths (temp, invoice_patch, attachment)

**See Also:**

- RdeInputDirPaths: Input path structure for source data
- RdeDatasetPaths: Unified view of input and output paths
- workflows.run: Main workflow function that provides these paths
- Config: Configuration controlling save_raw, save_thumbnail_image, and extended_mode

### `attachment` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.attachment]

```python
attachment: Path | None = None
```

### `invoice` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.invoice]

```python
invoice: Path
```

### `invoice_org` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.invoice_org]

```python
invoice_org: Path
```

### `invoice_patch` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.invoice_patch]

```python
invoice_patch: Path | None = None
```

### `invoice_schema_json` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.invoice_schema_json]

```python
invoice_schema_json: Path
```

### `logs` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.logs]

```python
logs: Path
```

### `main_image` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.main_image]

```python
main_image: Path
```

### `meta` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.meta]

```python
meta: Path
```

### `nonshared_raw` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.nonshared_raw]

```python
nonshared_raw: Path
```

### `other_image` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.other_image]

```python
other_image: Path
```

### `raw` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.raw]

```python
raw: Path
```

### `rawfiles` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.rawfiles]

```python
rawfiles: tuple[Path, ...]
```

### `smarttable_rawfile` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.smarttable_rawfile]

```python
smarttable_rawfile: Path | None = None
```

### `smarttable_row_data` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.smarttable_row_data]

```python
smarttable_row_data: dict[str, Any] | None = None
```

### `smarttable_rowfile` *property* [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.smarttable_rowfile]

```python
smarttable_rowfile: Path | None
```

Deprecated alias for :pyattr:`smarttable_rawfile`.

### `struct` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.struct]

```python
struct: Path
```

### `temp` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.temp]

```python
temp: Path | None = None
```

### `thumbnail` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.thumbnail]

```python
thumbnail: Path
```

### `__post_init__` [#src.rdetoolkit.models.rde2types.RdeOutputResourcePath.__post_init__]

```python
def __post_init__(self, smarttable_rowfile: object = None) -> None
```

---

## `RdeDatasetPaths` *dataclass* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths]

```python
class RdeDatasetPaths(input_paths, output_paths)
```

Unified view over input and output paths used by dataset callbacks.

This class bundles the existing :class:`RdeInputDirPaths` and
:class:`RdeOutputResourcePath` instances while preserving the original
structures for backwards compatibility.  Callbacks using the new
single-argument style receive an instance of this class.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `input_paths` | `RdeInputDirPaths` | Original input directory information. |
| `output_paths` | `RdeOutputResourcePath` | Original output resource path information. |

### `attachment` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.attachment]

```python
attachment: Path | None
```

Return the directory for attachment files if available.

### `config` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.config]

```python
config: Config
```

Return the configuration associated with the dataset.

### `default_csv` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.default_csv]

```python
default_csv: Path
```

Return the resolved default CSV path.

### `input_paths` [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.input_paths]

```python
input_paths: RdeInputDirPaths
```

### `inputdata` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.inputdata]

```python
inputdata: Path
```

Return the input data directory.

### `invoice` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.invoice]

```python
invoice: Path
```

Return the output-side invoice directory.

### `invoice_org` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.invoice_org]

```python
invoice_org: Path
```

Return the path to the original invoice.json file.

### `invoice_patch` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.invoice_patch]

```python
invoice_patch: Path | None
```

Return the directory for invoice patch files if available.

### `invoice_schema_json` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.invoice_schema_json]

```python
invoice_schema_json: Path
```

Return the path to the invoice schema file.

### `logs` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.logs]

```python
logs: Path
```

Return the logs output directory.

### `main_image` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.main_image]

```python
main_image: Path
```

Return the main image output directory.

### `meta` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.meta]

```python
meta: Path
```

Return the metadata output directory.

### `metadata_def_json` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.metadata_def_json]

```python
metadata_def_json: Path
```

Return the path to metadata-def.json under tasksupport.

### `nonshared_raw` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.nonshared_raw]

```python
nonshared_raw: Path
```

Return the output directory for non-shared raw data.

### `other_image` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.other_image]

```python
other_image: Path
```

Return the auxiliary image output directory.

### `output_paths` [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.output_paths]

```python
output_paths: RdeOutputResourcePath
```

### `raw` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.raw]

```python
raw: Path
```

Return the output directory for raw data.

### `rawfiles` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.rawfiles]

```python
rawfiles: tuple[Path, ...]
```

Return the tuple of raw input files for the dataset.

### `smarttable_rawfile` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.smarttable_rawfile]

```python
smarttable_rawfile: Path | None
```

Return SmartTable row CSV path (None outside SmartTable mode).

### `smarttable_row_data` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.smarttable_row_data]

```python
smarttable_row_data: dict[str, Any] | None
```

Return parsed SmartTable row data as dictionary.

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any] \| None` | Dictionary containing the row data with column names as keys, |
| `dict[str, Any] \| None` | or None if not in SmartTable mode or data not available. |

**Example:**

\>\>\> paths = RdeDatasetPaths(input_paths, output_paths)
\>\>\> row_data = paths.smarttable_row_data
\>\>\> if row_data:
...     sample_name = row_data.get("sample/name", "")
...     data_name = row_data.get("basic/dataName", "")

### `smarttable_rowfile` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.smarttable_rowfile]

```python
smarttable_rowfile: Path | None
```

Deprecated alias for :pyattr:`smarttable_rawfile`.

### `struct` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.struct]

```python
struct: Path
```

Return the structured output directory.

### `tasksupport` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.tasksupport]

```python
tasksupport: Path
```

Return the tasksupport directory.

### `temp` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.temp]

```python
temp: Path | None
```

Return the temporary directory if available.

### `thumbnail` *property* [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.thumbnail]

```python
thumbnail: Path
```

Return the thumbnail image output directory.

### `as_legacy_args` [#src.rdetoolkit.models.rde2types.RdeDatasetPaths.as_legacy_args]

```python
def as_legacy_args(self) -> tuple[RdeInputDirPaths, RdeOutputResourcePath]
```

Return the bundled legacy arguments.

---

## `RdeFormatFlags` *dataclass* [#src.rdetoolkit.models.rde2types.RdeFormatFlags]

```python
class RdeFormatFlags()
```

Class for managing flags used in RDE.

This class has two private attributes: _is_rdeformat_enabled and _is_multifile_enabled.
These attributes are set in the __post_init__ method, depending on the existence of certain files.
Additionally, properties and setters are used to get and modify the values of these attributes.
However, it is not allowed for both attributes to be True simultaneously.

**Warning:**

Currently, this class is not used because the `data/tasksupport/rdeformat.txt` and `data/tasksupport/multifile.txt` files are not used. It is scheduled to be deleted in the next update.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `_is_rdeformat_enabled` | `bool` | Flag indicating whether RDE format is enabled |
| `_is_multifile_enabled` | `bool` | Flag indicating whether multi-file support is enabled |

### `is_multifile_enabled` *property* [#src.rdetoolkit.models.rde2types.RdeFormatFlags.is_multifile_enabled]

```python
is_multifile_enabled: bool
```

Property returning whether multi-file support is enabled.

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | Whether multi-file support is enabled |

### `is_rdeformat_enabled` *property* [#src.rdetoolkit.models.rde2types.RdeFormatFlags.is_rdeformat_enabled]

```python
is_rdeformat_enabled: bool
```

Property returning whether the RDE format is enabled.

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | Whether the RDE format is enabled |

### `__post_init__` [#src.rdetoolkit.models.rde2types.RdeFormatFlags.__post_init__]

```python
def __post_init__(self) -> None
```

Method called after object initialization.

This method checks for the existence of files named rdeformat.txt and multifile.txt in the data/tasksupport directory,
and sets the values of _is_rdeformat_enabled and _is_multifile_enabled accordingly.

---

## `Name` [#src.rdetoolkit.models.rde2types.Name]

```python
class Name()
```

Represents a name structure as a Typed Dictionary.

This class is designed to hold names in different languages,
specifically Japanese and English.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `ja` | `str` | The name in Japanese. |
| `en` | `str` | The name in English. |

### `en` [#src.rdetoolkit.models.rde2types.Name.en]

```python
en: str
```

### `ja` [#src.rdetoolkit.models.rde2types.Name.ja]

```python
ja: str
```

---

## `Schema` [#src.rdetoolkit.models.rde2types.Schema]

```python
class Schema()
```

Represents a schema definition as a Typed Dictionary.

This class is used to define the structure of a schema with optional keys.
It extends TypedDict with `total=False` to allow partial dictionaries.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `type` | `str` | The type of the schema. |
| `format` | `str` | The format of the schema. |

### `format` [#src.rdetoolkit.models.rde2types.Schema.format]

```python
format: str
```

### `type` [#src.rdetoolkit.models.rde2types.Schema.type]

```python
type: str
```

---

## `MetadataDefJson` [#src.rdetoolkit.models.rde2types.MetadataDefJson]

```python
class MetadataDefJson()
```

Defines the metadata structure for a JSON object as a Typed Dictionary.

This class specifies the required structure of metadata, including various fields
that describe characteristics and properties of the data.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `name` | `Name` | The name associated with the metadata. |
| `schema` | `Schema` | The schema of the metadata. |
| `unit` | `str` | The unit of measurement. |
| `description` | `str` | A description of the metadata. |
| `uri` | `str` | The URI associated with the metadata. |
| `originalName` | `str` | The original name of the metadata. |
| `originalType` | `str` | The original type of the metadata. |
| `mode` | `str` | The mode associated with the metadata. |
| `order` | `str` | The order of the metadata. |
| `valiable` | `int` | A variable associated with the metadata. |
| `_feature` | `bool` | A private attribute indicating a feature. |
| `action` | `str` | An action associated with the metadata. |

### `action` [#src.rdetoolkit.models.rde2types.MetadataDefJson.action]

```python
action: str
```

### `description` [#src.rdetoolkit.models.rde2types.MetadataDefJson.description]

```python
description: str
```

### `mode` [#src.rdetoolkit.models.rde2types.MetadataDefJson.mode]

```python
mode: str
```

### `name` [#src.rdetoolkit.models.rde2types.MetadataDefJson.name]

```python
name: Name
```

### `order` [#src.rdetoolkit.models.rde2types.MetadataDefJson.order]

```python
order: str
```

### `originalName` [#src.rdetoolkit.models.rde2types.MetadataDefJson.originalName]

```python
originalName: str
```

### `originalType` [#src.rdetoolkit.models.rde2types.MetadataDefJson.originalType]

```python
originalType: str
```

### `schema` [#src.rdetoolkit.models.rde2types.MetadataDefJson.schema]

```python
schema: Schema
```

### `unit` [#src.rdetoolkit.models.rde2types.MetadataDefJson.unit]

```python
unit: str
```

### `uri` [#src.rdetoolkit.models.rde2types.MetadataDefJson.uri]

```python
uri: str
```

### `valiable` [#src.rdetoolkit.models.rde2types.MetadataDefJson.valiable]

```python
valiable: int
```

---

## `ValueUnitPair` *dataclass* [#src.rdetoolkit.models.rde2types.ValueUnitPair]

```python
class ValueUnitPair(value: str, unit: str)
```

Dataclass representing a pair of value and unit.

This class is used to store and manage a value along with its associated unit.
It uses the features of dataclass for simplified data handling.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `value` | `str` | The value part of the pair. |
| `unit` | `str` | The unit associated with the value. |

### `unit` [#src.rdetoolkit.models.rde2types.ValueUnitPair.unit]

```python
unit: str
```

### `value` [#src.rdetoolkit.models.rde2types.ValueUnitPair.value]

```python
value: str
```
