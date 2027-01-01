---
title: Call an external converter
slug: migration/recipes/external-converter
sidebar:
  label: External converter
---

## What you want to do

When Python cannot read a vendor format, convert it to text with a converter bundled with the template, then register the result. The text the converter writes becomes structured data, and the graph PDF it writes becomes the main image as PNG. The ULVAC-PHI format of RDE_XPS (a Windows converter run under wine) has this shape.

## The v1 shape

The v1 RDE_XPS ran the bundled `MPExport.exe` under wine through `convert_raw2txt_with_wine`, wrote the converted text to `structured/` and then read it. The v1 RDE_SIMPLE_REGISTRATION made the main image by rendering the first page of a PDF to PNG at 350 dpi with pdf2image. Both templates wrote the call and its error handling themselves.

## The v2 flow

The example assumes the template bundles the converter as `tasksupport/converter`. Called as `converter <input file> <output directory>`, it writes `<input stem>.csv` and `<input stem>.pdf` to the output directory.

{/* test: external-converter-flow */}
```python title="main.py"
import tempfile
from pathlib import Path

from rdetoolkit import flow, workflows
from rdetoolkit.nodes import copy_file, render_png, run_program
from rdetoolkit.types import InputPaths, OutputContext


@flow
def pipeline(paths: InputPaths, out: OutputContext) -> None:
    source = paths.rawfiles[0]
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        run_program(
            [paths.tasksupport / "converter", source, work],
            timeout=600,
            error_code=60,
            error_message=f"The converter could not read {source.name}",
        )
        copy_file(work / f"{source.stem}.csv", out, f"{source.stem}.csv", kind="struct")
        render_png(work / f"{source.stem}.pdf", out, f"{source.stem}.png")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

When the conversion succeeds, the flow writes `structured/<stem>.csv` and `main_image/<stem>.png`. When the converter exits with a non-zero code, `run_program` raises a `StructuredError` with code 60, and `job.failed` reads:

```text
ErrorCode=60
ErrorMessage=The converter could not read XPS.spe
```

The flow is built on three points:

- `run_program` calls the converter. It waits for the converter to finish and stops with the `error_code` when it fails. The failure does not become [E3001](/rdetoolkit/en/reference/error-catalog#e3001) as a plain exception would.
- The converter's working files go in a `tempfile.TemporaryDirectory()`, and `copy_file` copies only what you register to the output. `OutputContext` has nothing that corresponds to v1's `resource_paths.temp`.
- `render_png` makes the main image from the first page of a PDF. Its defaults (page 1, 350 dpi) are those of the v1 simple-registration template, and its default destination is `main_image`.

To run a Windows converter under wine, pass `wine="auto"`. Outside Windows it puts `wine` in front of the command and turns `Path` arguments into the `Z:\...` form. Convert a path you embed in an option string with `to_wine_path`.

{/* no-test: needs wine and the vendor's Windows program */}
```python
run_program(
    [paths.tasksupport / "MPExport.exe", source, f"-OutputFolder:{to_wine_path(work)}"],
    wine="auto",
    timeout=600,
    error_code=60,
)
```

## Notes

- Pass `args` as a list of strings. A single string raises `TypeError`.
- With `error_message`, the message in `job.failed` is that text. Without it, the message is one line with the command line, the exit code, the run time and the tail of the standard error. In both cases, the command line and the result are written to the log.
- `render_png` needs the optional `rdetoolkit[render]` for PDF. Without it, the node raises an `ImportError` that names the extra. PDF pages are drawn with pypdfium2 instead of v1's pdf2image (poppler), so the pixels may differ from v1.
- If the converter writes directly to `structured/` or another output, pass a directory such as `out.struct` as an argument.
- The RDE_XPS template rewrite had no environment that could run wine and the converter, so the ULVAC-PHI path was not ported with `run_program` and compared. When you port it, compare against the v1 output inside the template's Docker image. Until then, stop that path as in [Stop explicitly on input you cannot convert](/rdetoolkit/en/migration/recipes/stop-on-unsupported).

## Related pages

- [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes#running-external-programs): arguments of `run_program` and `to_wine_path`
- [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping#run-an-external-converter-run_program)
- Rewriting the public templates: [RDE_XPS](/rdetoolkit/en/migration/cases/xps), [RDE_SIMPLE_REGISTRATION](/rdetoolkit/en/migration/cases/simple_registration)
