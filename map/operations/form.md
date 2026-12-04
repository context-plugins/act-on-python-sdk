<!-- Generated file — do not edit; regenerated with the SDK. -->

# Form — operations

Accessor: `client.form` · Source: `act_on/apis/form.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.form.get_classic_form_urls

- **Route**: `GET /api/1/form/{id}/urls`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_classic_form_urls(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.form.get_form_list

- **Route**: `GET /api/1/form`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_form_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[Api1FormResponse]`
- **Returns (raw)**: `ApiResult[list[Api1FormResponse], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1FormResponse` | `act_on/models/api1_form_response.py` |

### client.form.get_form_report

- **Route**: `GET /api/1/form/{id}/report`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_form_report(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1FormReportResponse`
- **Returns (raw)**: `ApiResult[Api1FormReportResponse, GetFormReportErrorBody]`
- **Error**: `GetFormReportErrorBody` — **Case A (typed)**
- **Error arms**: `Api1FormReport400ErrorGetFormReport` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1FormReportResponse` | `act_on/models/api1_form_report_response.py` |
| `GetFormReportErrorBody` | `act_on/errors/get_form_report_error.py` |
| `Api1FormReport400ErrorGetFormReport` | `act_on/models/api1_form_report400_error_get_form_report.py` |

