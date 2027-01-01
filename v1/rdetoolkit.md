---
title: API Documentation
slug: rdetoolkit
---

## Purpose

This section provides comprehensive API documentation for RDEToolKit modules. The documentation combines auto-generated content from Python docstrings with manual explanations and practical usage examples.

## Core Modules

- [workflows](</rdetoolkit/v1/rdetoolkit/workflows>): Module for defining and managing workflows in structured data processing.
- [config](</rdetoolkit/v1/rdetoolkit/config>): Module for loading and managing configuration files.
- [fileops](</rdetoolkit/v1/rdetoolkit/fileops>): Module providing RDE-related file operations.
- [rde2util](</rdetoolkit/v1/rdetoolkit/rde2util>): Module providing RDE-related utility functions.
- [invoicefile](</rdetoolkit/v1/rdetoolkit/invoicefile>): Module for processing invoice files.
- [validation](</rdetoolkit/v1/rdetoolkit/validation>): Module for data validation and verification.
- [modeproc](</rdetoolkit/v1/rdetoolkit/modeproc>): Module for mode processing operations.
- [img2thumb](</rdetoolkit/v1/rdetoolkit/img2thumb>): Module for converting images to thumbnails.
- [rdelogger](</rdetoolkit/v1/rdetoolkit/rdelogger>): Module providing logging functionality.
- [exceptions](</rdetoolkit/v1/rdetoolkit/exceptions>): Module for exception handling.
- [errors](</rdetoolkit/v1/rdetoolkit/errors>): Module for error handling and exception management.
- [traceback](</rdetoolkit/v1/rdetoolkit/traceback>): Module for LLM/AI-friendly stacktrace formatting.
- [core](</rdetoolkit/v1/rdetoolkit/core>): Core functionality module.

## Data Models

- [config](</rdetoolkit/v1/rdetoolkit/models/config>): Configuration file loading and management models.
- [invoice_schema](</rdetoolkit/v1/rdetoolkit/models/invoice_schema>): Invoice schema definition models.
- [invoice](</rdetoolkit/v1/rdetoolkit/models/invoice>): Invoice and Excel invoice information models.
- [metadata](</rdetoolkit/v1/rdetoolkit/models/metadata>): Metadata management models.
- [rde2types](</rdetoolkit/v1/rdetoolkit/models/rde2types>): RDE-related type definitions.
- [result](</rdetoolkit/v1/rdetoolkit/models/result>): Processing result management models.

## Implementation

- [compressed_controller](</rdetoolkit/v1/rdetoolkit/impl/compressed_controller>): Compressed file management implementation.
- [input_controller](</rdetoolkit/v1/rdetoolkit/impl/input_controller>): Input mode management implementation.

## Interfaces

- [filechecker](</rdetoolkit/v1/rdetoolkit/interface/filechecker>): File checking interface definitions.

## Commands

- [command](</rdetoolkit/v1/rdetoolkit/cmd/command>): Base command implementations.
- [gen_config](</rdetoolkit/v1/rdetoolkit/cmd/gen_config>): CLI for generating validated configuration templates.

## Storage & Artifacts {#storage-artifacts}

- [minio](</rdetoolkit/v1/rdetoolkit/storage/minio>): MinIO object storage integration.
- [report](</rdetoolkit/v1/rdetoolkit/artifact/report>): Report generation functionality.

---

## Getting Started

Each module documentation includes:

- **Purpose**: Overview of the module's functionality
- **Key Features**: Main capabilities and features
- **Auto-generated API**: Complete function and class documentation from docstrings
- **Practical Usage**: Code examples and real-world usage patterns

Navigate to any module above to explore its detailed API documentation.
