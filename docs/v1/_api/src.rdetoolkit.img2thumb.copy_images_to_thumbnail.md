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
