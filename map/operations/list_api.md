<!-- Generated file — do not edit; regenerated with the SDK. -->

# ListApi — operations

Accessor: `client.list_api` · Source: `act_on/apis/list_api.py` · 21 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.list_api.add_a_contact

- **Route**: `POST /api/1/list/{listid}/record`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_a_contact(listid: str, *, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `listid`
- **Params**: `listid` — path · `raw_body` — form field `RAW_BODY`
- **Returns (parsed)**: `Api1ListRecordResponseAddAContact`
- **Returns (raw)**: `ApiResult[Api1ListRecordResponseAddAContact, AddAContactErrorBody]`
- **Error**: `AddAContactErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1ListRecordResponseAddAContact` | `act_on/models/api1_list_record_response_add_a_contact.py` |
| `AddAContactErrorBody` | `act_on/errors/add_a_contact_error.py` |

### client.list_api.create_a_new_list

- **Route**: `POST /api/1/list`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def create_a_new_list(*, body: Api1ListRequest | Api1ListRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1ListRequest` | `act_on/models/api1_list_request.py` |
| `Api1ListRequestDict` | `act_on/models/api1_list_request.py` |

### client.list_api.delete_a_contact

- **Route**: `DELETE /api/1/list/{listid}/record/{recordid}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_a_contact(listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `listid`, `recordid`
- **Params**: `listid` — path · `recordid` — path
- **Returns (parsed)**: `Api1ListRecordResponse`
- **Returns (raw)**: `ApiResult[Api1ListRecordResponse, DeleteAContactErrorBody]`
- **Error**: `DeleteAContactErrorBody` — **Case A (typed)**
- **Error arms**: `Api1ListRecord400ErrorModel` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1ListRecordResponse` | `act_on/models/api1_list_record_response.py` |
| `DeleteAContactErrorBody` | `act_on/errors/delete_a_contact_error.py` |
| `Api1ListRecord400ErrorModel` | `act_on/models/api1_list_record400_error_model.py` |

### client.list_api.delete_a_list

- **Route**: `DELETE /api/1/list/{listid}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_a_list(listid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `listid`
- **Params**: `listid` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.list_api.delete_records_from_a_list

- **Route**: `DELETE /api/1/list/{listid}/record`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_records_from_a_list(listid: str, *, contactids: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `listid`
- **Params**: `listid` — path · `contactids` — query
- **Returns (parsed)**: `Api1ListRecordResponseDeleteRecordsFromAList`
- **Returns (raw)**: `ApiResult[Api1ListRecordResponseDeleteRecordsFromAList, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1ListRecordResponseDeleteRecordsFromAList` | `act_on/models/api1_list_record_response_delete_records_from_a_list.py` |

### client.list_api.download_list

- **Route**: `GET /api/1/list/{listid}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def download_list(listid: str, *, count: int | None = None, offset: int | None = 0, modbefore: str | None = None, modafter: str | None = None, createdbefore: str | None = None, createdafter: str | None = None, fields: str | None = None, datequalifiers: str | None = None, responseformat: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `listid`
- **Params**: `listid` — path · `count` — query · `offset` — query · `modbefore` — query · `modafter` — query · `createdbefore` — query · `createdafter` — query · `fields` — query · `datequalifiers` — query · `responseformat` — query
- **Returns (parsed)**: `Api1ListResponse`
- **Returns (raw)**: `ApiResult[Api1ListResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1ListResponse` | `act_on/models/api1_list_response.py` |

### client.list_api.get_contact_from_list_based_on_cookie_id_or_e_mail

- **Route**: `GET /api/1/list/lookup/{listid}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contact_from_list_based_on_cookie_id_or_e_mail(listid: str, *, email: str | None = None, cookieid: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `listid`
- **Params**: `listid` — path · `email` — query · `cookieid` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetContactFromListBasedOnCookieIdOrEMailErrorBody]`
- **Error**: `GetContactFromListBasedOnCookieIdOrEMailErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactFromListBasedOnCookieIdOrEMailErrorBody` | `act_on/errors/get_contact_from_list_based_on_cookie_id_or_e_mail_error.py` |

### client.list_api.get_contact_history_and_score

- **Route**: `GET /api/1/list/{listid}/record/{recordid}/facts`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contact_history_and_score(listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `listid`, `recordid`
- **Params**: `listid` — path · `recordid` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.list_api.get_contact_record

- **Route**: `GET /api/1/list/{listid}/record/{recordid}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contact_record(listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `listid`, `recordid`
- **Params**: `listid` — path · `recordid` — path
- **Returns (parsed)**: `list[str]`
- **Returns (raw)**: `ApiResult[list[str], GetContactRecordErrorBody]`
- **Error**: `GetContactRecordErrorBody` — **Case A (typed)**
- **Error arms**: `Api1ListRecord400ErrorModel` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactRecordErrorBody` | `act_on/errors/get_contact_record_error.py` |
| `Api1ListRecord400ErrorModel` | `act_on/models/api1_list_record400_error_model.py` |

### client.list_api.get_contact_record_id_based_on_cookie_value

- **Route**: `GET /api/1/list/lookup`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contact_record_id_based_on_cookie_value(*, cookie: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `cookie` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.list_api.get_hard_bounce_list

- **Route**: `GET /api/1/list/hardbounce`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_hard_bounce_list(*, count: str | None = None, offset: str | None = "0", createdbefore: str | None = None, createdafter: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `count` — query · `offset` — query · `createdbefore` — query · `createdafter` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.list_api.get_list_of_act_on_assets

- **Route**: `GET /api/1/list`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_list_of_act_on_assets(*, listingtype: str | None = None, count: int | None = None, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `listingtype` — query · `count` — query · `offset` — query
- **Returns (parsed)**: `Any`
- **Returns (raw)**: `ApiResult[Any, RawError]`
- **Error**: `RawError` — **Case B**

### client.list_api.get_list_upload_status

- **Route**: `GET /api/1/list/{jobid}/status`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_list_upload_status(jobid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `jobid`
- **Params**: `jobid` — path
- **Returns (parsed)**: `Api1ListStatusResponse`
- **Returns (raw)**: `ApiResult[Api1ListStatusResponse, GetListUploadStatusErrorBody]`
- **Error**: `GetListUploadStatusErrorBody` — **Case A (typed)**
- **Error arms**: `Api1ListStatus400ErrorGetListUploadStatus` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1ListStatusResponse` | `act_on/models/unions/api1_list_status_response.py` |
| `GetListUploadStatusErrorBody` | `act_on/errors/get_list_upload_status_error.py` |
| `Api1ListStatus400ErrorGetListUploadStatus` | `act_on/models/api1_list_status400_error_get_list_upload_status.py` |

### client.list_api.get_opt_out_list

- **Route**: `GET /api/1/list/optout`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_opt_out_list(*, count: int | None = None, offset: int | None = 0, createdbefore: str | None = None, createdafter: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `count` — query · `offset` — query · `createdbefore` — query · `createdafter` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.list_api.get_rejected_records_from_an_upload

- **Route**: `GET /api/1/list/rejectedUploadRecords`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_rejected_records_from_an_upload(*, filename: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filename` — query
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRejectedRecordsFromAnUploadErrorBody]`
- **Error**: `GetRejectedRecordsFromAnUploadErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRejectedRecordsFromAnUploadErrorBody` | `act_on/errors/get_rejected_records_from_an_upload_error.py` |

### client.list_api.get_spam_complaint_list

- **Route**: `GET /api/1/list/spamcomplaint`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_spam_complaint_list(*, count: int | None = None, offset: int | None = 0, createdbefore: str | None = None, createdafter: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `count` — query · `offset` — query · `createdbefore` — query · `createdafter` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.list_api.remove_opt_outs_1

- **Route**: `PUT /api/1/list/optin`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def remove_opt_outs_1(*, body: Api1ListOptinRequest | Api1ListOptinRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1ListOptinRequest` | `act_on/models/api1_list_optin_request.py` |
| `Api1ListOptinRequestDict` | `act_on/models/api1_list_optin_request.py` |

### client.list_api.update_a_contact_by_record_id

- **Route**: `PUT /api/1/list/{listid}/record/{recordid}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_a_contact_by_record_id(listid: str, recordid: str, *, returncontact: str | None = None, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `listid`, `recordid`
- **Params**: `listid` — path · `recordid` — path · `returncontact` — query · `raw_body` — form field `RAW_BODY`
- **Returns (parsed)**: `Api1ListRecordResponse`
- **Returns (raw)**: `ApiResult[Api1ListRecordResponse, UpdateAContactByRecordIdErrorBody]`
- **Error**: `UpdateAContactByRecordIdErrorBody` — **Case A (typed)**
- **Error arms**: `Api1ListRecord400ErrorModel` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1ListRecordResponse` | `act_on/models/api1_list_record_response.py` |
| `UpdateAContactByRecordIdErrorBody` | `act_on/errors/update_a_contact_by_record_id_error.py` |
| `Api1ListRecord400ErrorModel` | `act_on/models/api1_list_record400_error_model.py` |

### client.list_api.update_optout_list

- **Route**: `PUT /api/1/list/optout`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_optout_list(*, body: Api1ListOptoutRequest | Api1ListOptoutRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Api1ListOptoutRequest` | `act_on/models/api1_list_optout_request.py` |
| `Api1ListOptoutRequestDict` | `act_on/models/api1_list_optout_request.py` |

### client.list_api.update_or_merge_a_list

- **Route**: `PUT /api/1/list/{listid}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_or_merge_a_list(listid: str, *, body: Api1ListRequestUpdateOrMergeAList | Api1ListRequestUpdateOrMergeAListDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `listid`
- **Params**: `listid` — path · `body` — JSON body
- **Returns (parsed)**: `Api1ListResponseUpdateOrMergeAList`
- **Returns (raw)**: `ApiResult[Api1ListResponseUpdateOrMergeAList, UpdateOrMergeAListErrorBody]`
- **Error**: `UpdateOrMergeAListErrorBody` — **Case A (typed)**
- **Error arms**: `Api1ListResponseUpdateOrMergeAListOneOf` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Api1ListRequestUpdateOrMergeAList` | `act_on/models/api1_list_request_update_or_merge_a_list.py` |
| `Api1ListRequestUpdateOrMergeAListDict` | `act_on/models/api1_list_request_update_or_merge_a_list.py` |
| `Api1ListResponseUpdateOrMergeAList` | `act_on/models/api1_list_response_update_or_merge_a_list.py` |
| `UpdateOrMergeAListErrorBody` | `act_on/errors/update_or_merge_a_list_error.py` |
| `Api1ListResponseUpdateOrMergeAListOneOf` | `act_on/models/unions/api1_list_response_update_or_merge_a_list_one_of.py` |

### client.list_api.upsert_a_contact_record_by_email

- **Route**: `PUT /api/1/list/{listid}/record`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def upsert_a_contact_record_by_email(listid: str, *, email: str | None = None, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `listid`
- **Params**: `listid` — path · `email` — query · `raw_body` — form field `RAW_BODY`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

