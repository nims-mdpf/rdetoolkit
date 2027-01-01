---
title: Using RDEToolKit with Docker
slug: usage/docker
sidebar:
  label: Using Docker
---

## Overview

This page explains how to run a structuring process built with RDEToolKit on Docker. Docker keeps your environment consistent and simplifies deployment.

## Prerequisites

- Docker Desktop or Docker Engine installed
- Basic knowledge of Docker commands
- An understanding of the basic structure of an RDEToolKit project

## Directory structure

This is the recommended directory structure for a structuring process project. `container/`, `input/`, and `template/` have the same names as the directories that `rdetoolkit init` creates. `rdetoolkit init` also creates starter files for `container/Dockerfile` and `container/requirements.txt`.

```shell
(structuring project directory)
├── container
│   ├── data/
│   ├── modules/
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── input
│   ├── inputdata
│   └── invoice
├── README.md
└── template
    └── tasksupport
        ├── invoice.schema.json
        └── metadata-def.json
```

Depending on the RDE dataset template, `template/` contains additional files such as `catalog.schema.json`. Projects created with the v1 `rdetoolkit init` use `templates/` (plural). `rdetoolkit migrate apply --no-dry-run -o <output directory>` renames `templates/` to `template/` when it writes a copy of the project to the output directory. It does not change the original directory.

## Creating the Dockerfile

Create `container/Dockerfile`. Here is a basic example.

```dockerfile title="container/Dockerfile"
FROM python:3.11.9

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY main.py /app
COPY modules/ /app/modules/
```

:::tip[Customization]
Change the Docker image and the instructions freely to fit each project's requirements.
:::

Write the rdetoolkit version in `requirements.txt`. The `requirements.txt` that `rdetoolkit init` creates already contains the version of RDEToolKit that ran it.

```text title="container/requirements.txt"
rdetoolkit==2.0.1
```

## Creating main.py

So that the container's exit code shows whether processing succeeded, specify `exit_on_failure=True` in `main.py`. By default, `workflows.run(flow=...)` does not raise an exception on failure and does not change the exit code.

```python title="container/main.py"
from rdetoolkit import workflows

from modules.processing import pipeline

if __name__ == "__main__":
    workflows.run(flow=pipeline, exit_on_failure=True)
```

`pipeline` is the `@flow` function written in `container/modules/processing.py`. The exit code is 0 on success, 1 on failure, and 2 when only some tiles failed. In every case, `data/job.failed` (on failure) and `data/logs/run_report_<run_id>.json` are written before the process exits.

A `main.py` that uses the v1-style `workflows.run(custom_dataset_function=...)` behaves as in v1: on failure it writes `job.failed` and then exits with `SystemExit(1)`.

:::note[Reference]
You can find base images in the [Docker Hub Container Image Library](https://hub.docker.com/).
:::

## Building the image

### Basic build

Go to the directory that contains the `Dockerfile` and run docker build.

```bash title="Build the image"
# Basic command
docker build -t image_name:tag path

# Example
docker build -t sample_tif:v1 .
```

### Options

- `-t` option: Specifies the image name and tag. Any image name works, but it should be unique.
- Path: The path of the directory that contains the `Dockerfile`. Use `.` for the current directory.

### Building behind a proxy

When building behind a proxy, add the following options.

```bash title="Build behind a proxy"
docker build -t sample_tif:v1 \
  --build-arg http_proxy=http://proxy.example.com:8080 \
  --build-arg https_proxy=http://proxy.example.com:8080 \
  .
```

## Fixing pip errors

If pip fails with an SSL certificate error, do the following.

### Creating pip.conf

Create a `pip.conf` file in the same directory as the Dockerfile.

```ini title="pip.conf"
[install]
trusted-host =
    pypi.python.org
    files.pythonhosted.org
    pypi.org
```

### Updating the Dockerfile

Update the Dockerfile to use pip.conf.

```dockerfile title="Updated Dockerfile"
FROM python:3.11

WORKDIR /app

COPY requirements.txt .
COPY pip.conf /etc/pip.conf

RUN pip install -r requirements.txt

COPY main.py /app
COPY modules/ /app/modules/
```

## Running the Docker container

### Basic usage

To run the image you built, use the `docker run` command.

```bash title="Run the container"
# Basic command
docker run [options] image_name [command]

# Example
docker run -it -v ${HOME}/sample_tif/container/data:/app2/data --name "sample_tifv1" sample_tif:v1 "/bin/bash"
```

### Option details

| Option | Description |
|-----------|------|
| `-it` | Runs the container in interactive mode, giving you a terminal and command-line interface |
| `-v host_path:container_path` | Mounts a directory between the host and the container |
| `--name "container_name"` | Gives the container a name |
| `image_name:tag` | The name and version of the Docker image to run |
| `"/bin/bash"` | The command to run in the container |

### Mounting data volumes

To test a structuring process, mount the data directory. The Runner reads `data/` in the working directory (`/app2`), so put the input files in `container/data/inputdata/` on the host.

```bash title="Data mount example"
docker run -it \
  -v ${HOME}/sample_tif/container/data:/app2/data \
  --name "sample_tifv1" \
  sample_tif:v1 \
  "/bin/bash"
```

:::tip[Terminal prompt change]
Once the container starts, the terminal prompt changes to something like `root@(container ID):`.
:::

## Running the program in the container

Once the container starts, run the program you developed.

```bash title="Run the program"
# Move to the working directory
cd /app2

# Run the structuring program
python3 /app/main.py

# Check the exit code (0 success / 1 failure / 2 partial failure)
echo $?
```

`/app2` contains `data/`, so the Runner uses it as the data directory. Check the result in `/app2/data/logs/run_report_<run_id>.json` (see [Inspecting and reproducing run results](/rdetoolkit/en/usage/run-reports)).

## Managing containers

### Exiting a container

```bash title="Exit the container"
exit
```

### Restarting a container

```bash title="Restart a stopped container"
docker start sample_tifv1
docker exec -it sample_tifv1 /bin/bash
```

### Removing a container

```bash title="Remove the container"
docker rm sample_tifv1
```

## Best practices

### Multi-stage builds

In production, you can use a multi-stage build to reduce the image size.

```dockerfile title="Multi-stage Dockerfile"
# Build stage
FROM python:3.11 as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# Runtime stage
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY main.py /app
COPY modules/ /app/modules/
ENV PATH=/root/.local/bin:$PATH
```

### .dockerignore file

Exclude unneeded files from the build context.

```text title=".dockerignore"
.git
.gitignore
README.md
Dockerfile
.dockerignore
__pycache__
*.pyc
*.pyo
*.pyd
.Python
env
pip-log.txt
pip-delete-this-directory.txt
.tox
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
*.log
.venv
```

## Troubleshooting

### Common problems and solutions

1. **Volume mount errors**
   - Check that the paths are correct
   - Check the permission settings

2. **Out-of-memory errors**
   - Check Docker's memory limit
   - Stop containers you do not need

## Next steps

- Understand the [concepts of the structuring process](/rdetoolkit/en/user-guide/structured-processing)
- Learn about settings for Docker environments in [Configuration file](/rdetoolkit/en/user-guide/config)
- See how to create a submission archive with `rdetoolkit package` in [Command line interface](/rdetoolkit/en/usage/cli)
