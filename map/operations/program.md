<!-- Generated file — do not edit; regenerated with the SDK. -->

# Program — operations

Accessor: `client.program` · Source: `act_on/apis/program.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.program.get_list_of_programs

- **Route**: `GET /api/1/program`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_list_of_programs(*, type_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `type_` — query `type`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

