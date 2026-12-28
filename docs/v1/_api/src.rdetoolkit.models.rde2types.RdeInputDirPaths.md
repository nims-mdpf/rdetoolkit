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
