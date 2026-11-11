---
title: API Documentation
slug: rdetoolkit
sidebar:
  label: 概要
---

## Purpose

This section provides comprehensive API documentation for RDEToolKit modules. The documentation combines auto-generated content from Python docstrings with manual explanations and practical usage examples.

## Core Modules

- [workflows](/rdetoolkit/workflows): Module for defining and managing workflows in structured data processing.
- [config](/rdetoolkit/config): Module for loading and managing configuration files.
- [fileops](/rdetoolkit/fileops): Module providing RDE-related file operations.
- [rde2util](/rdetoolkit/rde2util): Module providing RDE-related utility functions.
- [invoicefile](/rdetoolkit/invoicefile): Module for processing invoice files.
- [validation](/rdetoolkit/validation): Module for data validation and verification.
- [modeproc](/rdetoolkit/modeproc): Module for mode processing operations.
- [img2thumb](/rdetoolkit/img2thumb): Module for converting images to thumbnails.
- [rdelogger](/rdetoolkit/rdelogger): Module providing logging functionality.
- [exceptions](/rdetoolkit/exceptions): Module for exception handling.
- [errors](/rdetoolkit/errors): Module for error handling and exception management.
- [traceback](/rdetoolkit/traceback): Module for LLM/AI-friendly stacktrace formatting.
- [core](/rdetoolkit/core): Core functionality module.

## Data Models

- [config](/rdetoolkit/models/config): Configuration file loading and management models.
- [invoice_schema](/rdetoolkit/models/invoice_schema): Invoice schema definition models.
- [invoice](/rdetoolkit/models/invoice): Invoice and Excel invoice information models.
- [metadata](/rdetoolkit/models/metadata): Metadata management models.
- [rde2types](/rdetoolkit/models/rde2types): RDE-related type definitions.
- [result](/rdetoolkit/models/result): Processing result management models.

## Implementation

- [compressed_controller](/rdetoolkit/impl/compressed_controller): Compressed file management implementation.
- [input_controller](/rdetoolkit/impl/input_controller): Input mode management implementation.

## Interfaces

- [filechecker](/rdetoolkit/interface/filechecker): File checking interface definitions.

## Commands

- [command](/rdetoolkit/cmd/command): Base command implementations.
- [gen_config](/rdetoolkit/cmd/gen_config): CLI for generating validated configuration templates.

## Storage & Artifacts {#storage-artifacts}

- [minio](/rdetoolkit/storage/minio): MinIO object storage integration.
- [report](/rdetoolkit/artifact/report): Report generation functionality.

---

## Getting Started

Each module documentation includes:

- **Purpose**: Overview of the module's functionality
- **Key Features**: Main capabilities and features
- **Auto-generated API**: Complete function and class documentation from docstrings
- **Practical Usage**: Code examples and real-world usage patterns

Navigate to any module above to explore its detailed API documentation.
