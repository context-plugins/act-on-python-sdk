<!-- Generated file — do not edit; regenerated with the SDK. -->

# Media — operations

Accessor: `client.media` · Source: `act_on/apis/media.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.media.add_a_media_file

- **Route**: `POST /api/1/media`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_a_media_file(*, body: Api1MediaRequestAddAMediaFile | Api1MediaRequestAddAMediaFileDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Api1MediaResponseWithStatus`
- **Returns (raw)**: `ApiResult[Api1MediaResponseWithStatus, AddAMediaFileErrorBody]`
- **Error**: `AddAMediaFileErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Media403ErrorAddAMediaFile` [403] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1MediaRequestAddAMediaFile` | `act_on/models/api1_media_request_add_a_media_file.py` |
| `Api1MediaRequestAddAMediaFileDict` | `act_on/models/api1_media_request_add_a_media_file.py` |
| `Api1MediaResponseWithStatus` | `act_on/models/api1_media_response_with_status.py` |
| `AddAMediaFileErrorBody` | `act_on/errors/add_a_media_file_error.py` |
| `Api1Media403ErrorAddAMediaFile` | `act_on/models/api1_media403_error_add_a_media_file.py` |

### client.media.delete_a_media_object

- **Route**: `DELETE /api/1/media/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_a_media_object(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1MediaResponseDeleteAMediaObject`
- **Returns (raw)**: `ApiResult[Api1MediaResponseDeleteAMediaObject, DeleteAMediaObjectErrorBody]`
- **Error**: `DeleteAMediaObjectErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Media404ErrorDeleteAMediaObject` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1MediaResponseDeleteAMediaObject` | `act_on/models/api1_media_response_delete_a_media_object.py` |
| `DeleteAMediaObjectErrorBody` | `act_on/errors/delete_a_media_object_error.py` |
| `Api1Media404ErrorDeleteAMediaObject` | `act_on/models/api1_media404_error_delete_a_media_object.py` |

### client.media.get_a_media_timeline_report

- **Route**: `GET /api/1/media/{id}/report/timeline`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_a_media_timeline_report(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `list[Api1MediaReportTimelineResponse]`
- **Returns (raw)**: `ApiResult[list[Api1MediaReportTimelineResponse], GetAMediaTimelineReportErrorBody]`
- **Error**: `GetAMediaTimelineReportErrorBody` — **Case A (typed)**
- **Error arms**: `Api1MediaReportTimeline400ErrorGetAMediaTimelineReport` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1MediaReportTimelineResponse` | `act_on/models/api1_media_report_timeline_response.py` |
| `GetAMediaTimelineReportErrorBody` | `act_on/errors/get_a_media_timeline_report_error.py` |
| `Api1MediaReportTimeline400ErrorGetAMediaTimelineReport` | `act_on/models/api1_media_report_timeline400_error_get_a_media_timeline_report.py` |

### client.media.get_a_media_view_report

- **Route**: `GET /api/1/media/{id}/report/views`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_a_media_view_report(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `list[Api1MediaReportViewsResponse]`
- **Returns (raw)**: `ApiResult[list[Api1MediaReportViewsResponse], GetAMediaViewReportErrorBody]`
- **Error**: `GetAMediaViewReportErrorBody` — **Case A (typed)**
- **Error arms**: `Api1MediaReportViews400ErrorGetAMediaViewReport` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1MediaReportViewsResponse` | `act_on/models/api1_media_report_views_response.py` |
| `GetAMediaViewReportErrorBody` | `act_on/errors/get_a_media_view_report_error.py` |
| `Api1MediaReportViews400ErrorGetAMediaViewReport` | `act_on/models/api1_media_report_views400_error_get_a_media_view_report.py` |

### client.media.get_media_file

- **Route**: `GET /api/1/media/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_media_file(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1MediaResponseGetMediaFile`
- **Returns (raw)**: `ApiResult[Api1MediaResponseGetMediaFile, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1MediaResponseGetMediaFile` | `act_on/models/api1_media_response_get_media_file.py` |

### client.media.get_media_list

- **Route**: `GET /api/1/media/`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_media_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[Api1MediaResponse]`
- **Returns (raw)**: `ApiResult[list[Api1MediaResponse], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1MediaResponse` | `act_on/models/api1_media_response.py` |

### client.media.get_media_message_report

- **Route**: `GET /api/1/media/{id}/report/messages`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_media_message_report(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.media.get_media_report

- **Route**: `GET /api/1/media/{id}/report/`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_media_report(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Api1MediaReportResponse`
- **Returns (raw)**: `ApiResult[Api1MediaReportResponse, GetMediaReportErrorBody]`
- **Error**: `GetMediaReportErrorBody` — **Case A (typed)**
- **Error arms**: `Api1MediaReport400ErrorGetMediaReport` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1MediaReportResponse` | `act_on/models/api1_media_report_response.py` |
| `GetMediaReportErrorBody` | `act_on/errors/get_media_report_error.py` |
| `Api1MediaReport400ErrorGetMediaReport` | `act_on/models/api1_media_report400_error_get_media_report.py` |

### client.media.update_media_file

- **Route**: `PUT /api/1/media/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_media_file(id_: str, *, body: Api1MediaRequest | Api1MediaRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Api1MediaResponseWithStatus`
- **Returns (raw)**: `ApiResult[Api1MediaResponseWithStatus, UpdateMediaFileErrorBody]`
- **Error**: `UpdateMediaFileErrorBody` — **Case A (typed)**
- **Error arms**: `Api1Media400ErrorUpdateMediaFile` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1MediaRequest` | `act_on/models/api1_media_request.py` |
| `Api1MediaRequestDict` | `act_on/models/api1_media_request.py` |
| `Api1MediaResponseWithStatus` | `act_on/models/api1_media_response_with_status.py` |
| `UpdateMediaFileErrorBody` | `act_on/errors/update_media_file_error.py` |
| `Api1Media400ErrorUpdateMediaFile` | `act_on/models/api1_media400_error_update_media_file.py` |

