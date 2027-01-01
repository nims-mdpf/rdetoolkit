---
title: rdetoolkit.protocols
slug: rdetoolkit/protocols
---

`rdetoolkit.protocols` defines five Protocols for moving v1 class-based components (file reading, metadata extraction, data processing, result writing and visualization) to v2. They exist only for migration. New code should use [rdetoolkit.templates](</rdetoolkit/en/rdetoolkit/templates>) or plain functions.

All five are `runtime_checkable`, so `isinstance` tells you whether an existing class has methods with the same names. It does not check their parameters or return types. Import them as `from rdetoolkit.protocols import FileReader`.

---

## `FileReader` [#src.rdetoolkit.protocols.FileReader]

```python
class FileReader()
```

Migration-only contract for v1-style file-reader classes.

New code should use templates (Design §5.2) or plain functions (Design §3).

### `read` [#src.rdetoolkit.protocols.FileReader.read]

```python
def read(self, paths: InputPaths) -> tuple[Metadata, pd.DataFrame]
```

Read metadata and structured data from input paths.

---

## `MetadataExtractor` [#src.rdetoolkit.protocols.MetadataExtractor]

```python
class MetadataExtractor()
```

Migration-only contract for v1-style metadata extractors.

New code should use templates (Design §5.2) or plain functions (Design §3).

### `extract` [#src.rdetoolkit.protocols.MetadataExtractor.extract]

```python
def extract(self, df: pd.DataFrame, invoice: InvoiceData) -> Metadata
```

Extract metadata from structured data and invoice content.

---

## `DataProcessor` [#src.rdetoolkit.protocols.DataProcessor]

```python
class DataProcessor()
```

Migration-only contract for v1-style data processors.

New code should use templates (Design §5.2) or plain functions (Design §3).

### `process` [#src.rdetoolkit.protocols.DataProcessor.process]

```python
def process(self, df: pd.DataFrame, meta: Metadata) -> pd.DataFrame
```

Process structured data using extracted metadata.

---

## `ResultWriter` [#src.rdetoolkit.protocols.ResultWriter]

```python
class ResultWriter()
```

Migration-only contract for v1-style result writers.

New code should use templates (Design §5.2) or plain functions (Design §3).

### `write` [#src.rdetoolkit.protocols.ResultWriter.write]

```python
def write(self, df: pd.DataFrame, meta: Metadata, out: OutputContext) -> None
```

Write structured data and metadata to an output context.

---

## `Visualizer` [#src.rdetoolkit.protocols.Visualizer]

```python
class Visualizer()
```

Migration-only contract for v1-style visualizers.

New code should use templates (Design §5.2) or plain functions (Design §3).

### `visualize` [#src.rdetoolkit.protocols.Visualizer.visualize]

```python
def visualize(self, df: pd.DataFrame, out: OutputContext) -> list[Path]
```

Render visualizations and return their output paths.
