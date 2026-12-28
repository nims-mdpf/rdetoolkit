## `GeneralTermRegistry` [#src.rdetoolkit.models.invoice.GeneralTermRegistry]

```python
class GeneralTermRegistry(csv_path: str)
```

Class for managing general terms.

### `df` [#src.rdetoolkit.models.invoice.GeneralTermRegistry.df]

```python
df = pl.read_csv(csv_path, schema_overrides=(self._base_schema()))
```

### `by_en` [#src.rdetoolkit.models.invoice.GeneralTermRegistry.by_en]

```python
def by_en(self, en_text: str) -> list[dict[str, Any]]
```

Search for terms in English text.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `en_text` | `str` | The English text to search for. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[dict[str, Any]]` | list[dict[str, Any]]: A list of dictionaries containing the search results with keys "term_id", "key_name", and "term_description". |

### `by_ja` [#src.rdetoolkit.models.invoice.GeneralTermRegistry.by_ja]

```python
def by_ja(self, ja_text: str) -> list[dict[str, Any]]
```

Search for records with Japanese text.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `ja_text` | `str` | The Japanese text to search for. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[dict[str, Any]]` | list[dict[str, Any]]: A list of dictionaries containing the search results with keys "term_id", "key_name", and "term_description". |

### `by_term_id` [#src.rdetoolkit.models.invoice.GeneralTermRegistry.by_term_id]

```python
def by_term_id(self, term_id: str) -> list[dict[str, Any]]
```

Retrieve a list of dictionaries containing invoice details filtered by term ID.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `term_id` | `str` | The term ID to filter invoices by. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[dict[str, Any]]` | list[dict[str, Any]]: A list of dictionaries, each containing the keys |
| `list[dict[str, Any]]` | "term_id", "key_name", and "term_description" with their corresponding values. |

### `search` [#src.rdetoolkit.models.invoice.GeneralTermRegistry.search]

```python
def search(
    self,
    column: str,
    value: str,
    out_cols: list[str],
) -> list[dict[str, Any]]
```

Search for rows in the DataFrame where the specified column matches the given value and return selected columns.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `column` | `str` | The name of the column to search. | *required* |
| `value` | `str` | The value to search for in the specified column. | *required* |
| `out_cols` | `list[str]` | A list of column names to include in the output. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `list[dict[str, Any]]` | list[dict[str, Any]]: A list of dictionaries representing the rows that match the search criteria, with only the specified columns included. |
