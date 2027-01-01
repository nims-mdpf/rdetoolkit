---
title: "RDE_SIMPLE_REGISTRATION: migrating a template with no analysis"
slug: migration/cases/simple_registration
sidebar:
  label: RDE_SIMPLE_REGISTRATION
---

This case rewrites a template that registers its input without analyzing it, using a plain `@flow` and a few small custom nodes. Even with no analysis, v1 has implicit rules. This page shows how to take an inventory of them and carry them over. The v1 template is at [nims-mdpf/RDE_SIMPLE_REGISTRATION](https://github.com/nims-mdpf/RDE_SIMPLE_REGISTRATION).

:::caution[Check the source repository first]
This page rewrites the template at commit [`f161d4a`](https://github.com/nims-mdpf/RDE_SIMPLE_REGISTRATION/tree/f161d4a24551c3450a2a7a6d7258c4fb7bb5d03d) (2026-08-25) of [nims-mdpf/RDE_SIMPLE_REGISTRATION](https://github.com/nims-mdpf/RDE_SIMPLE_REGISTRATION), and stays at that point in time. Once the source repository supports v2, use that repository instead of this page. When you migrate the template, always check the latest state of the source repository first.
:::

:::note[Recorded version]
The comparison used rdetoolkit 1.7.1 for v1 and a 2.0.0rc1-series pre-release for v2. For the fixes made after the record (#589, #590), see [Rewriting the public templates](/rdetoolkit/en/migration/cases). This case compares metadata.json as JSON, so the change to the `save_meta` indent does not affect the comparison result.
:::

## About this template

- Target: a "simple registration" template that does not depend on a specific instrument. It registers the input files as they are, without analyzing them. Input files that can be treated as images (JPEG / PNG / GIF / BMP / TIFF / SVG / PDF, and so on) are published as the representative image (main_image) and other images (other_image). The metadata definition is empty (`metadata-def.json` is `{}`). The dataset templates dt0001 to dt0004 differ only in `invoice.schema.json`.
- Supported modes: invoice, ExcelInvoice (file zip / folder zip), and MultiDataTile (the sample `rdeconfig.yaml` sets `extended_mode: MultiDataTile` and `magic_variable: true`). The Runner creates thumbnails according to `save_thumbnail_image: true`.
- v1 structure: `main.py` (`workflows.run(custom_dataset_function=datasets_process.dataset)`) and `modules/` (`datasets_process.py`, `inputfile_handler.py`, `graph_handler.py`, `meta_handler.py`, `interfaces.py`). About 440 lines in total. The error decorator is commented out.
- What this case teaches:
  - Even a template with no analysis has implicit rules in v1 (how the representative image is chosen, when the invoice is copied, how images are converted). This page shows how to take an inventory of those rules and move them into custom nodes.
  - It also shows how to fill the gaps where built-in nodes are not enough (the kind of output destination, PDF / SVG conversion, byte-for-byte copies).

## Inventory of the v1 processing

| Step | v1 code | Output | Conditions and errors |
|---|---|---|---|
| Extract images | `FileReader._extract_image_files` (libmagic reports `image/*`, or the MIME type guessed from the extension is `image/*` or `application/pdf`) | A list of images (in the order of their lowercased paths) | If an exception occurs during detection, that file is treated as not an image |
| Choose the representative image | `FileReader.divide` | One representative image and the other images | If the invoice's `custom.main_image` exists in the copy under `nonshared_raw/` (or `raw/` if that is absent), it is used. Otherwise the first image is used. If `save_nonshared_raw` and `save_raw` are both false, there is no representative image and no image is output at all |
| Metadata | `MetaParser.save_meta` → `rde2util.Meta(...).writefile` | `meta/metadata.json` = `{"constant": {}, "variable": []}` | The definition is empty, so no values are assigned |
| Invoice snapshot | `shutil.copy(resource_paths.invoice / "invoice.json", struct / "invoice_org.json")` | `structured/invoice_org.json` | Copies the tile's invoice.json as is (the content before magic variable substitution) |
| Generate the representative image | `GraphPlotter._create_main_image` | `main_image/` | JPEG / PNG / GIF are copied as is. For PDF, the first page is rendered to PNG at 350 dpi. SVG is converted to PNG with cairosvg. Everything else is converted to PNG with Pillow. Raises an exception on failure |
| Generate other images | `GraphPlotter._create_other_image` | `other_image/` | Same conversion rules as the representative image |
| Thumbnail | (Runner) | `thumbnail/` | `save_thumbnail_image: true` |
| Errors | No decorator | `job.failed` | Every failure gets the default code (999 in v1) |

## Design in v2

The shape of the flow (called once per tile):

```text
workflows.run(flow=pipeline, exit_on_failure=True)
  └ pipeline(paths, out, config, invoice)
      ├ select_images(paths.rawfiles) → choose_main_image(...)
      ├ build_meta({}, metadata-def.json) → save_meta → meta/metadata.json
      ├ snapshot_invoice(out.invoice/invoice.json) → structured/invoice_org.json
      └ for each image, _publish: detect_mime → save_main_image / to_png / render_png + write_image
```

Built-in nodes:

- `build_meta`: builds a `Metadata` from the empty definition.
- `save_meta`: writes metadata.json.
- `save_main_image`: copies JPEG / PNG / GIF into main_image.
- `to_png`: writes an image that Pillow can read into other_image as PNG.

Custom nodes:

- `select_images`: selects images with libmagic and the extension.
- `choose_main_image`: splits them into the representative image and the other images.
- `detect_mime`: looks up the MIME type with libmagic.
- `render_png`: turns the first page of a PDF, an SVG, or a Pillow conversion into PNG bytes.
- `write_image`: writes bytes to main_image / other_image.
- `snapshot_invoice`: copies the tile's invoice byte for byte into structured.

ProcessingTemplate is not used. The core of the processing is "branching on the image type and the output destination", which does not fit a fixed sequence of stages (read → analyze → save). Writing it as a plain `@flow` with ordinary `if` statements makes the correspondence with v1 easier to follow.

Error codes: v1 has no decorator (it is commented out), so `@flow` gets no `error_code`. An exception raised in a body without a decorator becomes 3001, not v1's 999. The migration guide treats this as an intentional difference ([Cases where results differ from v1](/rdetoolkit/en/migration/differences)).

## Replacement map

| v1 | v2 | Notes |
|---|---|---|
| `workflows.run(custom_dataset_function=dataset)` | `workflows.run(flow=pipeline, exit_on_failure=True)` | The exit code on failure is returned after the Runner's post-processing finishes |
| `srcpaths` / `resource_paths` | `paths: InputPaths`, `out: OutputContext`, `config: RdeConfig`, `invoice: InvoiceData` | Injected according to the type annotations |
| `resource_paths.rawfiles` | `paths.rawfiles` | |
| `read_from_json_file(resource_paths.invoice / "invoice.json")["custom"]` | `invoice.raw["custom"]` | |
| `srcpaths.config.system.save_nonshared_raw` | `config.system.save_nonshared_raw` | |
| `MetaParser.save_meta(..., Meta(metadata-def.json))` | `save_meta(build_meta({}, paths.tasksupport / "metadata-def.json"), out)` | The empty definition yields `{"constant": {}, "variable": []}` |
| `shutil.copy(invoice.json, struct/invoice_org.json)` | Custom `snapshot_invoice` (`out.write_bytes("struct", ...)`) | `save_json` rewrites the content, so it does not match byte for byte |
| `shutil.copy(src, main_image)` | `save_main_image(source, out, source.name)` | |
| `shutil.copy(src, other_image/...)` | Custom `write_image(source.read_bytes(), out, "other_image", name)` | At the time of the record, no built-in node copied a file unchanged into other_image ([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599)). Now there is `copy_file(source, out, name, kind="other_image")` |
| `Image.open(...).save(other_image/...png)` | `to_png(source, out, png_name)` | At the time of the record, the output destination of `to_png` was fixed to other_image ([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599)). Now `kind=` selects it |
| PDF / SVG conversion, Pillow conversion into main_image | Custom `render_png` + `write_image` | After the record, a built-in node with the same name, `render_png` (first page and 350 dpi by default), was added ([#627](https://github.com/nims-mdpf/rdetoolkit/issues/627)). It renders PDFs with pypdfium2, so the pixels may not match v1 |

Imports used in the excerpts (`nodes` is the module of custom nodes written for the rewrite):

```python
from pathlib import Path

from rdetoolkit import node
from rdetoolkit.nodes import build_meta, save_main_image, save_meta, to_png
from rdetoolkit.types import OutputContext

from simplereg_v2 import nodes
```

Metadata, before / after:

```python
# v1 (datasets_process.py)
module.meta_parser.save_meta(
    resource_paths.meta.joinpath("metadata.json"),
    Meta(srcpaths.tasksupport.joinpath("metadata-def.json")))
```

```python
# v2 (pipeline.py)
save_meta(build_meta({}, paths.tasksupport / "metadata-def.json"), out)
```

The invoice snapshot:

```python
# v1
shutil.copy(resource_paths.invoice.joinpath("invoice.json"),
            os.path.join(resource_paths.struct, "invoice_org.json"))
```

```python
# v2 (nodes.py)
@node(id="simplereg_v2.snapshot_invoice")
def snapshot_invoice(tile_invoice: Path, out: OutputContext) -> Path:
    """Copy the tile's invoice.json, byte for byte, to ``structured/invoice_org.json``."""
    return out.write_bytes("struct", "invoice_org.json", Path(tile_invoice).read_bytes())
```

The image branch by output destination. Built-in nodes are used only where they are enough.

```python
def _publish(source: Path, out: OutputContext, kind: str) -> None:
    mime = nodes.detect_mime(source)
    png_name = f"{source.stem}.png"
    if mime in nodes.COPY_MIMES:
        if kind == "main_image":
            save_main_image(source, out, source.name)
        else:  # no builtin copies bytes unchanged into other_image
            nodes.write_image(source.read_bytes(), out, kind, source.name)
    elif kind == "other_image" and mime not in {nodes.PDF_MIME, nodes.SVG_MIME}:
        to_png(source, out, png_name)  # Pillow conversion; to_png can only write other_image
    else:
        data = nodes.render_png(source, mime)
        if data is not None:
            nodes.write_image(data, out, kind, png_name)
```

## Rewrite steps

1. Inventory: read v1's `modules/` and built the inventory table. Three points in particular were checked.
   - The representative image rule looks at the saved raw copies, not at the list of images.
   - When the invoice snapshot is taken.
   - The image conversion rules.
2. Package creation: left v1's `modules/` in place and created a new package `simplereg_v2/` (`pipeline.py` and `nodes.py`). The dependencies (python-magic, pdf2image, cairosvg, and the system libraries libmagic, poppler, and cairo) are the same as v1.
3. Nodes: split v1's classes (`FileReader`, `GraphPlotter`, `MetaParser`) into function nodes with explicit arguments and return values. No state is kept on instances. `choose_main_image` takes an argument `raw_saved`, which keeps v1's behavior of "output no images if there is no raw copy".
4. main.py: reduced to the single line `workflows.run(flow=pipeline, exit_on_failure=True)`.
5. Tests: wrote per-node tests with `rdetoolkit.testing.make_output_context`. Added one end-to-end test that runs the template's sample through the real Runner (10 tests in total).
6. Comparison: ran the same input through v1 (1.7.1) and the v2 rewrite, and compared the file set, invoice.json and metadata.json, `structured/invoice_org.json`, the image names, and job.failed.
7. Resolving differences: writing invoice_org.json with `save_json` changed the indentation, so it did not match byte for byte. It was replaced with a node that copies the bytes as they are.

The key part of the end-to-end test:

```python
    report = workflows.run(flow=pipeline)

    assert report.status == "success", report.error
    assert sorted(p.name for p in (data / "main_image").iterdir()) == ["report.png"]
    assert sorted(p.name for p in (data / "other_image").iterdir()) == ["a.png", "f27.png", "image.png",
                                                                        "materials.png"]
    assert (data / "other_image" / "a.png").read_bytes() == (data / "inputdata" / "a.png").read_bytes()
    assert sorted(p.name for p in (data / "thumbnail").iterdir()) == ["report.png"]
    assert json.loads((data / "meta" / "metadata.json").read_text(encoding="utf-8")) == {"constant": {},
                                                                                         "variable": []}
    assert (data / "structured" / "invoice_org.json").read_bytes() == staged
```

## Pitfalls

- The representative image rule: v1 looks for the name in `custom.main_image` among the copies in `nonshared_raw/` (or `raw/`), not in the list of images. This leads to the following behavior, which v2 reproduces as is.
  - If `save_nonshared_raw` and `save_raw` are both false, no image is output at all.
  - If `custom.main_image` names an input file that is not an image, that file is treated as the representative image, and the Pillow conversion fails.
  - In MultiDataTile, if the named file is not in that tile, the first image is used.
- When the invoice snapshot is taken: `structured/invoice_org.json` is the invoice before magic variable substitution (in MultiDataTile, `dataName` stays `${filename}`). In v2 too, `out.invoice / "invoice.json"` at the time the flow is called holds the content before substitution, and it matched v1 byte for byte.
- What built-in nodes can do (recorded version):
  - `to_png` can only write to other_image ([#599](https://github.com/nims-mdpf/rdetoolkit/issues/599)), and handles only formats that Pillow can read.
  - `save_main_image` can only write to main_image.
  - There is no node that copies a file unchanged into other_image (#599), and no node that turns a PDF / SVG into an image.
  - Fill the gaps with small custom nodes that use `out.write_bytes(kind, filename, data)`.
  - After the record, `to_png(..., kind=...)`, `copy_file` for copying to any output destination (#599), and `render_png` for turning a PDF / SVG into PNG (#627) were added. Comparisons with these swapped in were not rerun.
- Keeping JSON "as is": `save_json` rewrites the content, so the result does not match the original file byte for byte. If the goal is a copy, write the bytes as they are.
- Error codes: adding `@flow(error_code=...)` to a template that had no decorator in v1 changes its behavior. To keep it the same as v1, use a plain `@flow` and accept only the change from 999 to 3001.
- Messages on failure: v2 reads the input paths passed to the flow (`paths.rawfiles`, on the `data/inputdata/` side). So the paths in exception messages differ from v1 (on the `data/nonshared_raw/` side). The code is the same.
- The `os.environ["LC_CTYPE"]` setting was carried over from v1 for Japanese text inside SVGs. It affects the whole process, as in v1.

## Verification

Comparison criteria:

- The file set and the number of divided tiles
- invoice.json
- metadata.json (whether the content matches)
- `structured/invoice_org.json` (whether it matches byte for byte)
- The image names in main_image / other_image / thumbnail
- The exit code and the ErrorCode in job.failed

All inputs were the samples bundled with the template (dt0001). Only for the failure case was an input made, by placing a text file named `broken.tif`.

| Case | Input | Result |
|---|---|---|
| invoice (with images) | bmp / tif / svg / pdf, `main_image = report.pdf` | Match |
| invoice (no images) | `.spe` only | Match (the only outputs are metadata.json and invoice_org.json) |
| MultiDataTile | 4 files in 4 tiles (3 divided) | Match. invoice_org.json holds the content before substitution and matches byte for byte |
| ExcelInvoice (folder zip) | 3 rows in 3 tiles (2 divided) | Match |
| Failure: broken image | A text file placed as `.tif` | Match (exit code 1, ErrorCode 999 → 3001) |

- ExcelInvoice with a file zip was left out of the cases, because its processing is the same as the folder zip and it has no images.
- Running the original v1 `main.py` unchanged through v2's compatibility entry point (`custom_dataset_function=`) also matched in all five cases.
- Two differences were accepted.
  - The ErrorCode of an exception raised in a body without a decorator changes from 999 to 3001 (an intentional difference in the migration guide).
  - The paths in failure messages differ.
- metadata.json was compared as JSON and matched. A byte-for-byte match was not a comparison criterion.
- Images were compared by the set of names. The end-to-end test also confirms that images copied as is match byte for byte. The pixels of converted PNGs were not compared.

## Applying this to other templates

- The less analysis a template has, the more v1's implicit rules are the specification. For example, which directory a check looks at, and at what point a file is copied. Build the inventory table first and compare against it.
- Use built-in nodes only where the kind of output destination and the format fit. Where they do not, fill in with small `@node` functions that use `out.write_bytes`, and write the branches in the flow as ordinary `if` statements.
- Do not read settings inside a node for branches that depend on settings (`save_raw` / `save_nonshared_raw`, and so on). Take them from `config` in the flow and pass them as arguments. This makes per-node tests easier to write.
- If v1 had no error decorator, do not add `error_code` in v2 either. If you want a code different from v1, treat it as a change separate from the migration.
- Copy files that must stay byte-identical as they are, without passing them through a node that rewrites JSON.
- In addition to per-node tests, keep one test that runs the template's sample through the real Runner. This checks the layout for each mode as well (tile division, thumbnails).
