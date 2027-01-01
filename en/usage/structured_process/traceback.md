---
title: Compatibility with the legacy traceback feature
slug: usage/structured_process/traceback
sidebar:
  label: Legacy traceback feature
---

This page explains how v2 handles the traceback features carried over from v1 (`handle_exception`, `CompactTraceFormatter`, `SecretsSanitizer`, and the `TRACE_VERBOSE` / `TRACE_FORMAT` environment variables). It is for you if your v1 structuring process uses these features, or if you want to pass failure information to an AI agent or a script.

There are three main points.

- These features remain in v2 with unchanged behavior. No public name is removed or moved, and no new warning is emitted.
- Only the v1-style entry points (`workflows.run(custom_dataset_function=...)`, `rdetoolkit run --legacy`) write this traceback to standard error. The v2 flow entry point does not.
- To pass failure information to an agent or a script, use `rdetoolkit report diagnose --json` instead of this traceback.

```bash
rdetoolkit report diagnose data/logs/run_report_<run_id>.json --json
```

`report diagnose --json` prints the failed tiles, the node and call ids, the error code, and the remedy as JSON with a fixed shape. It does not copy exception messages, source lines, local variables, environment variable values, or input file paths. For the format and its limits, see [Find the cause with the diagnostic commands](/rdetoolkit/en/usage/diagnostics).

## Compatibility summary

The following v1 features work unchanged in v2. The only change is that the compact `<STACKTRACE>` format is no longer recommended as "the main format to pass to an AI agent".

| Feature | Status in v2 | Behavior that is kept |
| --- | --- | --- |
| `rdetoolkit.errors.handle_exception` | Kept for v1 compatibility | Returns a `StructuredError`. The traceback format is chosen from an explicit `Config.traceback`, then the environment variables, then the standard Python format |
| `errors.handle_generic_error`, `handle_and_exit_on_structured_error`, `format_simplified_traceback` | Kept for v1 compatibility | Printing to standard error, how exceptions are wrapped, and exit behavior |
| `rdetoolkit.traceback.formatter.CompactTraceFormatter` (also available as `errors.CompactTraceFormatter`) | Kept for v1 compatibility | The `CFG`, `E`, `F`, and `RC` lines of `<STACKTRACE>` |
| `rdetoolkit.traceback.masking.SecretsSanitizer` | Kept for v1 compatibility | Masking by variable name, extra patterns, and value truncation |
| `rdetoolkit.models.config.TracebackSettings`, `Config.traceback` | Kept for v1 compatibility | The `compact`, `python`, and `duplex` formats, and the existing fields and defaults |
| `config.get_traceback_settings_from_env` | Kept for v1 compatibility | Control through `TRACE_VERBOSE` / `TRACE_FORMAT` |
| The v1-style entry point `workflows.run(custom_dataset_function=...)` | Kept | Traceback settings and their precedence. No new warning |
| Passing `<STACKTRACE>` to an AI agent, and examples that send it to an LLM or an issue automatically | No longer recommended | Use `report diagnose --json` instead, and check the contents before you send them outside |

## Where the traceback is written and where it is not

The v1-style entry points write the traceback with the same formatter, settings, and precedence as v1.7.1. They write the traceback of the error that goes into `job.failed` not only for failures inside the callback, but also for failures outside it, such as loading the settings, detecting the mode, and validating the invoice or the output.

When a plain exception occurs at a v1-style entry point, the outermost exception in the traceback is a `TileExecutionError` chained from your exception. Its message has the form `[NodeExecutionFailed] Dataset callback <module>.<function> failed (<exception type>): <exception text>`. In v1.7.1 it was `StructuredError: Unexpected error in <mode> mode: ...`.

The v2 flow entry point (`workflows.run(flow=...)`, `rdetoolkit run REF`) does not write this traceback, even if you set `TRACE_VERBOSE`. Check the details of a failure in `iterations[].stacktrace` of the RunReport, in the diagnostics file `data/logs/diagnostics_<run_id>.json`, and with `rdetoolkit report explain` ([Find the cause with the diagnostic commands](/rdetoolkit/en/usage/diagnostics)).

How the `traceback:` section of a settings file is handled depends on the format of the settings file.

| Settings file | How `traceback:` is handled |
| --- | --- |
| The v1-style `data/tasksupport/rdeconfig.yaml` | Accepted. The v1-style entry points use it as the formatter settings; the flow entry point ignores it |
| The v2-style `rdeconfig.yaml` at the project root | The run fails with settings error 1002 (`ConfigLoadFailed`) |

## Settings for local investigation

The compact format is disabled by default. The defaults of `TracebackSettings()` are `enabled=False`, `format="duplex"`, `include_context=False`, `include_locals=False`, `include_env=False`, and a per-value limit for local variables of `max_locals_size=512` (UTF-8 bytes). Settings given explicitly in a program or a settings file take precedence over the environment variables.

| Environment variable | Meaning |
| --- | --- |
| `TRACE_VERBOSE` unset or empty | No setting from the environment. The standard Python traceback is still printed |
| `TRACE_VERBOSE=off` (`false`, `disable`, and `disabled` mean the same; case-insensitive) | Disables the compact format. It does not suppress or anonymize the Python traceback |
| `TRACE_VERBOSE=context,locals,env` | Includes source lines, local variables, and the runtime environment (Python and OS information), respectively |
| `TRACE_FORMAT=compact`, `python`, `duplex` | Chooses the format. When enabled, the default is `duplex` (prints both) |

`include_env` adds Python and OS information, not a list of environment variables.

Here is an example of using it from a program.

```python
from rdetoolkit.errors import handle_exception
from rdetoolkit.models.config import Config, TracebackSettings


def validate_data(data):
    if not data.get("required_field"):
        raise ValueError("Invalid input data")


config = Config(traceback=TracebackSettings(enabled=True, format="compact", include_context=True))

try:
    validate_data({})
except Exception as e:
    structured_error = handle_exception(e, config=config)
    print(structured_error.traceback_info)
```

```text
<STACKTRACE>
CFG v=1 ctx=1 locals=0 env=0
E ts=2026-11-21T02:11:26Z type="ValueError" msg="Invalid input data"
F0 mod="tb" fn="<module>" file="tb.py:13" in_app=1
F1 mod="tb" fn="validate_data" file="tb.py:7" in_app=1 context="raise ValueError(\"Invalid input data\")"
RC frame="F0" hint="Invalid input data"
</STACKTRACE>
```

The `CFG` line is the settings actually used, the `E` line is the exception, the `F` lines are the call frames, and the `RC` line is a hint about the cause. `RC` is a guess from the frames and the exception text, not an identified cause. When you need more, check the Python exception chain locally.

In a v1-style settings file, write it as follows.

```yaml title="data/tasksupport/rdeconfig.yaml"
traceback:
  enabled: true
  format: duplex
  include_context: true
  include_locals: false
  include_env: false
```

## What masking cannot do

Before it shows a value, `SecretsSanitizer` matches the variable name and hides the values of variables with names such as `password` or `token`. It matches names only. It cannot hide the following.

- Credentials nested inside a variable with an ordinary name
- Exception messages, source lines, and file names
- The output of `repr` for arbitrary objects

The regular expressions and size limits only help reduce some leaks. They do not prove that research data, credentials, or personal information were removed. Even with both source lines and local variables disabled, information in exception messages and file names remains.

Keep detailed tracebacks and `rdetoolkit repro export` zip files on your machine until you have checked their contents. When you pass something outside, prefer `report diagnose --json`, and if you need the file layout, use `rdetoolkit repro export --manifest-only`. A `--manifest-only` zip is not necessarily anonymous either, because known files can be identified from digests and sizes. Do not attach either zip to an external service automatically.

## Related documentation

- [Find the cause with the diagnostic commands](/rdetoolkit/en/usage/diagnostics)
- [Error handling](/rdetoolkit/en/usage/structured_process/errorhandling)
- [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports)
- [Configuration file](/rdetoolkit/en/user-guide/config)
