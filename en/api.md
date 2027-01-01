---
title: API reference
slug: api
sidebar:
  label: Overview
---

This reference lists the public API of RDEToolKit by module. Each module page has a short introduction followed by the specification of its functions and classes, generated from the docstrings in the source code. The generated part is in English, as the docstrings are.

## How to read a page

Each function or class has a heading, its signature, and the body of its docstring. Google-style sections in a docstring are converted into the following tables.

- `Parameters`: argument name, type, description, and default. An argument whose default column says *required* cannot be omitted.
- `Returns` / `Yields`: the type and description of the return value.
- `Raises`: the exceptions raised and when.
- `Attributes`: the attributes of the class.

Under a class, its public methods and attributes follow as headings one level deeper. Members whose names start with a single `_` are not listed.

## Where to start

A new structuring process written for v2 mainly uses `@flow` / `@node` from the [v2 core API](</rdetoolkit/en/rdetoolkit/core>), the [reserved types](</rdetoolkit/en/rdetoolkit/types>), and the [built-in nodes](</rdetoolkit/en/rdetoolkit/nodes>). The modules carried over from v1 are for existing structuring processes written for the v1 entry point `run(custom_dataset_function=...)`, and for calling v1 components from inside a flow.

The correspondence between the v1 and v2 APIs is summarized in [v1 → v2 API mapping](/rdetoolkit/en/migration/api-mapping).

## Modules removed in v2

The following modules and functions were removed in v2, so this reference does not include them. To read the v1 API pages, select v1 in the version switcher.

- `rdetoolkit.modeproc`
- The whole `rdetoolkit.processing` package (`Pipeline`, `ProcessingContext`, and every `Processor`)
- The per-mode functions of `rdetoolkit.workflows` (`invoice_mode_process`, `excel_invoice_mode_process`, `multifile_mode_process`, `rdeformat_mode_process`, `smarttable_invoice_mode_process`)

`rdetoolkit.impl` and `rdetoolkit.interfaces` remain as internal parts of the Runner, but they are no longer public API. This reference does not cover them.

`rdetoolkit.get_agent_guide()`, which existed only in the v2 release candidates, and `ErrorCode`, `RdeIOError`, `RdeCompileError`, and similar names in `rdetoolkit.errors` were removed before the first stable release (2.0.1).

## Module list

### v2 core API

- [rdetoolkit package](</rdetoolkit/en/rdetoolkit>): names you can import from the top level, and where they are defined
- [rdetoolkit.core](</rdetoolkit/en/rdetoolkit/core>): the `@node` / `@flow` decorators (including `@flow(prepare=...)`) and the Rust extension functions
- [rdetoolkit.types](</rdetoolkit/en/rdetoolkit/types>): reserved types (`InputPaths`, `OutputContext`, and others) and `RdeConfig`
- [rdetoolkit.nodes](</rdetoolkit/en/rdetoolkit/nodes>): built-in nodes (reading, saving, invoice, metadata, images, raw, graphs, external programs, log files) and `as_node`
- [rdetoolkit.workflows](</rdetoolkit/en/rdetoolkit/workflows>): the entry point `run()` and functions that classify input files
- [rdetoolkit.runner](</rdetoolkit/en/rdetoolkit/runner>): loading the configuration (`load_run_config`) and determining the mode (`resolve_mode_decision`, `ModeDecision`)
- [rdetoolkit.templates](</rdetoolkit/en/rdetoolkit/templates>): `ProcessingTemplate` and `@slot`, for building processing skeletons
- [rdetoolkit.testing](</rdetoolkit/en/rdetoolkit/testing>): helpers for testing flows and nodes, integration tests with `RdeTestRunner` / `rde_case`, and pytest fixtures
- [rdetoolkit.report](</rdetoolkit/en/rdetoolkit/report>): `RunReport` and run events (`Event`, `EventSink`)
- [rdetoolkit.plugin](</rdetoolkit/en/rdetoolkit/plugin>): discovery of `rdetoolkit.plugins` entry points
- [rdetoolkit.result](</rdetoolkit/en/api/result>): the `Result` type, which returns success or failure without exceptions
- [rdetoolkit.graph](</rdetoolkit/en/rdetoolkit/graph>): the graph engine (`render_graph`, `GraphSpec`, table readers, renderers)
- [rdetoolkit.domain.magic](</rdetoolkit/en/rdetoolkit/domain/magic>): an API that expands and checks magic variables without writing files

### Errors and tracebacks

- [rdetoolkit.errors](</rdetoolkit/en/rdetoolkit/errors>): the error catalog, the v2 exception hierarchy and `ProcessingError`, and the v1 error handling functions
- [rdetoolkit.exceptions](</rdetoolkit/en/rdetoolkit/exceptions>): `StructuredError` and the per-mode exceptions
- [rdetoolkit.traceback](</rdetoolkit/en/rdetoolkit/traceback>): settings for the traceback formatting carried over from v1
- [rdetoolkit.traceback.formatter](</rdetoolkit/en/rdetoolkit/traceback/formatter>): `CompactTraceFormatter`
- [rdetoolkit.traceback.masking](</rdetoolkit/en/rdetoolkit/traceback/masking>): `SecretsSanitizer`

### Modules carried over from v1

- [rdetoolkit.config](</rdetoolkit/en/rdetoolkit/config>): loading v1 configuration files
- [rdetoolkit.invoicefile](</rdetoolkit/en/rdetoolkit/invoicefile>): reading and writing invoice.json and Excel invoices
- [rdetoolkit.invoice_generator](</rdetoolkit/en/rdetoolkit/invoice_generator>): generating invoice.json from invoice.schema.json
- [rdetoolkit.rde2util](</rdetoolkit/en/rdetoolkit/rde2util>): utilities such as writing metadata (`Meta`) and type conversion
- [rdetoolkit.rdelogger](</rdetoolkit/en/rdetoolkit/rdelogger>): getting loggers and logging decorators
- [rdetoolkit.img2thumb](</rdetoolkit/en/rdetoolkit/img2thumb>): creating thumbnail images from representative images
- [rdetoolkit.graph (csv2graph)](</rdetoolkit/en/rdetoolkit/csv2graph>): the v1-compatible `csv2graph` and `plot_from_dataframe`, which draw graphs from CSV
- [rdetoolkit.validation](</rdetoolkit/en/rdetoolkit/validation>): validating the invoice and metadata
- [rdetoolkit.fileops](</rdetoolkit/en/rdetoolkit/fileops>): reading and writing JSON with character encoding detection
- [rdetoolkit.protocols](</rdetoolkit/en/rdetoolkit/protocols>): Protocols for moving v1 class-based components to v2

### Data models

- [rdetoolkit.models.config](</rdetoolkit/en/rdetoolkit/models/config>): the v1 configuration model `Config`
- [rdetoolkit.models.invoice](</rdetoolkit/en/rdetoolkit/models/invoice>): models for generating Excel invoice templates
- [rdetoolkit.models.invoice_schema](</rdetoolkit/en/rdetoolkit/models/invoice_schema>): models of invoice.schema.json
- [rdetoolkit.models.metadata](</rdetoolkit/en/rdetoolkit/models/metadata>): models of metadata.json
- [rdetoolkit.models.rde2types](</rdetoolkit/en/rdetoolkit/models/rde2types>): v1 path types (`RdeInputDirPaths`, `RdeOutputResourcePath`, and others)
- [rdetoolkit.models.result](</rdetoolkit/en/rdetoolkit/models/result>): models of the execution status returned by the v1 entry point
- [rdetoolkit.models.reports](</rdetoolkit/en/rdetoolkit/models/report>): models of the report items of `rdetoolkit package`

### Command implementations

- [rdetoolkit.cmd.command](</rdetoolkit/en/rdetoolkit/cmd/command>): implementation of the `init` and `version` commands
- [rdetoolkit.cmd.archive](</rdetoolkit/en/rdetoolkit/cmd/archive>): implementation of the `package` command
- [rdetoolkit.cmd.gen_config](</rdetoolkit/en/rdetoolkit/cmd/gen_config>): implementation of the `new config` command
- [rdetoolkit.cmd.gen_excelinvoice](</rdetoolkit/en/rdetoolkit/cmd/gen_excelinvoice>): implementation of the `new excelinvoice` command
- [rdetoolkit.cmd.gen_invoice](</rdetoolkit/en/rdetoolkit/cmd/gen_invoice>): implementation of the `new invoice` command
- [rdetoolkit.cmd.validate](</rdetoolkit/en/rdetoolkit/cmd/validate>): implementation of the `validate` subcommands

### Storage and artifacts

- [rdetoolkit.storage.minio](</rdetoolkit/en/rdetoolkit/storage/minio>): client for MinIO (S3-compatible storage)
- [rdetoolkit.artifact.report](</rdetoolkit/en/rdetoolkit/artifact/report>): report generation and source code inspection for the `package` command

## Related references

- [CLI reference](</rdetoolkit/en/reference/cli>)
- [Configuration file specification](</rdetoolkit/en/reference/config>)
- [Error catalog](</rdetoolkit/en/reference/error-catalog>)
- [RunReport / Events schema](</rdetoolkit/en/reference/run-report>)
