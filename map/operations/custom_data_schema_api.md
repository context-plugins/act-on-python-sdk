<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomDataSchemaApi — operations

Accessor: `client.custom_data_schema_api` · Source: `act_on/apis/custom_data_schema_api.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_data_schema_api.add_fields

- **Route**: `POST /v1/{accountId}/schema/{objectId}/field`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def add_fields(account_id: str, object_id: str, body: list[FieldDefinitionDto | FieldDefinitionDtoDict], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `body`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AddFieldsErrorBody]`
- **Error**: `AddFieldsErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldDefinitionDto` | `act_on/models/field_definition_dto.py` |
| `FieldDefinitionDtoDict` | `act_on/models/field_definition_dto.py` |
| `AddFieldsErrorBody` | `act_on/errors/add_fields_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_schema_api.create_schema

- **Route**: `POST /v1/{accountId}/schema`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def create_schema(account_id: str, body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict, *, dry_run: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `body`
- **Params**: `account_id` — path `accountId` · `dry_run` — query `dryRun` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CreateSchemaErrorBody]`
- **Error**: `CreateSchemaErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [403, 409, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateSchemaRequestDto` | `act_on/models/create_schema_request_dto.py` |
| `CreateSchemaRequestDtoDict` | `act_on/models/create_schema_request_dto.py` |
| `CreateSchemaErrorBody` | `act_on/errors/create_schema_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_schema_api.delete_all_schemas

- **Route**: `DELETE /v1/{accountId}/schema/all`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def delete_all_schemas(account_id: str, *, hard: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId` · `hard` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAllSchemasErrorBody]`
- **Error**: `DeleteAllSchemasErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAllSchemasErrorBody` | `act_on/errors/delete_all_schemas_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_schema_api.delete_fields

- **Route**: `DELETE /v1/{accountId}/schema/{objectId}/field`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def delete_fields(account_id: str, object_id: str, body: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `body`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFieldsErrorBody]`
- **Error**: `DeleteFieldsErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFieldsErrorBody` | `act_on/errors/delete_fields_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_schema_api.delete_schema

- **Route**: `DELETE /v1/{accountId}/schema/{objectId}`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def delete_schema(account_id: str, object_id: str, *, hard: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `hard` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSchemaErrorBody]`
- **Error**: `DeleteSchemaErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSchemaErrorBody` | `act_on/errors/delete_schema_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_schema_api.get_all_schemas

- **Route**: `GET /v1/{accountId}/schema/all`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def get_all_schemas(account_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetAllSchemasErrorBody]`
- **Error**: `GetAllSchemasErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAllSchemasErrorBody` | `act_on/errors/get_all_schemas_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_schema_api.get_schema

- **Route**: `GET /v1/{accountId}/schema/{objectId}`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def get_schema(account_id: str, object_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetSchemaApiErrorBody]`
- **Error**: `GetSchemaApiErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSchemaApiErrorBody` | `act_on/errors/get_schema_api_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_schema_api.update_fields

- **Route**: `PUT /v1/{accountId}/schema/{objectId}/field`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def update_fields(account_id: str, object_id: str, body: list[FieldDefinitionDto | FieldDefinitionDtoDict], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `body`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateFieldsErrorBody]`
- **Error**: `UpdateFieldsErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FieldDefinitionDto` | `act_on/models/field_definition_dto.py` |
| `FieldDefinitionDtoDict` | `act_on/models/field_definition_dto.py` |
| `UpdateFieldsErrorBody` | `act_on/errors/update_fields_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

### client.custom_data_schema_api.update_schema

- **Route**: `PUT /v1/{accountId}/schema/{objectId}`
- **Auth**: `bearer_auth`
- **Server**: `default_custom_objects_service_custom_data_dataset_api`
- **Signature**: `def update_schema(account_id: str, object_id: str, body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `object_id`, `body`
- **Params**: `account_id` — path `accountId` · `object_id` — path `objectId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateSchemaErrorBody]`
- **Error**: `UpdateSchemaErrorBody` — **Case A (typed)**
- **Error arms**: `HttpErrorResponse` [400, 401, 500] · `dict[str, Any]` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateSchemaRequestDto` | `act_on/models/create_schema_request_dto.py` |
| `CreateSchemaRequestDtoDict` | `act_on/models/create_schema_request_dto.py` |
| `UpdateSchemaErrorBody` | `act_on/errors/update_schema_error.py` |
| `HttpErrorResponse` | `act_on/models/http_error_response.py` |

