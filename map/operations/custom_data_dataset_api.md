<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomDataDatasetApi — operations

Accessor: `client.custom_data_dataset_api` · Source: `act_on/apis/custom_data_dataset_api.py` · 12 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_data_dataset_api.create_dataset

- **Route**: `POST /v1/{accountId}/data/{objectId}`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def create_dataset(account_id: str, object_id: str, body: CreateDatasetRequestDto | CreateDatasetRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `body`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateDatasetErrorBody]`
- **Error**: `CreateDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateDatasetRequestDto` | `act_on/models/create_dataset_request_dto.py` |
| `CreateDatasetRequestDtoDict` | `act_on/models/create_dataset_request_dto.py` |
| `CreateDatasetErrorBody` | `act_on/errors/create_dataset_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_dataset_api.delete_dataset

- **Route**: `DELETE /v1/{accountId}/data/{objectId}/{identifier}`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def delete_dataset(account_id: str, object_id: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `identifier`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDatasetErrorBody]`
- **Error**: `DeleteDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDatasetErrorBody` | `act_on/errors/delete_dataset_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_dataset_api.delete_ids

- **Route**: `DELETE /v1/{accountId}/data/{objectId}/{identifier}/ids`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def delete_ids(account_id: str, object_id: str, identifier: str, body: DeleteRecordsRequestDto | DeleteRecordsRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `identifier`, `body`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteIdsErrorBody]`
- **Error**: `DeleteIdsErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteRecordsRequestDto` | `act_on/models/delete_records_request_dto.py` |
| `DeleteRecordsRequestDtoDict` | `act_on/models/delete_records_request_dto.py` |
| `DeleteIdsErrorBody` | `act_on/errors/delete_ids_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_dataset_api.describe_dataset

- **Route**: `GET /v1/{accountId}/data/{objectId}/{identifier}`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def describe_dataset(account_id: str, object_id: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `identifier`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `identifier` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DescribeDatasetErrorBody]`
- **Error**: `DescribeDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDatasetErrorBody` | `act_on/errors/describe_dataset_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_dataset_api.get_job_report

- **Route**: `GET /v1/{accountId}/data/report/{jobId}`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def get_job_report(account_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `job_id`
- **Params**: `account_id` — path `accountId` · `job_id` — path `jobId`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetJobReportErrorBody]`
- **Error**: `GetJobReportErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `RawError` [403, 415, anything unmapped]

| Type | Source |
| --- | --- |
| `GetJobReportErrorBody` | `act_on/errors/get_job_report_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_dataset_api.get_job_status

- **Route**: `GET /v1/{accountId}/data/status/{jobId}`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def get_job_status(account_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `job_id`
- **Params**: `account_id` — path `accountId` · `job_id` — path `jobId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetJobStatusErrorBody]`
- **Error**: `GetJobStatusErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetJobStatusErrorBody` | `act_on/errors/get_job_status_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_dataset_api.ingest_file

- **Route**: `POST /v1/{accountId}/data/{objectId}/{identifier}/file`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def ingest_file(account_id: str, object_id: str, identifier: str, file: FileInput, *, ingest_mode: IngestModeOrStr | None = IngestMode.UPSERT, create_new_dataset: bool | None = False, abort_on_invalid_row: bool | None = False, description: str | None = None, file_type: str | None = "csv", request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `identifier`, `file`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `identifier` — path · `ingest_mode` — query `ingestMode` · `create_new_dataset` — query `createNewDataset` · `abort_on_invalid_row` — query `abortOnInvalidRow` · `description` — query · `file_type` — query `fileType` · `file` — multipart file
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], IngestFileErrorBody]`
- **Error**: `IngestFileErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403, 409, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IngestModeOrStr` | `act_on/models/enums/ingest_mode.py` |
| `IngestFileErrorBody` | `act_on/errors/ingest_file_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_dataset_api.ingest_json_stream

- **Route**: `POST /v1/{accountId}/data/{objectId}/{identifier}/json`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def ingest_json_stream(account_id: str, object_id: str, identifier: str, ingest_mode: str, abort_on_invalid_row: bool, *, description: str | None = None, create_new_dataset: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `identifier`, `ingest_mode`, `abort_on_invalid_row`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `identifier` — path · `ingest_mode` — query `ingestMode` · `abort_on_invalid_row` — query `abortOnInvalidRow` · `description` — query · `create_new_dataset` — query `createNewDataset`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], IngestJsonStreamErrorBody]`
- **Error**: `IngestJsonStreamErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403, 409, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IngestJsonStreamErrorBody` | `act_on/errors/ingest_json_stream_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_dataset_api.list_all_datasets

- **Route**: `GET /v1/{accountId}/data/all`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def list_all_datasets(account_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ListAllDatasetsErrorBody]`
- **Error**: `ListAllDatasetsErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAllDatasetsErrorBody` | `act_on/errors/list_all_datasets_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_dataset_api.list_datasets_by_schema_id

- **Route**: `GET /v1/{accountId}/data/{objectId}/all`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def list_datasets_by_schema_id(account_id: str, object_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ListDatasetsBySchemaIdErrorBody]`
- **Error**: `ListDatasetsBySchemaIdErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDatasetsBySchemaIdErrorBody` | `act_on/errors/list_datasets_by_schema_id_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_dataset_api.update_dataset

- **Route**: `POST /v1/{accountId}/data/{objectId}/{identifier}`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def update_dataset(account_id: str, object_id: str, identifier: str, body: UpdateDatasetRequestDto | UpdateDatasetRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `identifier`, `body`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateDatasetErrorBody]`
- **Error**: `UpdateDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403, 404, 409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateDatasetRequestDto` | `act_on/models/update_dataset_request_dto.py` |
| `UpdateDatasetRequestDtoDict` | `act_on/models/update_dataset_request_dto.py` |
| `UpdateDatasetErrorBody` | `act_on/errors/update_dataset_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_dataset_api.validate_file

- **Route**: `POST /v1/{accountId}/data/{objectId}/validate`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def validate_file(account_id: str, object_id: str, file: FileInput, *, file_type: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `file`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `file` — multipart file · `file_type` — multipart field `fileType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ValidateFileErrorBody]`
- **Error**: `ValidateFileErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403, 409, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ValidateFileErrorBody` | `act_on/errors/validate_file_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

