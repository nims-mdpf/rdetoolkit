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
