<!-- Generated file — do not edit; regenerated with the SDK. -->

# Image — operations

Accessor: `client.image` · Source: `act_on/apis/image.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.image.add_an_image

- **Route**: `POST /api/1/image`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_an_image(*, body: Api1ImageRequest | Api1ImageRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, AddAnImageErrorBody]`
- **Error**: `AddAnImageErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Image400ErrorAddAnImage` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1ImageRequest` | `act_on/models/api1_image_request.py` |
| `Api1ImageRequestDict` | `act_on/models/api1_image_request.py` |
| `AddAnImageErrorBody` | `act_on/errors/add_an_image_error.py` |
| `Api1Image400ErrorAddAnImage` | `act_on/models/api1_image400_error_add_an_image.py` |

### client.image.delete_an_image

- **Route**: `DELETE /api/1/image/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_an_image(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1ImageResponseDeleteAnImage`
- **Returns (raw)**: `ApiResult[Api1ImageResponseDeleteAnImage, DeleteAnImageErrorBody]`
- **Error**: `DeleteAnImageErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Image404ErrorDeleteAnImage` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1ImageResponseDeleteAnImage` | `act_on/models/api1_image_response_delete_an_image.py` |
| `DeleteAnImageErrorBody` | `act_on/errors/delete_an_image_error.py` |
| `Api1Image404ErrorDeleteAnImage` | `act_on/models/api1_image404_error_delete_an_image.py` |

### client.image.get_an_image

- **Route**: `GET /api/1/image/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_an_image(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1ImageResponseGetAnImage`
- **Returns (raw)**: `ApiResult[Api1ImageResponseGetAnImage, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1ImageResponseGetAnImage` | `act_on/models/api1_image_response_get_an_image.py` |

### client.image.get_image_list

- **Route**: `GET /api/1/image`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_image_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[Api1ImageResponse]`
- **Returns (raw)**: `ApiResult[list[Api1ImageResponse], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1ImageResponse` | `act_on/models/api1_image_response.py` |

### client.image.update_an_image

- **Route**: `PUT /api/1/image/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_an_image(id_: str, *, body: Api1ImageRequestUpdateAnImage | Api1ImageRequestUpdateAnImageDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1ImageRequestUpdateAnImage` | `act_on/models/api1_image_request_update_an_image.py` |
| `Api1ImageRequestUpdateAnImageDict` | `act_on/models/api1_image_request_update_an_image.py` |

