---
title: rdetoolkit.traceback.masking
slug: rdetoolkit/traceback/masking
---

`rdetoolkit.traceback.masking` defines `SecretsSanitizer`, which removes sensitive information such as passwords and tokens from a formatted traceback. You can add patterns to mask with `TracebackSettings.sensitive_patterns`.

`SecretsSanitizer` matches variable names only. It does not hide values in exception messages, source lines, or file names. Check the output yourself before you pass it to anyone outside.

---

<include>/_api/src.rdetoolkit.traceback.masking.SecretsSanitizer.md</include>
