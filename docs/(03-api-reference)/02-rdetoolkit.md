---
title: API Documentation
slug: rdetoolkit
---

## Purpose

This section provides comprehensive API documentation for RDEToolKit modules. The documentation combines auto-generated content from Python docstrings with manual explanations and practical usage examples.

## Core Modules

- [workflows](<./(03-core-modules)/03-workflows.md>): Module for defining and managing workflows in structured data processing.
- [config](<./(03-core-modules)/01-config.md>): Module for loading and managing configuration files.
- [fileops](<./(03-core-modules)/14-fileops.md>): Module providing RDE-related file operations.
- [rde2util](<./(03-core-modules)/07-rde2util.md>): Module providing RDE-related utility functions.
- [invoicefile](<./(03-core-modules)/05-invoicefile.md>): Module for processing invoice files.
- [validation](<./(03-core-modules)/11-validation.md>): Module for data validation and verification.
- [modeproc](<./(03-core-modules)/04-modeproc.md>): Module for mode processing operations.
- [img2thumb](<./(03-core-modules)/09-img2thumb.md>): Module for converting images to thumbnails.
- [rdelogger](<./(03-core-modules)/08-rdelogger.md>): Module providing logging functionality.
- [exceptions](<./(03-core-modules)/12-exceptions.md>): Module for exception handling.
- [errors](<./(03-core-modules)/13-errors.md>): Module for error handling and exception management.
- [traceback](<./(05-traceback)/01-traceback.md>): Module for LLM/AI-friendly stacktrace formatting.
- [core](<./(03-core-modules)/02-core.mdx>): Core functionality module.

## Data Models

- [config](<./(06-data-models)/01-config.md>): Configuration file loading and management models.
- [invoice_schema](<./(06-data-models)/03-invoice_schema.md>): Invoice schema definition models.
- [invoice](<./(06-data-models)/02-invoice.md>): Invoice and Excel invoice information models.
- [metadata](<./(06-data-models)/04-metadata.md>): Metadata management models.
- [rde2types](<./(06-data-models)/05-rde2types.md>): RDE-related type definitions.
- [result](<./(06-data-models)/06-result.md>): Processing result management models.

## Implementation

- [compressed_controller](<./(07-implementation)/01-compressed_controller.md>): Compressed file management implementation.
- [input_controller](<./(07-implementation)/02-input_controller.md>): Input mode management implementation.

## Interfaces

- [filechecker](<./(08-interfaces)/01-filechecker.md>): File checking interface definitions.

## Commands

- [command](<./(09-commands)/01-command.md>): Base command implementations.
- [gen_config](<./(09-commands)/03-gen_config.md>): CLI for generating validated configuration templates.

## Storage & Artifacts {#storage-artifacts}

- [minio](<./(10-storage)/01-minio.md>): MinIO object storage integration.
- [report](<./(11-artifacts)/01-report.md>): Report generation functionality.

---

## Getting Started

Each module documentation includes:

- **Purpose**: Overview of the module's functionality
- **Key Features**: Main capabilities and features
- **Auto-generated API**: Complete function and class documentation from docstrings
- **Practical Usage**: Code examples and real-world usage patterns

Navigate to any module above to explore its detailed API documentation.
