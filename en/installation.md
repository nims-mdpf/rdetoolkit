---
title: Installation
slug: installation
search:
  keywords: ["pip install", "uv add", "upgrade", "extras", "requirements.txt"]
---

This page explains how to install RDEToolKit and how to add extra features (extras).

## Prerequisites

- Python 3.10 through 3.14
- pip

Supported operating systems are Linux, Windows, and macOS. When you use the prebuilt wheels from PyPI, you do not need Rust or any other compiler.

## Install

We recommend creating a virtual environment before you install.

```bash title="macOS / Linux"
python3 -m venv .venv
source .venv/bin/activate
pip install rdetoolkit
```

```powershell title="Windows"
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install rdetoolkit
```

If you manage your project with uv, add it with `uv add rdetoolkit`.

To set a version range, specify it as follows.

```bash
pip install "rdetoolkit>=2.0.1,<3"
```

You can write the same specifier in the `requirements.txt` of your structuring process. The `requirements.txt` that `rdetoolkit init` generates contains the version of RDEToolKit that ran it (for example, `rdetoolkit==2.0.1`).

## Install with extra features

Some features are available only when you install extra dependency packages (extras). Specify the names of the features you use in square brackets.

| extra | What it installs | Features that use it |
|---|---|---|
| `minio` | `minio` | Integration with object storage (MinIO) ([details](/rdetoolkit/en/usage/object_storage)) |
| `plotly` | `plotly` | Interactive HTML graphs with Plotly (`rdetoolkit plot --html`, the built-in node `save_html_figure`, and others) |
| `render` | `pypdfium2`, `cairosvg` | Conversion from PDF and SVG to PNG with the built-in node `render_png` |
| `testing` | `pytest` | `rdetoolkit test` and the test kit `rdetoolkit.testing` ([details](/rdetoolkit/en/usage/testing)) |

```bash
pip install "rdetoolkit[testing]"
pip install "rdetoolkit[minio,plotly]"
```

## Get the Agent Skills for AI agents separately

The Agent Skills that teach coding agents such as Claude Code and Codex how to write v2 are not included in the package that pip installs. For each release, they are attached to the GitHub Release as `rdetoolkit-skills-<version>.zip`, and you can use only the pack whose version matches the installed RDEToolKit. [Install the Agent Skills](/rdetoolkit/en/usage/agent_skills) explains how to get and install them.

## Verify the installation

`rdetoolkit version` shows the version. If it shows `2.0.1` or later, v2 is installed.

```bash
rdetoolkit version
```

```text title="Output"
2.0.1
```

You can also check that the v2 API can be imported from Python.

```bash
python -c "from rdetoolkit import flow, node; import rdetoolkit; print(rdetoolkit.__version__)"
```

## Install the development version

To try changes that are not released yet, or to contribute to RDEToolKit, install the development version from GitHub.

```bash
pip install "git+https://github.com/nims-mdpf/rdetoolkit.git@develop/v2"
```

RDEToolKit contains a Rust extension module, so installing from source requires the Rust toolchain (`cargo`). The development version is a work in progress, so use a released version for structuring processes in production.

To add extras to the development version, specify them as in `pip install "rdetoolkit[testing] @ git+https://github.com/nims-mdpf/rdetoolkit.git@develop/v2"`.

## Roll back to v1

If you run into problems with v2, pin the latest v1 release.

```bash
pip install "rdetoolkit==1.7.1"
```

In `requirements.txt`, write `rdetoolkit==1.7.1`. A development version that keeps v1's old execution path is not on PyPI. It is available only when you install from source at the git tag `v2.0.0a1`. This tag is for isolating problems, and its `__version__` shows `2.0.0`.

## 32-bit x86 Linux

v2 does not provide manylinux wheels for i686. On 32-bit x86 Linux, use the musllinux wheel for i686 or the source distribution (sdist). The targets of the other wheels are the same as in v1.

## Dependency conflicts

If pip reports a dependency conflict in an existing environment, create a new virtual environment and install again.

```bash
python3 -m venv clean_env
source clean_env/bin/activate
pip install rdetoolkit
```

## Next steps

- [Quick start](/rdetoolkit/en/quick-start)
- [Build a structuring process from scratch with v2](/rdetoolkit/en/tutorials/first-flow)
- [What's new in v2](/rdetoolkit/en/whats-new)
