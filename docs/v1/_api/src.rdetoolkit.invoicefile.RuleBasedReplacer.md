## `RuleBasedReplacer` [#src.rdetoolkit.invoicefile.RuleBasedReplacer]

```python
class RuleBasedReplacer(*, rule_file_path: str | Path | None = None)
```

### `last_apply_result` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.last_apply_result]

```python
last_apply_result
```

### `rules` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.rules]

```python
rules
```

### `get_apply_rules_obj` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.get_apply_rules_obj]

```python
def get_apply_rules_obj(
    self,
    replacements: Mapping[str, Any],
    source_json_obj: MutableMapping[str, Any] | None,
    *,
    mapping_rules: Mapping[str, str] | None = None,
) -> dict[str, Any]
```

### `load_rules` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.load_rules]

```python
def load_rules(self, filepath: str | Path) -> None
```

### `set_rule` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.set_rule]

```python
def set_rule(self, path: str, variable: str) -> None
```

### `write_rule` [#src.rdetoolkit.invoicefile.RuleBasedReplacer.write_rule]

```python
def write_rule(
    self,
    replacements_rule: dict[str, Any],
    save_file_path: str | Path,
) -> str
```
