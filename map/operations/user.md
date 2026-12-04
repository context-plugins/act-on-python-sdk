<!-- Generated file — do not edit; regenerated with the SDK. -->

# User — operations

Accessor: `client.user` · Source: `act_on/apis/user.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.user.create_new_account_user

- **Route**: `POST /api/1/user`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def create_new_account_user(*, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `raw_body` — form field `RAW_BODY`
- **Returns (parsed)**: `list[Api1UserResponse]`
- **Returns (raw)**: `ApiResult[list[Api1UserResponse], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1UserResponse` | `act_on/models/api1_user_response.py` |

### client.user.delete_account_user

- **Route**: `DELETE /api/1/user/{email}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_account_user(email: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `email`
- **Params**: `email` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.user.delete_account_users

- **Route**: `POST /api/1/user/delete`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_account_users(*, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `raw_body` — form field `RAW_BODY`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

