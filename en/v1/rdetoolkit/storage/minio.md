---
title: MinIO Integration API
slug: rdetoolkit/storage/minio
sidebar:
  label: MinIO Integration
---

## Purpose

This module provides MinIO object storage integration for RDEToolKit. It handles file upload, download, and management operations with MinIO storage systems, enabling cloud-based data storage and retrieval.

## Key Features

### MinIO Operations
- File upload and download operations
- Bucket management and configuration
- Authentication and connection handling

### Storage Integration
- Integration with structured processing workflows
- Batch operations support
- Error handling and retry mechanisms

---

## `minio` [#src.rdetoolkit.storage.minio]

### `HAS_MINIO` [#src.rdetoolkit.storage.minio.HAS_MINIO]

```python
HAS_MINIO = True
```

### `MinIOStorage` [#src.rdetoolkit.storage.minio.MinIOStorage]

```python
class MinIOStorage(
    endpoint: str,
    access_key: str | None = None,
    secret_key: str | None = None,
    secure: bool = True,
    region: str | None = None,
    http_client: urllib3.PoolManager | None = None,
)
```

Handles file operations on MinIO.

**Attributes:**

| Name | Type | Description |
| --- | --- | --- |
| `access_key` | `str` | MinIO access key. |
| `secret_key` | `str` | MinIO secret key. |
| `client` | `Minio` | MinIO client instance. |

#### `access_key` [#src.rdetoolkit.storage.minio.MinIOStorage.access_key]

```python
access_key = access_key if access_key else os.environ.get('MINIO_ACCESS_KEY')
```

#### `client` [#src.rdetoolkit.storage.minio.MinIOStorage.client]

```python
client = Minio(endpoint=endpoint, access_key=access_key, secret_key=secret_key, secure=secure, region=region, http_client=http_client)
```

#### `secret_key` [#src.rdetoolkit.storage.minio.MinIOStorage.secret_key]

```python
secret_key = secret_key if secret_key else os.environ.get('MINIO_SECRET_KEY')
```

#### `bucket_exists` [#src.rdetoolkit.storage.minio.MinIOStorage.bucket_exists]

```python
def bucket_exists(self, bucket_name: str) -> bool
```

Checks if a bucket exists.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bucket_name` | `str` | Name of the bucket. | *required* |

**Returns:**

| Type | Description |
| --- | --- |
| `bool` | True if bucket exists, else False. |

#### `create_default_http_client` *staticmethod* [#src.rdetoolkit.storage.minio.MinIOStorage.create_default_http_client]

```python
def create_default_http_client() -> ProxyManager | PoolManager
```

Creates a default HTTP client with optional proxy.

**Returns:**

| Type | Description |
| --- | --- |
| `ProxyManager \| PoolManager` | ProxyManager \| PoolManager: Configured client for communicating with MinIO. |

#### `create_proxy_client` *staticmethod* [#src.rdetoolkit.storage.minio.MinIOStorage.create_proxy_client]

```python
def create_proxy_client(
    proxy_url: str,
    timeout: Any = urllib3.Timeout.DEFAULT_TIMEOUT,
    cert_reqs: str = 'CERT_REQUIRED',
    ca_certs: str | None = None,
    retries: Any = None,
)
```

Creates a proxy client with specified settings.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `proxy_url` | `str` | The proxy URL. | *required* |
| `timeout` | `Any` | Timeout object or setting. | `urllib3.Timeout.DEFAULT_TIMEOUT` |
| `cert_reqs` | `str` | Certificate requirement level. | `'CERT_REQUIRED'` |
| `ca_certs` | `str \| None` | Path to CA bundle file. | `None` |
| `retries` | `Any` | Retry settings. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
|  | A configured proxy manager instance. |

#### `fget_object` [#src.rdetoolkit.storage.minio.MinIOStorage.fget_object]

```python
def fget_object(
    self,
    bucket_name: str,
    object_name: str,
    file_path: str,
    request_headers: Mapping[str, Any] | None = None,
    ssec: SseCustomerKey | None = None,
    version_id: str | None = None,
    extra_query_params: Mapping[str, Any] | None = None,
    tmp_file_path: str | None = None,
) -> BaseHTTPResponse
```

Downloads an object to a file.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bucket_name` | `str` | Name of the bucket. | *required* |
| `object_name` | `str` | Object name in the bucket. | *required* |
| `file_path` | `str` | Destination path for the downloaded file. | *required* |
| `request_headers` | `Mapping[str, Any] \| None` | Extra request headers. | `None` |
| `ssec` | `SseCustomerKey \| None` | Encryption key. | `None` |
| `version_id` | `str \| None` | Specific version of the object. | `None` |
| `extra_query_params` | `Mapping[str, Any] \| None` | Extra query parameters. | `None` |
| `tmp_file_path` | `str \| None` | Temporary file path. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `BaseHTTPResponse` | The downloaded file response. |

#### `fput_object` [#src.rdetoolkit.storage.minio.MinIOStorage.fput_object]

```python
def fput_object(
    self,
    bucket_name: str,
    object_name: str,
    file_path: str | Path,
    content_type: str = 'application/octet-stream',
    metadata: Mapping[str, Any] | None = None,
    sse: SseCustomerKey | None = None,
    part_size: int = 0,
    num_parallel_uploads: int = 3,
    tags: Tags | None = None,
    retention: Retention | None = None,
    legal_hold: bool = False,
) -> Any
```

Uploads a file from local storage to a bucket.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bucket_name` | `str` | Name of the bucket. | *required* |
| `object_name` | `str` | Object name in the bucket. | *required* |
| `file_path` | `str \| Path` | Path to source file. | *required* |
| `content_type` | `str` | MIME type of the file. | `'application/octet-stream'` |
| `metadata` | `Mapping[str, Any] \| None` | Additional metadata. | `None` |
| `sse` | `SseCustomerKey \| None` | Server-side encryption. | `None` |
| `part_size` | `int` | Part size for multipart upload. | `0` |
| `num_parallel_uploads` | `int` | Number of parallel uploads. | `3` |
| `tags` | `Tags \| None` | Key-value tags for the object. | `None` |
| `retention` | `Retention \| None` | Retention configuration. | `None` |
| `legal_hold` | `bool` | Whether to enable legal hold. | `False` |

**Returns:**

| Type | Description |
| --- | --- |
| `Any` | Information about the upload result. |

#### `get_object` [#src.rdetoolkit.storage.minio.MinIOStorage.get_object]

```python
def get_object(
    self,
    bucket_name: str,
    object_name: str,
    offset: int = 0,
    length: int = 0,
    ssec: SseCustomerKey | None = None,
    version_id: str | None = None,
    extra_query_params: Mapping[str, Any] | None = None,
) -> BaseHTTPResponse
```

Retrieves an object from a bucket.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bucket_name` | `str` | Name of the bucket. | *required* |
| `object_name` | `str` | Object name in the bucket. | *required* |
| `offset` | `int` | Start byte of the requested range. | `0` |
| `length` | `int` | Number of bytes to read. | `0` |
| `ssec` | `SseCustomerKey \| None` | Server-side encryption key. | `None` |
| `version_id` | `str \| None` | Specific version of the object. | `None` |
| `extra_query_params` | `Mapping[str, Any] \| None` | Extra query parameters. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `BaseHTTPResponse` | The retrieved object data response. |

#### `list_buckets` [#src.rdetoolkit.storage.minio.MinIOStorage.list_buckets]

```python
def list_buckets(self) -> list[dict[str, Any]]
```

Lists all existing buckets.

**Returns:**

| Type | Description |
| --- | --- |
| `list[dict[str, Any]]` | list[dict[str, Any]]: List of bucket information. |

#### `make_bucket` [#src.rdetoolkit.storage.minio.MinIOStorage.make_bucket]

```python
def make_bucket(
    self,
    backet_name: str,
    location: str = 'us-east-1',
    object_lock: bool = False,
) -> None
```

Creates a new bucket in MinIO.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `backet_name` | `str` | Name of the bucket. | *required* |
| `location` | `str` | Region for the bucket. | `'us-east-1'` |
| `object_lock` | `bool` | Whether to enable object lock. | `False` |

#### `presigned_get_object` [#src.rdetoolkit.storage.minio.MinIOStorage.presigned_get_object]

```python
def presigned_get_object(
    self,
    bucket_name: str,
    object_name: str,
    expires: timedelta = timedelta(days=7),
    response_headers: Mapping[str, Any] | None = None,
    request_date: datetime | None = None,
    version_id: str | None = None,
    extra_query_params: Mapping[str, Any] | None = None,
) -> str
```

Generates a presigned GET URL.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bucket_name` | `str` | Name of the bucket. | *required* |
| `object_name` | `str` | Object name in the bucket. | *required* |
| `expires` | `timedelta` | URL expiration time. | `timedelta(days=7)` |
| `response_headers` | `Mapping[str, Any] \| None` | Custom response headers. | `None` |
| `request_date` | `datetime \| None` | A specific request date. | `None` |
| `version_id` | `str \| None` | Specific version of the object. | `None` |
| `extra_query_params` | `Mapping[str, Any] \| None` | Extra parameters. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The presigned URL. |

#### `presigned_put_object` [#src.rdetoolkit.storage.minio.MinIOStorage.presigned_put_object]

```python
def presigned_put_object(
    self,
    bucket_name: str,
    object_name: str,
    expires: timedelta = timedelta(days=7),
) -> str
```

Generates a presigned PUT URL.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bucket_name` | `str` | Name of the bucket. | *required* |
| `object_name` | `str` | Object name in the bucket. | *required* |
| `expires` | `timedelta` | URL expiration time. | `timedelta(days=7)` |

**Returns:**

| Type | Description |
| --- | --- |
| `str` | The presigned URL. |

#### `put_object` [#src.rdetoolkit.storage.minio.MinIOStorage.put_object]

```python
def put_object(
    self,
    bucket_name: str,
    object_name: str,
    data: bytes | str,
    length: int,
    *,
    content_type: str = 'application/octet-stream',
    metadata: Mapping[str, Any] | None = None,
) -> Any
```

Uploads data as an object to a bucket.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bucket_name` | `str` | Name of the bucket. | *required* |
| `object_name` | `str` | Object name in the bucket. | *required* |
| `data` | `bytes \| str` | Data to upload. | *required* |
| `length` | `int` | Size of the data. | *required* |
| `content_type` | `str` | MIME type of the object. | `'application/octet-stream'` |
| `metadata` | `Mapping[str, Any] \| None` | Additional metadata. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Any` | Information about the upload result. |

#### `remove_bucket` [#src.rdetoolkit.storage.minio.MinIOStorage.remove_bucket]

```python
def remove_bucket(self, bucket_name: str) -> None
```

Removes an existing bucket.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bucket_name` | `str` | Name of the bucket. | *required* |

**Raises:**

| Type | Description |
| --- | --- |
| `ValueError` | If bucket does not exist. |

#### `remove_object` [#src.rdetoolkit.storage.minio.MinIOStorage.remove_object]

```python
def remove_object(
    self,
    bucket_name: str,
    object_name: str,
    version_id: str | None = None,
) -> None
```

Removes an object from a bucket.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bucket_name` | `str` | Name of the bucket. | *required* |
| `object_name` | `str` | Object name in the bucket. | *required* |
| `version_id` | `str \| None` | Specific version of the object. | `None` |

#### `secure_get_object` [#src.rdetoolkit.storage.minio.MinIOStorage.secure_get_object]

```python
def secure_get_object(
    self,
    bucket_name: str,
    object_name: str,
    *,
    expires: timedelta = timedelta(minutes=15),
    ssec: SseCustomerKey | None = None,
    version_id: str | None = None,
    use_ssl: bool = True,
) -> BaseHTTPResponse
```

Recommended method for securely retrieving objects.

Generates a short-lived presigned URL and accesses it with a dedicated client.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bucket_name` | `str` | Name of the bucket. | *required* |
| `object_name` | `str` | Name of the object to retrieve. | *required* |
| `expires` | `timedelta` | Expiration time for the URL (default: 15 minutes). | `timedelta(minutes=15)` |
| `ssec` | `SseCustomerKey \| None` | Server-side encryption key. | `None` |
| `version_id` | `str \| None` | Specific version of the object. | `None` |
| `use_ssl` | `bool` | Whether to use SSL connection. | `True` |

**Returns:**

| Type | Description |
| --- | --- |
| `BaseHTTPResponse` | HTTP response containing object data. |

**Notes:**

This method is recommended over the traditional get_object method.
The expiration time is intentionally short for improved security.

#### `stat_object` [#src.rdetoolkit.storage.minio.MinIOStorage.stat_object]

```python
def stat_object(
    self,
    bucket_name: str,
    object_name: str,
    ssec: SseCustomerKey | None = None,
    version_id: str | None = None,
    extra_headers: Mapping[str, Any] | None = None,
) -> Any
```

Fetches metadata of an object in a bucket.

**Parameters:**

| Name | Type | Description | Default |
| --- | --- | --- | --- |
| `bucket_name` | `str` | Name of the bucket. | *required* |
| `object_name` | `str` | Object name in the bucket. | *required* |
| `ssec` | `SseCustomerKey \| None` | Encryption key. | `None` |
| `version_id` | `str \| None` | Specific version of the object. | `None` |
| `extra_headers` | `Mapping[str, Any] \| None` | Additional headers. | `None` |

**Returns:**

| Type | Description |
| --- | --- |
| `Any` | Metadata of the requested object. |

---

## Practical Usage

### Basic MinIO Operations

```python title="minio_operations.py"
from rdetoolkit.storage.minio import MinIOClient
from pathlib import Path

# Initialize MinIO client
client = MinIOClient(
    endpoint="localhost:9000",
    access_key="minioadmin",
    secret_key="minioadmin",
    secure=False
)

# Upload file
local_file = Path("data/sample.json")
bucket_name = "rdetoolkit-data"
object_name = "experiments/sample.json"

result = client.upload_file(local_file, bucket_name, object_name)
print(f"Upload result: {result}")

# Download file
download_path = Path("data/downloaded/sample.json")
result = client.download_file(bucket_name, object_name, download_path)
print(f"Download result: {result}")
```
