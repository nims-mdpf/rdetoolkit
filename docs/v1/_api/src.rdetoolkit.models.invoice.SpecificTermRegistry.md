## `SpecificTermRegistry` [#src.rdetoolkit.models.invoice.SpecificTermRegistry]

```python
class SpecificTermRegistry(csv_path: str)
```

Class for managing specific terms.

### `df` [#src.rdetoolkit.models.invoice.SpecificTermRegistry.df]

```python
df = pl.read_csv(csv_path, schema_overrides=schema)
```

### `by_en` [#src.rdetoolkit.models.invoice.SpecificTermRegistry.by_en]

```python
def by_en(self, en_text: list[str]) -> list[dict[str, Any]]
```

Search for records in the database using the provided English text.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `en_text` | `list[str]` | The English text to search for. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[dict[str, Any]]` | list[dict[str, Any]]: A list of dictionaries containing the search results. |

### `by_ja` [#src.rdetoolkit.models.invoice.SpecificTermRegistry.by_ja]

```python
def by_ja(self, ja_text: list[str]) -> list[dict[str, Any]]
```

Search for records by Japanese text.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `ja_text` | `list[str]` | The Japanese text to search for. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[dict[str, Any]]` | list[dict[str, Any]]: A list of dictionaries containing the search results. |

### `by_key_name` [#src.rdetoolkit.models.invoice.SpecificTermRegistry.by_key_name]

```python
def by_key_name(self, key_name: list[str]) -> list[dict[str, Any]]
```

Retrieve a list of dictionaries containing specific fields for entries matching the given key name.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `key_name` | `list[str]` | The key name to search for. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[dict[str, Any]]` | list[dict[str, Any]]: A list of dictionaries, each containing the fields "sample_class_id", "term_id", "key_name", "ja", and "en" for entries that match the key name. |

### `by_term_and_class_id` [#src.rdetoolkit.models.invoice.SpecificTermRegistry.by_term_and_class_id]

```python
def by_term_and_class_id(
    self,
    term_id: str,
    sample_class_id: str,
) -> list[dict[str, Any]]
```

Retrieve a list of dictionaries containing specific fields for entries matching the given term and sample class IDs.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `term_id` | `str` | The term ID to search for. | *required* |
| `sample_class_id` | `str` | The sample class ID to search for. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[dict[str, Any]]` | list[dict[str, Any]]: A list of dictionaries, each containing the fields "sample_class_id", "term_id", "key_name", "ja", and "en" for entries that match the term and sample class IDs. |

### `search` [#src.rdetoolkit.models.invoice.SpecificTermRegistry.search]

```python
def search(
    self,
    columns: list[str],
    values: list[str],
    out_cols: list[str],
) -> list[dict[str, Any]]
```

Search for rows in the DataFrame where the specified column matches the given value and return the selected columns.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `columns` | `list[str]` | The name of the column to search. | *required* |
| `values` | `list[str]` | The value to search for in the specified column. | *required* |
| `out_cols` | `list[str]` | A list of column names to include in the output. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[dict[str, Any]]` | list[dict[str, Any]]: A list of dictionaries representing the rows that match the search criteria, with only the specified columns included. |
