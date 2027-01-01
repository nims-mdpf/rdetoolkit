---
title: RDE2Util API
slug: rdetoolkit/rde2util
---

## Purpose

This module provides various utility functions used in RDEToolKit's structured processing. It includes a wide range of support functions such as metadata management, storage operations, character encoding detection, and data type conversion.

## Key Features

### Metadata Management
- Creation, updating, and validation of metadata
- Conversion of dictionary format data to metadata
- Reading and writing metadata files

### Storage Operations
- Management and creation of data directories
- Dynamic generation of output directories
- Standardization of file paths

### Data Processing
- Automatic detection of character encoding
- Automatic data type conversion and casting
- Reading and writing JSON files
- Extraction of Japanese ZIP files

---

## `Meta` [#src.rdetoolkit.rde2util.Meta]

```python
class Meta(
    metadef_filepath: RdeFsPath,
    *,
    metafilepath: RdeFsPath | None = None,
)
```

This class initializes metadata from a definition file, with existing metadata loading not currently supported.

### `actions` [#src.rdetoolkit.rde2util.Meta.actions]

```python
actions = []
```

### `metaConst` [#src.rdetoolkit.rde2util.Meta.metaConst]

```python
metaConst = {}
```

### `metaDef` [#src.rdetoolkit.rde2util.Meta.metaDef]

```python
metaDef = self._read_metadef_file(metadef_filepath)
```

### `metaVar` [#src.rdetoolkit.rde2util.Meta.metaVar]

```python
metaVar = []
```

### `referedmap` [#src.rdetoolkit.rde2util.Meta.referedmap]

```python
referedmap = {}
```

### `__convert_to_str` [#src.rdetoolkit.rde2util.Meta.__convert_to_str]

```python
def __convert_to_str(
    self,
    value: str | float | list | datetime.datetime,
) -> str | list[str]
```

Convert the given value to string or list of strings.

### `__get_source_key` [#src.rdetoolkit.rde2util.Meta.__get_source_key]

```python
def __get_source_key(
    self,
    kdef: str,
    vdef: MetadataDefJson,
    entry_dict_meta: MetaType | RepeatedMetaType,
) -> str | None
```

### `__process_meta_value` [#src.rdetoolkit.rde2util.Meta.__process_meta_value]

```python
def __process_meta_value(
    self,
    kdef: str,
    vdef: MetadataDefJson,
    _vsrc: str | list[str],
    ignore_empty_strvalue: bool,
) -> None
```

### `__register_refered_values` [#src.rdetoolkit.rde2util.Meta.__register_refered_values]

```python
def __register_refered_values(
    self,
    entry_dict_meta: MetaType | RepeatedMetaType,
) -> None
```

Register referred values in the reference table.

This method converts the values from the input metadata dictionary to strings
and registers them in the referred values table using the original keys.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `entry_dict_meta` | `MetaType \| RepeatedMetaType` | Metadata dictionary containing key-value pairs to register. | *required* |

### `__registerd_refered_table` [#src.rdetoolkit.rde2util.Meta.__registerd_refered_table]

```python
def __registerd_refered_table(self, key: str, value: str | list[str]) -> None
```

Registers the referenced value in the referred value table for actions and referred units, using the raw name.

This method updates the referred value table with the provided key and value. If the key already exists in the table,
its value is replaced. If the key does not exist and is found within any of the actions, it is added to the table.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `key` | `str` | The key to be registered in the referred value table. Typically represents an action or unit name. | *required* |
| `value` | `str \| list[str]` | The value to be registered in the referred value table. This can be a single string or a list of strings, representing the raw names to be associated with the key. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | This method does not return anything. It updates the referredmap attribute of the class. |

**Note:**

This method is intended for internal use and not covered by automated testing (as indicated by 'pragma: no cover').

### `__set_const_metadata` [#src.rdetoolkit.rde2util.Meta.__set_const_metadata]

```python
def __set_const_metadata(
    self,
    key: str,
    metavalue: str | list[str],
    metadefvalue: MetadataDefJson,
) -> None
```

### `__set_variable_metadata` [#src.rdetoolkit.rde2util.Meta.__set_variable_metadata]

```python
def __set_variable_metadata(
    self,
    key: str,
    metavalues: str | list[str],
    metadefvalue: MetadataDefJson,
    opt_ignore_emptystr: bool,
) -> None
```

### `__sort_by_metadef` [#src.rdetoolkit.rde2util.Meta.__sort_by_metadef]

```python
def __sort_by_metadef(self, data_dict: dict[str, Any]) -> dict[str, Any]
```

### `assign_vals` [#src.rdetoolkit.rde2util.Meta.assign_vals]

```python
def assign_vals(
    self,
    entry_dict_meta: MetaType | RepeatedMetaType,
    *,
    ignore_empty_strvalue: bool = True,
) -> dict[str, set]
```

Register the value of metadata.

Perform validation and casting on the input metadata value in the specified format, and register it.
The target format is validated using the key, format, and Unit specified in metadata-def.json.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `entry_dict_meta` | `MetaType \| RepeatedMetaType` | Metadata key/value pairs to register. | *required* |
| `ignore_empty_strvalue` | `bool` | When True, empty-string values are still registered. When False, empty strings are skipped. Defaults to True. | `True` |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | an exception is raised when the 'action' is included in the metadata-def.json. |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, set]` | dict[str, set]: The key that could be registered as metadata is added to the object ret for storing the registration result. |

Caution!
/ Items with a metadata value of None to be registered are excluded from assignment.

### `metadata_validation` [#src.rdetoolkit.rde2util.Meta.metadata_validation]

```python
def metadata_validation(
    self,
    vsrc: str,
    outtype: str | None,
    outfmt: str | None,
    orgtype: str | None,
    outunit: str | None,
) -> dict[str, bool | int | float | str]
```

Casts the input metadata to the specified format and performs validation to check.

if it can be cast to the specified data type. The formats for various metadata are described in metadata-def.json.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `vsrc` | `str` | The value of the input metadata. | *required* |
| `outtype` | `Optional[str]` | The data type of the converted metadata. | *required* |
| `outfmt` | `Optional[str]` | The format of the converted metadata. | *required* |
| `orgtype` | `Optional[str]` | The data type of the original metadata. | *required* |
| `outunit` | `Optional[str]` | The unit of the converted metadata. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, bool \| int \| float \| str]` | dict[str, bool \| int \| float \| str]: Returns the conversion result in the form of metadata for metadata.json. |

**Note:**

original func: _vDict()

### `writefile` [#src.rdetoolkit.rde2util.Meta.writefile]

```python
def writefile(self, meta_filepath: str, enc: str = 'utf_8') -> dict[str, Any]
```

Writes the metadata to a file after processing units and actions.

This method serializes the metadata into JSON format and writes it to the specified file.
It processes units and actions for each metadata entry, sorts items according to 'metaDef',
and outputs the sorted data to a file.

The method also returns a list of keys from 'metaDef' that were not assigned values in the output.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `meta_filepath` | `str` | The file path where the metadata will be written. | *required* |
| `enc` | `str` | The encoding for the output file. Default is "utf_8". | `'utf_8'` |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | A dictionary with keys 'assigned' and 'unknown'. 'assigned' contains the set of keys that were assigned values, and 'unknown' contains the set of keys from 'metaDef' that were not used. |

**Raises:**

| Type | Description |
| --- | --- |
| `CustomException` | If the metadata generation fails, with a custom error message and error code. |

---

## `StorageDir` [#src.rdetoolkit.rde2util.StorageDir]

```python
class StorageDir()
```

A class to handle storage directory operations.

It provides methods to generate and create
directories for storing data, with support for dividing data into specific indexes.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `__nDigit` | `int` | The number of digits used for the divided data index. Fixed value. |

**Note:**

In this system, the creation and support of the following folders are accommodated.
Other folders can also be created, but they will not be reflected in the system:

- invoice
- invoice_patch
- inputdata
- invoice_patch
- structured
- temp
- logs
- meta
- thumbnail
- main_image
- other_image
- attachment
- nonshared_raw
- raw
- tasksupport

### `__nDigit` [#src.rdetoolkit.rde2util.StorageDir.__nDigit]

```python
__nDigit = 4
```

### `get_datadir` *classmethod* [#src.rdetoolkit.rde2util.StorageDir.get_datadir]

```python
def get_datadir(cls, is_mkdir: bool, idx: int = 0) -> str
```

Generates a data directory path based on an index and optionally creates it.

This method generates a directory path under 'data' or 'data/divided' based on the provided index.
If `is_mkdir` is True, the directory is created.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `is_mkdir` | `bool` | Flag to indicate whether to create the directory. | *required* |
| `idx` | `int` | The index for the divided data. Default is 0, which refers to the base 'data' directory. | `0` |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The path of the generated data directory. |

**Warning:**

This method is deprecated. Use 'from rdetoolkit.core import DirectoryOps' instead.

### `get_specific_outputdir` *classmethod* [#src.rdetoolkit.rde2util.StorageDir.get_specific_outputdir]

```python
def get_specific_outputdir(
    cls,
    is_mkdir: bool,
    dir_basename: str,
    idx: int = 0,
) -> pathlib.Path
```

Generates and optionally creates a specific output directory based on a base name and index.

This method facilitates creating directories for specific outputs like 'invoice_patch', 'temp', etc.,
within the structured data directories.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `is_mkdir` | `bool` | Flag to indicate whether to create the directory. | *required* |
| `dir_basename` | `str` | The base name of the specific output directory. | *required* |
| `idx` | `int` | The index for the divided data. Default is 0. | `0` |

**Returns:**

| Type | Description |
| --- | --- |
| `pathlib.Path` | pathlib.Path: The path of the specific output directory. |

**Warning:**

This method is deprecated. Use 'from rdetoolkit.core import DirectoryOps' instead.

---

## `get_default_values` [#src.rdetoolkit.rde2util.get_default_values]

```python
def get_default_values(default_values_filepath: RdeFsPath) -> dict[str, Any]
```

Reads default values from a default_value.csv file and returns them as a dictionary.

This function opens a file specified by 'default_values_filepath', detects its encoding,
and reads its content as a CSV. Each row in the CSV file should have 'key' and 'value' columns.
The function constructs and returns a dictionary mapping keys to their corresponding values.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `default_values_filepath` | `RdeFsPath` | The file path to the CSV file containing default values. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | A dictionary containing the keys and their corresponding default values. |

---

## `CharDecEncoding` [#src.rdetoolkit.rde2util.CharDecEncoding]

```python
class CharDecEncoding()
```

A class to handle character encoding detection and conversion for text files.

### `USUAL_ENCs` [#src.rdetoolkit.rde2util.CharDecEncoding.USUAL_ENCs]

```python
USUAL_ENCs = ('ascii', 'shift_jis', 'utf_8', 'utf_8_sig', 'euc_jp')
```

### `__detect` *classmethod* [#src.rdetoolkit.rde2util.CharDecEncoding.__detect]

```python
def __detect(cls, raw: bytes) -> str
```

Detect the encoding of raw bytes using chardet public API.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `raw` | `bytes` | The raw bytes to analyze for encoding detection. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The detected encoding, or an empty string if detection fails. |

### `detect_text_file_encoding` *classmethod* [#src.rdetoolkit.rde2util.CharDecEncoding.detect_text_file_encoding]

```python
def detect_text_file_encoding(cls, text_filepath: RdeFsPath) -> str
```

Detect the encoding of a given text file.

This function attempts to detect the encoding of a text file. If the initially
detected encoding isn't one of the usual ones, it uses chardet for a more thorough detection.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `text_filepath` | `RdeFsPath` | Path to the text file to be analyzed. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The detected encoding of the text file. |

**Raises:**

| Type | Description |
| --- | --- |
| `FileNotFoundError` | If the given file path does not exist. |

---

## `unzip_japanese_zip` [#src.rdetoolkit.rde2util.unzip_japanese_zip]

```python
def unzip_japanese_zip(src_zipfilepath: str, dst_dirpath: str) -> None
```

Extracts files from a ZIP archive considering Japanese file name encodings.

This function handles ZIP archives that may have file names encoded with
Japanese-specific encodings (like Shift JIS). It decodes the file names
appropriately before extracting them to ensure they are correctly named
in the destination directory.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `src_zipfilepath` | `str` | Path to the source ZIP file to be extracted. | *required* |
| `dst_dirpath` | `str` | Destination directory path where the files should be extracted. | *required* |

---

## `read_from_json_file` [#src.rdetoolkit.rde2util.read_from_json_file]

```python
def read_from_json_file(invoice_file_path: RdeFsPath) -> dict[str, Any]
```

A function that reads json file and returns the json object.

.. deprecated:: 1.1.0
    Use :func:`rdetoolkit.fileops.readf_json` instead.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoice_file_path` | `RdeFsPath` | The path to the JSON file. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, Any]` | dict[str, Any]: The parsed json object. |

---

## `write_to_json_file` [#src.rdetoolkit.rde2util.write_to_json_file]

```python
def write_to_json_file(
    invoicefile_path: RdeFsPath,
    invoiceobj: dict[str, Any],
    enc: str = 'utf_8',
) -> None
```

Writes an content to a JSON file.

.. deprecated:: 1.0.0
    Use :func:`rdetoolkit.fileops.writef_json` instead.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoicefile_path` | `RdeFsPath` | Path to the destination JSON file. | *required* |
| `invoiceobj` | `dict[str, Any]` | Object to be serialized and written. | *required* |
| `enc` | `str` | Encoding to use when writing the file. Defaults to "utf_8". | `'utf_8'` |

**Returns:**

| Type | Description |
| --- | --- |
| `None` | dict[str, Any]: The written json object. |

---

## `castval` [#src.rdetoolkit.rde2util.castval]

```python
def castval(valstr: Any, outtype: str | None, outfmt: str | None) -> Any
```

Cast the value-string to the specified type-string.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `valstr` | `Any` | Value to cast. | *required* |
| `outtype` | `str \| None` | Data type ("boolean", "integer", "number", "string"). | *required* |
| `outfmt` | `str \| None` | Data format (used only for "string" type). | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Any` | Casted value. For "string" without a format, returns the original value. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If the type conversion fails or the type is unknown. |

---

## `ValueCaster` [#src.rdetoolkit.rde2util.ValueCaster]

```python
class ValueCaster()
```

A utility class for casting values and converting date formats.

### `convert_to_date_format` *staticmethod* [#src.rdetoolkit.rde2util.ValueCaster.convert_to_date_format]

```python
def convert_to_date_format(value: str, fmt: str) -> str
```

Converts the given value to the specified date format.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `value` | `str` | The value to be converted. | *required* |
| `fmt` | `str` | The desired date format. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The converted value in the specified date format. |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If the specified format is unknown. |

### `trycast` *staticmethod* [#src.rdetoolkit.rde2util.ValueCaster.trycast]

```python
def trycast(valstr: str, tp: Callable[[str], Any]) -> Any
```

Tries to cast the given value string to the specified type.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `valstr` | `str` | The value string to be casted. | *required* |
| `tp` | `Callable[[str], Any]` | The type to cast the value to. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `Any` | The casted value if successful, otherwise None. |

---

## `dict2meta` [#src.rdetoolkit.rde2util.dict2meta]

```python
def dict2meta(
    metadef_filepath: pathlib.Path,
    metaout_filepath: pathlib.Path,
    const_info: MetaType,
    val_info: MetaType,
) -> dict[str, set[Any]]
```

Converts dictionary data into metadata and writes it to a specified file.

This function takes metadata definitions and dictionary information for constants and variables,
then creates a Meta object to process and write this data to a metadata output file.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `metadef_filepath` | `pathlib.Path` | The file path to the metadata definition file. This file defines the structure and expected types of the metadata. | *required* |
| `metaout_filepath` | `pathlib.Path` | The file path where the processed metadata should be written. | *required* |
| `const_info` | `MetaType` | A dictionary containing constant metadata information. This should match the structure defined in the metadef_filepath. | *required* |
| `val_info` | `MetaType` | A dictionary containing variable metadata information. This too should align with the structure defined in the metadef_filepath. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `dict[str, set[Any]]` | A dictionary containing information about the assigned and unknown metadata fields. The 'assigned' key contains a set of fields that were successfully assigned values, while the 'unknown' key contains a set of fields defined in the metadata definition but not present in the input dictionaries. |

**Note:**

MetaType is expected to be a dictionary or a similar structure containing metadata information.

---

## Practical Usage

### Metadata Creation and Management

```python title="metadata_management.py"
from rdetoolkit.rde2util import Meta, dict2meta
from pathlib import Path

# Create metadata object
meta = Meta()

# Assign values
meta.assign_vals("temperature", 25.5, "℃")
meta.assign_vals("pressure", 1013.25, "hPa")
meta.assign_vals("humidity", 60, "%")

# Write metadata file
output_path = Path("data/meta/metadata.json")
meta.writefile(output_path)

# Convert dictionary to metadata
data_dict = {
    "experiment_id": "EXP001",
    "date": "2024-01-01",
    "researcher": "John Doe"
}
metadata = dict2meta(data_dict)
```

### Storage Directory Management

```python title="storage_management.py"
from rdetoolkit.rde2util import StorageDir

# Get data directory
data_dir = StorageDir.get_datadir()
print(f"Data directory: {data_dir}")

# Get specific output directories
rawfiles_dir = StorageDir.get_specific_outputdir(False, "rawfiles")
meta_dir = StorageDir.get_specific_outputdir(False, "meta")
thumbnail_dir = StorageDir.get_specific_outputdir(False, "thumbnail")

print(f"Raw data directory: {rawfiles_dir}")
print(f"Metadata directory: {meta_dir}")
print(f"Thumbnail directory: {thumbnail_dir}")
```

### Character Encoding Detection

```python title="encoding_detection.py"
from rdetoolkit.rde2util import CharDecEncoding
from pathlib import Path

# Create encoding detector
detector = CharDecEncoding()

# Detect text file encoding
text_file = Path("data/sample.txt")
encoding = detector.detect_text_file_encoding(text_file)
print(f"Detected encoding: {encoding}")

# Read file using detected encoding
with open(text_file, 'r', encoding=encoding) as f:
    content = f.read()
    print(f"File content: {content[:100]}...")
```

### Data Type Conversion

```python title="data_casting.py"
from rdetoolkit.rde2util import castval, ValueCaster

# Basic type conversion
int_value = castval("123", int)
float_value = castval("45.67", float)
bool_value = castval("true", bool)

print(f"Integer: {int_value}, Float: {float_value}, Boolean: {bool_value}")

# Advanced conversion using ValueCaster
caster = ValueCaster()
converted_values = caster.cast_multiple([
    ("100", int),
    ("3.14", float),
    ("yes", bool)
])
print(f"Conversion results: {converted_values}")
```

### JSON File Operations

```python title="json_operations.py"
from rdetoolkit.rde2util import read_from_json_file, write_to_json_file
from pathlib import Path

# Read JSON file
json_path = Path("data/config.json")
data = read_from_json_file(json_path)
print(f"Loaded data: {data}")

# Write JSON file
output_data = {
    "experiment": "sample_001",
    "parameters": {
        "temperature": 25.0,
        "pressure": 1013.25
    },
    "results": [1.2, 3.4, 5.6]
}

output_path = Path("data/output.json")
write_to_json_file(output_data, output_path)
print(f"Data saved to {output_path}")
```
