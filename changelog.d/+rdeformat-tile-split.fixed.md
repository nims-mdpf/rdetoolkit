RDEFormat tiles are split by the archive's own numbered directories in the v1
callback entry (`workflows.run(custom_dataset_function=...)` and
`run --legacy`). On Windows, and on any platform when a directory above the
project had a four-digit name such as `/srv/2026/`, every file was put into one
tile and the run still succeeded. v2 flows were not affected.
