<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ete — operations

Accessor: `client.ete` · Source: `act_on/apis/ete.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ete.ete_request

- **Route**: `POST /ete/v1/email/{accountid}/{templateid}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def ete_request(accountid: str, templateid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `accountid`, `templateid`
- **Params**: `accountid` — path · `templateid` — path
- **Returns (parsed)**: `EteV1EmailResponse`
- **Returns (raw)**: `ApiResult[EteV1EmailResponse, EteRequestErrorBody]`
- **Error**: `EteRequestErrorBody` — **Case A (typed)**
- **Error arms**: `EteV1EmailResponseEteRequest` [400] · `EteV1Email500ErrorEteRequest` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EteV1EmailResponse` | `act_on/models/ete_v1_email_response.py` |
| `EteRequestErrorBody` | `act_on/errors/ete_request_error.py` |
| `EteV1EmailResponseEteRequest` | `act_on/models/unions/ete_v1_email_response_ete_request.py` |
| `EteV1Email500ErrorEteRequest` | `act_on/models/ete_v1_email500_error_ete_request.py` |

