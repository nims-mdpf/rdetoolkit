---
title: rdetoolkit.traceback.masking
slug: rdetoolkit/traceback/masking
---

`rdetoolkit.traceback.masking` は、整形したトレースバックからパスワードやトークンなどの機密情報を取り除く `SecretsSanitizer` を定義します。マスク対象のパターンは `TracebackSettings.sensitive_patterns` で追加できます。

`SecretsSanitizer` が照合するのは変数名だけです。例外のメッセージ、ソースの行、ファイル名に含まれる値は隠しません。出力を外部に渡す前には、内容を自分で確認してください。

---

<include>/_api/src.rdetoolkit.traceback.masking.SecretsSanitizer.md</include>
