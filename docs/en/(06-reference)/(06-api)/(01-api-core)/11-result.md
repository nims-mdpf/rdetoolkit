---
title: rdetoolkit.result
slug: api/result
---

`rdetoolkit.result` provides the `Result` type, which returns either a success value or a failure value instead of raising an exception. `Result` is a type alias for `Success` and `Failure`. Functions whose names end in `_result`, such as `rdetoolkit.workflows.check_files_result()`, return this type.

The four names can be imported from the top level, as in `from rdetoolkit import Result, Success, Failure, try_result`.

---

<include>/_api/src.rdetoolkit.result.Result.md</include>

---

<include>/_api/src.rdetoolkit.result.Success.md</include>

---

<include>/_api/src.rdetoolkit.result.Failure.md</include>

---

<include>/_api/src.rdetoolkit.result.try_result.md</include>
