---
title: rdetoolkit.img2thumb
slug: rdetoolkit/img2thumb
---

`rdetoolkit.img2thumb` copies the representative image to the thumbnail directory and shrinks it. In a flow, you can use the built-in node `make_thumbnail` ([rdetoolkit.nodes](</rdetoolkit/en/rdetoolkit/nodes>)).

---

## `copy_images_to_thumbnail` [#src.rdetoolkit.img2thumb.copy_images_to_thumbnail]

```python
def copy_images_to_thumbnail(
    out_dir_thumb_img: str | Path,
    out_dir_main_img: str | Path,
    *,
    target_image_name: str | None = None,
    img_ext: str | None = None,
) -> None
```

Copy the image files in the other image folder and the main image folder to the thumbnail folder.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `out_dir_thumb_img` | `str` | directory path where thumbnail image is saved | *required* |
| `out_dir_main_img` | `str` | directory path where main image is saved | *required* |
| `target_image_name` | `str` | Specify the name of the image file to be copied to the thumbnail folder. | `None` |
| `img_ext` | `str` | image file extension. | `None` |

---

## `resize_image` [#src.rdetoolkit.img2thumb.resize_image]

```python
def resize_image(
    path: str | Path,
    width: int = 640,
    height: int = 480,
    output_path: str | Path | None = None,
) -> str
```

Resize an image to the specified width and height while maintaining its aspect ratio.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | `str \| Path` | The path to the image file. | *required* |
| `width` | `int` | The target width of the resized image. Defaults to 640. | `640` |
| `height` | `int` | The target height of the resized image. Defaults to 480. | `480` |
| `output_path` | `str \| Path \| None` | The path where the resized image will be saved. If None, the original image will be overwritten. | `None` |

**Raises:**

| Type | Description |
| --- | --- |
| `StructuredError` | If the width or height is less than or equal to 0. |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | This function does not return a value. |
