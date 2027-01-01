---
title: Register files without analysis
slug: migration/recipes/register-files
sidebar:
  label: Registering without analysis
---

## What you want to do

Register the uploaded files without analyzing them. One of the files that can be shown as an image becomes the main image, and the rest become other images. Formats other than JPEG, PNG and GIF (TIFF, BMP, PDF, SVG) are converted to PNG. The template also keeps empty metadata and a copy of the invoice. RDE_SIMPLE_REGISTRATION has this shape.

## The v1 shape

The v1 template split picking the images, choosing the main image and converting the images into separate classes, and took the invoice copy with `shutil.copy`.

{/* no-test: excerpt of the v1 shape */}
```python
module.meta_parser.save_meta(
    resource_paths.meta.joinpath("metadata.json"),
    Meta(srcpaths.tasksupport.joinpath("metadata-def.json")))
shutil.copy(resource_paths.invoice.joinpath("invoice.json"),
            os.path.join(resource_paths.struct, "invoice_org.json"))
```

## The v2 flow

The file name of the main image comes from `custom.main_image` in the invoice, which `invoice.schema.json` defines as a `string`. `metadata-def.json` is `{}`. The Runner makes the thumbnail because `rdeconfig.yaml` sets `save_thumbnail_image: true`.

{/* test: register-files-flow */}
```python title="main.py"
from pathlib import Path
from typing import Literal

from rdetoolkit import flow, workflows
from rdetoolkit.nodes import build_meta, copy_file, render_png, save_meta, to_png
from rdetoolkit.types import InputPaths, InvoiceData, OutputContext

COPY_AS_IS = {".jpg", ".jpeg", ".png", ".gif"}
RENDER = {".pdf", ".svg", ".svgz"}
CONVERT = {".bmp", ".tif", ".tiff"}


def publish(source: Path, out: OutputContext, kind: Literal["main_image", "other_image"]) -> None:
    suffix = source.suffix.lower()
    if suffix in COPY_AS_IS:
        copy_file(source, out, source.name, kind=kind)
    elif suffix in RENDER:
        render_png(source, out, f"{source.stem}.png", kind=kind)
    else:
        to_png(source, out, f"{source.stem}.png", kind=kind)


@flow
def pipeline(paths: InputPaths, out: OutputContext, invoice: InvoiceData) -> None:
    save_meta(build_meta({}, paths.tasksupport / "metadata-def.json"), out)
    # The tile's invoice as the Runner staged it, byte for byte.
    copy_file(out.invoice / "invoice.json", out, "invoice_org.json", kind="struct")

    images = sorted(
        (path for path in paths.rawfiles if path.suffix.lower() in COPY_AS_IS | RENDER | CONVERT),
        key=lambda path: path.name.lower(),
    )
    if not images:
        return
    wanted = invoice.raw["custom"].get("main_image")
    main = next((path for path in images if path.name == wanted), images[0])
    for image in images:
        publish(image, out, "main_image" if image == main else "other_image")


if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

With `a.png`, `b.tif` and `notes.txt` uploaded and `b.tif` in the invoice's `custom.main_image`, the flow writes these files:

- `main_image/b.png` (the TIFF converted to PNG), and `thumbnail/b.png`, which the Runner makes from it
- `other_image/a.png` (the PNG copied as is)
- `meta/metadata.json` (`{"constant": {}, "variable": []}`)
- `structured/invoice_org.json`

`notes.txt` is not an image, so the Runner only copies it to `nonshared_raw/`. When `main_image` is empty, or names a file that is not an input of the tile, the first image by name becomes the main image.

The flow is built on three points:

- Three built-in nodes cover the images: `copy_file` for formats that can be shown as they are, `render_png` for PDF and SVG, and `to_png` for the rest. Each takes `kind=` to choose the main image or the other images, so you do not write one branch per destination as in v1.
- `copy_file` copies the invoice byte for byte. `save_json` and `save_invoice` rewrite the content, so their output does not match the original file byte for byte.
- Even without analysis, when `metadata-def.json` is `{}`, `build_meta({}, ...)` writes empty metadata.

## Notes

- When the flow is called, `out.invoice / "invoice.json"` is the invoice before magic variables are replaced, which is what the v1 copy held. In MultiDataTile, `dataName` stays `${filename}`.
- PDF and SVG need the optional `rdetoolkit[render]`, and SVG also needs the Cairo system library. PDF pages are drawn with pypdfium2 instead of v1's pdf2image (poppler), so the pixels may differ from v1.
- This recipe picks images by extension. v1 looked at the file content with libmagic, so files whose extension and content disagree are handled differently. To match v1, put a MIME check in a `@node` of your own.
- v1 looked up the main image name in the raw copies the Runner saved, not in the list of images. As a result, when `save_raw` and `save_nonshared_raw` are both false, v1 publishes no image at all. To keep that behavior, branch in the flow on `config.system.save_raw` and `config.system.save_nonshared_raw`.
- The v1 template has no error decorator, so the flow has no `error_code` either. A plain exception, such as an image that cannot be converted, becomes [E3001](/rdetoolkit/en/reference/error-catalog#e3001) instead of v1's 999 ([Cases where results differ from v1](/rdetoolkit/en/migration/differences)).

## Related pages

- [Reading and writing with built-in nodes](/rdetoolkit/en/usage/builtin-nodes#saving-images): arguments of `copy_file`, `to_png` and `render_png`
- [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping#images-and-figures)
- Rewriting the public templates: [RDE_SIMPLE_REGISTRATION](/rdetoolkit/en/migration/cases/simple_registration)
