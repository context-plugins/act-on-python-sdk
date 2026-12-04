<!-- Generated file — do not edit; regenerated with the SDK. -->

# Footer — operations

Accessor: `client.footer` · Source: `act_on/apis/footer.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.footer.add_a_new_footer

- **Route**: `POST /api/1/footer/`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_a_new_footer(*, body: Api1FooterRequestAddANewFooter | Api1FooterRequestAddANewFooterDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1FooterRequestAddANewFooter` | `act_on/models/api1_footer_request_add_a_new_footer.py` |
| `Api1FooterRequestAddANewFooterDict` | `act_on/models/api1_footer_request_add_a_new_footer.py` |

### client.footer.delete_a_footer

- **Route**: `DELETE /api/1/footer/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_a_footer(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.footer.get_a_footer

- **Route**: `GET /api/1/footer/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_a_footer(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.footer.get_footer_list

- **Route**: `GET /api/1/footer`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_footer_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.footer.update_a_footer

- **Route**: `PUT /api/1/footer/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_a_footer(id_: str, *, body: Api1FooterRequest | Api1FooterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1FooterRequest` | `act_on/models/api1_footer_request.py` |
| `Api1FooterRequestDict` | `act_on/models/api1_footer_request.py` |

