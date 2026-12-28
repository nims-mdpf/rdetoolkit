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
