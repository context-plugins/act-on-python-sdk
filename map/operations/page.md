<!-- Generated file — do not edit; regenerated with the SDK. -->

# Page — operations

Accessor: `client.page` · Source: `act_on/apis/page.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.page.delete_landing_page

- **Route**: `DELETE /api/1/page/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_landing_page(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.page.get_landing_page

- **Route**: `GET /api/1/page/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_landing_page(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.page.get_landing_page_list

- **Route**: `GET /api/1/page`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_landing_page_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[Api1PageResponse]`
- **Returns (raw)**: `ApiResult[list[Api1PageResponse], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1PageResponse` | `act_on/models/api1_page_response.py` |

### client.page.get_landing_page_report

- **Route**: `GET /api/1/page/{id}/report`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_landing_page_report(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1PageReportResponse`
- **Returns (raw)**: `ApiResult[Api1PageReportResponse, GetLandingPageReportErrorBody]`
- **Error**: `GetLandingPageReportErrorBody` — **Case A (typed)**
- **Error arms**: `Api1PageReport400ErrorGetLandingPageReport` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1PageReportResponse` | `act_on/models/api1_page_report_response.py` |
| `GetLandingPageReportErrorBody` | `act_on/errors/get_landing_page_report_error.py` |
| `Api1PageReport400ErrorGetLandingPageReport` | `act_on/models/api1_page_report400_error_get_landing_page_report.py` |

### client.page.get_landing_page_urls

- **Route**: `GET /api/1/page/{id}/urls`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_landing_page_urls(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

