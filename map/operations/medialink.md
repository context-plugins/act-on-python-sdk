<!-- Generated file — do not edit; regenerated with the SDK. -->

# Medialink — operations

Accessor: `client.medialink` · Source: `act_on/apis/medialink.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.medialink.add_a_media_link

- **Route**: `POST /api/1/medialink`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_a_media_link(*, body: Api1MedialinkRequest | Api1MedialinkRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, AddAMediaLinkErrorBody]`
- **Error**: `AddAMediaLinkErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Medialink400ErrorAddAMediaLink` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1MedialinkRequest` | `act_on/models/api1_medialink_request.py` |
| `Api1MedialinkRequestDict` | `act_on/models/api1_medialink_request.py` |
| `AddAMediaLinkErrorBody` | `act_on/errors/add_a_media_link_error.py` |
| `Api1Medialink400ErrorAddAMediaLink` | `act_on/models/api1_medialink400_error_add_a_media_link.py` |

