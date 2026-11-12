---
title: LLM/AI-friendly traceback
slug: usage/structured_process/traceback
sidebar:
  label: LLM/AI-friendly traceback
---

RDEToolkit can generate stack traces in a structured format that LLMs and AI agents can analyze efficiently. This makes it possible to automate error analysis, fix suggestions, bug report generation, and similar tasks.

## Scope

Only the v1-style entry point `workflows.run(custom_dataset_function=...)` writes this traceback to standard error.

- The v1-style entry point uses the same formatter, settings, and precedence as v1.7.1. It prints the traceback of the error recorded in `job.failed`, not only for failures inside the callback but also for failures outside it, such as loading the configuration, determining the mode, and validating the invoice or outputs.
- The `@flow` entry points (`workflows.run(flow=...)`, `rdetoolkit run --flow`) do not print this traceback. Check failure details in `iterations[].stacktrace` and `error` of `data/logs/run_report_<run_id>.json` (see [Inspecting and reproducing run results](/usage/run-reports)).

How the `traceback:` section of a configuration file is handled depends on the configuration file format.

| Configuration file | How `traceback:` is handled |
|--------------|---------------------|
| v1-format `data/tasksupport/rdeconfig.yaml` | Accepted. The v1-style entry point uses it as formatter settings; the `@flow` entry point ignores it |
| v2-format `rdeconfig.yaml` at the project root | The run fails with configuration error E1002 (`ConfigLoadFailed`) |

When a bare exception occurs under the v1-style entry point, the outermost exception in the traceback is a `TileExecutionError` chained from the user's exception (its message is the text of error catalog entry E3001). In v1.7.1 it was `StructuredError: Unexpected error in <mode> mode: ...`.

## Overview

This feature provides a "duplex output" system that can print the following two formats at the same time:

- **Compact format**: A structured, machine-readable format for LLMs and AI agents
- **Python format**: The traditional human-readable format for developers

## Basic usage

### Default behavior

**Important**: This feature is **disabled by default**. You can enable it in the following ways:

### 1. Environment variables

```bash
# Basic activation
export TRACE_VERBOSE=context,locals,env

# Output format selection
export TRACE_FORMAT=compact    # LLM-optimized only
export TRACE_FORMAT=python     # Traditional format only
export TRACE_FORMAT=duplex     # Both formats (default)

# Disable the feature
export TRACE_VERBOSE=off       # Explicitly disable
export TRACE_VERBOSE=""        # Empty string also disables
```

**Option descriptions**:
- `context`: Shows the source line where the error occurred
- `locals`: Shows local variable values (sensitive information is masked automatically)
- `env`: Shows runtime environment information (Python version, OS)

### 2. Configuration file

Write a `traceback:` section in the v1-format `data/tasksupport/rdeconfig.yaml`.

```yaml
traceback:
  enabled: true
  format: duplex
  include_context: true
  include_locals: false
  include_env: false
```

### 3. In your program

```python
from rdetoolkit.models.config import Config, TracebackSettings
from rdetoolkit.errors import handle_exception

# Create configuration
config = Config(
    traceback=TracebackSettings(
        enabled=True,
        format="duplex",
        include_context=True,
        include_locals=False,  # OFF for security
        include_env=False
    )
)

# Use in error handling
try:
    # Process
    process_data()
except Exception as e:
    structured_error = handle_exception(e, config=config)
    print(structured_error.traceback_info)
```

## Output examples

### Compact format (for AI)

```
<STACKTRACE>
CFG v=1 ctx=1 locals=0 env=0
E ts=2025-09-08T15:30:45Z type="ValueError" msg="Invalid input data"
F0 mod="myapp.processor" fn="validate_data" file="processor.py:45" in_app=1 context="if not data.get('required_field'):"
F1 mod="myapp.main" fn="main" file="main.py:12" in_app=1
RC frame="F0" hint="Invalid input data"
</STACKTRACE>
```

### Duplex output

The traditional Python format is printed together with the compact format:

```
<STACKTRACE>
CFG v=1 ctx=1 locals=0 env=0
E ts=2025-09-08T15:30:45Z type="ValueError" msg="Invalid input data"
F0 mod="myapp.processor" fn="validate_data" file="processor.py:45" in_app=1 context="if not data.get('required_field'):"
F1 mod="myapp.main" fn="main" file="main.py:12" in_app=1
RC frame="F0" hint="Invalid input data"
</STACKTRACE>

Traceback (simplified message):
Call Path:
   File: /path/to/myapp/main.py, Line: 12 in main()
    └─ File: /path/to/myapp/processor.py, Line: 45 in validate_data()
        └─> L45: if not data.get('required_field'): 🔥

Exception Type: ValueError
Error: Invalid input data
```

## Use cases for AI agents

### Automated error correction

```python
from rdetoolkit.models.config import Config, TracebackSettings
from rdetoolkit.errors import handle_exception

# AI agent configuration
ai_config = Config(
    traceback=TracebackSettings(
        enabled=True,
        format="compact",           # Machine-readable format
        include_context=True,       # Code of the error line
        include_locals=False,       # Privacy protection
        include_env=False,          # Environment info not needed
        max_locals_size=256
    )
)

def handle_error_with_ai(exception):
    structured_error = handle_exception(exception, config=ai_config)
    
    # Message for the AI agent
    ai_prompt = f"""
    An error has occurred. Please analyze the following structured trace
    information and suggest a fix:

    {structured_error.traceback_info}
    """
    
    # Send to the LLM API and get a fix suggestion
    response = call_llm_api(ai_prompt)
    return response

try:
    risky_operation()
except Exception as e:
    suggestion = handle_error_with_ai(e)
    print(f"AI fix suggestion: {suggestion}")
```

### Automated bug report generation

````python
def generate_bug_report(exception):
    structured_error = handle_exception(exception, config=ai_config)
    
    # Create a GitHub issue automatically
    issue_body = f"""
## Error Overview
{structured_error.emsg}

## Structured Trace Information
```
{structured_error.traceback_info}
```

## AI Analysis Results
{analyze_with_ai(structured_error.traceback_info)}
"""
    
    create_github_issue("Auto-detected Error", issue_body)
````

## Usage scenarios

### 1. Development and debugging
```bash
# Detailed output including local variables
export TRACE_VERBOSE=context,locals
export TRACE_FORMAT=duplex
python your_script.py
```

### 2. CI/CD pipelines
```bash
# Structured error information for efficient log analysis
export TRACE_VERBOSE=context
export TRACE_FORMAT=compact
python your_rde_script.py
```

### 3. Production monitoring
```bash
# Minimal configuration without sensitive information
export TRACE_VERBOSE=""
export TRACE_FORMAT=compact
```

## Security features

### Automatic masking

Variables whose names contain the following keywords are automatically masked with `***`:

- `password`, `passwd`, `pwd`
- `token`, `auth`, `authorization`
- `secret`, `key`, `api_key`
- `cookie`, `session`
- `credential`, `cred`

### Custom masking

```python
config = Config(
    traceback=TracebackSettings(
        enabled=True,
        sensitive_patterns=[
            "database_url",
            "private_key",
            "connection_string"
        ]
    )
)
```

## Troubleshooting

### Settings are not applied

1. Check that you are not running through the `@flow` entry point. Only the v1-style entry point prints this traceback.
2. Check the environment variables
```bash
echo $TRACE_VERBOSE
echo $TRACE_FORMAT
```

3. Check the order of precedence
   - Settings (`Config.traceback`: a `Config` passed in your program, or `traceback:` in the configuration file)
   - Environment variables (`TRACE_VERBOSE` / `TRACE_FORMAT`)
   - If neither is set, the Python format

### Output differs from what you expect

1. Check the actual settings in the `CFG` line
2. Check the application code scope with `in_app=1`
3. Check whether security masking hid the information

### Performance issues

1. Disable variable output with `include_locals=false`
2. Set a smaller `max_locals_size`
3. Use `format=compact` in production

## Related documentation

- [Configuration file](/user-guide/config)
- [How to handle errors](/usage/structured_process/errorhandling)
- [Inspecting and reproducing run results](/usage/run-reports)
- [API reference](/api)
