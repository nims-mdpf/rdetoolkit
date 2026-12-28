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
