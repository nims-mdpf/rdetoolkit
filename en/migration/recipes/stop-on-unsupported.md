---
title: Stop explicitly on input you cannot convert
slug: migration/recipes/stop-on-unsupported
sidebar:
  label: Stopping on unsupported input
---

## What you want to do

When the flow receives input it cannot convert correctly, it stops with the reason and what to do, instead of writing output that only looks right. This covers formats not ported yet, files with the wrong extension and files with broken content. The person who registered the data reads `job.failed` and knows what to do next. This is how RDE_XPS stopped the ULVAC-PHI format it did not port.

## The v1 shape

The v1 templates raised failures as `StructuredError(message, code)`, or let the decorator `@catch_exception_with_message()` turn plain exceptions into code 1. There was no field for what to do, so any guidance had to go in the message text. The v1 RDE_XPS processed the ULVAC-PHI format with a converter run under wine, so its move to v2 left a path whose converter could not run and whose output could not be compared with v1.

## The v2 flow

This flow converts only the VAMAS format (`.vms`). The ULVAC-PHI extensions are treated as formats not ported yet and stop with a message of their own.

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

When `XPS.spe` is uploaded, nothing is written to `structured/`, and `job.failed` reads:

```text
ErrorCode=3007
ErrorMessage=XPS.spe: ULVAC-PHI files (.spe) are not supported by this template version. Remediation: Register the file with the previous template version, or export it as VAMAS (.vms).
```

The flow is built on three points:

- Raise a failure you want the user to read as `ProcessingError(message, remediation=...)`. Its code is always [E3007](/rdetoolkit/en/reference/error-catalog#e3007), and the Runner appends `Remediation: <what to do>` to the message in `job.failed`.
- Check the input before writing anything. No half-written artifacts are left behind, which makes the failure easier to trace.
- Give formats not ported yet a different message from unknown formats. The user can then tell "this template cannot handle it yet" from "I picked the wrong file".

## Notes

- `@flow(error_code=..., error_message=...)` and v1's `catch_exception_with_message` do not replace a `ProcessingError`. It keeps 3007 and the remediation.
- If the `job.failed` code must stay the same as in v1, raise `StructuredError(message, code)` as v1 did. It has no remediation field, so put what to do in the message.
- An exception raised while reading (such as `ValueError`) becomes [E3001](/rdetoolkit/en/reference/error-catalog#e3001) if you leave it alone. To tell the user the cause, catch it and use `raise ProcessingError(...) from exc`. The original exception is kept as the cause.
- Users of a format not ported yet keep using the previous template version, which runs on the v1 entry point, until the port is done and compared with the v1 output. The RDE_XPS template rewrite handled it this way.
- The message and the remediation are text for the person who registered the data. Write file names and actions the user can take, not flow function names or internal variable names.

## Related pages

- [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping#tell-users-about-a-failure-with-processingerror): how to write `ProcessingError`
- [How error codes work](/rdetoolkit/en/concepts/error-codes)
- Rewriting the public templates: [RDE_XPS](/rdetoolkit/en/migration/cases/xps)
