<!-- Generated file — do not edit; regenerated with the SDK. -->

# Seoreport — operations

Accessor: `client.seoreport` · Source: `act_on/apis/seoreport.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.seoreport.get_a_new_seo_report

- **Route**: `GET /api/1/seoreport`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_a_new_seo_report(*, keyword: str | None = None, url: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `keyword` — query · `url` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

