"""Parametrized generics keep their arguments in NodeSpec type names.

On Python 3.10 ``isinstance(list[int], type)`` is true (3.11 changed it), so a
class check alone rendered ``list[int]`` as ``list`` there. The call-log
rejection detail has the same rule and is pinned by TC-GA688-EV-016.

| ID | Partition | Expected |
|---|---|---|
| TC-PG-001 | parametrized generic parameters | ``list[int]``, ``dict[str, int]`` |
| TC-PG-002 | parametrized generic return | ``("list[int]",)`` |
| TC-PG-003 | tuple return with a parametrized member | ``("list[str]", "int")`` |
| TC-PG-004 | plain class (boundary: no arguments) | ``int``, ``pathlib.Path`` unchanged |
"""

from __future__ import annotations

from pathlib import Path

from rdetoolkit.core.node import node


def test_parametrized_parameters_keep_arguments__tc_pg_001() -> None:
    """TC-PG-001: generic parameter annotations render with their arguments."""

    @node
    def counts(values: list[int], index: dict[str, int]) -> int:
        return len(values) + len(index)

    schema = counts.__node_spec__.input_schema  # type: ignore[attr-defined]
    assert schema["values"]["type_name"] == "list[int]"
    assert schema["index"]["type_name"] == "dict[str, int]"


def test_parametrized_return_keeps_arguments__tc_pg_002() -> None:
    """TC-PG-002: a generic return annotation renders with its arguments."""

    @node
    def numbers(count: int) -> list[int]:
        return list(range(count))

    assert numbers.__node_spec__.output_schema == ("list[int]",)  # type: ignore[attr-defined]


def test_tuple_return_member_keeps_arguments__tc_pg_003() -> None:
    """TC-PG-003: each positional output keeps its own arguments."""

    @node
    def split(text: str) -> tuple[list[str], int]:
        parts = text.split()
        return parts, len(parts)

    assert split.__node_spec__.output_schema == ("list[str]", "int")  # type: ignore[attr-defined]


def test_plain_classes_are_unchanged__tc_pg_004() -> None:
    """TC-PG-004: classes without arguments keep the canonical type names."""

    @node
    def read(path: Path, limit: int) -> str:
        return path.read_text()[:limit]

    spec = read.__node_spec__  # type: ignore[attr-defined]
    assert spec.input_schema["path"]["type_name"] == "pathlib.Path"
    assert spec.input_schema["limit"]["type_name"] == "int"
    assert spec.output_schema == ("str",)
