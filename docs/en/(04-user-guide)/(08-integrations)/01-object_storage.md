---
title: Using object storage (MinIO)
slug: usage/object_storage
sidebar:
  label: Object storage (MinIO)
---

## Overview

MinIOStorage is a Python interface that makes it easy to work with MinIO, an object storage service. It gives you MinIO's main features, such as uploading and downloading files and retrieving metadata.

## Prerequisites

- Python 3.10 or later
- Access to a MinIO server (endpoint URL, access key, secret key)

## Installation

It is provided as the `minio` extra of the rdetoolkit package. To install it together with the v2 pre-release (2.0.0rc1), add `--pre` or specify the version. Without `--pre` or a version, the latest v1 release is installed.

```bash
pip install --pre "rdetoolkit[minio]"
pip install "rdetoolkit[minio]==2.0.0rc1"
```

`rdetoolkit.storage` is unchanged from v1. When you use it inside a `@flow`, calls to `MinIOStorage` methods are not recorded in the run record (call log). To record them, wrap the calls in a function decorated with `@node`.

## Basic usage

### Instantiating MinIOStorage

```python
from rdetoolkit.storage.minio import MinIOStorage

# Method to specify authentication information directly
storage = MinIOStorage(
    endpoint="minio.example.com:9000",
    access_key="your-access-key",
    secret_key="your-secret-key",
    secure=True  # Set to True when using HTTPS
)

# Method to get authentication information from environment variables
import os
os.environ["MINIO_ACCESS_KEY"] = "your-access-key"
os.environ["MINIO_SECRET_KEY"] = "your-secret-key"

storage = MinIOStorage(
    endpoint="minio.example.com:9000",
    # Omitting access_key and secret_key will read from environment variables
)
```

### Bucket operations

#### Creating a bucket

```python
storage.make_bucket("my-bucket", location="us-east-1")
```

#### Listing buckets

```python
buckets = storage.list_buckets()
for bucket in buckets:
    print(f"Bucket name: {bucket['name']}, Creation date: {bucket['creation_date']}")
```

#### Checking whether a bucket exists

```python
if storage.bucket_exists("my-bucket"):
    print("Bucket exists")
else:
    print("Bucket does not exist")
```

#### Removing a bucket

```python
storage.remove_bucket("my-bucket")  # Bucket must be empty
```

### Object operations

#### Uploading an object (from data in memory)

```python
# Upload from string
data = "Hello, MinIO!"
storage.put_object(
    bucket_name="my-bucket",
    object_name="hello.txt",
    data=data,
    length=len(data),
    content_type="text/plain"
)

# Upload from binary data
binary_data = b"\x00\x01\x02\x03"
storage.put_object(
    bucket_name="my-bucket",
    object_name="binary-file",
    data=binary_data,
    length=len(binary_data),
    content_type="application/octet-stream"
)
```

#### Uploading from a file

```python
storage.fput_object(
    bucket_name="my-bucket",
    object_name="document.pdf",
    file_path="/path/to/local/document.pdf",
    content_type="application/pdf"
)
```

#### Uploading with metadata

```python
metadata = {
    "Author": "John Doe",
    "Version": "1.0",
    "Department": "Development"
}

storage.fput_object(
    bucket_name="my-bucket",
    object_name="document.pdf",
    file_path="/path/to/local/document.pdf",
    content_type="application/pdf",
    metadata=metadata
)
```

#### Downloading an object (into memory)

```python
response = storage.get_object(
    bucket_name="my-bucket",
    object_name="hello.txt"
)

# Read response data
data = response.read()
print(data.decode('utf-8'))  # "Hello, MinIO!"

# Release resources when done
response.close()
```

#### Downloading an object to a file

```python
storage.fget_object(
    bucket_name="my-bucket",
    object_name="document.pdf",
    file_path="/path/to/save/document.pdf"
)
```

#### Getting object metadata

```python
object_info = storage.stat_object(
    bucket_name="my-bucket",
    object_name="document.pdf"
)

print(f"Size: {object_info.size} bytes")
print(f"Last modified: {object_info.last_modified}")
print(f"ETag: {object_info.etag}")
print(f"Content type: {object_info.content_type}")
print(f"Metadata: {object_info.metadata}")
```

#### Removing an object

```python
storage.remove_object(
    bucket_name="my-bucket",
    object_name="document.pdf"
)
```

### Generating presigned URLs

#### Presigned URL for retrieving an object

```python
from datetime import timedelta

# Generate presigned URL valid for 1 hour
url = storage.presigned_get_object(
    bucket_name="my-bucket",
    object_name="private-document.pdf",
    expires=timedelta(hours=1)
)

print(f"Download from this URL: {url}")
# This URL is accessible without authentication for 1 hour only
```

#### Presigned URL for uploading an object

```python
# Generate presigned URL valid for 1 day
url = storage.presigned_put_object(
    bucket_name="my-bucket",
    object_name="upload-here.zip",
    expires=timedelta(days=1)
)

print(f"Upload to this URL: {url}")
# You can upload by sending a PUT request to this URL
```

### Secure object retrieval

Retrieves an object more securely than the regular `get_object`. `secure_get_object` issues a presigned URL with a short expiry (15 minutes by default) and fetches the data from that URL with a dedicated HTTP client.

```python
response = storage.secure_get_object(
    bucket_name="my-bucket",
    object_name="sensitive-document.pdf",
    expires=timedelta(minutes=5)  # Set very short expiration time
)

# Read data
data = response.read()

# Release resources when done
response.close()
```

## Using it behind a proxy

To use MinIOStorage behind a proxy, set environment variables as shown below or specify an HTTP client explicitly.

### Setting the proxy with environment variables

```python
import os

# Set proxy with environment variables
os.environ["HTTP_PROXY"] = "http://proxy.example.com:8080"
os.environ["HTTPS_PROXY"] = "http://proxy.example.com:8080"

# Instantiate normally
storage = MinIOStorage(
    endpoint="minio.example.com:9000",
    access_key="your-access-key",
    secret_key="your-secret-key"
)
```

### Configuring a custom HTTP client

```python
from rdetoolkit.storage.minio import MinIOStorage

# Create custom proxy client
proxy_client = MinIOStorage.create_proxy_client(
    proxy_url="http://proxy.example.com:8080"
)

# Instantiate using proxy client
storage = MinIOStorage(
    endpoint="minio.example.com:9000",
    access_key="your-access-key",
    secret_key="your-secret-key",
    http_client=proxy_client
)
```

## Troubleshooting

### Common errors

1. **Authentication errors**
   - Check that the access key and secret key are correct
   - Check that the environment variables are set correctly

2. **Connection errors**
   - Check that the endpoint is correct
   - Check that the MinIO server is running
   - Check your network connection
   - If a proxy is required, check that it is configured correctly

3. **Permission errors**
   - Check that you have permission to operate on the bucket or object

4. **Bucket not found errors**
   - Check the spelling of the bucket name
   - Check that the bucket exists with `bucket_exists()`

### Checking logs

To help troubleshoot, you can enable more detailed logs.

```python
import logging

# Enable MinIO logs
logging.basicConfig(level=logging.DEBUG)
```

## Practical example

### A basic file management system

```python
from rdetoolkit.storage.minio import MinIOStorage
from datetime import timedelta
import os

# Initialize MinIOStorage
storage = MinIOStorage(
    endpoint="minio.example.com:9000",
    access_key="your-access-key",
    secret_key="your-secret-key"
)

# Create working bucket
bucket_name = "my-documents"
if not storage.bucket_exists(bucket_name):
    storage.make_bucket(bucket_name)
    print(f"Created bucket '{bucket_name}'")

# Upload file
local_file = "/path/to/important-doc.pdf"
object_name = os.path.basename(local_file)

storage.fput_object(
    bucket_name=bucket_name,
    object_name=object_name,
    file_path=local_file,
    content_type="application/pdf",
    metadata={"CreatedBy": "User123"}
)
print(f"Uploaded file '{object_name}'")

# Create temporary share link
share_url = storage.presigned_get_object(
    bucket_name=bucket_name,
    object_name=object_name,
    expires=timedelta(hours=24)
)
print(f"Share link valid for 24 hours: {share_url}")

# Download file
download_path = f"/path/to/downloads/{object_name}"
storage.fget_object(
    bucket_name=bucket_name,
    object_name=object_name,
    file_path=download_path
)
print(f"Downloaded file to '{download_path}'")
```

## Next steps

- Explore the features in detail in the [API reference](/api)
- See the [official MinIO Python SDK documentation](https://min.io/docs/minio/linux/developers/python/API.html)
- See [What is structuring processing](/user-guide/structured-processing) for how to write the `@node` that records the calls
