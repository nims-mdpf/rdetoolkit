---
title: 変換できない入力で明示的に止める
slug: migration/recipes/stop-on-unsupported
sidebar:
  label: 対応しない入力で止める
---

## やりたいこと

flow が正しく変換できない入力を受け取ったとき、それらしい出力を作らずに、理由と対処の方法を添えて止めます。まだ移していない形式、拡張子の違うファイル、中身の壊れたファイルが対象です。データを登録した人が `job.failed` を読んで次に何をすればよいかわかるようにします。RDE_XPS で、移していない ULVAC-PHI 形式を止めた形です。

## v1 での形

v1 のテンプレートは失敗を `StructuredError(メッセージ, コード)` で送出するか、素の例外をデコレータ `@catch_exception_with_message()` でコード 1 に変えていました。対処の方法を書く欄はなく、書くならメッセージの文に含めるしかありませんでした。RDE_XPS の v1 は ULVAC-PHI 形式を wine で動かす変換プログラムで処理していたので、v2 に移すときに、変換プログラムを動かせず v1 の出力と比べられない経路が残りました。

## v2 の flow

VAMAS 形式(`.vms`)だけを変換する flow です。ULVAC-PHI 形式の拡張子は移していない形式として扱い、別のメッセージで止めます。

{/* test: stop-on-unsupported-flow */}
```python title="main.py"
from pathlib import Path

from rdetoolkit import flow, workflows
from rdetoolkit.exceptions import ProcessingError
from rdetoolkit.nodes import read_lines, save_text
from rdetoolkit.types import InputPaths, OutputContext

VAMAS_FIRST_LINE = "VAMAS Surface Chemical Analysis Standard Data Transfer Format 1988 May 4"
NOT_PORTED = {".spe", ".pro", ".ang"}


def check_input(source: Path) -> None:
    """Stop before any output is written if this flow cannot convert the file."""
    suffix = source.suffix.lower()
    if suffix in NOT_PORTED:
        raise ProcessingError(
            f"{source.name}: ULVAC-PHI files ({suffix}) are not supported by this template version.",
            remediation="Register the file with the previous template version, or export it as VAMAS (.vms).",
        )
    if suffix != ".vms":
        raise ProcessingError(
            f"{source.name}: {suffix or 'no extension'} is not a supported file type.",
            remediation="Upload a VAMAS (.vms) file.",
        )


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    source = paths.rawfiles[0]
    check_input(source)
    lines = read_lines(source)
    if not lines or lines[0] != VAMAS_FIRST_LINE:
        raise ProcessingError(
            f"{source.name} is not a VAMAS file.",
            remediation="Export the measurement again as VAMAS (.vms) and upload it.",
        )
    save_text("\n".join(lines) + "\n", out, f"{source.stem}.txt")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

`XPS.spe` をアップロードすると、`structured/` には何も書かれず、`job.failed` は次のようになります。

```text
ErrorCode=3007
ErrorMessage=XPS.spe: ULVAC-PHI files (.spe) are not supported by this template version. Remediation: Register the file with the previous template version, or export it as VAMAS (.vms).
```

組み立て方の要点は次の 3 つです。

- 利用者に伝えたい失敗は `ProcessingError(message, remediation=...)` で送出します。コードは常に [E3007](/rdetoolkit/reference/error-catalog#e3007) で、Runner が `job.failed` のメッセージの後ろに `Remediation: <対処の方法>` を付けます。
- 入力を確かめる処理は何かを書き出す前に置きます。途中まで書いた成果物が残らないので、失敗の原因を追いやすくなります。
- 移していない形式と知らない形式では、メッセージを分けます。利用者は「このテンプレートではまだ扱えない」ことと「ファイルの選び間違い」を区別できます。

## 注意点

- `ProcessingError` は `@flow(error_code=..., error_message=...)` でも v1 の `catch_exception_with_message` でも置き換わらず、3007 と対処の方法を保ちます。
- `job.failed` のコードを v1 と同じ値に保つ必要がある場合は、v1 と同じく `StructuredError(メッセージ, コード)` を送出します。この場合 `remediation` の欄はないので、対処の方法はメッセージに書きます。
- 読み込みの途中で出た例外(`ValueError` など)をそのままにすると [E3001](/rdetoolkit/reference/error-catalog#e3001) になります。利用者に原因を伝えたい場合は、`except` で受けて `raise ProcessingError(...) from exc` とします。もとの例外は原因として残ります。
- 移していない形式の利用者には、移し終えて v1 の出力と比べるまで、v1 の入口で動く前のバージョンのテンプレートを使ってもらいます。RDE_XPS の書き直しではこう扱いました。
- メッセージと対処の方法はデータを登録した人が読む文です。flow の関数名や内部の変数名ではなく、ファイル名と、利用者ができる操作を書きます。

## 関連するページ

- [v1 → v2 API 対応表](/rdetoolkit/migration/api-mapping#processingerror-で利用者に失敗を伝える): `ProcessingError` の書き方
- [エラーコードの考え方](/rdetoolkit/concepts/error-codes)
- 公開テンプレートの書き直し: [RDE_XPS](/rdetoolkit/migration/cases/xps)
