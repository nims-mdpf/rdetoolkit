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
