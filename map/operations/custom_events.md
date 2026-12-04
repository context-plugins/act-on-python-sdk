<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomEvents — operations

Accessor: `client.custom_events` · Source: `act_on/apis/custom_events.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.custom_events.get_upload_custom_event_status

- **Route**: `GET /api/1/customevents/{id}/status`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_upload_custom_event_status(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.custom_events.upload_custom_events

- **Route**: `POST /api/1/customevents`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def upload_custom_events(*, body: Api1CustomeventsRequest | Api1CustomeventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1CustomeventsRequest` | `act_on/models/api1_customevents_request.py` |
| `Api1CustomeventsRequestDict` | `act_on/models/api1_customevents_request.py` |

