<!-- Generated file — do not edit; regenerated with the SDK. -->

# Token — operations

Accessor: `client.token` · Source: `act_on/apis/token.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.token.grant_type_password

- **Route**: `POST /token?grant_type=password`
- **Server**: `default`
- **Signature**: `def grant_type_password(username: str, password: str, client_id: str, client_secret: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `username`, `password`, `client_id`, `client_secret`
- **Params**: `username` — form field · `password` — form field · `client_id` — form field · `client_secret` — form field
- **Returns (parsed)**: `TokenGrantTypePasswordResponse`
- **Returns (raw)**: `ApiResult[TokenGrantTypePasswordResponse, GrantTypePasswordErrorBody]`
- **Error**: `GrantTypePasswordErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [401, 403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TokenGrantTypePasswordResponse` | `act_on/models/token_grant_type_password_response.py` |
| `GrantTypePasswordErrorBody` | `act_on/errors/grant_type_password_error.py` |

### client.token.grant_type_password_scott

- **Route**: `POST /token`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def grant_type_password_scott(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GrantTypePasswordScottErrorBody]`
- **Error**: `GrantTypePasswordScottErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GrantTypePasswordScottErrorBody` | `act_on/errors/grant_type_password_scott_error.py` |

