<!-- Generated file — do not edit; regenerated with the SDK. -->

# Logo — operations

Accessor: `client.logo` · Source: `act_on/apis/logo.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.logo.add_a_logo

- **Route**: `POST /api/1/logo`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_a_logo(*, body: Api1LogoRequest | Api1LogoRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Api1LogoResponseWithStatus`
- **Returns (raw)**: `ApiResult[Api1LogoResponseWithStatus, AddALogoErrorBody]`
- **Error**: `AddALogoErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Logo400ErrorModel` [400] · `Api1Logo422ErrorAddALogo` [422] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1LogoRequest` | `act_on/models/api1_logo_request.py` |
| `Api1LogoRequestDict` | `act_on/models/api1_logo_request.py` |
| `Api1LogoResponseWithStatus` | `act_on/models/api1_logo_response_with_status.py` |
| `AddALogoErrorBody` | `act_on/errors/add_a_logo_error.py` |
| `Api1Logo400ErrorModel` | `act_on/models/api1_logo400_error_model.py` |
| `Api1Logo422ErrorAddALogo` | `act_on/models/api1_logo422_error_add_a_logo.py` |

### client.logo.delete_a_logo

- **Route**: `DELETE /api/1/logo/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_a_logo(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1LogoResponseDeleteALogo`
- **Returns (raw)**: `ApiResult[Api1LogoResponseDeleteALogo, DeleteALogoErrorBody]`
- **Error**: `DeleteALogoErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Logo404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1LogoResponseDeleteALogo` | `act_on/models/api1_logo_response_delete_a_logo.py` |
| `DeleteALogoErrorBody` | `act_on/errors/delete_a_logo_error.py` |
| `Api1Logo404ErrorModel` | `act_on/models/api1_logo404_error_model.py` |

### client.logo.get_a_logo

- **Route**: `GET /api/1/logo/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_a_logo(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1LogoResponseGetALogo`
- **Returns (raw)**: `ApiResult[Api1LogoResponseGetALogo, GetALogoErrorBody]`
- **Error**: `GetALogoErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Logo404ErrorModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1LogoResponseGetALogo` | `act_on/models/api1_logo_response_get_a_logo.py` |
| `GetALogoErrorBody` | `act_on/errors/get_a_logo_error.py` |
| `Api1Logo404ErrorModel` | `act_on/models/api1_logo404_error_model.py` |

### client.logo.get_logo_list

- **Route**: `GET /api/1/logo`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_logo_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `Api1LogoResponse`
- **Returns (raw)**: `ApiResult[Api1LogoResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1LogoResponse` | `act_on/models/api1_logo_response.py` |

### client.logo.update_a_logo

- **Route**: `PUT /api/1/logo/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_a_logo(id_: str, *, body: Api1LogoRequestUpdateALogo | Api1LogoRequestUpdateALogoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Api1LogoResponseWithStatus`
- **Returns (raw)**: `ApiResult[Api1LogoResponseWithStatus, UpdateALogoErrorBody]`
- **Error**: `UpdateALogoErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Logo400ErrorModel` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1LogoRequestUpdateALogo` | `act_on/models/api1_logo_request_update_a_logo.py` |
| `Api1LogoRequestUpdateALogoDict` | `act_on/models/api1_logo_request_update_a_logo.py` |
| `Api1LogoResponseWithStatus` | `act_on/models/api1_logo_response_with_status.py` |
| `UpdateALogoErrorBody` | `act_on/errors/update_a_logo_error.py` |
| `Api1Logo400ErrorModel` | `act_on/models/api1_logo400_error_model.py` |

