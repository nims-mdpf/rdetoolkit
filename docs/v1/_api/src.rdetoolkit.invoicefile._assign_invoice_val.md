## `_assign_invoice_val` [#src.rdetoolkit.invoicefile._assign_invoice_val]

```python
def _assign_invoice_val(
    invoiceobj: MutableMapping[str, Any],
    key1: str,
    key2: str,
    valobj: Any,
    invoiceschema_obj: Mapping[str, Any],
) -> None
```

When the destination key, which is the first key 'keys1', is 'custom', valobj is cast according to the invoiceschema_obj. In all other cases, valobj is assigned without changing its type.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `invoiceobj` | `MutableMapping[str, Any]` | The invoice object to mutate (performs assignments). | *required* |
| `key1` | `str` | The first-level key (e.g., 'basic', 'custom'). | *required* |
| `key2` | `str` | The second-level key within key1. | *required* |
| `valobj` | `Any` | The value to assign. | *required* |
| `invoiceschema_obj` | `Mapping[str, Any]` | The invoice schema for type casting (read-only). | *required* |
