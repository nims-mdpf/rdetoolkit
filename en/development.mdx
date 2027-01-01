---
title: Developer guide
slug: development
sidebar:
  label: Overview
---

Repository automation and code-search decisions are maintained in the [tooling policy](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/docs/development/tooling-policy.md).

The release gate for the coding-agent workflow is described in [coding-agent readiness gate](https://github.com/nims-mdpf/rdetoolkit/blob/develop/v2/docs/development/agent-readiness-gate.md).

## Purpose

This section explains how to contribute to the RDEToolKit project and set up a development environment. We welcome various forms of contribution, including bug fixes, new feature additions, and documentation improvements.

## Types of contributions

### Code contributions

- Bug Fixes: Resolving existing issues
- New Feature Development: Adding and extending functionality
- Performance Improvements: Optimizing processing speed and memory usage
- Test Additions: Improving coverage

### Documentation contributions

- Documentation Improvements: Enhancing quality of existing documentation
- Translation: Expanding multilingual support
- Tutorial Creation: Enriching learning resources

### Community contributions

- Bug Reports: Finding and reporting issues
- Feature Requests: Proposing new features
- Answering Questions: Community support

## Development environment setup

### Prerequisites

- Python: 3.10 or higher
- Git: Version control
- uv: Package management tool

### Setup steps

1. Clone Repository
   ```bash title="terminal"
   git clone https://github.com/nims-mdpf/rdetoolkit.git
   cd rdetoolkit
   ```

2. Install uv
   ```bash title="terminal"
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

3. Install Dependencies
   ```bash title="terminal"
   uv sync
   ```

4. Activate Development Environment
   ```bash title="terminal"
   source .venv/bin/activate
   ```

5. Setup pre-commit
   ```bash title="terminal"
   pre-commit install
   ```

## Development workflow

### Branch strategy

- main: Stable main branch
- develop/v2: The v2 development branch. Create v2 work branches named `v2/phase-<letter>` from it
- `develop/v<x.y.z>`: A v1 maintenance branch. Create work branches named `develop/v<x.y.z>/<prefix>/<short-description>` from it
- feature/: New feature development branches
- bugfix/: Bug fix branches
- docs/: Documentation update branches

### Development process

1. Create or Check Issue
   - Clarify work content in GitHub Issues
   - Check if existing Issue exists

2. Create Branch
   ```bash title="terminal"
   git checkout -b feature/your-feature-name
   ```

3. Development and Testing
   ```bash title="terminal"
   # Make code changes
   # Run tests
   uv run pytest

   # Lint check
   uv run ruff check src/

   # Format
   uv run ruff format src/
   ```

4. Commit and Push
   ```bash title="terminal"
   git add .
   git commit -m "feat: add new feature description"
   git push origin feature/your-feature-name
   ```

5. Create Pull Request
   - Create pull request on GitHub
   - Include detailed description and test results

## Coding standards

### Python style

- PEP 8: Comply with Python standard style guide
- Type Hints: Add type annotations to all functions
- docstring: Use Google-style docstrings

```python title="example_function.py"
def process_data(
    input_data: List[Dict[str, Any]],
    config: Optional[Config] = None
) -> ProcessResult:
    """
    Function to process data

    Args:
        input_data: List of data to be processed
        config: Processing configuration (optional)

    Returns:
        ProcessResult object containing processing results

    Raises:
        ValueError: When input data is invalid
        ProcessingError: When error occurs during processing

    Example:
        >>> data = [{"key": "value"}]
        >>> result = process_data(data)
        >>> print(result.status)
        'success'
    """
    if not input_data:
        raise ValueError("Input data cannot be empty")

    # Processing logic
    return ProcessResult(status="success")
```

### Writing tests

```python title="test_example.py"
import pytest
from rdetoolkit import node


@node(tags=["example"])
def to_kelvin(celsius: float) -> float:
    if celsius < -273.15:
        raise ValueError("below absolute zero")
    return celsius + 273.15


class TestToKelvin:
    def test_valid_input(self):
        """A @node is a plain function: call it directly."""
        assert to_kelvin(0.0) == 273.15

    def test_invalid_input(self):
        """Domain errors propagate unchanged."""
        with pytest.raises(ValueError):
            to_kelvin(-300.0)
```

## Quality assurance

### Automated checks

- pre-commit: Automatic checks before commit
- GitHub Actions: CI/CD pipeline
- codecov: Test coverage measurement

### Check items

- Lint and format: Ruff (including the security rules `S`, equivalent to flake8-bandit)
- Type check: mypy (strict)
- Test: pytest (run through tox)

## Release process

### Versioning

The project uses Semantic Versioning (SemVer).

- MAJOR: Breaking changes
- MINOR: Backward-compatible feature additions
- PATCH: Backward-compatible bug fixes

### Release steps

1. Update Changelog
2. Update Version Number
3. Create Tag
4. Publish to PyPI
5. Create GitHub Release

## Community guidelines

### Communication

- GitHub Issues: Bug reports and feature requests
- GitHub Discussions: Questions and discussions
- Pull Request: Code review and discussion

### Code of conduct

- Respect: Respect all participants
- Constructive: Provide constructive feedback
- Collaborative: Value teamwork
- Inclusive: Welcome diversity

## Next steps

To participate in development:

1. [Contributing](/rdetoolkit/en/development/contributing) - Detailed contribution guidelines
2. [Documentation Creation](/rdetoolkit/en/development/docs) - How to create documentation
3. [GitHub Issues](https://github.com/nims-mdpf/rdetoolkit/issues) - Check available tasks

:::tip[For First-time Contributors]
If you're contributing for the first time, we recommend starting with Issues labeled "good first issue".
:::
