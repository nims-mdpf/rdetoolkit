On Python 3.10, a parametrized generic annotation such as `list[int]` keeps
its arguments in a node's `input_schema` / `output_schema` (shown by
`rdetoolkit nodes show`) and in the `expected_type` of a
`type_check: strict` argument rejection. Python 3.10 treats `list[int]` as a
class, so both rendered it as `list`; Python 3.11 and later were not affected.
