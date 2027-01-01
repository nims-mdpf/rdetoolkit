---
title: Error catalog
slug: reference/error-catalog
search:
  keywords: ["error code", "job.failed", "ErrorCode", "Remediation"]
---

This is the list of error codes and warning codes that RDEToolKit uses. Use it to look up the meaning of a code written to `data/job.failed` or to the RunReport, and how to fix the problem. The list is generated from the catalogs in the source code (`rdetoolkit.errors.ERROR_CATALOG` and `WARNING_CATALOG`), so the codes and messages match the implementation.

For the ideas behind error codes, see [Error codes](/rdetoolkit/en/concepts/error-codes). For how to investigate a failure, see [Investigate a failed run](/rdetoolkit/en/tutorials/debugging).

## How to read the list

The error table has the following four columns.

- `Code`: the error code, a 4-digit integer. This is the value written to `data/job.failed` and to `error.code` in the RunReport. Output such as `rdetoolkit nodes lint` prefixes it with `E`, as in `E2001`.
- `Name`: the error name. It is written to `error.name` in the RunReport.
- `Message template`: the message template. Parts in curly braces (such as `reason` and `call_id`) are replaced with concrete values at run time.
- `Remediation`: how to fix the problem. It is also appended to the error message after `Remediation:`.

Codes with a strikethrough are retired. Their numbers are never reused for another meaning. The warning table has no remediation column, and its codes are prefixed with `W`. Warning numbers are a separate space from error numbers, so W1001 and 1001 are unrelated.

The remediation text is in English, as it is in the catalog.

### Code bands

The thousands digit of a code shows its category.

| Band | Category | Main contents | Exception class |
| --- | --- | --- | --- |
| 1xxx | Configuration and how you call rdetoolkit | Arguments of `run()` (1001), configuration files (1002), arguments of the testing and metadata helpers (1003, 1004), mismatches between the registration mode and the input (1005, 1007, 1008, 1009), the output stage setting (1006) | `RdeConfigError` |
| 2xxx | Registration and declaration | Duplicate and unstable node IDs (2001, 2005), flow arguments (2003, 2006), duplicate flow IDs (2007), processing skeleton validation (2101 to 2105), notebooks (22xx) | `RdeRegistryError` |
| 3xxx | Runtime | Exceptions in a node or flow (3001), type mismatches (3002), interruption (3004), failures in the output stage after the flow succeeded (3005, 3006), `ProcessingError` (3007), concurrent runs on the same data root (3008). 3003 is in the catalog but is not raised at present | `RdeExecutionError` |
| 4xxx | Validation | Invoice schema (4001), metadata definition (4002), missing required files (4003), empty Excel invoice (4004), SmartTable mapping (4005), input grouping (4006), magic variable interpolation (4007 to 4010), invoice custom field helpers (4011 to 4013) | `RdeValidationError` |
| 5xxx | Bugs inside rdetoolkit | 5001 | `RdeInternalError` |
| W1xxx | Warnings (the run does not stop) | Mode override (W1001), event log limit (W1002), `self` state in a processing skeleton (W1101), interpolation diagnostics (W1102) | None |

The exception classes are in [rdetoolkit.errors](/rdetoolkit/en/rdetoolkit/errors).

### When a code is not in the list

If `data/job.failed` contains a code that is not in the list, the code was chosen by the structuring process code. When it raises `StructuredError(emsg, ecode)`, that `ecode` and `emsg` are used as is. The same applies to a code given with `@flow(error_code=...)`.

When you do not need to choose a code yourself, raise `ProcessingError(message, remediation=...)`. The code is always 3007 `ProcessingFailed`, and `job.failed` gets `<message> Remediation: <remediation>`. For how to write it, see [How to handle errors](/rdetoolkit/en/usage/structured_process/errorhandling).

`rdetoolkit report diagnose` does not look up a code written by `StructuredError` in the catalog, and shows its name as `ExecutionError`. This is because the number can overlap with a catalog number. The codes 4011 to 4013 from the built-in `set_custom_fields()` and `resolve_custom_key()` are also raised as `StructuredError`, so `report diagnose` shows them as, for example, `ExecutionError (4011)`. Check the message in `job.failed` for the detailed reason.

## Mapping from v1 codes

Even for existing structuring processes run through the v1 entry point `run(custom_dataset_function=...)`, the code or message in `job.failed` can change in v2.

| Case | v1 | v2 |
| --- | --- | --- |
| The callback raises `StructuredError(msg, ecode)` | `ecode` | The same |
| The callback raises a plain exception | 999 | 3001 `NodeExecutionFailed`. If the exception is raised outside a node, the message has the form `Dataset callback <module>.<qualname> failed (<exception type>): <message> Remediation: ...`. If it is raised inside a node that the callback called, the message gives the call ID of that node call |
| `invoice.schema.json` is invalid | Depends on the mode and the callback | 4001 `InvoiceSchemaInvalid`. The run stops before the callback is called |
| The input `invoice.json` violates the schema | Depends on the mode and the callback | 4001 `InvoiceSchemaInvalid`. In the v1 entry point, the content is validated after all tiles are processed (`post_validate`), so that the callback can fill in required fields |
| The configuration file is invalid (when `config` is omitted) | 999 | 999 (v1 entry point). 1002 `ConfigLoadFailed` with the flow entry point |
| An Excel invoice with no data rows | 999 | 999 (v1 entry point). 4004 `EmptyExcelInvoice` with the flow entry point |
| SIGTERM during a run | `job.failed` is not written | 3004 `RunInterrupted` |

When the input invoice is validated depends on the entry point and the mode, as follows. In every case, the check that `invoice.json` and `invoice.schema.json` exist (4003) and the validation of `invoice.schema.json` itself (4001) come first.

| Entry point and mode | Validation of the content of the input `invoice.json` |
| --- | --- |
| invoice, MultiDataTile, and RDEFormat with the flow entry point | Before the flow is called (`pre_validate`). If there is a violation, the flow is not called and there are zero tiles |
| invoice, MultiDataTile, and RDEFormat with the v1 entry point | After all tiles are processed (`post_validate`). The tiles processed until then remain completed |
| ExcelInvoice and SmartTable (with either entry point) | The content of the input invoice is not validated. The final invoice built from the rows is validated |

For details, see [Cases where results differ from v1](/rdetoolkit/en/migration/differences).

{/* Generated by scripts/gen_error_docs.py. Do not edit by hand. */}

## Errors

| Code | Name | Message template | Remediation |
|------|------|------------------|-------------|
| <a id="e1001"></a>E1001 | RunArgumentUsageError | `Specify exactly one of flow or custom_dataset_function.` | Call run() with exactly one entry point: run(flow=...) for v2 pipelines or run(custom\_dataset\_function=...) for v1 workflows. |
| <a id="e1002"></a>E1002 | ConfigLoadFailed | `Failed to load RDE configuration: {reason}` | Fix the reported issue in rdeconfig.yaml (or [tool.rdetoolkit] in pyproject.toml). Unknown keys are rejected: check for typos and remove settings this version does not support. |
| <a id="e1003"></a>E1003 | InvalidTestInputPath | `Test input file must name a file inside inputdata: {path}` | Pass relative file names to make\_input\_paths(files=...). Avoid absolute paths, directories, parent paths escaping inputdata, and symlinks pointing outside the input tree. |
| <a id="e1004"></a>E1004 | InvalidMetadataMatchMode | `Unsupported metadata source matching mode: {mode}` | Pass match='key', match='original\_name' or match='both' to build\_meta(). |
| <a id="e1005"></a>E1005 | ModeInputConflict | `Configured registration mode conflicts with input evidence: {reason}` | Remove the conflicting special input or explicitly request its matching mode. Omit extended\_mode for automatic selection. |
| <a id="e1006"></a>E1006 | InvalidArtifactStagePlan | `Invalid artifact-stage plan: {reason}` | Use each supported stage at most once: thumbnail, structured, magic, description. Place description after every other selected stage. |
| <a id="e1007"></a>E1007 | AmbiguousModeInput | `Registration input is ambiguous: {reason}` | Provide one special table/workbook and an unambiguous archive with unique safe member names. |
| <a id="e1008"></a>E1008 | ModeInputMissing | `Registration mode input is missing or unreadable: {reason}` | Provide the matching SmartTable, Excel invoice, or RDEFormat ZIP input, then validate again. |
| <a id="e1009"></a>E1009 | UnsupportedModeInput | `Input indicates a registration mode the template does not support: {reason}` | Remove the special input file, or add its mode to registration.supported\_modes if the template processes it. |
| <a id="e2001"></a>E2001 | DuplicateNodeId | `Duplicate node id registered: {node_id}` | Rename one of the functions or move it to another module (the node id is '\{module\}.\{qualname\}'), or pass an explicit id via @node(id=...). |
| <a id="e2002"></a>E2002 | ~~ReservedParamMismatch~~ (retired) | `Reserved flow parameter has an incompatible type: {param_name}` | Retired by design revision R1: DI is type-based and parameter names are advisory only, so a name mismatch is no longer an error. This number must not be reused. |
| <a id="e2003"></a>E2003 | UnresolvableFlowParam | `Could not resolve flow parameter: {param_name}` | Annotate the parameter with one of the reserved types (InputPaths, OutputContext, RdeConfig, InvoiceData, IterationInfo) or give it a default value. |
| <a id="e2005"></a>E2005 | UnstableNodeId | `Node id is unstable because it is derived from a local function qualname: {node_id}` | Move the node function to module scope or pass a stable explicit id via @node(id=...). |
| <a id="e2006"></a>E2006 | DuplicateReservedTypeAnnotation | `Reserved type {type_name} is annotated on more than one flow parameter: {param_names}` | A flow signature may declare each reserved type at most once; merge the duplicated parameters into one. |
| <a id="e2007"></a>E2007 | DuplicateFlowId | `Duplicate flow id registered: {flow_id} is already owned by {registered_source_location}; rejected {rejected_source_location}` | Give one of the flows a different explicit id via @flow(id=...), or rename or move one of the functions. Flow ids are never replaced: a module that defines a flow cannot be re-executed (importlib.reload, re-running a notebook cell) in the same process, so restart the interpreter instead. |
| <a id="e2101"></a>E2101 | TemplateSlotMissing | `Template slot is not implemented: {slot_name}` | Implement the required slot method declared by the template; 'rdetoolkit nodes lint' lists missing slots. |
| <a id="e2102"></a>E2102 | TemplateSlotSignatureMismatch | `Template slot signature mismatch: {slot_name}` | Match the slot's declared signature (parameter names and type annotations); see 'rdetoolkit skeletons show \<name\>'. |
| <a id="e2103"></a>E2103 | TemplateFinalOverride | `Template skeleton method must not be overridden: {method_name}` | Implement only the declared slots and hooks; if you need a different pipeline shape, write a plain @flow instead. |
| <a id="e2104"></a>E2104 | TemplateDeepInheritance | `Template subclass must not be inherited further: {class_name}` | Inherit directly from the provider's template class (one level only); compose behavior via slots/hooks or a plain @flow. |
| <a id="e2105"></a>E2105 | TemplateCtorNotDefault | `Template class must be constructible with no arguments: {class_name}` | Remove required \_\_init\_\_ parameters; receive parameters via config.custom instead. |
| <a id="e2201"></a>E2201 | MarkerFormatInvalid | `` Notebook marker line does not match the canonical `# rde:` format: {line} `` | Insert a single space after 'rde:' (e.g. '# rde: slot=read'); if the line is not meant to be a marker, remove the 'rde:' prefix. |
| <a id="e2208"></a>E2208 | RequiredSlotMissing | `Notebook does not implement required slot: {slot_name}` | Add a cell marked '# rde: slot=\{slot\_name\}' implementing the required slot. |
| <a id="e2211"></a>E2211 | NotebookUnreadable | `Notebook file could not be read: {reason}` | Open the notebook in Jupyter and re-save it; notebooks below nbformat 4 are not supported. |
| <a id="e2212"></a>E2212 | NoMarkersFound | `` No `# rde:` markers were found in the notebook `` | Add at least one '# rde: slot=\<name\>' marker cell, or check for a typo in the marker prefix. |
| <a id="e3001"></a>E3001 | NodeExecutionFailed | `Node execution failed for call {call_id}: {reason}` | Inspect the chained original exception (\_\_cause\_\_) and the call-log entry for the failing call; fix the node implementation or its inputs. Nodes are plain functions - reproduce directly with pytest. |
| <a id="e3002"></a>E3002 | NodeTypeMismatch | `Node argument type mismatch for {node_id}.{param_name}` | Pass a value matching the node's type annotation, or adjust the annotation. Set execution.type\_check to 'off' or 'warn' if strict checking is not desired. |
| <a id="e3003"></a>E3003 | UndecoratedNodeCall | `Undecorated callable cannot be recorded as a node: {callable_name}` | Decorate the callable with @node, or call it as a plain helper (plain calls work but are not recorded in the call log). |
| <a id="e3004"></a>E3004 | RunInterrupted | `The run was interrupted by an external termination signal.` | Review partial results in data/logs/iterations/, then rerun the workflow to complete the interrupted processing. |
| <a id="e3005"></a>E3005 | ArtifactPublicationFailed | `Publishing tile artifacts failed after the flow completed: {reason}` | The flow itself succeeded; the failure is in the rdetoolkit output stage. Check free space and write permissions for the data/ output directories (raw, nonshared\_raw, thumbnail, structured, invoice), then rerun. |
| <a id="e3006"></a>E3006 | InvoiceArtifactFailed | `Applying the configured invoice artifact steps failed: {reason}` | The flow itself succeeded; the failure is in the rdetoolkit invoice output stage (structured copy, magic variable, or description update). Check that data/invoice/invoice.json and the tasksupport schema are readable and consistent with the enabled system.\* settings, then rerun. |
| <a id="e3007"></a>E3007 | ProcessingFailed | `{message}` | The structured-processing code reported that it could not process this input. Follow the reported message, fix the input data or settings it names, then rerun. |
| <a id="e3008"></a>E3008 | RunRootBusy | `The run was refused before writing anything: {reason}.` | Wait for the other run on this data root to finish, or give each concurrent run its own data root. Nothing of the refused run was written. |
| <a id="e4001"></a>E4001 | InvoiceSchemaInvalid | `Invoice schema validation failed: {reason}` | Fix invoice.schema.json (or the generated invoice.json) so it validates; the reported reason names the failing keyword and path. |
| <a id="e4002"></a>E4002 | MetadataDefinitionInvalid | `Metadata definition validation failed: {reason}` | Fix metadata-def.json to satisfy the metadata definition schema; the reported reason names the offending field. |
| <a id="e4003"></a>E4003 | RequiredArtifactMissing | `Required output artifact is missing: {path}` | Ensure the flow writes the artifact before finalize (use the save nodes in rdetoolkit.nodes); check that the reported path is produced in the expected output directory. |
| <a id="e4004"></a>E4004 | EmptyExcelInvoice | `The Excel invoice has no data rows.` | Add at least one data row to the Excel invoice, then rerun. |
| <a id="e4005"></a>E4005 | SmartTableMappingInvalid | `SmartTable mapping failed at row {row}, column {column}: {reason}` | Correct the indicated mapping header or cell type using invoice.schema.json and metadata-def.json, then validate the complete table again. |
| <a id="e4006"></a>E4006 | InputPlanningFailed | `Input grouping cannot be planned: {reason}` | Check workbook rows and archive member names; use unique relative paths and safe ZIP entries. |
| <a id="e4007"></a>E4007 | InvalidMagicOutput | `Interpolation produced an invalid invoice field: {reason}` | Correct the source or template so each output satisfies the invoice schema, length limits, and dataName character rules. The invoice has not been replaced. |
| <a id="e4008"></a>E4008 | InvalidMappingRule | `A rule mapping destination is invalid: {reason}` | Use nonempty dotted object paths without overlapping parent/child destinations or scalar ancestors. |
| <a id="e4009"></a>E4009 | InvalidMagicExpression | `Invalid v2 magic-variable expression: {reason}` | Use filename, invoice:basic/custom:field, invoice:sample:names, or metadata:constant:key inside $\{...\}; use $$\{...\} for a literal. Check the reported character offset and parser limits. |
| <a id="e4010"></a>E4010 | MissingMagicSource | `A requested interpolation source is unavailable or invalid: {reason}` | Provide the requested invoice/metadata field or exactly one raw file for filename; use custom.interpolation.missing=omit only for intentionally absent values. |
| <a id="e4011"></a>E4011 | InvoiceCustomKeyUndefined | `Field 'custom.{key}' is not defined in invoice.schema.json.` | Add the field to invoice.schema.json, or fix the key passed to set\_custom\_fields(). |
| <a id="e4012"></a>E4012 | InvoiceCustomLabelUnknown | `Label '{label}' does not match any custom field label in invoice.schema.json.` | Check the spreadsheet header against label.ja / label.en in invoice.schema.json, or pass lang= to resolve\_custom\_key(). |
| <a id="e4013"></a>E4013 | InvoiceCustomLabelAmbiguous | `Label '{label}' matches more than one custom field in invoice.schema.json: {keys}.` | Make the labels unique in invoice.schema.json, or pass lang= to resolve\_custom\_key() to restrict the match. |
| <a id="e5001"></a>E5001 | InternalInvariantViolation | `Internal rdetoolkit invariant failed: {reason}` | This is a bug in rdetoolkit, not in user code. Please report it together with the run report and the stack trace. |

## Warnings

| Code | Name | Message template |
|------|------|------------------|
| <a id="w1001"></a>W1001 | ModeOverriddenByFileDetection | `Configured mode was overridden by input file detection: {mode}` |
| <a id="w1002"></a>W1002 | EventsLogTruncated | `events log truncated at the size cap; node-level events are no longer recorded for this run` |
| <a id="w1101"></a>W1101 | TemplateSelfStateUsage | `Template slot or hook uses hidden self state: {qualified_name}.{attribute_name}` |
| <a id="w1102"></a>W1102 | InterpolationDiagnostic | `Interpolation stage diagnostic: {reason}` |
