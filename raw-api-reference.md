# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [ActOnClient](act_on/client.py)

## Account

> Source: [Account](act_on/apis/account.py)

<details>
<summary><code>def get_defined_email_senders(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of all defined email senders for the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account.with_raw_response.get_defined_email_senders()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.account.with_raw_response.get_defined_email_senders()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Campaigns

> Source: [Campaigns](act_on/apis/campaigns.py)

<details>
<summary><code>def get_campaign(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use to retrieve a listing of emails by type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.get_campaign("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.get_campaign("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the Campaign |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_campaigns_list(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use to retrieve a listing of emails by type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.campaigns.with_raw_response.get_campaigns_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.campaigns.with_raw_response.get_campaigns_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## CustomDataDatasetApi

> Source: [CustomDataDatasetApi](act_on/apis/custom_data_dataset_api.py)

<details>
<summary><code>def create_dataset(account_id: str, object_id: str, body: CreateDatasetRequestDto | CreateDatasetRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CreateDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an empty dataset for a specific Custom Data schema

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.create_dataset(
    "some example string", "some example string", CreateDatasetRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDatasetErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.create_dataset(
    "some example string", "some example string", CreateDatasetRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>object_id</code> | <code>str</code> | The schema ID for this request |
| <code>body</code> | <code>[CreateDatasetRequestDto](act_on/models/create_dataset_request_dto.py) \| [CreateDatasetRequestDtoDict](act_on/models/create_dataset_request_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [CreateDatasetErrorBody](act_on/errors/create_dataset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful response

**On `Failure`**: `error` is <code>[CreateDatasetErrorBody](act_on/errors/create_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_dataset(account_id: str, object_id: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Permanently removes a dataset and all its data

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.delete_dataset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDatasetErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.delete_dataset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for the deletion request |
| <code>object_id</code> | <code>str</code> | The Custom Object Id for the deletion request |
| <code>identifier</code> | <code>str</code> | The custom object dataset Id or dataset name for the deletion request |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteDatasetErrorBody](act_on/errors/delete_dataset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful response

**On `Failure`**: `error` is <code>[DeleteDatasetErrorBody](act_on/errors/delete_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_ids(account_id: str, object_id: str, identifier: str, body: DeleteRecordsRequestDto | DeleteRecordsRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteIdsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.delete_ids(
    "some example string", "some example string", "some example string", DeleteRecordsRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdsErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.delete_ids(
    "some example string", "some example string", "some example string", DeleteRecordsRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for the deletion request |
| <code>object_id</code> | <code>str</code> | The custom object schema Id for the deletion request |
| <code>identifier</code> | <code>str</code> | The custom object dataset Id or name for the deletion request |
| <code>body</code> | <code>[DeleteRecordsRequestDto](act_on/models/delete_records_request_dto.py) \| [DeleteRecordsRequestDtoDict](act_on/models/delete_records_request_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteIdsErrorBody](act_on/errors/delete_ids_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful response

**On `Failure`**: `error` is <code>[DeleteIdsErrorBody](act_on/errors/delete_ids_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_dataset(account_id: str, object_id: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DescribeDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about a dataset

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.describe_dataset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDatasetErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.describe_dataset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id |
| <code>object_id</code> | <code>str</code> | The Custom Object Id |
| <code>identifier</code> | <code>str</code> | The dataset ID or name |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DescribeDatasetErrorBody](act_on/errors/describe_dataset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Dataset details retrieved successfully

**On `Failure`**: `error` is <code>[DescribeDatasetErrorBody](act_on/errors/describe_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403, 404 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job_report(account_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetJobReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a report for a completed job

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.get_job_report("some example string", "some example string")
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobReportErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.get_job_report(
    "some example string", "some example string"
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>job_id</code> | <code>str</code> | The custom object job Id for this request |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;None, [GetJobReportErrorBody](act_on/errors/get_job_report_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetJobReportErrorBody](act_on/errors/get_job_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403, 415 | <code>[RawError](act_on/core/results.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job_status(account_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetJobStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

If complete and not successful, also retrieves the report download endpoint

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.get_job_status("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobStatusErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.get_job_status(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>job_id</code> | <code>str</code> | The custom object job Id for this request |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetJobStatusErrorBody](act_on/errors/get_job_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful response

**On `Failure`**: `error` is <code>[GetJobStatusErrorBody](act_on/errors/get_job_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403, 415 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def ingest_file(account_id: str, object_id: str, identifier: str, file: FileInput, *, ingest_mode: IngestModeOrStr | None = IngestMode.UPSERT, create_new_dataset: bool | None = False, abort_on_invalid_row: bool | None = False, description: str | None = None, file_type: str | None = "csv", request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], IngestFileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Uploads and processes a data file for the specified dataset

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.ingest_file(
    "some example string", "some example string", "some example string", Path("path/to/file.bin")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IngestFileErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.ingest_file(
    "some example string", "some example string", "some example string", Path("path/to/file.bin")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IngestFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>object_id</code> | <code>str</code> | The Custom ObjectId for this request |
| <code>identifier</code> | <code>str</code> | The dataset ID or name |
| <code>file</code> | <code>FileInput</code> | Value sent with the request. |
| <code>ingest_mode</code> | <code>[IngestModeOrStr](act_on/models/enums/ingest_mode.py) \| None</code> | The ingest mode (UPSERT, REPLACE, or DELETE)<br>**Default**: <code>IngestMode.UPSERT</code> |
| <code>create_new_dataset</code> | <code>bool \| None</code> | Whether to create a new dataset<br>**Default**: <code>False</code> |
| <code>abort_on_invalid_row</code> | <code>bool \| None</code> | Whether to abort on invalid row<br>**Default**: <code>False</code> |
| <code>description</code> | <code>str \| None</code> | Dataset description<br>**Default**: <code>None</code> |
| <code>file_type</code> | <code>str \| None</code> | File type (csv or json)<br>**Default**: <code>"csv"</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [IngestFileErrorBody](act_on/errors/ingest_file_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful response

**On `Failure`**: `error` is <code>[IngestFileErrorBody](act_on/errors/ingest_file_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403, 409, 415 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def ingest_json_stream(account_id: str, object_id: str, identifier: str, ingest_mode: str, abort_on_invalid_row: bool, *, description: str | None = None, create_new_dataset: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], IngestJsonStreamErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Processes a JSON data stream for the specified dataset

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.ingest_json_stream(
    "some example string", "some example string", "some example string", "some example string", True
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IngestJsonStreamErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.ingest_json_stream(
    "some example string", "some example string", "some example string", "some example string", True
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type IngestJsonStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>object_id</code> | <code>str</code> | The Custom ObjectId for this request |
| <code>identifier</code> | <code>str</code> | The dataset ID or name |
| <code>ingest_mode</code> | <code>str</code> | The ingest mode (upsert, replace, or delete) |
| <code>abort_on_invalid_row</code> | <code>bool</code> | Whether to abort processing on invalid data |
| <code>description</code> | <code>str \| None</code> | Optional description for the dataset<br>**Default**: <code>None</code> |
| <code>create_new_dataset</code> | <code>bool \| None</code> | Whether to create a new dataset<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [IngestJsonStreamErrorBody](act_on/errors/ingest_json_stream_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful response

**On `Failure`**: `error` is <code>[IngestJsonStreamErrorBody](act_on/errors/ingest_json_stream_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403, 409, 415 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_all_datasets(account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ListAllDatasetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all datasets available for the account

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.list_all_datasets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAllDatasetsErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.list_all_datasets("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAllDatasetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [ListAllDatasetsErrorBody](act_on/errors/list_all_datasets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful response

**On `Failure`**: `error` is <code>[ListAllDatasetsErrorBody](act_on/errors/list_all_datasets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_datasets_by_schema_id(account_id: str, object_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ListDatasetsBySchemaIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns all datasets for a specific custom object schema

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.list_datasets_by_schema_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatasetsBySchemaIdErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.list_datasets_by_schema_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatasetsBySchemaIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id |
| <code>object_id</code> | <code>str</code> | The schema Id |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [ListDatasetsBySchemaIdErrorBody](act_on/errors/list_datasets_by_schema_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful response

**On `Failure`**: `error` is <code>[ListDatasetsBySchemaIdErrorBody](act_on/errors/list_datasets_by_schema_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_dataset(account_id: str, object_id: str, identifier: str, body: UpdateDatasetRequestDto | UpdateDatasetRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies metadata for an existing dataset

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.update_dataset(
    "some example string", "some example string", "some example string", UpdateDatasetRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDatasetErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.update_dataset(
    "some example string", "some example string", "some example string", UpdateDatasetRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id |
| <code>object_id</code> | <code>str</code> | The Custom Object Id |
| <code>identifier</code> | <code>str</code> | The dataset ID or name |
| <code>body</code> | <code>[UpdateDatasetRequestDto](act_on/models/update_dataset_request_dto.py) \| [UpdateDatasetRequestDtoDict](act_on/models/update_dataset_request_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateDatasetErrorBody](act_on/errors/update_dataset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Dataset successfully updated

**On `Failure`**: `error` is <code>[UpdateDatasetErrorBody](act_on/errors/update_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403, 404, 409 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def validate_file(account_id: str, object_id: str, file: FileInput, *, file_type: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], ValidateFileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks if a file is valid for the specified schema

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_dataset_api.with_raw_response.validate_file(
    "some example string", "some example string", Path("path/to/file.bin")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidateFileErrorBody
```

**Async**

```python
result = await async_client.custom_data_dataset_api.with_raw_response.validate_file(
    "some example string", "some example string", Path("path/to/file.bin")
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ValidateFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>object_id</code> | <code>str</code> | The schema Id for this request |
| <code>file</code> | <code>FileInput</code> | The file to validate. |
| <code>file_type</code> | <code>str \| None</code> | The type of file being ingested. Either csv or json. Default is csv.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [ValidateFileErrorBody](act_on/errors/validate_file_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful response

**On `Failure`**: `error` is <code>[ValidateFileErrorBody](act_on/errors/validate_file_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403, 409, 415 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CustomDataQueryApi

> Source: [CustomDataQueryApi](act_on/apis/custom_data_query_api.py)

<details>
<summary><code>def cache_hydration_preflight(account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CacheHydrationPreflightErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Performs cache hydration to optimize subsequent query performance

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_query_api.with_raw_response.cache_hydration_preflight("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CacheHydrationPreflightErrorBody
```

**Async**

```python
result = await async_client.custom_data_query_api.with_raw_response.cache_hydration_preflight("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CacheHydrationPreflightErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | Account ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [CacheHydrationPreflightErrorBody](act_on/errors/cache_hydration_preflight_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Cache hydration completed successfully

**On `Failure`**: `error` is <code>[CacheHydrationPreflightErrorBody](act_on/errors/cache_hydration_preflight_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def internal_query_data(account_id: str, object_id: str, dataset_id: str, body: DataQueryRequestDto | DataQueryRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], InternalQueryDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Performs an internal query on custom object data with a simple join with Account Object Context

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_query_api.with_raw_response.internal_query_data(
    "some example string", "some example string", "some example string", DataQueryRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InternalQueryDataErrorBody
```

**Async**

```python
result = await async_client.custom_data_query_api.with_raw_response.internal_query_data(
    "some example string", "some example string", "some example string", DataQueryRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InternalQueryDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | Account ID |
| <code>object_id</code> | <code>str</code> | The Custom Object Schema Id for this request |
| <code>dataset_id</code> | <code>str</code> | The Custom Object Dataset Id for this request |
| <code>body</code> | <code>[DataQueryRequestDto](act_on/models/data_query_request_dto.py) \| [DataQueryRequestDtoDict](act_on/models/data_query_request_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [InternalQueryDataErrorBody](act_on/errors/internal_query_data_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Query executed successfully

**On `Failure`**: `error` is <code>[InternalQueryDataErrorBody](act_on/errors/internal_query_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403, 404 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def query_data(account_id: str, object_id: str, dataset_id: str, body: DataQueryRequestDto | DataQueryRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], QueryDataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Performs a query on Custom Data dataset with a simple join with Account Object Context

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_query_api.with_raw_response.query_data(
    "some example string", "some example string", "some example string", DataQueryRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryDataErrorBody
```

**Async**

```python
result = await async_client.custom_data_query_api.with_raw_response.query_data(
    "some example string", "some example string", "some example string", DataQueryRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryDataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | Account ID |
| <code>object_id</code> | <code>str</code> | The Custom Data Schema Id for this request |
| <code>dataset_id</code> | <code>str</code> | The Custom Data Dataset Id for this request |
| <code>body</code> | <code>[DataQueryRequestDto](act_on/models/data_query_request_dto.py) \| [DataQueryRequestDtoDict](act_on/models/data_query_request_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [QueryDataErrorBody](act_on/errors/query_data_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Query executed successfully

**On `Failure`**: `error` is <code>[QueryDataErrorBody](act_on/errors/query_data_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403, 404 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CustomDataSchemaApi

> Source: [CustomDataSchemaApi](act_on/apis/custom_data_schema_api.py)

<details>
<summary><code>def add_fields(account_id: str, object_id: str, body: list[FieldDefinitionDto | FieldDefinitionDtoDict], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AddFieldsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_schema_api.with_raw_response.add_fields(
    "some example string", "some example string", [FieldDefinitionDto()]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddFieldsErrorBody
```

**Async**

```python
result = await async_client.custom_data_schema_api.with_raw_response.add_fields(
    "some example string", "some example string", [FieldDefinitionDto()]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddFieldsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>object_id</code> | <code>str</code> | The Custom Data schema Id for this request |
| <code>body</code> | <code>list&#91;[FieldDefinitionDto](act_on/models/field_definition_dto.py) \| [FieldDefinitionDtoDict](act_on/models/field_definition_dto.py)&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [AddFieldsErrorBody](act_on/errors/add_fields_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Fields added successfully

**On `Failure`**: `error` is <code>[AddFieldsErrorBody](act_on/errors/add_fields_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 404, 415 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_schema(account_id: str, body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict, *, dry_run: bool | None = False, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CreateSchemaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_schema_api.with_raw_response.create_schema("some example string", CreateSchemaRequestDto())
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSchemaErrorBody
```

**Async**

```python
result = await async_client.custom_data_schema_api.with_raw_response.create_schema(
    "some example string", CreateSchemaRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>body</code> | <code>[CreateSchemaRequestDto](act_on/models/create_schema_request_dto.py) \| [CreateSchemaRequestDtoDict](act_on/models/create_schema_request_dto.py)</code> | The request body. |
| <code>dry_run</code> | <code>bool \| None</code> | When true, validates the request without creating the schema<br>**Default**: <code>False</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [CreateSchemaErrorBody](act_on/errors/create_schema_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Successful response

**On `Failure`**: `error` is <code>[CreateSchemaErrorBody](act_on/errors/create_schema_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 403, 409, 415 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_all_schemas(account_id: str, *, hard: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteAllSchemasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_schema_api.with_raw_response.delete_all_schemas("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAllSchemasErrorBody
```

**Async**

```python
result = await async_client.custom_data_schema_api.with_raw_response.delete_all_schemas("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAllSchemasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>hard</code> | <code>bool \| None</code> | Whether to perform a hard delete<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteAllSchemasErrorBody](act_on/errors/delete_all_schemas_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Retrieved.

**On `Failure`**: `error` is <code>[DeleteAllSchemasErrorBody](act_on/errors/delete_all_schemas_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 415 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_fields(account_id: str, object_id: str, body: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteFieldsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_schema_api.with_raw_response.delete_fields(
    "some example string", "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFieldsErrorBody
```

**Async**

```python
result = await async_client.custom_data_schema_api.with_raw_response.delete_fields(
    "some example string", "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFieldsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>object_id</code> | <code>str</code> | The Custom Data schema Id for this request |
| <code>body</code> | <code>list&#91;str&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteFieldsErrorBody](act_on/errors/delete_fields_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Fields deleted successfully

**On `Failure`**: `error` is <code>[DeleteFieldsErrorBody](act_on/errors/delete_fields_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 404, 415 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_schema(account_id: str, object_id: str, *, hard: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteSchemaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_schema_api.with_raw_response.delete_schema("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSchemaErrorBody
```

**Async**

```python
result = await async_client.custom_data_schema_api.with_raw_response.delete_schema(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>object_id</code> | <code>str</code> | The Custom Data schema Id to delete |
| <code>hard</code> | <code>bool \| None</code> | Whether to perform a hard delete<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteSchemaErrorBody](act_on/errors/delete_schema_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Retrieved.

**On `Failure`**: `error` is <code>[DeleteSchemaErrorBody](act_on/errors/delete_schema_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 404, 415 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_all_schemas(account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetAllSchemasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get all Custom Data schemas

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_schema_api.with_raw_response.get_all_schemas("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllSchemasErrorBody
```

**Async**

```python
result = await async_client.custom_data_schema_api.with_raw_response.get_all_schemas("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllSchemasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetAllSchemasErrorBody](act_on/errors/get_all_schemas_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Retrieved.

**On `Failure`**: `error` is <code>[GetAllSchemasErrorBody](act_on/errors/get_all_schemas_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 415 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_schema(account_id: str, object_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetSchemaApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a Custom Data schema

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_schema_api.with_raw_response.get_schema("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSchemaApiErrorBody
```

**Async**

```python
result = await async_client.custom_data_schema_api.with_raw_response.get_schema(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSchemaApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>object_id</code> | <code>str</code> | The Custom Data Schema Id for this request |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetSchemaApiErrorBody](act_on/errors/get_schema_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Retrieved.

**On `Failure`**: `error` is <code>[GetSchemaApiErrorBody](act_on/errors/get_schema_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 404, 415 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_fields(account_id: str, object_id: str, body: list[FieldDefinitionDto | FieldDefinitionDtoDict], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateFieldsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a Custom Data schema fields basic properties

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_schema_api.with_raw_response.update_fields(
    "some example string", "some example string", [FieldDefinitionDto()]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFieldsErrorBody
```

**Async**

```python
result = await async_client.custom_data_schema_api.with_raw_response.update_fields(
    "some example string", "some example string", [FieldDefinitionDto()]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFieldsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>object_id</code> | <code>str</code> | The Custom Data schema Id for this request |
| <code>body</code> | <code>list&#91;[FieldDefinitionDto](act_on/models/field_definition_dto.py) \| [FieldDefinitionDtoDict](act_on/models/field_definition_dto.py)&#93;</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateFieldsErrorBody](act_on/errors/update_fields_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Fields updated successfully

**On `Failure`**: `error` is <code>[UpdateFieldsErrorBody](act_on/errors/update_fields_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 404 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_schema(account_id: str, object_id: str, body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateSchemaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_data_schema_api.with_raw_response.update_schema(
    "some example string", "some example string", CreateSchemaRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSchemaErrorBody
```

**Async**

```python
result = await async_client.custom_data_schema_api.with_raw_response.update_schema(
    "some example string", "some example string", CreateSchemaRequestDto()
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>object_id</code> | <code>str</code> | The Custom Data schema Id for this request |
| <code>body</code> | <code>[CreateSchemaRequestDto](act_on/models/create_schema_request_dto.py) \| [CreateSchemaRequestDtoDict](act_on/models/create_schema_request_dto.py)</code> | The request body. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateSchemaErrorBody](act_on/errors/update_schema_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Schema updated successfully

**On `Failure`**: `error` is <code>[UpdateSchemaErrorBody](act_on/errors/update_schema_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 500 | <code>[HttpErrorResponse](act_on/models/http_error_response.py)</code> |
| 404 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CustomEvents

> Source: [CustomEvents](act_on/apis/custom_events.py)

<details>
<summary><code>def get_upload_custom_event_status(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the status of a custom event upload a simple HTTP GET to the Fact & Reporting API

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_events.with_raw_response.get_upload_custom_event_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.custom_events.with_raw_response.get_upload_custom_event_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The jobId returned from the "Upload Custom Event" request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upload_custom_events(*, body: Api1CustomeventsRequest | Api1CustomeventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Upload a set of custom events with a simple HTTP POST to the Fact API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.custom_events.with_raw_response.upload_custom_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.custom_events.with_raw_response.upload_custom_events()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1CustomeventsRequest](act_on/models/api1_customevents_request.py) \| [Api1CustomeventsRequestDict](act_on/models/api1_customevents_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Ete

> Source: [Ete](act_on/apis/ete.py)

<details>
<summary><code>def ete_request(accountid: str, templateid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[EteV1EmailResponse, EteRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ete.with_raw_response.ete_request("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EteV1EmailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EteRequestErrorBody
```

**Async**

```python
result = await async_client.ete.with_raw_response.ete_request("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type EteV1EmailResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type EteRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>accountid</code> | <code>str</code> | Value sent with the request. |
| <code>templateid</code> | <code>str</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[EteV1EmailResponse](act_on/models/ete_v1_email_response.py), [EteRequestErrorBody](act_on/errors/ete_request_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[EteV1EmailResponse](act_on/models/ete_v1_email_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[EteRequestErrorBody](act_on/errors/ete_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EteV1EmailResponseEteRequest](act_on/models/unions/ete_v1_email_response_ete_request.py)</code> |
| 500 | <code>[EteV1Email500ErrorEteRequest](act_on/models/ete_v1_email500_error_ete_request.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Footer

> Source: [Footer](act_on/apis/footer.py)

<details>
<summary><code>def add_a_new_footer(*, body: Api1FooterRequestAddANewFooter | Api1FooterRequestAddANewFooterDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a new footer to your account. To view default formatting for footers, use the Get footer list API. The default footer (id 0) contains standard elements that you might want to re-use while creating a new footer.
When you add a new footer, Act-On automatically assigns an id. You can, however, assign a meaningful footer title of your choosing.

NOTE: the request must be URL form encoded.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.footer.with_raw_response.add_a_new_footer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.footer.with_raw_response.add_a_new_footer()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1FooterRequestAddANewFooter](act_on/models/api1_footer_request_add_a_new_footer.py) \| [Api1FooterRequestAddANewFooterDict](act_on/models/api1_footer_request_add_a_new_footer.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_footer(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing footer from the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.footer.with_raw_response.delete_a_footer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.footer.with_raw_response.delete_a_footer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the footer to be deleted |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_a_footer(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the specified footer by ID. Act-On assigns integer IDs to footers in numerical order when added, starting with the default footer with ID of 0 at account initiation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.footer.with_raw_response.get_a_footer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.footer.with_raw_response.get_a_footer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the footer |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_footer_list(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of footers in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.footer.with_raw_response.get_footer_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.footer.with_raw_response.get_footer_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_footer(id_: str, *, body: Api1FooterRequest | Api1FooterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing footer in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.footer.with_raw_response.update_a_footer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.footer.with_raw_response.update_a_footer("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the footer |
| <code>body</code> | <code>[Api1FooterRequest](act_on/models/api1_footer_request.py) \| [Api1FooterRequestDict](act_on/models/api1_footer_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Form

> Source: [Form](act_on/apis/form.py)

<details>
<summary><code>def get_classic_form_urls(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the promotional URLs associated with the specified form, by form ID. To get a listing of forms in an account with their associated IDs, use the Get Forms List API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.form.with_raw_response.get_classic_form_urls("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.form.with_raw_response.get_classic_form_urls("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the classic form |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_form_list(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Api1FormResponse], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of the forms in your Forms repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.form.with_raw_response.get_form_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1FormResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.form.with_raw_response.get_form_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1FormResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;list&#91;[Api1FormResponse](act_on/models/api1_form_response.py)&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Api1FormResponse](act_on/models/api1_form_response.py)&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_form_report(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1FormReportResponse, GetFormReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a report on a form by ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.form.with_raw_response.get_form_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1FormReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFormReportErrorBody
```

**Async**

```python
result = await async_client.form.with_raw_response.get_form_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1FormReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFormReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the form |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1FormReportResponse](act_on/models/api1_form_report_response.py), [GetFormReportErrorBody](act_on/errors/get_form_report_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1FormReportResponse](act_on/models/api1_form_report_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[GetFormReportErrorBody](act_on/errors/get_form_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1FormReport400ErrorGetFormReport](act_on/models/api1_form_report400_error_get_form_report.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Header

> Source: [Header](act_on/apis/header.py)

<details>
<summary><code>def add_a_header(*, body: Api1HeaderRequestAddAHeader | Api1HeaderRequestAddAHeaderDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a new header to your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.header.with_raw_response.add_a_header()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.header.with_raw_response.add_a_header()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1HeaderRequestAddAHeader](act_on/models/api1_header_request_add_a_header.py) \| [Api1HeaderRequestAddAHeaderDict](act_on/models/api1_header_request_add_a_header.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_header(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete the specified header from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.header.with_raw_response.delete_a_header("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.header.with_raw_response.delete_a_header("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the header |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_a_header(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the specified header from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.header.with_raw_response.get_a_header("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.header.with_raw_response.get_a_header("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the header |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_header_list(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of headers in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.header.with_raw_response.get_header_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.header.with_raw_response.get_header_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_header(id_: str, *, body: Api1HeaderRequest | Api1HeaderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update the specified header.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.header.with_raw_response.update_a_header("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.header.with_raw_response.update_a_header("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the header |
| <code>body</code> | <code>[Api1HeaderRequest](act_on/models/api1_header_request.py) \| [Api1HeaderRequestDict](act_on/models/api1_header_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Image

> Source: [Image](act_on/apis/image.py)

<details>
<summary><code>def add_an_image(*, body: Api1ImageRequest | Api1ImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, AddAnImageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a new image to your account.
NOTE: This is a "multipart/form-data" post.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.image.with_raw_response.add_an_image()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAnImageErrorBody
```

**Async**

```python
result = await async_client.image.with_raw_response.add_an_image()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAnImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1ImageRequest](act_on/models/api1_image_request.py) \| [Api1ImageRequestDict](act_on/models/api1_image_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;Any, [AddAnImageErrorBody](act_on/errors/add_an_image_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- 200

**On `Failure`**: `error` is <code>[AddAnImageErrorBody](act_on/errors/add_an_image_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1Image400ErrorAddAnImage](act_on/models/api1_image400_error_add_an_image.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_an_image(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1ImageResponseDeleteAnImage, DeleteAnImageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an image (by id) from your account. To obtain a list of all images in the account the associated ids, use Get image list

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.image.with_raw_response.delete_an_image("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ImageResponseDeleteAnImage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnImageErrorBody
```

**Async**

```python
result = await async_client.image.with_raw_response.delete_an_image("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ImageResponseDeleteAnImage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAnImageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the image |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1ImageResponseDeleteAnImage](act_on/models/api1_image_response_delete_an_image.py), [DeleteAnImageErrorBody](act_on/errors/delete_an_image_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1ImageResponseDeleteAnImage](act_on/models/api1_image_response_delete_an_image.py)</code> -- 200

**On `Failure`**: `error` is <code>[DeleteAnImageErrorBody](act_on/errors/delete_an_image_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Api1Image404ErrorDeleteAnImage](act_on/models/api1_image404_error_delete_an_image.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_an_image(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1ImageResponseGetAnImage, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the image, specified by Act-On id, from the account. To obtain a list of all images in the account the associated ids, use Get image list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.image.with_raw_response.get_an_image("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ImageResponseGetAnImage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.image.with_raw_response.get_an_image("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ImageResponseGetAnImage
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the image |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1ImageResponseGetAnImage](act_on/models/api1_image_response_get_an_image.py), [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1ImageResponseGetAnImage](act_on/models/api1_image_response_get_an_image.py)</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_image_list(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Api1ImageResponse], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of the images in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.image.with_raw_response.get_image_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1ImageResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.image.with_raw_response.get_image_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1ImageResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;list&#91;[Api1ImageResponse](act_on/models/api1_image_response.py)&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Api1ImageResponse](act_on/models/api1_image_response.py)&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_an_image(id_: str, *, body: Api1ImageRequestUpdateAnImage | Api1ImageRequestUpdateAnImageDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replace an existing image in the image repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.image.with_raw_response.update_an_image("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.image.with_raw_response.update_an_image("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the image |
| <code>body</code> | <code>[Api1ImageRequestUpdateAnImage](act_on/models/api1_image_request_update_an_image.py) \| [Api1ImageRequestUpdateAnImageDict](act_on/models/api1_image_request_update_an_image.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;Any, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## ListApi

> Source: [ListApi](act_on/apis/list_api.py)

<details>
<summary><code>def add_a_contact(listid: str, *, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1ListRecordResponseAddAContact, AddAContactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a contact record to the specified list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.add_a_contact("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListRecordResponseAddAContact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAContactErrorBody
```

**Async**

```python
result = await async_client.list_api.with_raw_response.add_a_contact("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListRecordResponseAddAContact
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listid</code> | <code>str</code> | Specify the list id |
| <code>raw_body</code> | <code>str \| None</code> | Use Example Value <p>"{\n    \"EMAIL\": \"name@domain.com\",\n    \"FIRSTNAME\": \"John\",\n    \"LASTNAME\": \"Smith\"\n}"</p><br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1ListRecordResponseAddAContact](act_on/models/api1_list_record_response_add_a_contact.py), [AddAContactErrorBody](act_on/errors/add_a_contact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1ListRecordResponseAddAContact](act_on/models/api1_list_record_response_add_a_contact.py)</code> -- 200

**On `Failure`**: `error` is <code>[AddAContactErrorBody](act_on/errors/add_a_contact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_new_list(*, body: Api1ListRequest | Api1ListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a new list in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.create_a_new_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.create_a_new_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1ListRequest](act_on/models/api1_list_request.py) \| [Api1ListRequestDict](act_on/models/api1_list_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_contact(listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1ListRecordResponse, DeleteAContactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove the specified contact record from the specified list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.delete_a_contact("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListRecordResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAContactErrorBody
```

**Async**

```python
result = await async_client.list_api.with_raw_response.delete_a_contact("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListRecordResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listid</code> | <code>str</code> | Specify the list id |
| <code>recordid</code> | <code>str</code> | Specify the id of the record ("{listid}:{recordid}") |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1ListRecordResponse](act_on/models/api1_list_record_response.py), [DeleteAContactErrorBody](act_on/errors/delete_a_contact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1ListRecordResponse](act_on/models/api1_list_record_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[DeleteAContactErrorBody](act_on/errors/delete_a_contact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1ListRecord400ErrorModel](act_on/models/api1_list_record400_error_model.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_list(listid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete the specified list from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.delete_a_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.delete_a_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listid</code> | <code>str</code> | Specify the list ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_records_from_a_list(listid: str, *, contactids: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1ListRecordResponseDeleteRecordsFromAList, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete multiple records from the specified list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.delete_records_from_a_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListRecordResponseDeleteRecordsFromAList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.delete_records_from_a_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListRecordResponseDeleteRecordsFromAList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listid</code> | <code>str</code> | Specift the list ID |
| <code>contactids</code> | <code>str \| None</code> | Up to 100 record ids in the format of l-0001:1,l-0001:2,l-0001:a<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1ListRecordResponseDeleteRecordsFromAList](act_on/models/api1_list_record_response_delete_records_from_a_list.py), [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1ListRecordResponseDeleteRecordsFromAList](act_on/models/api1_list_record_response_delete_records_from_a_list.py)</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def download_list(listid: str, *, count: int | None = None, offset: int | None = 0, modbefore: str | None = None, modafter: str | None = None, createdbefore: str | None = None, createdafter: str | None = None, fields: str | None = None, datequalifiers: str | None = None, responseformat: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1ListResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get listing of lists

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.download_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.download_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listid</code> | <code>str</code> | Specify the list id |
| <code>count</code> | <code>int \| None</code> | Specify the number of elements to fetch. (Maximum=1000)<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>int \| None</code> | Specify the element offset to begin the fetch.<br>**Default**: <code>0</code> |
| <code>modbefore</code> | <code>str \| None</code> | Filter records modified before the specified date. Unix timestamps<br>**Default**: <code>None</code> |
| <code>modafter</code> | <code>str \| None</code> | Filter records modified after the specified date. Unix timestamps<br>**Default**: <code>None</code> |
| <code>createdbefore</code> | <code>str \| None</code> | Filter records created before the specified date. Unix timestamps<br>**Default**: <code>None</code> |
| <code>createdafter</code> | <code>str \| None</code> | Filter records created after the specified date. Unix timestamps<br>**Default**: <code>None</code> |
| <code>fields</code> | <code>str \| None</code> | Using a semicolon as the delimiter specify the fields (URLEncoded Required) you would like returned. <p>The query parameter "datequalifiers" cannot be used in conjunction with this option.</p><br>**Default**: <code>None</code> |
| <code>datequalifiers</code> | <code>str \| None</code> | A "true" values return the dates created and modified. These columns will be headed with the names "created_date" and "modified_date". <p>The query parameter "fields" cannot be used in conjunction with this option.</p><br>**Default**: <code>None</code> |
| <code>responseformat</code> | <code>str \| None</code> | Specify the desired response format. <p>("JSON", "CSV")</p><br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1ListResponse](act_on/models/api1_list_response.py), [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1ListResponse](act_on/models/api1_list_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_from_list_based_on_cookie_id_or_e_mail(listid: str, *, email: str | None = None, cookieid: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetContactFromListBasedOnCookieIdOrEMailErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a contact record from a list based on a cookie ID and/or email address.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.get_contact_from_list_based_on_cookie_id_or_e_mail("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactFromListBasedOnCookieIdOrEMailErrorBody
```

**Async**

```python
result = await async_client.list_api.with_raw_response.get_contact_from_list_based_on_cookie_id_or_e_mail(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactFromListBasedOnCookieIdOrEMailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listid</code> | <code>str</code> | Specify the List ID that contains the record |
| <code>email</code> | <code>str \| None</code> | Specify the email address of the record<br>**Default**: <code>None</code> |
| <code>cookieid</code> | <code>str \| None</code> | Specify the Cookie id<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetContactFromListBasedOnCookieIdOrEMailErrorBody](act_on/errors/get_contact_from_list_based_on_cookie_id_or_e_mail_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactFromListBasedOnCookieIdOrEMailErrorBody](act_on/errors/get_contact_from_list_based_on_cookie_id_or_e_mail_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_history_and_score(listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Download a contact record from your account.
For information about how to get a contact record when you do not know the record's recID and only have their email address, please review question #8 on our API FAQ

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.get_contact_history_and_score("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.get_contact_history_and_score(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listid</code> | <code>str</code> | Specify the list id |
| <code>recordid</code> | <code>str</code> | Specify the record id. ("{listid}:{recordid}") |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_record(listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[str], GetContactRecordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Download a contact record from your account.
For information about how to get a contact record when you do not know the record's recID and only have their email address, please review question #8 on our API FAQ

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.get_contact_record("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[str]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactRecordErrorBody
```

**Async**

```python
result = await async_client.list_api.with_raw_response.get_contact_record("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[str]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactRecordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listid</code> | <code>str</code> | Specify the list id |
| <code>recordid</code> | <code>str</code> | Specify the record id ("{listid}:{recordid}") |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;list&#91;str&#93;, [GetContactRecordErrorBody](act_on/errors/get_contact_record_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;str&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactRecordErrorBody](act_on/errors/get_contact_record_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1ListRecord400ErrorModel](act_on/models/api1_list_record400_error_model.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_record_id_based_on_cookie_value(*, cookie: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a contact record ID from your account based on a cookie ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.get_contact_record_id_based_on_cookie_value()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.get_contact_record_id_based_on_cookie_value()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cookie</code> | <code>str \| None</code> | Specify the cookie id<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_hard_bounce_list(*, count: str | None = None, offset: str | None = "0", createdbefore: str | None = None, createdafter: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of hard bounces associated with the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.get_hard_bounce_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.get_hard_bounce_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>count</code> | <code>str \| None</code> | Specify the number of elements to fetch. (Maximum=1000)<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>str \| None</code> | Specify the element offset to begin the fetch.<br>**Default**: <code>"0"</code> |
| <code>createdbefore</code> | <code>str \| None</code> | Filter records created before the specified date.<br>**Default**: <code>None</code> |
| <code>createdafter</code> | <code>str \| None</code> | Filter records created after the specified date.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_list_of_act_on_assets(*, listingtype: str | None = None, count: int | None = None, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get listing of lists

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.get_list_of_act_on_assets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.get_list_of_act_on_assets()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listingtype</code> | <code>str \| None</code> | Specify the type of assets to pull using one of the following values: "contact_list", "header", "footer", "sender", "media", "pages", "custom_events", "template_message", "draft_message", "landing_page", "sent_message", "triggered_message", "test_message", "failed_message", "scheduled_message"<br>**Default**: <code>None</code> |
| <code>count</code> | <code>int \| None</code> | Specify the number of elements to fetch. (Maximum=1000)<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>int \| None</code> | Specify the element offset to begin the fetch<br>**Default**: <code>0</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;Any, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_list_upload_status(jobid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1ListStatusResponse, GetListUploadStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Check on the status of a list upload.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.get_list_upload_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListUploadStatusErrorBody
```

**Async**

```python
result = await async_client.list_api.with_raw_response.get_list_upload_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListUploadStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>jobid</code> | <code>str</code> | Specify the "jobId" of the list being uploaded. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1ListStatusResponse](act_on/models/unions/api1_list_status_response.py), [GetListUploadStatusErrorBody](act_on/errors/get_list_upload_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1ListStatusResponse](act_on/models/unions/api1_list_status_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[GetListUploadStatusErrorBody](act_on/errors/get_list_upload_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1ListStatus400ErrorGetListUploadStatus](act_on/models/api1_list_status400_error_get_list_upload_status.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_opt_out_list(*, count: int | None = None, offset: int | None = 0, createdbefore: str | None = None, createdafter: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of spam complaints from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.get_opt_out_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.get_opt_out_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>count</code> | <code>int \| None</code> | Specify the number of elements to fetch. (Maximum=1000)<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>int \| None</code> | Specify the element offset to begin the fetch.<br>**Default**: <code>0</code> |
| <code>createdbefore</code> | <code>str \| None</code> | Filter records created before the specified date. UNIX timestamp<br>**Default**: <code>None</code> |
| <code>createdafter</code> | <code>str \| None</code> | Filter records created after the specified date. UNIX timestamp<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rejected_records_from_an_upload(*, filename: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetRejectedRecordsFromAnUploadErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Download CSV file containing rejected upload records.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.get_rejected_records_from_an_upload()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRejectedRecordsFromAnUploadErrorBody
```

**Async**

```python
result = await async_client.list_api.with_raw_response.get_rejected_records_from_an_upload()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRejectedRecordsFromAnUploadErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>filename</code> | <code>str \| None</code> | Use the name of the file in the response of the endpoint "Get List Upload Status" if there were records to failed.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;None, [GetRejectedRecordsFromAnUploadErrorBody](act_on/errors/get_rejected_records_from_an_upload_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetRejectedRecordsFromAnUploadErrorBody](act_on/errors/get_rejected_records_from_an_upload_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_spam_complaint_list(*, count: int | None = None, offset: int | None = 0, createdbefore: str | None = None, createdafter: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of spam complaints from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.get_spam_complaint_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.get_spam_complaint_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>count</code> | <code>int \| None</code> | Specify the number of elements to fetch. (Maximum=1000)<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>int \| None</code> | Specify the element offset to begin the fetch.<br>**Default**: <code>0</code> |
| <code>createdbefore</code> | <code>str \| None</code> | Filter records created before the specified date. UNIX timestamp<br>**Default**: <code>None</code> |
| <code>createdafter</code> | <code>str \| None</code> | Filter records created after the specified date. UNIX timestamp<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_opt_outs_1(*, body: Api1ListOptinRequest | Api1ListOptinRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.remove_opt_outs_1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.remove_opt_outs_1()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1ListOptinRequest](act_on/models/api1_list_optin_request.py) \| [Api1ListOptinRequestDict](act_on/models/api1_list_optin_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_contact_by_record_id(listid: str, recordid: str, *, returncontact: str | None = None, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1ListRecordResponse, UpdateAContactByRecordIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update the specified contact record in the specified list.
NOTE: This only updates the identified record in list that you specify.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.update_a_contact_by_record_id("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListRecordResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAContactByRecordIdErrorBody
```

**Async**

```python
result = await async_client.list_api.with_raw_response.update_a_contact_by_record_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListRecordResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAContactByRecordIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listid</code> | <code>str</code> | Specify the list id |
| <code>recordid</code> | <code>str</code> | Specify the record id ("{listid}:{recordid}") |
| <code>returncontact</code> | <code>str \| None</code> | Return the data of the updated contact in the response? <p>("Y"/"N")</p><br>**Default**: <code>None</code> |
| <code>raw_body</code> | <code>str \| None</code> | Use Example Value : <p>"{\"EMAIL\":\"name@domain.com\",\"FIRSTNAME\":\"Joe\",\"LASTNAME\":\"Joe\"}"</p><br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1ListRecordResponse](act_on/models/api1_list_record_response.py), [UpdateAContactByRecordIdErrorBody](act_on/errors/update_a_contact_by_record_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1ListRecordResponse](act_on/models/api1_list_record_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[UpdateAContactByRecordIdErrorBody](act_on/errors/update_a_contact_by_record_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1ListRecord400ErrorModel](act_on/models/api1_list_record400_error_model.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_optout_list(*, body: Api1ListOptoutRequest | Api1ListOptoutRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update or Merge to an existing optout list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.update_optout_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.update_optout_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1ListOptoutRequest](act_on/models/api1_list_optout_request.py) \| [Api1ListOptoutRequestDict](act_on/models/api1_list_optout_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_or_merge_a_list(listid: str, *, body: Api1ListRequestUpdateOrMergeAList | Api1ListRequestUpdateOrMergeAListDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1ListResponseUpdateOrMergeAList, UpdateOrMergeAListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update or Merge to an existing Act-On list.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.update_or_merge_a_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListResponseUpdateOrMergeAList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrMergeAListErrorBody
```

**Async**

```python
result = await async_client.list_api.with_raw_response.update_or_merge_a_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1ListResponseUpdateOrMergeAList
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateOrMergeAListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listid</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[Api1ListRequestUpdateOrMergeAList](act_on/models/api1_list_request_update_or_merge_a_list.py) \| [Api1ListRequestUpdateOrMergeAListDict](act_on/models/api1_list_request_update_or_merge_a_list.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1ListResponseUpdateOrMergeAList](act_on/models/api1_list_response_update_or_merge_a_list.py), [UpdateOrMergeAListErrorBody](act_on/errors/update_or_merge_a_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1ListResponseUpdateOrMergeAList](act_on/models/api1_list_response_update_or_merge_a_list.py)</code> -- 200

**On `Failure`**: `error` is <code>[UpdateOrMergeAListErrorBody](act_on/errors/update_or_merge_a_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1ListResponseUpdateOrMergeAListOneOf](act_on/models/unions/api1_list_response_update_or_merge_a_list_one_of.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def upsert_a_contact_record_by_email(listid: str, *, email: str | None = None, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing record or insert a new contact record using the email address that you specify using the following logic:
If the email address exists in the list, only the first record matching that email address is updated with the data you provide.

If the email address is not already in the list, a new record is added.

Please take note that this means that any duplicate records are NOT updated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.list_api.with_raw_response.upsert_a_contact_record_by_email("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.list_api.with_raw_response.upsert_a_contact_record_by_email("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>listid</code> | <code>str</code> | Specify the list id |
| <code>email</code> | <code>str \| None</code> | Specify the email address<br>**Default**: <code>None</code> |
| <code>raw_body</code> | <code>str \| None</code> | Use Example Value: <p>"{\"EMAIL\":\"name@domain.com\",\"FIRSTNAME\":\"John\",\"LASTNAME\":\"Joe\"}" </p><br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Logo

> Source: [Logo](act_on/apis/logo.py)

<details>
<summary><code>def add_a_logo(*, body: Api1LogoRequest | Api1LogoRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1LogoResponseWithStatus, AddALogoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a logo image file or URL to your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.logo.with_raw_response.add_a_logo()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1LogoResponseWithStatus
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddALogoErrorBody
```

**Async**

```python
result = await async_client.logo.with_raw_response.add_a_logo()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1LogoResponseWithStatus
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddALogoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1LogoRequest](act_on/models/api1_logo_request.py) \| [Api1LogoRequestDict](act_on/models/api1_logo_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1LogoResponseWithStatus](act_on/models/api1_logo_response_with_status.py), [AddALogoErrorBody](act_on/errors/add_a_logo_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1LogoResponseWithStatus](act_on/models/api1_logo_response_with_status.py)</code> -- 200

**On `Failure`**: `error` is <code>[AddALogoErrorBody](act_on/errors/add_a_logo_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1Logo400ErrorModel](act_on/models/api1_logo400_error_model.py)</code> |
| 422 | <code>[Api1Logo422ErrorAddALogo](act_on/models/api1_logo422_error_add_a_logo.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_logo(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1LogoResponseDeleteALogo, DeleteALogoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete the specified logo from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.logo.with_raw_response.delete_a_logo("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1LogoResponseDeleteALogo
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteALogoErrorBody
```

**Async**

```python
result = await async_client.logo.with_raw_response.delete_a_logo("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1LogoResponseDeleteALogo
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteALogoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the logo |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1LogoResponseDeleteALogo](act_on/models/api1_logo_response_delete_a_logo.py), [DeleteALogoErrorBody](act_on/errors/delete_a_logo_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1LogoResponseDeleteALogo](act_on/models/api1_logo_response_delete_a_logo.py)</code> -- 200

**On `Failure`**: `error` is <code>[DeleteALogoErrorBody](act_on/errors/delete_a_logo_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Api1Logo404ErrorModel](act_on/models/api1_logo404_error_model.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_a_logo(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1LogoResponseGetALogo, GetALogoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the specified logo from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.logo.with_raw_response.get_a_logo("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1LogoResponseGetALogo
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetALogoErrorBody
```

**Async**

```python
result = await async_client.logo.with_raw_response.get_a_logo("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1LogoResponseGetALogo
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetALogoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the logo |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1LogoResponseGetALogo](act_on/models/api1_logo_response_get_a_logo.py), [GetALogoErrorBody](act_on/errors/get_a_logo_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1LogoResponseGetALogo](act_on/models/api1_logo_response_get_a_logo.py)</code> -- 200

**On `Failure`**: `error` is <code>[GetALogoErrorBody](act_on/errors/get_a_logo_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Api1Logo404ErrorModel](act_on/models/api1_logo404_error_model.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_logo_list(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1LogoResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of the logos in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.logo.with_raw_response.get_logo_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1LogoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.logo.with_raw_response.get_logo_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1LogoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1LogoResponse](act_on/models/api1_logo_response.py), [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1LogoResponse](act_on/models/api1_logo_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_a_logo(id_: str, *, body: Api1LogoRequestUpdateALogo | Api1LogoRequestUpdateALogoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1LogoResponseWithStatus, UpdateALogoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the information for an existing logo in your logo repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.logo.with_raw_response.update_a_logo("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1LogoResponseWithStatus
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateALogoErrorBody
```

**Async**

```python
result = await async_client.logo.with_raw_response.update_a_logo("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1LogoResponseWithStatus
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateALogoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the logo |
| <code>body</code> | <code>[Api1LogoRequestUpdateALogo](act_on/models/api1_logo_request_update_a_logo.py) \| [Api1LogoRequestUpdateALogoDict](act_on/models/api1_logo_request_update_a_logo.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1LogoResponseWithStatus](act_on/models/api1_logo_response_with_status.py), [UpdateALogoErrorBody](act_on/errors/update_a_logo_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1LogoResponseWithStatus](act_on/models/api1_logo_response_with_status.py)</code> -- 200

**On `Failure`**: `error` is <code>[UpdateALogoErrorBody](act_on/errors/update_a_logo_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1Logo400ErrorModel](act_on/models/api1_logo400_error_model.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Media

> Source: [Media](act_on/apis/media.py)

<details>
<summary><code>def add_a_media_file(*, body: Api1MediaRequestAddAMediaFile | Api1MediaRequestAddAMediaFileDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1MediaResponseWithStatus, AddAMediaFileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a media file to your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.media.with_raw_response.add_a_media_file()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MediaResponseWithStatus
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAMediaFileErrorBody
```

**Async**

```python
result = await async_client.media.with_raw_response.add_a_media_file()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MediaResponseWithStatus
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAMediaFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1MediaRequestAddAMediaFile](act_on/models/api1_media_request_add_a_media_file.py) \| [Api1MediaRequestAddAMediaFileDict](act_on/models/api1_media_request_add_a_media_file.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1MediaResponseWithStatus](act_on/models/api1_media_response_with_status.py), [AddAMediaFileErrorBody](act_on/errors/add_a_media_file_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1MediaResponseWithStatus](act_on/models/api1_media_response_with_status.py)</code> -- 200

**On `Failure`**: `error` is <code>[AddAMediaFileErrorBody](act_on/errors/add_a_media_file_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 403 | <code>[Api1Media403ErrorAddAMediaFile](act_on/models/api1_media403_error_add_a_media_file.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_media_object(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1MediaResponseDeleteAMediaObject, DeleteAMediaObjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a media file from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.media.with_raw_response.delete_a_media_object("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MediaResponseDeleteAMediaObject
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAMediaObjectErrorBody
```

**Async**

```python
result = await async_client.media.with_raw_response.delete_a_media_object("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MediaResponseDeleteAMediaObject
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAMediaObjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The id of the media object you want to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1MediaResponseDeleteAMediaObject](act_on/models/api1_media_response_delete_a_media_object.py), [DeleteAMediaObjectErrorBody](act_on/errors/delete_a_media_object_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1MediaResponseDeleteAMediaObject](act_on/models/api1_media_response_delete_a_media_object.py)</code> -- 200

**On `Failure`**: `error` is <code>[DeleteAMediaObjectErrorBody](act_on/errors/delete_a_media_object_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 404 | <code>[Api1Media404ErrorDeleteAMediaObject](act_on/models/api1_media404_error_delete_a_media_object.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_a_media_timeline_report(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Api1MediaReportTimelineResponse], GetAMediaTimelineReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a timeline report for specified media.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.media.with_raw_response.get_a_media_timeline_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1MediaReportTimelineResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAMediaTimelineReportErrorBody
```

**Async**

```python
result = await async_client.media.with_raw_response.get_a_media_timeline_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1MediaReportTimelineResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAMediaTimelineReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the media object |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;list&#91;[Api1MediaReportTimelineResponse](act_on/models/api1_media_report_timeline_response.py)&#93;, [GetAMediaTimelineReportErrorBody](act_on/errors/get_a_media_timeline_report_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Api1MediaReportTimelineResponse](act_on/models/api1_media_report_timeline_response.py)&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetAMediaTimelineReportErrorBody](act_on/errors/get_a_media_timeline_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1MediaReportTimeline400ErrorGetAMediaTimelineReport](act_on/models/api1_media_report_timeline400_error_get_a_media_timeline_report.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_a_media_view_report(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Api1MediaReportViewsResponse], GetAMediaViewReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a media view report from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.media.with_raw_response.get_a_media_view_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1MediaReportViewsResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAMediaViewReportErrorBody
```

**Async**

```python
result = await async_client.media.with_raw_response.get_a_media_view_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1MediaReportViewsResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAMediaViewReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the media object |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;list&#91;[Api1MediaReportViewsResponse](act_on/models/api1_media_report_views_response.py)&#93;, [GetAMediaViewReportErrorBody](act_on/errors/get_a_media_view_report_error.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Api1MediaReportViewsResponse](act_on/models/api1_media_report_views_response.py)&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetAMediaViewReportErrorBody](act_on/errors/get_a_media_view_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1MediaReportViews400ErrorGetAMediaViewReport](act_on/models/api1_media_report_views400_error_get_a_media_view_report.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_media_file(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1MediaResponseGetMediaFile, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a path to the specified media file that was previously added to your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.media.with_raw_response.get_media_file("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MediaResponseGetMediaFile
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.media.with_raw_response.get_media_file("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MediaResponseGetMediaFile
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the media file |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1MediaResponseGetMediaFile](act_on/models/api1_media_response_get_media_file.py), [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1MediaResponseGetMediaFile](act_on/models/api1_media_response_get_media_file.py)</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_media_list(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Api1MediaResponse], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a listing of media objects stored in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.media.with_raw_response.get_media_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1MediaResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.media.with_raw_response.get_media_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1MediaResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;list&#91;[Api1MediaResponse](act_on/models/api1_media_response.py)&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Api1MediaResponse](act_on/models/api1_media_response.py)&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_media_message_report(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a media message report from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.media.with_raw_response.get_media_message_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.media.with_raw_response.get_media_message_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the media object |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_media_report(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1MediaReportResponse, GetMediaReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a report on the specified media from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.media.with_raw_response.get_media_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MediaReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMediaReportErrorBody
```

**Async**

```python
result = await async_client.media.with_raw_response.get_media_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MediaReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMediaReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the media object |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1MediaReportResponse](act_on/models/api1_media_report_response.py), [GetMediaReportErrorBody](act_on/errors/get_media_report_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1MediaReportResponse](act_on/models/api1_media_report_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[GetMediaReportErrorBody](act_on/errors/get_media_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1MediaReport400ErrorGetMediaReport](act_on/models/api1_media_report400_error_get_media_report.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_media_file(id_: str, *, body: Api1MediaRequest | Api1MediaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1MediaResponseWithStatus, UpdateMediaFileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update/replace an existing media file in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.media.with_raw_response.update_media_file("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MediaResponseWithStatus
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMediaFileErrorBody
```

**Async**

```python
result = await async_client.media.with_raw_response.update_media_file("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MediaResponseWithStatus
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateMediaFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the media file |
| <code>body</code> | <code>[Api1MediaRequest](act_on/models/api1_media_request.py) \| [Api1MediaRequestDict](act_on/models/api1_media_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1MediaResponseWithStatus](act_on/models/api1_media_response_with_status.py), [UpdateMediaFileErrorBody](act_on/errors/update_media_file_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1MediaResponseWithStatus](act_on/models/api1_media_response_with_status.py)</code> -- 200

**On `Failure`**: `error` is <code>[UpdateMediaFileErrorBody](act_on/errors/update_media_file_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1Media400ErrorUpdateMediaFile](act_on/models/api1_media400_error_update_media_file.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Medialink

> Source: [Medialink](act_on/apis/medialink.py)

<details>
<summary><code>def add_a_media_link(*, body: Api1MedialinkRequest | Api1MedialinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, AddAMediaLinkErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a new URL as a trackable link in your media library.
NOTE: This is a "x-www-form-urlencoded" post

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.medialink.with_raw_response.add_a_media_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAMediaLinkErrorBody
```

**Async**

```python
result = await async_client.medialink.with_raw_response.add_a_media_link()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddAMediaLinkErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1MedialinkRequest](act_on/models/api1_medialink_request.py) \| [Api1MedialinkRequestDict](act_on/models/api1_medialink_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;Any, [AddAMediaLinkErrorBody](act_on/errors/add_a_media_link_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- 200

**On `Failure`**: `error` is <code>[AddAMediaLinkErrorBody](act_on/errors/add_a_media_link_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1Medialink400ErrorAddAMediaLink](act_on/models/api1_medialink400_error_add_a_media_link.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Message

> Source: [Message](act_on/apis/message.py)

<details>
<summary><code>def add_new_template_or_draft_message(*, body: Api1MessageRequest | Api1MessageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add a draft message or template message to your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.message.with_raw_response.add_new_template_or_draft_message()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.message.with_raw_response.add_new_template_or_draft_message()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1MessageRequest](act_on/models/api1_message_request.py) \| [Api1MessageRequestDict](act_on/models/api1_message_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_a_message(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a specified message or template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.message.with_raw_response.delete_a_message("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.message.with_raw_response.delete_a_message("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the message |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_message_html_contents(id_: str, recid: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the HTML content of a Sent, Draft or Message Template

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.message.with_raw_response.get_message_html_contents("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.message.with_raw_response.get_message_html_contents(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the message |
| <code>recid</code> | <code>str</code> | To see the personalization of a specific record specify a recipient ID |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_message_list(*, type_: str | None = None, count: str | None = None, offset: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1MessageResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use to retrieve a listing of emails by type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.message.with_raw_response.get_message_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MessageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.message.with_raw_response.get_message_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MessageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>type_</code> | <code>str \| None</code> | Specify the type of message to return. <p>("DRAFT", "TEMPLATE", "SENT", "TRIGGERED", "FAILED", "SCHEDULED")</p><br>**Default**: <code>None</code> |
| <code>count</code> | <code>str \| None</code> | Specify the number of elements to fetch. (Maximum=1000)<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>str \| None</code> | Specify the element offset to begin the fetch. (Default=0)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1MessageResponse](act_on/models/api1_message_response.py), [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1MessageResponse](act_on/models/api1_message_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_message_report(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1MessageReportResponse, GetMessageReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a report on the specified message.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.message.with_raw_response.get_message_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MessageReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMessageReportErrorBody
```

**Async**

```python
result = await async_client.message.with_raw_response.get_message_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MessageReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMessageReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the message |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1MessageReportResponse](act_on/models/api1_message_report_response.py), [GetMessageReportErrorBody](act_on/errors/get_message_report_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1MessageReportResponse](act_on/models/api1_message_report_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[GetMessageReportErrorBody](act_on/errors/get_message_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1MessageReport400ErrorModel](act_on/models/api1_message_report400_error_model.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_message_report_by_time_period(*, period: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Any, GetMessageReportByTimePeriodErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetch the message rollup report from your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.message.with_raw_response.get_message_report_by_time_period()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMessageReportByTimePeriodErrorBody
```

**Async**

```python
result = await async_client.message.with_raw_response.get_message_report_by_time_period()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Any
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMessageReportByTimePeriodErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>period</code> | <code>str \| None</code> | Specify the time period for the report. (Format: YYMM, eg. "1401")<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;Any, [GetMessageReportByTimePeriodErrorBody](act_on/errors/get_message_report_by_time_period_error.py)&#93;</code>

**On `Success`**: `payload` is <code>Any</code> -- 200

**On `Failure`**: `error` is <code>[GetMessageReportByTimePeriodErrorBody](act_on/errors/get_message_report_by_time_period_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1MessageReport400ErrorModel](act_on/models/api1_message_report400_error_model.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_message_report_drilldown(id_: str, drilldown: str, *, count: str | None = None, offset: str | None = None, responseformat: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1MessageReportResponseGetMessageReportDrilldown, GetMessageReportDrilldownErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a drilldown report for a specific email message.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.message.with_raw_response.get_message_report_drilldown("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MessageReportResponseGetMessageReportDrilldown
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMessageReportDrilldownErrorBody
```

**Async**

```python
result = await async_client.message.with_raw_response.get_message_report_drilldown(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1MessageReportResponseGetMessageReportDrilldown
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMessageReportDrilldownErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the message |
| <code>drilldown</code> | <code>str</code> | Specify the type to be returned. ("SENT", "SUPPRESSED", "OPENED", "CLICKED", "BOUNCED", "OPT_OUT", "SPAM") |
| <code>count</code> | <code>str \| None</code> | Specify the number of elements to fetch. (Maximum=1000)<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>str \| None</code> | Specify the element offset to begin the fetch. (Default=0)<br>**Default**: <code>None</code> |
| <code>responseformat</code> | <code>str \| None</code> | Specify the desired response format. ("JSON", "CSV")<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1MessageReportResponseGetMessageReportDrilldown](act_on/models/api1_message_report_response_get_message_report_drilldown.py), [GetMessageReportDrilldownErrorBody](act_on/errors/get_message_report_drilldown_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1MessageReportResponseGetMessageReportDrilldown](act_on/models/api1_message_report_response_get_message_report_drilldown.py)</code> -- 200

**On `Failure`**: `error` is <code>[GetMessageReportDrilldownErrorBody](act_on/errors/get_message_report_drilldown_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1MessageReport400ErrorModel](act_on/models/api1_message_report400_error_model.py)</code> |
| 404 | <code>[Api1MessageReport404ErrorGetMessageReportDrilldown](act_on/models/api1_message_report404_error_get_message_report_drilldown.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resend_a_message(msgid: str, *, body: Api1MessageSendRequestResendAMessage | Api1MessageSendRequestResendAMessageDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update/resend the specified message.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.message.with_raw_response.resend_a_message("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.message.with_raw_response.resend_a_message("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>msgid</code> | <code>str</code> | Specify the ID of the previously sent message. |
| <code>body</code> | <code>[Api1MessageSendRequestResendAMessage](act_on/models/api1_message_send_request_resend_a_message.py) \| [Api1MessageSendRequestResendAMessageDict](act_on/models/api1_message_send_request_resend_a_message.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_a_message(msgid: str, *, body: Api1MessageSendRequest | Api1MessageSendRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], SendAMessageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send the specified message with a simple HTTP POST to the Email Campaign API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.message.with_raw_response.send_a_message("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendAMessageErrorBody
```

**Async**

```python
result = await async_client.message.with_raw_response.send_a_message("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SendAMessageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>msgid</code> | <code>str</code> | If custom set the value to "custom" otherwise specify the ID of the Draft, Template, or Previously Sent Message. |
| <code>body</code> | <code>[Api1MessageSendRequest](act_on/models/api1_message_send_request.py) \| [Api1MessageSendRequestDict](act_on/models/api1_message_send_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [SendAMessageErrorBody](act_on/errors/send_a_message_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[SendAMessageErrorBody](act_on/errors/send_a_message_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_template_or_draft_message(id_: str, *, body: Api1MessageRequestUpdateTemplateOrDraftMessage | Api1MessageRequestUpdateTemplateOrDraftMessageDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing draft message or template in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.message.with_raw_response.update_template_or_draft_message("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.message.with_raw_response.update_template_or_draft_message("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the template or draft message |
| <code>body</code> | <code>[Api1MessageRequestUpdateTemplateOrDraftMessage](act_on/models/api1_message_request_update_template_or_draft_message.py) \| [Api1MessageRequestUpdateTemplateOrDraftMessageDict](act_on/models/api1_message_request_update_template_or_draft_message.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Page

> Source: [Page](act_on/apis/page.py)

<details>
<summary><code>def delete_landing_page(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a page

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.page.with_raw_response.delete_landing_page("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.page.with_raw_response.delete_landing_page("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the landing page |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_landing_page(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.page.with_raw_response.get_landing_page("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.page.with_raw_response.get_landing_page("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the landing page |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_landing_page_list(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Api1PageResponse], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of pages in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.page.with_raw_response.get_landing_page_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1PageResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.page.with_raw_response.get_landing_page_list()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1PageResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;list&#91;[Api1PageResponse](act_on/models/api1_page_response.py)&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Api1PageResponse](act_on/models/api1_page_response.py)&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_landing_page_report(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[Api1PageReportResponse, GetLandingPageReportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of the pages listed in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.page.with_raw_response.get_landing_page_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1PageReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLandingPageReportErrorBody
```

**Async**

```python
result = await async_client.page.with_raw_response.get_landing_page_report("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type Api1PageReportResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLandingPageReportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the landing page |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[Api1PageReportResponse](act_on/models/api1_page_report_response.py), [GetLandingPageReportErrorBody](act_on/errors/get_landing_page_report_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[Api1PageReportResponse](act_on/models/api1_page_report_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[GetLandingPageReportErrorBody](act_on/errors/get_landing_page_report_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[Api1PageReport400ErrorGetLandingPageReport](act_on/models/api1_page_report400_error_get_landing_page_report.py)</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_landing_page_urls(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the URLs for the specified promotional page.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.page.with_raw_response.get_landing_page_urls("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.page.with_raw_response.get_landing_page_urls("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | Specify the ID of the landing page. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Program

> Source: [Program](act_on/apis/program.py)

<details>
<summary><code>def get_list_of_programs(*, type_: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get a list of all programs of a specified type.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.program.with_raw_response.get_list_of_programs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.program.with_raw_response.get_list_of_programs()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>type_</code> | <code>str \| None</code> | Specify the type of program you would like returned. ("TRACK" for automated programs, "EVENT" for webinars, "LIST_MAINT" for list maintenance)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Seokeywords

> Source: [Seokeywords](act_on/apis/seokeywords.py)

<details>
<summary><code>def get_seo_keywords(*, url: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetch the SEO keywords defined in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.seokeywords.with_raw_response.get_seo_keywords()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.seokeywords.with_raw_response.get_seo_keywords()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>url</code> | <code>str \| None</code> | Specify a URL encoded URL<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Seoreport

> Source: [Seoreport](act_on/apis/seoreport.py)

<details>
<summary><code>def get_a_new_seo_report(*, keyword: str | None = None, url: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Run an SEO report on a website that you specify.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.seoreport.with_raw_response.get_a_new_seo_report()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.seoreport.with_raw_response.get_a_new_seo_report()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>keyword</code> | <code>str \| None</code> | Specify a keyword for the SEO report<br>**Default**: <code>None</code> |
| <code>url</code> | <code>str \| None</code> | Specify a URL encoded URL<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Subscription

> Source: [Subscription](act_on/apis/subscription.py)

<details>
<summary><code>def get_subscription_categories(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the subscription categories defined in the account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription.with_raw_response.get_subscription_categories()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.subscription.with_raw_response.get_subscription_categories()
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;None, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_subscription_opt_outs_by_category(*, category: str | None = None, count: str | None = None, offset: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Download list of records specifically opted out of a specific category

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription.with_raw_response.get_subscription_opt_outs_by_category()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.subscription.with_raw_response.get_subscription_opt_outs_by_category()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>category</code> | <code>str \| None</code> | Subscription Category Name<br>**Default**: <code>None</code> |
| <code>count</code> | <code>str \| None</code> | Specify the number of elements to fetch. (Maximum=1000)<br>**Default**: <code>None</code> |
| <code>offset</code> | <code>str \| None</code> | Specify the element offset to begin the fetch. (Default=0)<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_multiple_subscriptions_by_email_address(*, body: Api1SubscriptionSetcategoriesRequest | Api1SubscriptionSetcategoriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add/remove individual records from a subscription category by email address.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription.with_raw_response.set_multiple_subscriptions_by_email_address()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.subscription.with_raw_response.set_multiple_subscriptions_by_email_address()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1SubscriptionSetcategoriesRequest](act_on/models/api1_subscription_setcategories_request.py) \| [Api1SubscriptionSetcategoriesRequestDict](act_on/models/api1_subscription_setcategories_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_subscription_by_email(*, body: Api1SubscriptionOptoutRequest | Api1SubscriptionOptoutRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add/remove individual records from a subscription category by email address.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription.with_raw_response.update_subscription_by_email()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.subscription.with_raw_response.update_subscription_by_email()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[Api1SubscriptionOptoutRequest](act_on/models/api1_subscription_optout_request.py) \| [Api1SubscriptionOptoutRequestDict](act_on/models/api1_subscription_optout_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Token

> Source: [Token](act_on/apis/token.py)

<details>
<summary><code>def grant_type_password(username: str, password: str, client_id: str, client_secret: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[TokenGrantTypePasswordResponse, GrantTypePasswordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use Username and password to get access token and refresh token

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.token.with_raw_response.grant_type_password(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TokenGrantTypePasswordResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GrantTypePasswordErrorBody
```

**Async**

```python
result = await async_client.token.with_raw_response.grant_type_password(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type TokenGrantTypePasswordResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GrantTypePasswordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>username</code> | <code>str</code> | Act-On username (email) for the account |
| <code>password</code> | <code>str</code> | Act-On password for the username |
| <code>client_id</code> | <code>str</code> | Client ID |
| <code>client_secret</code> | <code>str</code> | Client Secret |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[TokenGrantTypePasswordResponse](act_on/models/token_grant_type_password_response.py), [GrantTypePasswordErrorBody](act_on/errors/grant_type_password_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[TokenGrantTypePasswordResponse](act_on/models/token_grant_type_password_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[GrantTypePasswordErrorBody](act_on/errors/grant_type_password_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401, 403 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def grant_type_password_scott(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GrantTypePasswordScottErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.token.with_raw_response.grant_type_password_scott()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GrantTypePasswordScottErrorBody
```

**Async**

```python
result = await async_client.token.with_raw_response.grant_type_password_scott()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GrantTypePasswordScottErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GrantTypePasswordScottErrorBody](act_on/errors/grant_type_password_scott_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GrantTypePasswordScottErrorBody](act_on/errors/grant_type_password_scott_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Ucl

> Source: [Ucl](act_on/apis/ucl.py)

<details>
<summary><code>def add_a_single_contact_to_the_act_on_contacts_list(account_id: str, create_contact_method: CreateContactMethodOrStr, *, body: UclV2ContactRequest | UclV2ContactRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AddASingleContactToTheActOnContactsListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.add_a_single_contact_to_the_act_on_contacts_list(
    "some example string", CreateContactMethod.EMAIL
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddASingleContactToTheActOnContactsListErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.add_a_single_contact_to_the_act_on_contacts_list(
    "some example string", CreateContactMethod.EMAIL
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddASingleContactToTheActOnContactsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>create_contact_method</code> | <code>[CreateContactMethodOrStr](act_on/models/enums/create_contact_method.py)</code> | The method used for creating a new contact |
| <code>body</code> | <code>[UclV2ContactRequest](act_on/models/ucl_v2_contact_request.py) \| [UclV2ContactRequestDict](act_on/models/ucl_v2_contact_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [AddASingleContactToTheActOnContactsListErrorBody](act_on/errors/add_a_single_contact_to_the_act_on_contacts_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[AddASingleContactToTheActOnContactsListErrorBody](act_on/errors/add_a_single_contact_to_the_act_on_contacts_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 406, 409, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def add_contacts_to_a_direct_select_segment(account_id: str, segment_id: str, *, body: UclV2SegmentContactsRequest | UclV2SegmentContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AddContactsToADirectSelectSegmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.add_contacts_to_a_direct_select_segment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddContactsToADirectSelectSegmentErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.add_contacts_to_a_direct_select_segment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddContactsToADirectSelectSegmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>segment_id</code> | <code>str</code> | The Act-On segment Id for this request |
| <code>body</code> | <code>[UclV2SegmentContactsRequest](act_on/models/ucl_v2_segment_contacts_request.py) \| [UclV2SegmentContactsRequestDict](act_on/models/ucl_v2_segment_contacts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [AddContactsToADirectSelectSegmentErrorBody](act_on/errors/add_contacts_to_a_direct_select_segment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[AddContactsToADirectSelectSegmentErrorBody](act_on/errors/add_contacts_to_a_direct_select_segment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def add_contacts_to_a_direct_select_segment_by_external_id(account_id: str, segment_id: str, *, body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AddContactsToADirectSelectSegmentByExternalIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.add_contacts_to_a_direct_select_segment_by_external_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddContactsToADirectSelectSegmentByExternalIdErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.add_contacts_to_a_direct_select_segment_by_external_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddContactsToADirectSelectSegmentByExternalIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>segment_id</code> | <code>str</code> | The Act-On segment Id for this request |
| <code>body</code> | <code>[UclV2SegmentExternalIdContactsRequest](act_on/models/ucl_v2_segment_external_id_contacts_request.py) \| [UclV2SegmentExternalIdContactsRequestDict](act_on/models/ucl_v2_segment_external_id_contacts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [AddContactsToADirectSelectSegmentByExternalIdErrorBody](act_on/errors/add_contacts_to_a_direct_select_segment_by_external_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[AddContactsToADirectSelectSegmentByExternalIdErrorBody](act_on/errors/add_contacts_to_a_direct_select_segment_by_external_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def add_field(account_id: str, *, body: UclV2SchemaFieldRequest | UclV2SchemaFieldRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UclV2SchemaFieldResponse, AddFieldErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.add_field(
    "some example string", body=UclV2SchemaFieldRequest(name="New Text Column", type_=Type.TEXT)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2SchemaFieldResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddFieldErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.add_field(
    "some example string", body=UclV2SchemaFieldRequest(name="New Text Column", type_=Type.TEXT)
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2SchemaFieldResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>body</code> | <code>[UclV2SchemaFieldRequest](act_on/models/ucl_v2_schema_field_request.py) \| [UclV2SchemaFieldRequestDict](act_on/models/ucl_v2_schema_field_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[UclV2SchemaFieldResponse](act_on/models/unions/ucl_v2_schema_field_response.py), [AddFieldErrorBody](act_on/errors/add_field_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UclV2SchemaFieldResponse](act_on/models/unions/ucl_v2_schema_field_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[AddFieldErrorBody](act_on/errors/add_field_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_a_segment(account_id: int, *, body: UclV2SegmentRequest | UclV2SegmentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UclV2SegmentResponse, CreateASegmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.create_a_segment(
    1,
    body=UclV2SegmentRequest(
        name="DS Segment Name", parent_id="l-unified-contacts", type_=TypeUclV2SegmentRequest.DIRECT_SELECT
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2SegmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateASegmentErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.create_a_segment(
    1,
    body=UclV2SegmentRequest(
        name="DS Segment Name", parent_id="l-unified-contacts", type_=TypeUclV2SegmentRequest.DIRECT_SELECT
    ),
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2SegmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateASegmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>int</code> | The Act-On account Id for this request |
| <code>body</code> | <code>[UclV2SegmentRequest](act_on/models/ucl_v2_segment_request.py) \| [UclV2SegmentRequestDict](act_on/models/ucl_v2_segment_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[UclV2SegmentResponse](act_on/models/ucl_v2_segment_response.py), [CreateASegmentErrorBody](act_on/errors/create_a_segment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UclV2SegmentResponse](act_on/models/ucl_v2_segment_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[CreateASegmentErrorBody](act_on/errors/create_a_segment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 409, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_an_import_definition(account_id: int, *, body: UclV2ImportDefinitionRequest | UclV2ImportDefinitionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UclV2ImportDefinitionResponse, CreateAnImportDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.create_an_import_definition(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2ImportDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnImportDefinitionErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.create_an_import_definition(1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2ImportDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAnImportDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>int</code> | The Act-On account Id for this request |
| <code>body</code> | <code>[UclV2ImportDefinitionRequest](act_on/models/ucl_v2_import_definition_request.py) \| [UclV2ImportDefinitionRequestDict](act_on/models/ucl_v2_import_definition_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[UclV2ImportDefinitionResponse](act_on/models/ucl_v2_import_definition_response.py), [CreateAnImportDefinitionErrorBody](act_on/errors/create_an_import_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UclV2ImportDefinitionResponse](act_on/models/ucl_v2_import_definition_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[CreateAnImportDefinitionErrorBody](act_on/errors/create_an_import_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 401, 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_contact_in_the_act_on_contacts_list_by_email_address(account_id: str, email_address: str, *, delete_contact_policy: str | None = "OLDEST_CONTACT", request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteContactInTheActOnContactsListByEmailAddressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.delete_contact_in_the_act_on_contacts_list_by_email_address(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactInTheActOnContactsListByEmailAddressErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.delete_contact_in_the_act_on_contacts_list_by_email_address(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactInTheActOnContactsListByEmailAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>email_address</code> | <code>str</code> | The email address of the contact to delete |
| <code>delete_contact_policy</code> | <code>str \| None</code> | The policy to delete the contact<br>**Default**: <code>"OLDEST_CONTACT"</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteContactInTheActOnContactsListByEmailAddressErrorBody](act_on/errors/delete_contact_in_the_act_on_contacts_list_by_email_address_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[DeleteContactInTheActOnContactsListByEmailAddressErrorBody](act_on/errors/delete_contact_in_the_act_on_contacts_list_by_email_address_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 406, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(account_id: str, external_id: str, object_type: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[bool, DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type bool
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type bool
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>external_id</code> | <code>str</code> | The externalId of the contact to delete |
| <code>object_type</code> | <code>str</code> | The object type of the contact to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;bool, [DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody](act_on/errors/delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>bool</code> -- 200

**On `Failure`**: `error` is <code>[DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody](act_on/errors/delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 406, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_contacts_in_the_act_on_contacts_list_by_emails(account_id: str, *, delete_contact_policy: str | None = "OLDEST_CONTACT", body: UclV2ContactEmailsRequest | UclV2ContactEmailsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteContactsInTheActOnContactsListByEmailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.delete_contacts_in_the_act_on_contacts_list_by_emails("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactsInTheActOnContactsListByEmailsErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.delete_contacts_in_the_act_on_contacts_list_by_emails(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactsInTheActOnContactsListByEmailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>delete_contact_policy</code> | <code>str \| None</code> | The policy to delete the contacts<br>**Default**: <code>"OLDEST_CONTACT"</code> |
| <code>body</code> | <code>[UclV2ContactEmailsRequest](act_on/models/ucl_v2_contact_emails_request.py) \| [UclV2ContactEmailsRequestDict](act_on/models/ucl_v2_contact_emails_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteContactsInTheActOnContactsListByEmailsErrorBody](act_on/errors/delete_contacts_in_the_act_on_contacts_list_by_emails_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[DeleteContactsInTheActOnContactsListByEmailsErrorBody](act_on/errors/delete_contacts_in_the_act_on_contacts_list_by_emails_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 406, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_contacts_in_the_act_on_contacts_list_by_ids(account_id: str, *, body: UclV2ContactIdsRequest | UclV2ContactIdsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteContactsInTheActOnContactsListByIdsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.delete_contacts_in_the_act_on_contacts_list_by_ids("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactsInTheActOnContactsListByIdsErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.delete_contacts_in_the_act_on_contacts_list_by_ids(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteContactsInTheActOnContactsListByIdsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>body</code> | <code>[UclV2ContactIdsRequest](act_on/models/ucl_v2_contact_ids_request.py) \| [UclV2ContactIdsRequestDict](act_on/models/ucl_v2_contact_ids_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteContactsInTheActOnContactsListByIdsErrorBody](act_on/errors/delete_contacts_in_the_act_on_contacts_list_by_ids_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[DeleteContactsInTheActOnContactsListByIdsErrorBody](act_on/errors/delete_contacts_in_the_act_on_contacts_list_by_ids_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_field(account_id: str, field_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteFieldErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.delete_field("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFieldErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.delete_field("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFieldErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>field_id</code> | <code>str</code> | The fieldId of the field to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteFieldErrorBody](act_on/errors/delete_field_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[DeleteFieldErrorBody](act_on/errors/delete_field_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_import_definition_by_id(account_id: str, import_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteImportDefinitionByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.delete_import_definition_by_id("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImportDefinitionByIdErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.delete_import_definition_by_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteImportDefinitionByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>import_definition_id</code> | <code>str</code> | The Id of the import definition to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteImportDefinitionByIdErrorBody](act_on/errors/delete_import_definition_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[DeleteImportDefinitionByIdErrorBody](act_on/errors/delete_import_definition_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 401, 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_segment(account_id: str, segment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteSegmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.delete_segment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSegmentErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.delete_segment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSegmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>segment_id</code> | <code>str</code> | The Act-On segment Id for this request |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteSegmentErrorBody](act_on/errors/delete_segment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[DeleteSegmentErrorBody](act_on/errors/delete_segment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 403, 404, 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_all_scores_for_a_contact_by_email_address(account_id: str, email_address: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetAllScoresForAContactByEmailAddressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_all_scores_for_a_contact_by_email_address(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllScoresForAContactByEmailAddressErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_all_scores_for_a_contact_by_email_address(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllScoresForAContactByEmailAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>email_address</code> | <code>str</code> | The email address of the contact to retrieve the score cards |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetAllScoresForAContactByEmailAddressErrorBody](act_on/errors/get_all_scores_for_a_contact_by_email_address_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetAllScoresForAContactByEmailAddressErrorBody](act_on/errors/get_all_scores_for_a_contact_by_email_address_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_all_scores_for_a_contact_by_externalid_and_object_type(account_id: str, external_id: str, object_type: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetAllScoresForAContactByExternalidAndObjectTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_all_scores_for_a_contact_by_externalid_and_object_type(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllScoresForAContactByExternalidAndObjectTypeErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_all_scores_for_a_contact_by_externalid_and_object_type(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllScoresForAContactByExternalidAndObjectTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>external_id</code> | <code>str</code> | The externalId of the contact to retrieve the score cards |
| <code>object_type</code> | <code>str</code> | The objectType of the contact to retrieve the score cards |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetAllScoresForAContactByExternalidAndObjectTypeErrorBody](act_on/errors/get_all_scores_for_a_contact_by_externalid_and_object_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetAllScoresForAContactByExternalidAndObjectTypeErrorBody](act_on/errors/get_all_scores_for_a_contact_by_externalid_and_object_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_all_scores_for_a_contact_by_id(account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetAllScoresForAContactByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_all_scores_for_a_contact_by_id("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllScoresForAContactByIdErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_all_scores_for_a_contact_by_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllScoresForAContactByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>id_</code> | <code>str</code> | The id of the contact to retrieve the score cards |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetAllScoresForAContactByIdErrorBody](act_on/errors/get_all_scores_for_a_contact_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetAllScoresForAContactByIdErrorBody](act_on/errors/get_all_scores_for_a_contact_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_all_segments_that_the_contact_belong_by_email_address(account_id: str, email_address: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByEmailAddressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_all_segments_that_the_contact_belong_by_email_address(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllSegmentsThatTheContactBelongByEmailAddressErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_all_segments_that_the_contact_belong_by_email_address(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllSegmentsThatTheContactBelongByEmailAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>email_address</code> | <code>str</code> | The email address of the contact to find the segments it belongs |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetAllSegmentsThatTheContactBelongByEmailAddressErrorBody](act_on/errors/get_all_segments_that_the_contact_belong_by_email_address_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetAllSegmentsThatTheContactBelongByEmailAddressErrorBody](act_on/errors/get_all_segments_that_the_contact_belong_by_email_address_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_all_segments_that_the_contact_belong_by_externalid_and_object_type(account_id: str, external_id: str, object_type: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByExternalidAndObjectTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_all_segments_that_the_contact_belong_by_externalid_and_object_type(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllSegmentsThatTheContactBelongByExternalidAndObjectTypeErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_all_segments_that_the_contact_belong_by_externalid_and_object_type(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllSegmentsThatTheContactBelongByExternalidAndObjectTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>external_id</code> | <code>str</code> | The externalId of the contact to find the segments it belongs |
| <code>object_type</code> | <code>str</code> | The objectType of the contact to find the segments it belongs |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetAllSegmentsThatTheContactBelongByExternalidAndObjectTypeErrorBody](act_on/errors/get_all_segments_that_the_contact_belong_by_externalid_and_object_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetAllSegmentsThatTheContactBelongByExternalidAndObjectTypeErrorBody](act_on/errors/get_all_segments_that_the_contact_belong_by_externalid_and_object_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_all_segments_that_the_contact_belong_by_id(account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_all_segments_that_the_contact_belong_by_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllSegmentsThatTheContactBelongByIdErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_all_segments_that_the_contact_belong_by_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAllSegmentsThatTheContactBelongByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>id_</code> | <code>str</code> | The id of the contact to find the segments it belongs |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetAllSegmentsThatTheContactBelongByIdErrorBody](act_on/errors/get_all_segments_that_the_contact_belong_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetAllSegmentsThatTheContactBelongByIdErrorBody](act_on/errors/get_all_segments_that_the_contact_belong_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_history_by_email_address(account_id: str, email_address: str, *, months_of_past_data: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetContactHistoryByEmailAddressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_contact_history_by_email_address("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactHistoryByEmailAddressErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_contact_history_by_email_address(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactHistoryByEmailAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>email_address</code> | <code>str</code> | The email address of the contact to retrieve the timeline data |
| <code>months_of_past_data</code> | <code>str \| None</code> | The number of past months of data to retrieve the activities<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetContactHistoryByEmailAddressErrorBody](act_on/errors/get_contact_history_by_email_address_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactHistoryByEmailAddressErrorBody](act_on/errors/get_contact_history_by_email_address_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_history_by_externalid_and_object_type(account_id: str, external_id: str, object_type: str, *, months_of_past_data: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetContactHistoryByExternalidAndObjectTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_contact_history_by_externalid_and_object_type(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactHistoryByExternalidAndObjectTypeErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_contact_history_by_externalid_and_object_type(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactHistoryByExternalidAndObjectTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>external_id</code> | <code>str</code> | The externalId of the contact to retrieve the timeline data |
| <code>object_type</code> | <code>str</code> | The objectType of the contact to retrieve the timeline data |
| <code>months_of_past_data</code> | <code>str \| None</code> | The number of past months of data to retrieve the activities<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetContactHistoryByExternalidAndObjectTypeErrorBody](act_on/errors/get_contact_history_by_externalid_and_object_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactHistoryByExternalidAndObjectTypeErrorBody](act_on/errors/get_contact_history_by_externalid_and_object_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_history_by_id(account_id: str, id_: str, *, months_of_past_data: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetContactHistoryByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_contact_history_by_id("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactHistoryByIdErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_contact_history_by_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactHistoryByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>id_</code> | <code>str</code> | The id of the contact to retrieve the timeline data |
| <code>months_of_past_data</code> | <code>str \| None</code> | The number of past months of data to retrieve the activities<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetContactHistoryByIdErrorBody](act_on/errors/get_contact_history_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactHistoryByIdErrorBody](act_on/errors/get_contact_history_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_in_the_act_on_contacts_list_by_cookie_id(account_id: str, cookie_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetContactInTheActOnContactsListByCookieIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_contact_in_the_act_on_contacts_list_by_cookie_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactInTheActOnContactsListByCookieIdErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_contact_in_the_act_on_contacts_list_by_cookie_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactInTheActOnContactsListByCookieIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>cookie_id</code> | <code>str</code> | The cookieId of the contact to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetContactInTheActOnContactsListByCookieIdErrorBody](act_on/errors/get_contact_in_the_act_on_contacts_list_by_cookie_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactInTheActOnContactsListByCookieIdErrorBody](act_on/errors/get_contact_in_the_act_on_contacts_list_by_cookie_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(account_id: str, external_id: str, object_type: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>external_id</code> | <code>str</code> | The externalId of the contact to retrieve |
| <code>object_type</code> | <code>str</code> | The object type of the contact to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody](act_on/errors/get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody](act_on/errors/get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 406, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_in_the_act_on_contacts_list_by_id(account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetContactInTheActOnContactsListByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_contact_in_the_act_on_contacts_list_by_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactInTheActOnContactsListByIdErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_contact_in_the_act_on_contacts_list_by_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactInTheActOnContactsListByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>id_</code> | <code>str</code> | The id of the contact to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetContactInTheActOnContactsListByIdErrorBody](act_on/errors/get_contact_in_the_act_on_contacts_list_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactInTheActOnContactsListByIdErrorBody](act_on/errors/get_contact_in_the_act_on_contacts_list_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 406, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contacts_from_a_segment(account_id: str, segment_id: str, *, page: int | None = 0, page_size: int | None = 50, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetContactsFromASegmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_contacts_from_a_segment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactsFromASegmentErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_contacts_from_a_segment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactsFromASegmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>segment_id</code> | <code>str</code> | The Act-On segment Id for this request |
| <code>page</code> | <code>int \| None</code> | The page number to return<br>**Default**: <code>0</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of results to return per page<br>**Default**: <code>50</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetContactsFromASegmentErrorBody](act_on/errors/get_contacts_from_a_segment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactsFromASegmentErrorBody](act_on/errors/get_contacts_from_a_segment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contacts_from_the_act_on_contacts_list(account_id: str, *, created_after: str | None = None, created_before: str | None = None, page: int | None = 0, page_size: int | None = 50, updated_after: str | None = None, updated_before: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_contacts_from_the_act_on_contacts_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactsFromTheActOnContactsListErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_contacts_from_the_act_on_contacts_list("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactsFromTheActOnContactsListErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>created_after</code> | <code>str \| None</code> | Optional filter for retrieving records created after the specified timestamp in seconds <p>Use Example Value: Unix Timestamp in seconds</p><br>**Default**: <code>None</code> |
| <code>created_before</code> | <code>str \| None</code> | Optional filter for retrieving records created before the specified timestamp in seconds <p>Use Example Value: Unix Timestamp in seconds</p><br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | The page number to retrieve<br>**Default**: <code>0</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of records to retrieve per page<br>**Default**: <code>50</code> |
| <code>updated_after</code> | <code>str \| None</code> | Optional filter for retrieving records updated after the specified timestamp in seconds <p>Use Example Value: Unix Timestamp in seconds</p><br>**Default**: <code>None</code> |
| <code>updated_before</code> | <code>str \| None</code> | Optional filter for retrieving records updated before the specified timestamp in seconds <p>Use Example Value: Unix Timestamp in seconds</p><br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetContactsFromTheActOnContactsListErrorBody](act_on/errors/get_contacts_from_the_act_on_contacts_list_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactsFromTheActOnContactsListErrorBody](act_on/errors/get_contacts_from_the_act_on_contacts_list_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 406, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contacts_from_the_act_on_contacts_list_by_email_address(account_id: str, email_address: str, *, page: int | None = 0, page_size: int | None = 2, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListByEmailAddressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_contacts_from_the_act_on_contacts_list_by_email_address(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactsFromTheActOnContactsListByEmailAddressErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_contacts_from_the_act_on_contacts_list_by_email_address(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactsFromTheActOnContactsListByEmailAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>email_address</code> | <code>str</code> | The email address of the contact to retrieve |
| <code>page</code> | <code>int \| None</code> | The page number to retrieve<br>**Default**: <code>0</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of records to retrieve per page<br>**Default**: <code>2</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetContactsFromTheActOnContactsListByEmailAddressErrorBody](act_on/errors/get_contacts_from_the_act_on_contacts_list_by_email_address_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactsFromTheActOnContactsListByEmailAddressErrorBody](act_on/errors/get_contacts_from_the_act_on_contacts_list_by_email_address_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 406, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned(account_id: str, *, created_after: str | None = None, created_before: str | None = None, page: int | None = 0, page_size: int | None = 50, updated_after: str | None = None, updated_before: str | None = None, body: UclV2ContactByFieldsRequest | UclV2ContactByFieldsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>created_after</code> | <code>str \| None</code> | Optional filter for retrieving records created after the specified timestamp in seconds <p>Use example value: Unix Timestamp in seconds</p><br>**Default**: <code>None</code> |
| <code>created_before</code> | <code>str \| None</code> | Optional filter for retrieving records created before the specified timestamp in seconds<br>**Default**: <code>None</code> |
| <code>page</code> | <code>int \| None</code> | The page number to retrieve<br>**Default**: <code>0</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of records to retrieve per page<br>**Default**: <code>50</code> |
| <code>updated_after</code> | <code>str \| None</code> | Optional filter for retrieving records updated after the specified timestamp in seconds  <p>Use example value: Unix Timestamp in seconds</p><br>**Default**: <code>None</code> |
| <code>updated_before</code> | <code>str \| None</code> | Optional filter for retrieving records updated before the specified timestamp in seconds  <p>Use example value: Unix Timestamp in seconds</p><br>**Default**: <code>None</code> |
| <code>body</code> | <code>[UclV2ContactByFieldsRequest](act_on/models/ucl_v2_contact_by_fields_request.py) \| [UclV2ContactByFieldsRequestDict](act_on/models/ucl_v2_contact_by_fields_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody](act_on/errors/get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody](act_on/errors/get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_import_definition_by_id(account_id: str, import_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetImportDefinitionByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_import_definition_by_id("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImportDefinitionByIdErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_import_definition_by_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImportDefinitionByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>import_definition_id</code> | <code>str</code> | The Id of the import definition to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetImportDefinitionByIdErrorBody](act_on/errors/get_import_definition_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetImportDefinitionByIdErrorBody](act_on/errors/get_import_definition_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 401, 404, 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_import_definitions(account_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetImportDefinitionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_import_definitions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImportDefinitionsErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_import_definitions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImportDefinitionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetImportDefinitionsErrorBody](act_on/errors/get_import_definitions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetImportDefinitionsErrorBody](act_on/errors/get_import_definitions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 401, 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_import_status(account_id: str, import_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UclV2ImportStatusResponse, GetImportStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_import_status("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2ImportStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImportStatusErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_import_status("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2ImportStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetImportStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>import_id</code> | <code>str</code> | The Id of the import to retrieve |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[UclV2ImportStatusResponse](act_on/models/ucl_v2_import_status_response.py), [GetImportStatusErrorBody](act_on/errors/get_import_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UclV2ImportStatusResponse](act_on/models/ucl_v2_import_status_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[GetImportStatusErrorBody](act_on/errors/get_import_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 401, 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_schema(account_id: str, *, skip_hidden: bool | None = True, skip_read_only: bool | None = True, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetSchemaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_schema("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSchemaErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_schema("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSchemaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>skip_hidden</code> | <code>bool \| None</code> | If hidden columns should be included in the response<br>**Default**: <code>True</code> |
| <code>skip_read_only</code> | <code>bool \| None</code> | If read-only columns should be included in the response<br>**Default**: <code>True</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetSchemaErrorBody](act_on/errors/get_schema_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetSchemaErrorBody](act_on/errors/get_schema_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_segment_by_id(account_id: str, segment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetSegmentByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_segment_by_id("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSegmentByIdErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_segment_by_id("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSegmentByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>segment_id</code> | <code>str</code> | The Act-On segment Id for this request |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetSegmentByIdErrorBody](act_on/errors/get_segment_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetSegmentByIdErrorBody](act_on/errors/get_segment_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_segments(account_id: str, *, page: int | None = 0, page_size: int | None = 50, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], GetSegmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `GET` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.get_segments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSegmentsErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.get_segments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSegmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>page</code> | <code>int \| None</code> | The page number to retrieve<br>**Default**: <code>0</code> |
| <code>page_size</code> | <code>int \| None</code> | The number of results to return per page<br>**Default**: <code>50</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [GetSegmentsErrorBody](act_on/errors/get_segments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[GetSegmentsErrorBody](act_on/errors/get_segments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def import_contacts(account_id: int, import_definition_id: int, *, cleanup_import_definition: bool | None = False, body: UclV2ImportContactsRequest | UclV2ImportContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UclV2ImportContactsResponse, ImportContactsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `POST` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.import_contacts(1, 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2ImportContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportContactsErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.import_contacts(1, 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2ImportContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ImportContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>int</code> | accountId |
| <code>import_definition_id</code> | <code>int</code> | The id of the import definition |
| <code>cleanup_import_definition</code> | <code>bool \| None</code> | Whether to delete the import definition after the import<br>**Default**: <code>False</code> |
| <code>body</code> | <code>[UclV2ImportContactsRequest](act_on/models/ucl_v2_import_contacts_request.py) \| [UclV2ImportContactsRequestDict](act_on/models/ucl_v2_import_contacts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[UclV2ImportContactsResponse](act_on/models/ucl_v2_import_contacts_response.py), [ImportContactsErrorBody](act_on/errors/import_contacts_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UclV2ImportContactsResponse](act_on/models/ucl_v2_import_contacts_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[ImportContactsErrorBody](act_on/errors/import_contacts_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[UclV2ImportContacts400ErrorImportContacts](act_on/models/ucl_v2_import_contacts400_error_import_contacts.py)</code> |
| 401, 403, 413, 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_contacts_from_direct_select_segment(account_id: str, segment_id: str, *, body: UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment | UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.remove_contacts_from_direct_select_segment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveContactsFromDirectSelectSegmentErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.remove_contacts_from_direct_select_segment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveContactsFromDirectSelectSegmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>segment_id</code> | <code>str</code> | The Act-On segment Id for this request |
| <code>body</code> | <code>[UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment](act_on/models/ucl_v2_segment_contacts_request_remove_contacts_from_direct_select_segment.py) \| [UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict](act_on/models/ucl_v2_segment_contacts_request_remove_contacts_from_direct_select_segment.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RemoveContactsFromDirectSelectSegmentErrorBody](act_on/errors/remove_contacts_from_direct_select_segment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RemoveContactsFromDirectSelectSegmentErrorBody](act_on/errors/remove_contacts_from_direct_select_segment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_contacts_from_direct_select_segment_by_email(account_id: str, segment_id: str, email: str, *, policy: str = "OLDEST_CONTACT", request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentByEmailErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.remove_contacts_from_direct_select_segment_by_email(
    "some example string", "some example string", "some example string", policy="OLDEST_CONTACT"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveContactsFromDirectSelectSegmentByEmailErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.remove_contacts_from_direct_select_segment_by_email(
    "some example string", "some example string", "some example string", policy="OLDEST_CONTACT"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveContactsFromDirectSelectSegmentByEmailErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>segment_id</code> | <code>str</code> | The Act-On segment Id for this request |
| <code>email</code> | <code>str</code> | The contact email for this request |
| <code>policy</code> | <code>str</code> | The policy for this request<br>**Default**: <code>"OLDEST_CONTACT"</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RemoveContactsFromDirectSelectSegmentByEmailErrorBody](act_on/errors/remove_contacts_from_direct_select_segment_by_email_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RemoveContactsFromDirectSelectSegmentByEmailErrorBody](act_on/errors/remove_contacts_from_direct_select_segment_by_email_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_contacts_from_direct_select_segment_by_external_id(account_id: str, segment_id: str, *, body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `DELETE` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.remove_contacts_from_direct_select_segment_by_external_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.remove_contacts_from_direct_select_segment_by_external_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>segment_id</code> | <code>str</code> | The Act-On segment Id for this request |
| <code>body</code> | <code>[UclV2SegmentExternalIdContactsRequest](act_on/models/ucl_v2_segment_external_id_contacts_request.py) \| [UclV2SegmentExternalIdContactsRequestDict](act_on/models/ucl_v2_segment_external_id_contacts_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody](act_on/errors/remove_contacts_from_direct_select_segment_by_external_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody](act_on/errors/remove_contacts_from_direct_select_segment_by_external_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_api(account_id: int, import_definition_id: int, *, raw_body: str | None = None, filter_: Filter | FilterDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UclV2UclV2ImportContactsResponse, TestApiErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create one or more users for an account. Each user is sent as an element in a JSON array.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.test_api(1, 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2UclV2ImportContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestApiErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.test_api(1, 1)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UclV2UclV2ImportContactsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TestApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>int</code> | Value sent with the request. |
| <code>import_definition_id</code> | <code>int</code> | Value sent with the request. |
| <code>raw_body</code> | <code>str \| None</code> | JSON object with the following required keys: userType, email, firstName, lastName, password.<br>**Default**: <code>None</code> |
| <code>filter_</code> | <code>[Filter](act_on/models/filter.py) \| [FilterDict](act_on/models/filter.py) \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;[UclV2UclV2ImportContactsResponse](act_on/models/ucl_v2_ucl_v2_import_contacts_response.py), [TestApiErrorBody](act_on/errors/test_api_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UclV2UclV2ImportContactsResponse](act_on/models/ucl_v2_ucl_v2_import_contacts_response.py)</code> -- 200

**On `Failure`**: `error` is <code>[TestApiErrorBody](act_on/errors/test_api_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_an_import_definition(account_id: int, import_definition_id: str, *, body: UclV2ImportDefinitionRequestUpdateAnImportDefinition | UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateAnImportDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.update_an_import_definition(1, "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnImportDefinitionErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.update_an_import_definition(1, "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAnImportDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>int</code> | The Act-On account Id for this request |
| <code>import_definition_id</code> | <code>str</code> | The Id of the import definition to update |
| <code>body</code> | <code>[UclV2ImportDefinitionRequestUpdateAnImportDefinition](act_on/models/ucl_v2_import_definition_request_update_an_import_definition.py) \| [UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict](act_on/models/ucl_v2_import_definition_request_update_an_import_definition.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateAnImportDefinitionErrorBody](act_on/errors/update_an_import_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[UpdateAnImportDefinitionErrorBody](act_on/errors/update_an_import_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match(account_id: str, external_id: str, object_type: str, *, upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT, body: UclV2ContactExternalIdExternalIdRequest | UclV2ContactExternalIdExternalIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody
        ...
```

**Async**

```python
result = await async_client.ucl.with_raw_response.update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        # TODO: Handle 'error' of type
        # UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody
        ...
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>external_id</code> | <code>str</code> | The externalId of the contact to update |
| <code>object_type</code> | <code>str</code> | The object type of the contact to update |
| <code>upsert_contact_policy</code> | <code>[UpsertContactPolicyOrStr](act_on/models/enums/upsert_contact_policy.py) \| None</code> | The policy to update the contacts<br>**Default**: <code>UpsertContactPolicy.OLDEST_CONTACT</code> |
| <code>body</code> | <code>[UclV2ContactExternalIdExternalIdRequest](act_on/models/ucl_v2_contact_external_id_external_id_request.py) \| [UclV2ContactExternalIdExternalIdRequestDict](act_on/models/ucl_v2_contact_external_id_external_id_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody](act_on/errors/update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody](act_on/errors/update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 406, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_contact_in_the_act_on_contacts_list_by_id(account_id: str, id_: str, *, body: UclV2ContactIdRequest | UclV2ContactIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateContactInTheActOnContactsListByIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.update_contact_in_the_act_on_contacts_list_by_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContactInTheActOnContactsListByIdErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.update_contact_in_the_act_on_contacts_list_by_id(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContactInTheActOnContactsListByIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>id_</code> | <code>str</code> | The id of the contact to update |
| <code>body</code> | <code>[UclV2ContactIdRequest](act_on/models/ucl_v2_contact_id_request.py) \| [UclV2ContactIdRequestDict](act_on/models/ucl_v2_contact_id_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateContactInTheActOnContactsListByIdErrorBody](act_on/errors/update_contact_in_the_act_on_contacts_list_by_id_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[UpdateContactInTheActOnContactsListByIdErrorBody](act_on/errors/update_contact_in_the_act_on_contacts_list_by_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 404, 406, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_contacts_in_the_act_on_contacts_list_by_email_address(account_id: str, email_address: str, *, upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT, body: UclV2ContactEmailRequest | UclV2ContactEmailRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateContactsInTheActOnContactsListByEmailAddressErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.update_contacts_in_the_act_on_contacts_list_by_email_address(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContactsInTheActOnContactsListByEmailAddressErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.update_contacts_in_the_act_on_contacts_list_by_email_address(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateContactsInTheActOnContactsListByEmailAddressErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>email_address</code> | <code>str</code> | The email address of the contact to update |
| <code>upsert_contact_policy</code> | <code>[UpsertContactPolicyOrStr](act_on/models/enums/upsert_contact_policy.py) \| None</code> | The policy to update the contacts<br>**Default**: <code>UpsertContactPolicy.OLDEST_CONTACT</code> |
| <code>body</code> | <code>[UclV2ContactEmailRequest](act_on/models/ucl_v2_contact_email_request.py) \| [UclV2ContactEmailRequestDict](act_on/models/ucl_v2_contact_email_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateContactsInTheActOnContactsListByEmailAddressErrorBody](act_on/errors/update_contacts_in_the_act_on_contacts_list_by_email_address_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[UpdateContactsInTheActOnContactsListByEmailAddressErrorBody](act_on/errors/update_contacts_in_the_act_on_contacts_list_by_email_address_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 406, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_fielddefinition(account_id: str, field_id: str, *, body: UclV2SchemaFieldRequestUpdateFielddefinition | UclV2SchemaFieldRequestUpdateFielddefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateFielddefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.update_fielddefinition("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFielddefinitionErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.update_fielddefinition("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFielddefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>field_id</code> | <code>str</code> | The fieldId of the field to update |
| <code>body</code> | <code>[UclV2SchemaFieldRequestUpdateFielddefinition](act_on/models/ucl_v2_schema_field_request_update_fielddefinition.py) \| [UclV2SchemaFieldRequestUpdateFielddefinitionDict](act_on/models/ucl_v2_schema_field_request_update_fielddefinition.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateFielddefinitionErrorBody](act_on/errors/update_fielddefinition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[UpdateFielddefinitionErrorBody](act_on/errors/update_fielddefinition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 415, 500 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated(account_id: str, segment_id: str, *, body: UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated | UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Send a `PUT` request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.ucl.with_raw_response.update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody
```

**Async**

```python
result = await async_client.ucl.with_raw_response.update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The Act-On account Id for this request |
| <code>segment_id</code> | <code>str</code> | The Act-On segment Id for this request |
| <code>body</code> | <code>[UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated](act_on/models/ucl_v2_segment_request_update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated.py) \| [UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict](act_on/models/ucl_v2_segment_request_update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody](act_on/errors/update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody](act_on/errors/update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>dict&#91;str, Any&#93;</code> |
| 403, 404, 415 | <code>Any</code> |
| anything unmapped | <code>[RawError](act_on/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## User

> Source: [User](act_on/apis/user.py)

<details>
<summary><code>def create_new_account_user(*, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[list[Api1UserResponse], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create one or more users for an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.create_new_account_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1UserResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.user.with_raw_response.create_new_account_user()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type list[Api1UserResponse]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>raw_body</code> | <code>str \| None</code> | "[{\n\"userType\":\"Marketing\",\n\"email\":\"name3@act-on.net\",\n\"firstName\":\"fName1\",\n\"lastName\":\"Surname1\",\n\"password\":\"pwxxx123\",\n\"title\":\"Marketing Manager\",\n\"phoneNumber\":\"111-111-1111\",\n\"mobileNumber\":\"111-111-1111\",\n\"faxNumber\":\"111-111-1111\",\n\"timeZone\":\"PT\",\n\"sendEmailConfirmation\":\"Y\"\n}\n]"<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;list&#91;[Api1UserResponse](act_on/models/api1_user_response.py)&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>list&#91;[Api1UserResponse](act_on/models/api1_user_response.py)&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_account_user(email: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete one user from an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.delete_account_user("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.user.with_raw_response.delete_account_user("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>email</code> | <code>str</code> | Enter the email address of the user |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_account_users(*, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete one or more users from an account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user.with_raw_response.delete_account_users()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.user.with_raw_response.delete_account_users()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>raw_body</code> | <code>str \| None</code> | "[{\"email\":\"name3@act-on.net\"}]"<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](act_on/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](act_on/core/results.py)&#91;dict&#91;str, Any&#93;, [RawError](act_on/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- 200

**On `Failure`**: `error` is <code>[RawError](act_on/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

