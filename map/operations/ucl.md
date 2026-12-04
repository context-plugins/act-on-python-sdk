<!-- Generated file — do not edit; regenerated with the SDK. -->

# Ucl — operations

Accessor: `client.ucl` · Source: `act_on/apis/ucl.py` · 46 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ucl.add_a_single_contact_to_the_act_on_contacts_list

- **Route**: `POST /ucl/v2/{accountId}/contact/`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_a_single_contact_to_the_act_on_contacts_list(account_id: str, create_contact_method: CreateContactMethodOrStr, *, body: UclV2ContactRequest | UclV2ContactRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `create_contact_method`
- **Params**: `account_id` — path `accountId` · `create_contact_method` — query `createContactMethod` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AddASingleContactToTheActOnContactsListErrorBody]`
- **Error**: `AddASingleContactToTheActOnContactsListErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [406, 409, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateContactMethodOrStr` | `act_on/models/enums/create_contact_method.py` |
| `UclV2ContactRequest` | `act_on/models/ucl_v2_contact_request.py` |
| `UclV2ContactRequestDict` | `act_on/models/ucl_v2_contact_request.py` |
| `AddASingleContactToTheActOnContactsListErrorBody` | `act_on/errors/add_a_single_contact_to_the_act_on_contacts_list_error.py` |

### client.ucl.add_contacts_to_a_direct_select_segment

- **Route**: `PUT /ucl/v2/{accountId}/segment/{segmentId}/contacts`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_contacts_to_a_direct_select_segment(account_id: str, segment_id: str, *, body: UclV2SegmentContactsRequest | UclV2SegmentContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `segment_id`
- **Params**: `account_id` — path `accountId` · `segment_id` — path `segmentId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AddContactsToADirectSelectSegmentErrorBody]`
- **Error**: `AddContactsToADirectSelectSegmentErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2SegmentContactsRequest` | `act_on/models/ucl_v2_segment_contacts_request.py` |
| `UclV2SegmentContactsRequestDict` | `act_on/models/ucl_v2_segment_contacts_request.py` |
| `AddContactsToADirectSelectSegmentErrorBody` | `act_on/errors/add_contacts_to_a_direct_select_segment_error.py` |

### client.ucl.add_contacts_to_a_direct_select_segment_by_external_id

- **Route**: `PUT /ucl/v2/{accountId}/segment/{segmentId}/externalId/contacts`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_contacts_to_a_direct_select_segment_by_external_id(account_id: str, segment_id: str, *, body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `segment_id`
- **Params**: `account_id` — path `accountId` · `segment_id` — path `segmentId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], AddContactsToADirectSelectSegmentByExternalIdErrorBody]`
- **Error**: `AddContactsToADirectSelectSegmentByExternalIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2SegmentExternalIdContactsRequest` | `act_on/models/ucl_v2_segment_external_id_contacts_request.py` |
| `UclV2SegmentExternalIdContactsRequestDict` | `act_on/models/ucl_v2_segment_external_id_contacts_request.py` |
| `AddContactsToADirectSelectSegmentByExternalIdErrorBody` | `act_on/errors/add_contacts_to_a_direct_select_segment_by_external_id_error.py` |

### client.ucl.add_field

- **Route**: `POST /ucl/v2/{accountId}/schema/field/`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def add_field(account_id: str, *, body: UclV2SchemaFieldRequest | UclV2SchemaFieldRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId` · `body` — JSON body
- **Returns (parsed)**: `UclV2SchemaFieldResponse`
- **Returns (raw)**: `ApiResult[UclV2SchemaFieldResponse, AddFieldErrorBody]`
- **Error**: `AddFieldErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2SchemaFieldRequest` | `act_on/models/ucl_v2_schema_field_request.py` |
| `UclV2SchemaFieldRequestDict` | `act_on/models/ucl_v2_schema_field_request.py` |
| `UclV2SchemaFieldResponse` | `act_on/models/unions/ucl_v2_schema_field_response.py` |
| `AddFieldErrorBody` | `act_on/errors/add_field_error.py` |

### client.ucl.create_a_segment

- **Route**: `POST /ucl/v2/{accountId}/segment/`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def create_a_segment(account_id: int, *, body: UclV2SegmentRequest | UclV2SegmentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId` · `body` — JSON body
- **Returns (parsed)**: `UclV2SegmentResponse`
- **Returns (raw)**: `ApiResult[UclV2SegmentResponse, CreateASegmentErrorBody]`
- **Error**: `CreateASegmentErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [409, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2SegmentRequest` | `act_on/models/ucl_v2_segment_request.py` |
| `UclV2SegmentRequestDict` | `act_on/models/ucl_v2_segment_request.py` |
| `UclV2SegmentResponse` | `act_on/models/ucl_v2_segment_response.py` |
| `CreateASegmentErrorBody` | `act_on/errors/create_a_segment_error.py` |

### client.ucl.create_an_import_definition

- **Route**: `POST /ucl/v2/{accountId}/import/definition`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def create_an_import_definition(account_id: int, *, body: UclV2ImportDefinitionRequest | UclV2ImportDefinitionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId` · `body` — JSON body
- **Returns (parsed)**: `UclV2ImportDefinitionResponse`
- **Returns (raw)**: `ApiResult[UclV2ImportDefinitionResponse, CreateAnImportDefinitionErrorBody]`
- **Error**: `CreateAnImportDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [401, 415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2ImportDefinitionRequest` | `act_on/models/ucl_v2_import_definition_request.py` |
| `UclV2ImportDefinitionRequestDict` | `act_on/models/ucl_v2_import_definition_request.py` |
| `UclV2ImportDefinitionResponse` | `act_on/models/ucl_v2_import_definition_response.py` |
| `CreateAnImportDefinitionErrorBody` | `act_on/errors/create_an_import_definition_error.py` |

### client.ucl.delete_contact_in_the_act_on_contacts_list_by_email_address

- **Route**: `DELETE /ucl/v2/{accountId}/contact/email/{emailAddress}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_contact_in_the_act_on_contacts_list_by_email_address(account_id: str, email_address: str, *, delete_contact_policy: str | None = "OLDEST_CONTACT", request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `email_address`
- **Params**: `account_id` — path `accountId` · `email_address` — path `emailAddress` · `delete_contact_policy` — query `deleteContactPolicy`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteContactInTheActOnContactsListByEmailAddressErrorBody]`
- **Error**: `DeleteContactInTheActOnContactsListByEmailAddressErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 406, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteContactInTheActOnContactsListByEmailAddressErrorBody` | `act_on/errors/delete_contact_in_the_act_on_contacts_list_by_email_address_error.py` |

### client.ucl.delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type

- **Route**: `DELETE /ucl/v2/{accountId}/contact/externalId/{objectType}/{externalId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(account_id: str, external_id: str, object_type: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `external_id`, `object_type`
- **Params**: `account_id` — path `accountId` · `external_id` — path `externalId` · `object_type` — path `objectType`
- **Returns (parsed)**: `bool`
- **Returns (raw)**: `ApiResult[bool, DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody]`
- **Error**: `DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 406, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody` | `act_on/errors/delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error.py` |

### client.ucl.delete_contacts_in_the_act_on_contacts_list_by_emails

- **Route**: `DELETE /ucl/v2/{accountId}/contact/emails`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_contacts_in_the_act_on_contacts_list_by_emails(account_id: str, *, delete_contact_policy: str | None = "OLDEST_CONTACT", body: UclV2ContactEmailsRequest | UclV2ContactEmailsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId` · `delete_contact_policy` — query `deleteContactPolicy` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteContactsInTheActOnContactsListByEmailsErrorBody]`
- **Error**: `DeleteContactsInTheActOnContactsListByEmailsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [406, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2ContactEmailsRequest` | `act_on/models/ucl_v2_contact_emails_request.py` |
| `UclV2ContactEmailsRequestDict` | `act_on/models/ucl_v2_contact_emails_request.py` |
| `DeleteContactsInTheActOnContactsListByEmailsErrorBody` | `act_on/errors/delete_contacts_in_the_act_on_contacts_list_by_emails_error.py` |

### client.ucl.delete_contacts_in_the_act_on_contacts_list_by_ids

- **Route**: `DELETE /ucl/v2/{accountId}/contact/ids`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_contacts_in_the_act_on_contacts_list_by_ids(account_id: str, *, body: UclV2ContactIdsRequest | UclV2ContactIdsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteContactsInTheActOnContactsListByIdsErrorBody]`
- **Error**: `DeleteContactsInTheActOnContactsListByIdsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2ContactIdsRequest` | `act_on/models/ucl_v2_contact_ids_request.py` |
| `UclV2ContactIdsRequestDict` | `act_on/models/ucl_v2_contact_ids_request.py` |
| `DeleteContactsInTheActOnContactsListByIdsErrorBody` | `act_on/errors/delete_contacts_in_the_act_on_contacts_list_by_ids_error.py` |

### client.ucl.delete_field

- **Route**: `DELETE /ucl/v2/{accountId}/schema/field/{fieldId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_field(account_id: str, field_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `field_id`
- **Params**: `account_id` — path `accountId` · `field_id` — path `fieldId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFieldErrorBody]`
- **Error**: `DeleteFieldErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFieldErrorBody` | `act_on/errors/delete_field_error.py` |

### client.ucl.delete_import_definition_by_id

- **Route**: `DELETE /ucl/v2/{accountId}/import/definition/{importDefinitionId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_import_definition_by_id(account_id: str, import_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `import_definition_id`
- **Params**: `account_id` — path `accountId` · `import_definition_id` — path `importDefinitionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteImportDefinitionByIdErrorBody]`
- **Error**: `DeleteImportDefinitionByIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [401, 415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteImportDefinitionByIdErrorBody` | `act_on/errors/delete_import_definition_by_id_error.py` |

### client.ucl.delete_segment

- **Route**: `DELETE /ucl/v2/{accountId}/segment/{segmentId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def delete_segment(account_id: str, segment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `segment_id`
- **Params**: `account_id` — path `accountId` · `segment_id` — path `segmentId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSegmentErrorBody]`
- **Error**: `DeleteSegmentErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [403, 404, 415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSegmentErrorBody` | `act_on/errors/delete_segment_error.py` |

### client.ucl.get_all_scores_for_a_contact_by_email_address

- **Route**: `GET /ucl/v2/{accountId}/contactReport/email/{emailAddress}/scores`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_all_scores_for_a_contact_by_email_address(account_id: str, email_address: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `email_address`
- **Params**: `account_id` — path `accountId` · `email_address` — path `emailAddress`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetAllScoresForAContactByEmailAddressErrorBody]`
- **Error**: `GetAllScoresForAContactByEmailAddressErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAllScoresForAContactByEmailAddressErrorBody` | `act_on/errors/get_all_scores_for_a_contact_by_email_address_error.py` |

### client.ucl.get_all_scores_for_a_contact_by_externalid_and_object_type

- **Route**: `GET /ucl/v2/{accountId}/contactReport/externalId/{objectType}/{externalId}/scores`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_all_scores_for_a_contact_by_externalid_and_object_type(account_id: str, external_id: str, object_type: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `external_id`, `object_type`
- **Params**: `account_id` — path `accountId` · `external_id` — path `externalId` · `object_type` — path `objectType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetAllScoresForAContactByExternalidAndObjectTypeErrorBody]`
- **Error**: `GetAllScoresForAContactByExternalidAndObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAllScoresForAContactByExternalidAndObjectTypeErrorBody` | `act_on/errors/get_all_scores_for_a_contact_by_externalid_and_object_type_error.py` |

### client.ucl.get_all_scores_for_a_contact_by_id

- **Route**: `GET /ucl/v2/{accountId}/contactReport/id/{id}/scores`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_all_scores_for_a_contact_by_id(account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `id_`
- **Params**: `account_id` — path `accountId` · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetAllScoresForAContactByIdErrorBody]`
- **Error**: `GetAllScoresForAContactByIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAllScoresForAContactByIdErrorBody` | `act_on/errors/get_all_scores_for_a_contact_by_id_error.py` |

### client.ucl.get_all_segments_that_the_contact_belong_by_email_address

- **Route**: `GET /ucl/v2/{accountId}/contactReport/email/{emailAddress}/segments`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_all_segments_that_the_contact_belong_by_email_address(account_id: str, email_address: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `email_address`
- **Params**: `account_id` — path `accountId` · `email_address` — path `emailAddress`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByEmailAddressErrorBody]`
- **Error**: `GetAllSegmentsThatTheContactBelongByEmailAddressErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAllSegmentsThatTheContactBelongByEmailAddressErrorBody` | `act_on/errors/get_all_segments_that_the_contact_belong_by_email_address_error.py` |

### client.ucl.get_all_segments_that_the_contact_belong_by_externalid_and_object_type

- **Route**: `GET /ucl/v2/{accountId}/contactReport/externalId/{objectType}/{externalId}/segments`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_all_segments_that_the_contact_belong_by_externalid_and_object_type(account_id: str, external_id: str, object_type: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `external_id`, `object_type`
- **Params**: `account_id` — path `accountId` · `external_id` — path `externalId` · `object_type` — path `objectType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByExternalidAndObjectTypeErrorBody]`
- **Error**: `GetAllSegmentsThatTheContactBelongByExternalidAndObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAllSegmentsThatTheContactBelongByExternalidAndObjectTypeErrorBody` | `act_on/errors/get_all_segments_that_the_contact_belong_by_externalid_and_object_type_error.py` |

### client.ucl.get_all_segments_that_the_contact_belong_by_id

- **Route**: `GET /ucl/v2/{accountId}/contactReport/id/{id}/segments`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_all_segments_that_the_contact_belong_by_id(account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `id_`
- **Params**: `account_id` — path `accountId` · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByIdErrorBody]`
- **Error**: `GetAllSegmentsThatTheContactBelongByIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAllSegmentsThatTheContactBelongByIdErrorBody` | `act_on/errors/get_all_segments_that_the_contact_belong_by_id_error.py` |

### client.ucl.get_contact_history_by_email_address

- **Route**: `GET /ucl/v2/{accountId}/contactReport/email/{emailAddress}/activity`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contact_history_by_email_address(account_id: str, email_address: str, *, months_of_past_data: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `email_address`
- **Params**: `account_id` — path `accountId` · `email_address` — path `emailAddress` · `months_of_past_data` — query `monthsOfPastData`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetContactHistoryByEmailAddressErrorBody]`
- **Error**: `GetContactHistoryByEmailAddressErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactHistoryByEmailAddressErrorBody` | `act_on/errors/get_contact_history_by_email_address_error.py` |

### client.ucl.get_contact_history_by_externalid_and_object_type

- **Route**: `GET /ucl/v2/{accountId}/contactReport/externalId/{objectType}/{externalId}/activity`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contact_history_by_externalid_and_object_type(account_id: str, external_id: str, object_type: str, *, months_of_past_data: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `external_id`, `object_type`
- **Params**: `account_id` — path `accountId` · `external_id` — path `externalId` · `object_type` — path `objectType` · `months_of_past_data` — query `monthsOfPastData`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetContactHistoryByExternalidAndObjectTypeErrorBody]`
- **Error**: `GetContactHistoryByExternalidAndObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactHistoryByExternalidAndObjectTypeErrorBody` | `act_on/errors/get_contact_history_by_externalid_and_object_type_error.py` |

### client.ucl.get_contact_history_by_id

- **Route**: `GET /ucl/v2/{accountId}/contactReport/id/{id}/activity`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contact_history_by_id(account_id: str, id_: str, *, months_of_past_data: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `id_`
- **Params**: `account_id` — path `accountId` · `id_` — path `id` · `months_of_past_data` — query `monthsOfPastData`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetContactHistoryByIdErrorBody]`
- **Error**: `GetContactHistoryByIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactHistoryByIdErrorBody` | `act_on/errors/get_contact_history_by_id_error.py` |

### client.ucl.get_contact_in_the_act_on_contacts_list_by_cookie_id

- **Route**: `GET /ucl/v2/{accountId}/contact/cookieId/{cookieId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contact_in_the_act_on_contacts_list_by_cookie_id(account_id: str, cookie_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `cookie_id`
- **Params**: `account_id` — path `accountId` · `cookie_id` — path `cookieId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetContactInTheActOnContactsListByCookieIdErrorBody]`
- **Error**: `GetContactInTheActOnContactsListByCookieIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactInTheActOnContactsListByCookieIdErrorBody` | `act_on/errors/get_contact_in_the_act_on_contacts_list_by_cookie_id_error.py` |

### client.ucl.get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type

- **Route**: `GET /ucl/v2/{accountId}/contact/externalId/{objectType}/{externalId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(account_id: str, external_id: str, object_type: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `external_id`, `object_type`
- **Params**: `account_id` — path `accountId` · `external_id` — path `externalId` · `object_type` — path `objectType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody]`
- **Error**: `GetContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 406, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody` | `act_on/errors/get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error.py` |

### client.ucl.get_contact_in_the_act_on_contacts_list_by_id

- **Route**: `GET /ucl/v2/{accountId}/contact/id/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contact_in_the_act_on_contacts_list_by_id(account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `id_`
- **Params**: `account_id` — path `accountId` · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetContactInTheActOnContactsListByIdErrorBody]`
- **Error**: `GetContactInTheActOnContactsListByIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 406, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactInTheActOnContactsListByIdErrorBody` | `act_on/errors/get_contact_in_the_act_on_contacts_list_by_id_error.py` |

### client.ucl.get_contacts_from_a_segment

- **Route**: `GET /ucl/v2/{accountId}/segment/{segmentId}/contacts`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contacts_from_a_segment(account_id: str, segment_id: str, *, page: int | None = 0, page_size: int | None = 50, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `segment_id`
- **Params**: `account_id` — path `accountId` · `segment_id` — path `segmentId` · `page` — query · `page_size` — query `pageSize`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetContactsFromASegmentErrorBody]`
- **Error**: `GetContactsFromASegmentErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactsFromASegmentErrorBody` | `act_on/errors/get_contacts_from_a_segment_error.py` |

### client.ucl.get_contacts_from_the_act_on_contacts_list

- **Route**: `GET /ucl/v2/{accountId}/contact/`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contacts_from_the_act_on_contacts_list(account_id: str, *, created_after: str | None = None, created_before: str | None = None, page: int | None = 0, page_size: int | None = 50, updated_after: str | None = None, updated_before: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId` · `created_after` — query `createdAfter` · `created_before` — query `createdBefore` · `page` — query · `page_size` — query `pageSize` · `updated_after` — query `updatedAfter` · `updated_before` — query `updatedBefore`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListErrorBody]`
- **Error**: `GetContactsFromTheActOnContactsListErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [406, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactsFromTheActOnContactsListErrorBody` | `act_on/errors/get_contacts_from_the_act_on_contacts_list_error.py` |

### client.ucl.get_contacts_from_the_act_on_contacts_list_by_email_address

- **Route**: `GET /ucl/v2/{accountId}/contact/email/{emailAddress}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contacts_from_the_act_on_contacts_list_by_email_address(account_id: str, email_address: str, *, page: int | None = 0, page_size: int | None = 2, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `email_address`
- **Params**: `account_id` — path `accountId` · `email_address` — path `emailAddress` · `page` — query · `page_size` — query `pageSize`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListByEmailAddressErrorBody]`
- **Error**: `GetContactsFromTheActOnContactsListByEmailAddressErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [406, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetContactsFromTheActOnContactsListByEmailAddressErrorBody` | `act_on/errors/get_contacts_from_the_act_on_contacts_list_by_email_address_error.py` |

### client.ucl.get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned

- **Route**: `POST /ucl/v2/{accountId}/contact/byFields`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned(account_id: str, *, created_after: str | None = None, created_before: str | None = None, page: int | None = 0, page_size: int | None = 50, updated_after: str | None = None, updated_before: str | None = None, body: UclV2ContactByFieldsRequest | UclV2ContactByFieldsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId` · `created_after` — query `createdAfter` · `created_before` — query `createdBefore` · `page` — query · `page_size` — query `pageSize` · `updated_after` — query `updatedAfter` · `updated_before` — query `updatedBefore` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody]`
- **Error**: `GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2ContactByFieldsRequest` | `act_on/models/ucl_v2_contact_by_fields_request.py` |
| `UclV2ContactByFieldsRequestDict` | `act_on/models/ucl_v2_contact_by_fields_request.py` |
| `GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody` | `act_on/errors/get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned_error.py` |

### client.ucl.get_import_definition_by_id

- **Route**: `GET /ucl/v2/{accountId}/import/definition/{importDefinitionId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_import_definition_by_id(account_id: str, import_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `import_definition_id`
- **Params**: `account_id` — path `accountId` · `import_definition_id` — path `importDefinitionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetImportDefinitionByIdErrorBody]`
- **Error**: `GetImportDefinitionByIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [401, 404, 415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetImportDefinitionByIdErrorBody` | `act_on/errors/get_import_definition_by_id_error.py` |

### client.ucl.get_import_definitions

- **Route**: `GET /ucl/v2/{accountId}/import/definition`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_import_definitions(account_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetImportDefinitionsErrorBody]`
- **Error**: `GetImportDefinitionsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [401, 415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetImportDefinitionsErrorBody` | `act_on/errors/get_import_definitions_error.py` |

### client.ucl.get_import_status

- **Route**: `GET /ucl/v2/{accountId}/import/status/{importId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_import_status(account_id: str, import_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `import_id`
- **Params**: `account_id` — path `accountId` · `import_id` — path `importId`
- **Returns (parsed)**: `UclV2ImportStatusResponse`
- **Returns (raw)**: `ApiResult[UclV2ImportStatusResponse, GetImportStatusErrorBody]`
- **Error**: `GetImportStatusErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [401, 415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2ImportStatusResponse` | `act_on/models/ucl_v2_import_status_response.py` |
| `GetImportStatusErrorBody` | `act_on/errors/get_import_status_error.py` |

### client.ucl.get_schema

- **Route**: `GET /ucl/v2/{accountId}/schema/`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_schema(account_id: str, *, skip_hidden: bool | None = True, skip_read_only: bool | None = True, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId` · `skip_hidden` — query `skipHidden` · `skip_read_only` — query `skipReadOnly`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetSchemaErrorBody]`
- **Error**: `GetSchemaErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSchemaErrorBody` | `act_on/errors/get_schema_error.py` |

### client.ucl.get_segment_by_id

- **Route**: `GET /ucl/v2/{accountId}/segment/{segmentId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_segment_by_id(account_id: str, segment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `segment_id`
- **Params**: `account_id` — path `accountId` · `segment_id` — path `segmentId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetSegmentByIdErrorBody]`
- **Error**: `GetSegmentByIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSegmentByIdErrorBody` | `act_on/errors/get_segment_by_id_error.py` |

### client.ucl.get_segments

- **Route**: `GET /ucl/v2/{accountId}/segment/`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def get_segments(account_id: str, *, page: int | None = 0, page_size: int | None = 50, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`
- **Params**: `account_id` — path `accountId` · `page` — query · `page_size` — query `pageSize`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GetSegmentsErrorBody]`
- **Error**: `GetSegmentsErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSegmentsErrorBody` | `act_on/errors/get_segments_error.py` |

### client.ucl.import_contacts

- **Route**: `POST /ucl/v2/{accountId}/import/contacts/{importDefinitionId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def import_contacts(account_id: int, import_definition_id: int, *, cleanup_import_definition: bool | None = False, body: UclV2ImportContactsRequest | UclV2ImportContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `import_definition_id`
- **Params**: `account_id` — path `accountId` · `import_definition_id` — path `importDefinitionId` · `cleanup_import_definition` — query `cleanupImportDefinition` · `body` — JSON body
- **Returns (parsed)**: `UclV2ImportContactsResponse`
- **Returns (raw)**: `ApiResult[UclV2ImportContactsResponse, ImportContactsErrorBody]`
- **Error**: `ImportContactsErrorBody` — **Case A (typed)**
- **Error arms**: `UclV2ImportContacts400ErrorImportContacts` [400] · `Any` [401, 403, 413, 415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2ImportContactsRequest` | `act_on/models/ucl_v2_import_contacts_request.py` |
| `UclV2ImportContactsRequestDict` | `act_on/models/ucl_v2_import_contacts_request.py` |
| `UclV2ImportContactsResponse` | `act_on/models/ucl_v2_import_contacts_response.py` |
| `ImportContactsErrorBody` | `act_on/errors/import_contacts_error.py` |
| `UclV2ImportContacts400ErrorImportContacts` | `act_on/models/ucl_v2_import_contacts400_error_import_contacts.py` |

### client.ucl.remove_contacts_from_direct_select_segment

- **Route**: `DELETE /ucl/v2/{accountId}/segment/{segmentId}/contacts`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def remove_contacts_from_direct_select_segment(account_id: str, segment_id: str, *, body: UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment | UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `segment_id`
- **Params**: `account_id` — path `accountId` · `segment_id` — path `segmentId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentErrorBody]`
- **Error**: `RemoveContactsFromDirectSelectSegmentErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment` | `act_on/models/ucl_v2_segment_contacts_request_remove_contacts_from_direct_select_segment.py` |
| `UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict` | `act_on/models/ucl_v2_segment_contacts_request_remove_contacts_from_direct_select_segment.py` |
| `RemoveContactsFromDirectSelectSegmentErrorBody` | `act_on/errors/remove_contacts_from_direct_select_segment_error.py` |

### client.ucl.remove_contacts_from_direct_select_segment_by_email

- **Route**: `DELETE /ucl/v2/{accountId}/segment/{segmentId}/email/contact`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def remove_contacts_from_direct_select_segment_by_email(account_id: str, segment_id: str, email: str, *, policy: str = "OLDEST_CONTACT", request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `segment_id`, `email`
- **Params**: `account_id` — path `accountId` · `segment_id` — path `segmentId` · `email` — query · `policy` — query
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentByEmailErrorBody]`
- **Error**: `RemoveContactsFromDirectSelectSegmentByEmailErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RemoveContactsFromDirectSelectSegmentByEmailErrorBody` | `act_on/errors/remove_contacts_from_direct_select_segment_by_email_error.py` |

### client.ucl.remove_contacts_from_direct_select_segment_by_external_id

- **Route**: `DELETE /ucl/v2/{accountId}/segment/{segmentId}/externalId/contacts`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def remove_contacts_from_direct_select_segment_by_external_id(account_id: str, segment_id: str, *, body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `segment_id`
- **Params**: `account_id` — path `accountId` · `segment_id` — path `segmentId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody]`
- **Error**: `RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2SegmentExternalIdContactsRequest` | `act_on/models/ucl_v2_segment_external_id_contacts_request.py` |
| `UclV2SegmentExternalIdContactsRequestDict` | `act_on/models/ucl_v2_segment_external_id_contacts_request.py` |
| `RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody` | `act_on/errors/remove_contacts_from_direct_select_segment_by_external_id_error.py` |

### client.ucl.test_api

- **Route**: `POST /ucl/v2/ucl/v2/{accountId}/import/contacts/{importDefinitionId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def test_api(account_id: int, import_definition_id: int, *, raw_body: str | None = None, filter_: Filter | FilterDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `import_definition_id`
- **Params**: `account_id` — path `accountId` · `import_definition_id` — path `importDefinitionId` · `raw_body` — form field `RAW_BODY` · `filter_` — form field `filter`
- **Returns (parsed)**: `UclV2UclV2ImportContactsResponse`
- **Returns (raw)**: `ApiResult[UclV2UclV2ImportContactsResponse, TestApiErrorBody]`
- **Error**: `TestApiErrorBody` — **Case A (typed)**
- **Error arms**: `Any` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Filter` | `act_on/models/filter.py` |
| `FilterDict` | `act_on/models/filter.py` |
| `UclV2UclV2ImportContactsResponse` | `act_on/models/ucl_v2_ucl_v2_import_contacts_response.py` |
| `TestApiErrorBody` | `act_on/errors/test_api_error.py` |

### client.ucl.update_an_import_definition

- **Route**: `PUT /ucl/v2/{accountId}/import/definition/{importDefinitionId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_an_import_definition(account_id: int, import_definition_id: str, *, body: UclV2ImportDefinitionRequestUpdateAnImportDefinition | UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `import_definition_id`
- **Params**: `account_id` — path `accountId` · `import_definition_id` — path `importDefinitionId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateAnImportDefinitionErrorBody]`
- **Error**: `UpdateAnImportDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2ImportDefinitionRequestUpdateAnImportDefinition` | `act_on/models/ucl_v2_import_definition_request_update_an_import_definition.py` |
| `UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict` | `act_on/models/ucl_v2_import_definition_request_update_an_import_definition.py` |
| `UpdateAnImportDefinitionErrorBody` | `act_on/errors/update_an_import_definition_error.py` |

### client.ucl.update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match

- **Route**: `PUT /ucl/v2/{accountId}/contact/externalId/{objectType}/{externalId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match(account_id: str, external_id: str, object_type: str, *, upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT, body: UclV2ContactExternalIdExternalIdRequest | UclV2ContactExternalIdExternalIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `external_id`, `object_type`
- **Params**: `account_id` — path `accountId` · `external_id` — path `externalId` · `object_type` — path `objectType` · `upsert_contact_policy` — query `upsertContactPolicy` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody]`
- **Error**: `UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [406, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpsertContactPolicyOrStr` | `act_on/models/enums/upsert_contact_policy.py` |
| `UclV2ContactExternalIdExternalIdRequest` | `act_on/models/ucl_v2_contact_external_id_external_id_request.py` |
| `UclV2ContactExternalIdExternalIdRequestDict` | `act_on/models/ucl_v2_contact_external_id_external_id_request.py` |
| `UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody` | `act_on/errors/update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match_error.py` |

### client.ucl.update_contact_in_the_act_on_contacts_list_by_id

- **Route**: `PUT /ucl/v2/{accountId}/contact/id/{id}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_contact_in_the_act_on_contacts_list_by_id(account_id: str, id_: str, *, body: UclV2ContactIdRequest | UclV2ContactIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `id_`
- **Params**: `account_id` — path `accountId` · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactInTheActOnContactsListByIdErrorBody]`
- **Error**: `UpdateContactInTheActOnContactsListByIdErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [404, 406, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2ContactIdRequest` | `act_on/models/ucl_v2_contact_id_request.py` |
| `UclV2ContactIdRequestDict` | `act_on/models/ucl_v2_contact_id_request.py` |
| `UpdateContactInTheActOnContactsListByIdErrorBody` | `act_on/errors/update_contact_in_the_act_on_contacts_list_by_id_error.py` |

### client.ucl.update_contacts_in_the_act_on_contacts_list_by_email_address

- **Route**: `PUT /ucl/v2/{accountId}/contact/email/{emailAddress}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_contacts_in_the_act_on_contacts_list_by_email_address(account_id: str, email_address: str, *, upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT, body: UclV2ContactEmailRequest | UclV2ContactEmailRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `email_address`
- **Params**: `account_id` — path `accountId` · `email_address` — path `emailAddress` · `upsert_contact_policy` — query `upsertContactPolicy` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateContactsInTheActOnContactsListByEmailAddressErrorBody]`
- **Error**: `UpdateContactsInTheActOnContactsListByEmailAddressErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [406, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpsertContactPolicyOrStr` | `act_on/models/enums/upsert_contact_policy.py` |
| `UclV2ContactEmailRequest` | `act_on/models/ucl_v2_contact_email_request.py` |
| `UclV2ContactEmailRequestDict` | `act_on/models/ucl_v2_contact_email_request.py` |
| `UpdateContactsInTheActOnContactsListByEmailAddressErrorBody` | `act_on/errors/update_contacts_in_the_act_on_contacts_list_by_email_address_error.py` |

### client.ucl.update_fielddefinition

- **Route**: `PUT /ucl/v2/{accountId}/schema/field/{fieldId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_fielddefinition(account_id: str, field_id: str, *, body: UclV2SchemaFieldRequestUpdateFielddefinition | UclV2SchemaFieldRequestUpdateFielddefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `field_id`
- **Params**: `account_id` — path `accountId` · `field_id` — path `fieldId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateFielddefinitionErrorBody]`
- **Error**: `UpdateFielddefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [415, 500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2SchemaFieldRequestUpdateFielddefinition` | `act_on/models/ucl_v2_schema_field_request_update_fielddefinition.py` |
| `UclV2SchemaFieldRequestUpdateFielddefinitionDict` | `act_on/models/ucl_v2_schema_field_request_update_fielddefinition.py` |
| `UpdateFielddefinitionErrorBody` | `act_on/errors/update_fielddefinition_error.py` |

### client.ucl.update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated

- **Route**: `PUT /ucl/v2/{accountId}/segment/{segmentId}`
- **Auth**: `sec0`
- **Server**: `default`
- **Signature**: `def update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated(account_id: str, segment_id: str, *, body: UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated | UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `segment_id`
- **Params**: `account_id` — path `accountId` · `segment_id` — path `segmentId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody]`
- **Error**: `UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody` — **Case A (typed)**
- **Error arms**: `dict[str, Any]` [400] · `Any` [403, 404, 415] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated` | `act_on/models/ucl_v2_segment_request_update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated.py` |
| `UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict` | `act_on/models/ucl_v2_segment_request_update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated.py` |
| `UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody` | `act_on/errors/update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated_error.py` |

