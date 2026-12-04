<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomDataQueryApi — operations

Accessor: `client.custom_data_query_api` · Source: `act_on/apis/custom_data_query_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_data_query_api.cache_hydration_preflight

- **Route**: `POST /v1/{accountId}/query/joinWithOtherPreflight`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def cache_hydration_preflight(account_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CacheHydrationPreflightErrorBody]`
- **Error**: `CacheHydrationPreflightErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CacheHydrationPreflightErrorBody` | `act_on/errors/cache_hydration_preflight_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_query_api.internal_query_data

- **Route**: `POST /v1/{accountId}/query/{objectId}/{datasetId}/joinWithOtherInternal`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def internal_query_data(account_id: str, object_id: str, dataset_id: str, body: DataQueryRequestDto | DataQueryRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `dataset_id`, `body`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `dataset_id` — path `datasetId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], InternalQueryDataErrorBody]`
- **Error**: `InternalQueryDataErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataQueryRequestDto` | `act_on/models/data_query_request_dto.py` |
| `DataQueryRequestDtoDict` | `act_on/models/data_query_request_dto.py` |
| `InternalQueryDataErrorBody` | `act_on/errors/internal_query_data_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_query_api.query_data

- **Route**: `POST /v1/{accountId}/query/{objectId}/{datasetId}/joinWithOther`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def query_data(account_id: str, object_id: str, dataset_id: str, body: DataQueryRequestDto | DataQueryRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `dataset_id`, `body`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `dataset_id` — path `datasetId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], QueryDataErrorBody]`
- **Error**: `QueryDataErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DataQueryRequestDto` | `act_on/models/data_query_request_dto.py` |
| `DataQueryRequestDtoDict` | `act_on/models/data_query_request_dto.py` |
| `QueryDataErrorBody` | `act_on/errors/query_data_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

