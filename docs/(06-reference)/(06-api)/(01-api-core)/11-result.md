---
title: rdetoolkit.result
slug: api/result
---

`rdetoolkit.result` は、例外を送出する代わりに成功値か失敗値を返す `Result` 型を提供します。`Result` は `Success` と `Failure` の型エイリアスです。`rdetoolkit.workflows.check_files_result()` のように名前が `_result` で終わる関数がこの型を返します。

4 つの名前はトップレベルから `from rdetoolkit import Result, Success, Failure, try_result` として import できます。

---

<include>/_api/src.rdetoolkit.result.Result.md</include>

---

<include>/_api/src.rdetoolkit.result.Success.md</include>

---

<include>/_api/src.rdetoolkit.result.Failure.md</include>

---

<include>/_api/src.rdetoolkit.result.try_result.md</include>
