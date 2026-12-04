<!-- Generated file — do not edit; regenerated with the SDK. -->

# Header — operations

Accessor: `client.header` · Source: `act_on/apis/header.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.header.add_a_header

- **Route**: `POST /api/1/header/`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_a_header(*, body: Api1HeaderRequestAddAHeader | Api1HeaderRequestAddAHeaderDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1HeaderRequestAddAHeader` | `act_on/models/api1_header_request_add_a_header.py` |
| `Api1HeaderRequestAddAHeaderDict` | `act_on/models/api1_header_request_add_a_header.py` |

### client.header.delete_a_header

- **Route**: `DELETE /api/1/header/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_a_header(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.header.get_a_header

- **Route**: `GET /api/1/header/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_a_header(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.header.get_header_list

- **Route**: `GET /api/1/header`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_header_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.header.update_a_header

- **Route**: `PUT /api/1/header/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_a_header(id_: str, *, body: Api1HeaderRequest | Api1HeaderRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1HeaderRequest` | `act_on/models/api1_header_request.py` |
| `Api1HeaderRequestDict` | `act_on/models/api1_header_request.py` |

