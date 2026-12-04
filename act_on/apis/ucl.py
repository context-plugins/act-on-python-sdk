from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    form_body,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.add_a_single_contact_to_the_act_on_contacts_list_error import (
    AddASingleContactToTheActOnContactsListErrorBody,
    add_a_single_contact_to_the_act_on_contacts_list_error_mapper,
)
from ..errors.add_contacts_to_a_direct_select_segment_by_external_id_error import (
    AddContactsToADirectSelectSegmentByExternalIdErrorBody,
    add_contacts_to_a_direct_select_segment_by_external_id_error_mapper,
)
from ..errors.add_contacts_to_a_direct_select_segment_error import (
    AddContactsToADirectSelectSegmentErrorBody,
    add_contacts_to_a_direct_select_segment_error_mapper,
)
from ..errors.add_field_error import AddFieldErrorBody, add_field_error_mapper
from ..errors.create_a_segment_error import CreateASegmentErrorBody, create_a_segment_error_mapper
from ..errors.create_an_import_definition_error import (
    CreateAnImportDefinitionErrorBody,
    create_an_import_definition_error_mapper,
)
from ..errors.delete_contact_in_the_act_on_contacts_list_by_email_address_error import (
    DeleteContactInTheActOnContactsListByEmailAddressErrorBody,
    delete_contact_in_the_act_on_contacts_list_by_email_address_error_mapper,
)
from ..errors.delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error import (
    DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody,
    delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error_mapper,
)
from ..errors.delete_contacts_in_the_act_on_contacts_list_by_emails_error import (
    DeleteContactsInTheActOnContactsListByEmailsErrorBody,
    delete_contacts_in_the_act_on_contacts_list_by_emails_error_mapper,
)
from ..errors.delete_contacts_in_the_act_on_contacts_list_by_ids_error import (
    DeleteContactsInTheActOnContactsListByIdsErrorBody,
    delete_contacts_in_the_act_on_contacts_list_by_ids_error_mapper,
)
from ..errors.delete_field_error import DeleteFieldErrorBody, delete_field_error_mapper
from ..errors.delete_import_definition_by_id_error import (
    DeleteImportDefinitionByIdErrorBody,
    delete_import_definition_by_id_error_mapper,
)
from ..errors.delete_segment_error import DeleteSegmentErrorBody, delete_segment_error_mapper
from ..errors.get_all_scores_for_a_contact_by_email_address_error import (
    GetAllScoresForAContactByEmailAddressErrorBody,
    get_all_scores_for_a_contact_by_email_address_error_mapper,
)
from ..errors.get_all_scores_for_a_contact_by_externalid_and_object_type_error import (
    GetAllScoresForAContactByExternalidAndObjectTypeErrorBody,
    get_all_scores_for_a_contact_by_externalid_and_object_type_error_mapper,
)
from ..errors.get_all_scores_for_a_contact_by_id_error import (
    GetAllScoresForAContactByIdErrorBody,
    get_all_scores_for_a_contact_by_id_error_mapper,
)
from ..errors.get_all_segments_that_the_contact_belong_by_email_address_error import (
    GetAllSegmentsThatTheContactBelongByEmailAddressErrorBody,
    get_all_segments_that_the_contact_belong_by_email_address_error_mapper,
)
from ..errors.get_all_segments_that_the_contact_belong_by_externalid_and_object_type_error import (
    GetAllSegmentsThatTheContactBelongByExternalidAndObjectTypeErrorBody,
    get_all_segments_that_the_contact_belong_by_externalid_and_object_type_error_mapper,
)
from ..errors.get_all_segments_that_the_contact_belong_by_id_error import (
    GetAllSegmentsThatTheContactBelongByIdErrorBody,
    get_all_segments_that_the_contact_belong_by_id_error_mapper,
)
from ..errors.get_contact_history_by_email_address_error import (
    GetContactHistoryByEmailAddressErrorBody,
    get_contact_history_by_email_address_error_mapper,
)
from ..errors.get_contact_history_by_externalid_and_object_type_error import (
    GetContactHistoryByExternalidAndObjectTypeErrorBody,
    get_contact_history_by_externalid_and_object_type_error_mapper,
)
from ..errors.get_contact_history_by_id_error import (
    GetContactHistoryByIdErrorBody,
    get_contact_history_by_id_error_mapper,
)
from ..errors.get_contact_in_the_act_on_contacts_list_by_cookie_id_error import (
    GetContactInTheActOnContactsListByCookieIdErrorBody,
    get_contact_in_the_act_on_contacts_list_by_cookie_id_error_mapper,
)
from ..errors.get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error import (
    GetContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody,
    get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error_mapper,
)
from ..errors.get_contact_in_the_act_on_contacts_list_by_id_error import (
    GetContactInTheActOnContactsListByIdErrorBody,
    get_contact_in_the_act_on_contacts_list_by_id_error_mapper,
)
from ..errors.get_contacts_from_a_segment_error import (
    GetContactsFromASegmentErrorBody,
    get_contacts_from_a_segment_error_mapper,
)
from ..errors.get_contacts_from_the_act_on_contacts_list_by_email_address_error import (
    GetContactsFromTheActOnContactsListByEmailAddressErrorBody,
    get_contacts_from_the_act_on_contacts_list_by_email_address_error_mapper,
)
from ..errors.get_contacts_from_the_act_on_contacts_list_error import (
    GetContactsFromTheActOnContactsListErrorBody,
    get_contacts_from_the_act_on_contacts_list_error_mapper,
)
from ..errors.get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned_error import (
    GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody,
    get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned_error_mapper,
)
from ..errors.get_import_definition_by_id_error import (
    GetImportDefinitionByIdErrorBody,
    get_import_definition_by_id_error_mapper,
)
from ..errors.get_import_definitions_error import GetImportDefinitionsErrorBody, get_import_definitions_error_mapper
from ..errors.get_import_status_error import GetImportStatusErrorBody, get_import_status_error_mapper
from ..errors.get_schema_error import GetSchemaErrorBody, get_schema_error_mapper
from ..errors.get_segment_by_id_error import GetSegmentByIdErrorBody, get_segment_by_id_error_mapper
from ..errors.get_segments_error import GetSegmentsErrorBody, get_segments_error_mapper
from ..errors.import_contacts_error import ImportContactsErrorBody, import_contacts_error_mapper
from ..errors.remove_contacts_from_direct_select_segment_by_email_error import (
    RemoveContactsFromDirectSelectSegmentByEmailErrorBody,
    remove_contacts_from_direct_select_segment_by_email_error_mapper,
)
from ..errors.remove_contacts_from_direct_select_segment_by_external_id_error import (
    RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody,
    remove_contacts_from_direct_select_segment_by_external_id_error_mapper,
)
from ..errors.remove_contacts_from_direct_select_segment_error import (
    RemoveContactsFromDirectSelectSegmentErrorBody,
    remove_contacts_from_direct_select_segment_error_mapper,
)
from ..errors.test_api_error import TestApiErrorBody, test_api_error_mapper
from ..errors.update_an_import_definition_error import (
    UpdateAnImportDefinitionErrorBody,
    update_an_import_definition_error_mapper,
)
from ..errors.update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match_error import (
    UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody,
    update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match_error_mapper,
)
from ..errors.update_contact_in_the_act_on_contacts_list_by_id_error import (
    UpdateContactInTheActOnContactsListByIdErrorBody,
    update_contact_in_the_act_on_contacts_list_by_id_error_mapper,
)
from ..errors.update_contacts_in_the_act_on_contacts_list_by_email_address_error import (
    UpdateContactsInTheActOnContactsListByEmailAddressErrorBody,
    update_contacts_in_the_act_on_contacts_list_by_email_address_error_mapper,
)
from ..errors.update_fielddefinition_error import UpdateFielddefinitionErrorBody, update_fielddefinition_error_mapper
from ..errors.update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated_error import (
    UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody,
    update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated_error_mapper,
)
from ..models.enums.create_contact_method import CreateContactMethodOrStr
from ..models.enums.upsert_contact_policy import UpsertContactPolicy, UpsertContactPolicyOrStr
from ..models.filter import Filter, FilterDict
from ..models.ucl_v2_contact_by_fields_request import UclV2ContactByFieldsRequest, UclV2ContactByFieldsRequestDict
from ..models.ucl_v2_contact_email_request import UclV2ContactEmailRequest, UclV2ContactEmailRequestDict
from ..models.ucl_v2_contact_emails_request import UclV2ContactEmailsRequest, UclV2ContactEmailsRequestDict
from ..models.ucl_v2_contact_external_id_external_id_request import (
    UclV2ContactExternalIdExternalIdRequest,
    UclV2ContactExternalIdExternalIdRequestDict,
)
from ..models.ucl_v2_contact_id_request import UclV2ContactIdRequest, UclV2ContactIdRequestDict
from ..models.ucl_v2_contact_ids_request import UclV2ContactIdsRequest, UclV2ContactIdsRequestDict
from ..models.ucl_v2_contact_request import UclV2ContactRequest, UclV2ContactRequestDict
from ..models.ucl_v2_import_contacts_request import UclV2ImportContactsRequest, UclV2ImportContactsRequestDict
from ..models.ucl_v2_import_contacts_response import UclV2ImportContactsResponse
from ..models.ucl_v2_import_definition_request import UclV2ImportDefinitionRequest, UclV2ImportDefinitionRequestDict
from ..models.ucl_v2_import_definition_request_update_an_import_definition import (
    UclV2ImportDefinitionRequestUpdateAnImportDefinition,
    UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict,
)
from ..models.ucl_v2_import_definition_response import UclV2ImportDefinitionResponse
from ..models.ucl_v2_import_status_response import UclV2ImportStatusResponse
from ..models.ucl_v2_schema_field_request import UclV2SchemaFieldRequest, UclV2SchemaFieldRequestDict
from ..models.ucl_v2_schema_field_request_update_fielddefinition import (
    UclV2SchemaFieldRequestUpdateFielddefinition,
    UclV2SchemaFieldRequestUpdateFielddefinitionDict,
)
from ..models.ucl_v2_segment_contacts_request import UclV2SegmentContactsRequest, UclV2SegmentContactsRequestDict
from ..models.ucl_v2_segment_contacts_request_remove_contacts_from_direct_select_segment import (
    UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment,
    UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict,
)
from ..models.ucl_v2_segment_external_id_contacts_request import (
    UclV2SegmentExternalIdContactsRequest,
    UclV2SegmentExternalIdContactsRequestDict,
)
from ..models.ucl_v2_segment_request import UclV2SegmentRequest, UclV2SegmentRequestDict
from ..models.ucl_v2_segment_request_update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated import (
    UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated,
    UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict,
)
from ..models.ucl_v2_segment_response import UclV2SegmentResponse
from ..models.ucl_v2_ucl_v2_import_contacts_response import UclV2UclV2ImportContactsResponse
from ..models.unions.ucl_v2_schema_field_response import UclV2SchemaFieldResponse
from ..server.server import Server


class Ucl:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UclWithRawResponse(client, server, auth)

    def add_a_single_contact_to_the_act_on_contacts_list(
        self,
        account_id: str,
        create_contact_method: CreateContactMethodOrStr,
        *,
        body: UclV2ContactRequest | UclV2ContactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            create_contact_method: The method used for creating a new contact
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 409 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.add_a_single_contact_to_the_act_on_contacts_list(
                account_id, create_contact_method, body=body, request_options=request_options
            ),
        )

    def add_contacts_to_a_direct_select_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentContactsRequest | UclV2SegmentContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.add_contacts_to_a_direct_select_segment(
                account_id, segment_id, body=body, request_options=request_options
            ),
        )

    def add_contacts_to_a_direct_select_segment_by_external_id(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.add_contacts_to_a_direct_select_segment_by_external_id(
                account_id, segment_id, body=body, request_options=request_options
            ),
        )

    def add_field(
        self,
        account_id: str,
        *,
        body: UclV2SchemaFieldRequest | UclV2SchemaFieldRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UclV2SchemaFieldResponse:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(self._with_raw_response.add_field(account_id, body=body, request_options=request_options))

    def create_a_segment(
        self,
        account_id: int,
        *,
        body: UclV2SegmentRequest | UclV2SegmentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UclV2SegmentResponse:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 409 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(self._with_raw_response.create_a_segment(account_id, body=body, request_options=request_options))

    def create_an_import_definition(
        self,
        account_id: int,
        *,
        body: UclV2ImportDefinitionRequest | UclV2ImportDefinitionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UclV2ImportDefinitionResponse:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.create_an_import_definition(account_id, body=body, request_options=request_options)
        )

    def delete_contact_in_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        delete_contact_policy: str | None = "OLDEST_CONTACT",
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to delete
            delete_contact_policy: The policy to delete the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 406 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.delete_contact_in_the_act_on_contacts_list_by_email_address(
                account_id, email_address, delete_contact_policy=delete_contact_policy, request_options=request_options
            ),
        )

    def delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> bool:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to delete
            object_type: The object type of the contact to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 406 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
                account_id, external_id, object_type, request_options=request_options
            ),
        )

    def delete_contacts_in_the_act_on_contacts_list_by_emails(
        self,
        account_id: str,
        *,
        delete_contact_policy: str | None = "OLDEST_CONTACT",
        body: UclV2ContactEmailsRequest | UclV2ContactEmailsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            delete_contact_policy: The policy to delete the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.delete_contacts_in_the_act_on_contacts_list_by_emails(
                account_id, delete_contact_policy=delete_contact_policy, body=body, request_options=request_options
            ),
        )

    def delete_contacts_in_the_act_on_contacts_list_by_ids(
        self,
        account_id: str,
        *,
        body: UclV2ContactIdsRequest | UclV2ContactIdsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.delete_contacts_in_the_act_on_contacts_list_by_ids(
                account_id, body=body, request_options=request_options
            ),
        )

    def delete_field(
        self, account_id: str, field_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            field_id: The fieldId of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(self._with_raw_response.delete_field(account_id, field_id, request_options=request_options))

    def delete_import_definition_by_id(
        self, account_id: str, import_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.delete_import_definition_by_id(
                account_id, import_definition_id, request_options=request_options
            ),
        )

    def delete_segment(
        self, account_id: str, segment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 403 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(self._with_raw_response.delete_segment(account_id, segment_id, request_options=request_options))

    def get_all_scores_for_a_contact_by_email_address(
        self, account_id: str, email_address: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_all_scores_for_a_contact_by_email_address(
                account_id, email_address, request_options=request_options
            ),
        )

    def get_all_scores_for_a_contact_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve the score cards
            object_type: The objectType of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_all_scores_for_a_contact_by_externalid_and_object_type(
                account_id, external_id, object_type, request_options=request_options
            ),
        )

    def get_all_scores_for_a_contact_by_id(
        self, account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_all_scores_for_a_contact_by_id(account_id, id_, request_options=request_options)
        )

    def get_all_segments_that_the_contact_belong_by_email_address(
        self, account_id: str, email_address: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_all_segments_that_the_contact_belong_by_email_address(
                account_id, email_address, request_options=request_options
            ),
        )

    def get_all_segments_that_the_contact_belong_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to find the segments it belongs
            object_type: The objectType of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_all_segments_that_the_contact_belong_by_externalid_and_object_type(
                account_id, external_id, object_type, request_options=request_options
            ),
        )

    def get_all_segments_that_the_contact_belong_by_id(
        self, account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_all_segments_that_the_contact_belong_by_id(
                account_id, id_, request_options=request_options
            ),
        )

    def get_contact_history_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        months_of_past_data: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_contact_history_by_email_address(
                account_id, email_address, months_of_past_data=months_of_past_data, request_options=request_options
            ),
        )

    def get_contact_history_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        months_of_past_data: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve the timeline data
            object_type: The objectType of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_contact_history_by_externalid_and_object_type(
                account_id,
                external_id,
                object_type,
                months_of_past_data=months_of_past_data,
                request_options=request_options,
            ),
        )

    def get_contact_history_by_id(
        self,
        account_id: str,
        id_: str,
        *,
        months_of_past_data: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_contact_history_by_id(
                account_id, id_, months_of_past_data=months_of_past_data, request_options=request_options
            ),
        )

    def get_contact_in_the_act_on_contacts_list_by_cookie_id(
        self, account_id: str, cookie_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            cookie_id: The cookieId of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_contact_in_the_act_on_contacts_list_by_cookie_id(
                account_id, cookie_id, request_options=request_options
            ),
        )

    def get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve
            object_type: The object type of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
                account_id, external_id, object_type, request_options=request_options
            ),
        )

    def get_contact_in_the_act_on_contacts_list_by_id(
        self, account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_contact_in_the_act_on_contacts_list_by_id(
                account_id, id_, request_options=request_options
            ),
        )

    def get_contacts_from_a_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        page: int | None = 0,
        page_size: int | None = 50,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            page: The page number to return
            page_size: The number of results to return per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_contacts_from_a_segment(
                account_id, segment_id, page=page, page_size=page_size, request_options=request_options
            ),
        )

    def get_contacts_from_the_act_on_contacts_list(
        self,
        account_id: str,
        *,
        created_after: str | None = None,
        created_before: str | None = None,
        page: int | None = 0,
        page_size: int | None = 50,
        updated_after: str | None = None,
        updated_before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            created_after: Optional filter for retrieving records created after the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            created_before: Optional filter for retrieving records created before the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            updated_after: Optional filter for retrieving records updated after the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            updated_before: Optional filter for retrieving records updated before the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_contacts_from_the_act_on_contacts_list(
                account_id,
                created_after=created_after,
                created_before=created_before,
                page=page,
                page_size=page_size,
                updated_after=updated_after,
                updated_before=updated_before,
                request_options=request_options,
            ),
        )

    def get_contacts_from_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        page: int | None = 0,
        page_size: int | None = 2,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_contacts_from_the_act_on_contacts_list_by_email_address(
                account_id, email_address, page=page, page_size=page_size, request_options=request_options
            ),
        )

    def get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned(
        self,
        account_id: str,
        *,
        created_after: str | None = None,
        created_before: str | None = None,
        page: int | None = 0,
        page_size: int | None = 50,
        updated_after: str | None = None,
        updated_before: str | None = None,
        body: UclV2ContactByFieldsRequest | UclV2ContactByFieldsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            created_after: Optional filter for retrieving records created after the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            created_before: Optional filter for retrieving records created before the specified timestamp in seconds
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            updated_after: Optional filter for retrieving records updated after the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            updated_before: Optional filter for retrieving records updated before the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned(
                account_id,
                created_after=created_after,
                created_before=created_before,
                page=page,
                page_size=page_size,
                updated_after=updated_after,
                updated_before=updated_before,
                body=body,
                request_options=request_options,
            ),
        )

    def get_import_definition_by_id(
        self, account_id: str, import_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_import_definition_by_id(
                account_id, import_definition_id, request_options=request_options
            ),
        )

    def get_import_definitions(
        self, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(self._with_raw_response.get_import_definitions(account_id, request_options=request_options))

    def get_import_status(
        self, account_id: str, import_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> UclV2ImportStatusResponse:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_id: The Id of the import to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(self._with_raw_response.get_import_status(account_id, import_id, request_options=request_options))

    def get_schema(
        self,
        account_id: str,
        *,
        skip_hidden: bool | None = True,
        skip_read_only: bool | None = True,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            skip_hidden: If hidden columns should be included in the response
            skip_read_only: If read-only columns should be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_schema(
                account_id, skip_hidden=skip_hidden, skip_read_only=skip_read_only, request_options=request_options
            ),
        )

    def get_segment_by_id(
        self, account_id: str, segment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_segment_by_id(account_id, segment_id, request_options=request_options)
        )

    def get_segments(
        self,
        account_id: str,
        *,
        page: int | None = 0,
        page_size: int | None = 50,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            page: The page number to retrieve
            page_size: The number of results to return per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.get_segments(
                account_id, page=page, page_size=page_size, request_options=request_options
            ),
        )

    def import_contacts(
        self,
        account_id: int,
        import_definition_id: int,
        *,
        cleanup_import_definition: bool | None = False,
        body: UclV2ImportContactsRequest | UclV2ImportContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UclV2ImportContactsResponse:
        """Send a ``POST`` request.

        Args:
            account_id: accountId
            import_definition_id: The id of the import definition
            cleanup_import_definition: Whether to delete the import definition after the import
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 403 413 415 500 ``error`` is ``UclV2ImportContacts400ErrorImportContacts | Any |
                RawError``."""
        return unwrap(
            self._with_raw_response.import_contacts(
                account_id,
                import_definition_id,
                cleanup_import_definition=cleanup_import_definition,
                body=body,
                request_options=request_options,
            ),
        )

    def remove_contacts_from_direct_select_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: (
            UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment
            | UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.remove_contacts_from_direct_select_segment(
                account_id, segment_id, body=body, request_options=request_options
            ),
        )

    def remove_contacts_from_direct_select_segment_by_email(
        self,
        account_id: str,
        segment_id: str,
        email: str,
        *,
        policy: str = "OLDEST_CONTACT",
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            email: The contact email for this request
            policy: The policy for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.remove_contacts_from_direct_select_segment_by_email(
                account_id, segment_id, email, policy=policy, request_options=request_options
            ),
        )

    def remove_contacts_from_direct_select_segment_by_external_id(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.remove_contacts_from_direct_select_segment_by_external_id(
                account_id, segment_id, body=body, request_options=request_options
            ),
        )

    def test_api(
        self,
        account_id: int,
        import_definition_id: int,
        *,
        raw_body: str | None = None,
        filter_: Filter | FilterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UclV2UclV2ImportContactsResponse:
        """Create one or more users for an account. Each user is sent as an element in a JSON array.

        Args:
            account_id: Value sent with the request.
            import_definition_id: Value sent with the request.
            raw_body: JSON object with the following required keys: userType, email, firstName, lastName, password.
            filter_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Any | RawError``."""
        return unwrap(
            self._with_raw_response.test_api(
                account_id, import_definition_id, raw_body=raw_body, filter_=filter_, request_options=request_options
            ),
        )

    def update_an_import_definition(
        self,
        account_id: int,
        import_definition_id: str,
        *,
        body: (
            UclV2ImportDefinitionRequestUpdateAnImportDefinition
            | UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.update_an_import_definition(
                account_id, import_definition_id, body=body, request_options=request_options
            ),
        )

    def update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT,
        body: UclV2ContactExternalIdExternalIdRequest | UclV2ContactExternalIdExternalIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to update
            object_type: The object type of the contact to update
            upsert_contact_policy: The policy to update the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match(
                account_id,
                external_id,
                object_type,
                upsert_contact_policy=upsert_contact_policy,
                body=body,
                request_options=request_options,
            ),
        )

    def update_contact_in_the_act_on_contacts_list_by_id(
        self,
        account_id: str,
        id_: str,
        *,
        body: UclV2ContactIdRequest | UclV2ContactIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.update_contact_in_the_act_on_contacts_list_by_id(
                account_id, id_, body=body, request_options=request_options
            ),
        )

    def update_contacts_in_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT,
        body: UclV2ContactEmailRequest | UclV2ContactEmailRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to update
            upsert_contact_policy: The policy to update the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.update_contacts_in_the_act_on_contacts_list_by_email_address(
                account_id,
                email_address,
                upsert_contact_policy=upsert_contact_policy,
                body=body,
                request_options=request_options,
            ),
        )

    def update_fielddefinition(
        self,
        account_id: str,
        field_id: str,
        *,
        body: (
            UclV2SchemaFieldRequestUpdateFielddefinition | UclV2SchemaFieldRequestUpdateFielddefinitionDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            field_id: The fieldId of the field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.update_fielddefinition(
                account_id, field_id, body=body, request_options=request_options
            ),
        )

    def update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: (
            UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated
            | UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 403 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            self._with_raw_response.update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated(
                account_id, segment_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> UclWithRawResponse:
        return self._with_raw_response


class AsyncUcl:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUclWithRawResponse(client, server, auth)

    async def add_a_single_contact_to_the_act_on_contacts_list(
        self,
        account_id: str,
        create_contact_method: CreateContactMethodOrStr,
        *,
        body: UclV2ContactRequest | UclV2ContactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            create_contact_method: The method used for creating a new contact
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 409 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.add_a_single_contact_to_the_act_on_contacts_list(
                account_id, create_contact_method, body=body, request_options=request_options
            ),
        )

    async def add_contacts_to_a_direct_select_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentContactsRequest | UclV2SegmentContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.add_contacts_to_a_direct_select_segment(
                account_id, segment_id, body=body, request_options=request_options
            ),
        )

    async def add_contacts_to_a_direct_select_segment_by_external_id(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.add_contacts_to_a_direct_select_segment_by_external_id(
                account_id, segment_id, body=body, request_options=request_options
            ),
        )

    async def add_field(
        self,
        account_id: str,
        *,
        body: UclV2SchemaFieldRequest | UclV2SchemaFieldRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UclV2SchemaFieldResponse:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(await self._with_raw_response.add_field(account_id, body=body, request_options=request_options))

    async def create_a_segment(
        self,
        account_id: int,
        *,
        body: UclV2SegmentRequest | UclV2SegmentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UclV2SegmentResponse:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 409 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.create_a_segment(account_id, body=body, request_options=request_options)
        )

    async def create_an_import_definition(
        self,
        account_id: int,
        *,
        body: UclV2ImportDefinitionRequest | UclV2ImportDefinitionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UclV2ImportDefinitionResponse:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.create_an_import_definition(
                account_id, body=body, request_options=request_options
            ),
        )

    async def delete_contact_in_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        delete_contact_policy: str | None = "OLDEST_CONTACT",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to delete
            delete_contact_policy: The policy to delete the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 406 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_contact_in_the_act_on_contacts_list_by_email_address(
                account_id, email_address, delete_contact_policy=delete_contact_policy, request_options=request_options
            ),
        )

    async def delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> bool:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to delete
            object_type: The object type of the contact to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 406 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
                account_id, external_id, object_type, request_options=request_options
            ),
        )

    async def delete_contacts_in_the_act_on_contacts_list_by_emails(
        self,
        account_id: str,
        *,
        delete_contact_policy: str | None = "OLDEST_CONTACT",
        body: UclV2ContactEmailsRequest | UclV2ContactEmailsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            delete_contact_policy: The policy to delete the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_contacts_in_the_act_on_contacts_list_by_emails(
                account_id, delete_contact_policy=delete_contact_policy, body=body, request_options=request_options
            ),
        )

    async def delete_contacts_in_the_act_on_contacts_list_by_ids(
        self,
        account_id: str,
        *,
        body: UclV2ContactIdsRequest | UclV2ContactIdsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_contacts_in_the_act_on_contacts_list_by_ids(
                account_id, body=body, request_options=request_options
            ),
        )

    async def delete_field(
        self, account_id: str, field_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            field_id: The fieldId of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(await self._with_raw_response.delete_field(account_id, field_id, request_options=request_options))

    async def delete_import_definition_by_id(
        self, account_id: str, import_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_import_definition_by_id(
                account_id, import_definition_id, request_options=request_options
            ),
        )

    async def delete_segment(
        self, account_id: str, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 403 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_segment(account_id, segment_id, request_options=request_options)
        )

    async def get_all_scores_for_a_contact_by_email_address(
        self, account_id: str, email_address: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_all_scores_for_a_contact_by_email_address(
                account_id, email_address, request_options=request_options
            ),
        )

    async def get_all_scores_for_a_contact_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve the score cards
            object_type: The objectType of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_all_scores_for_a_contact_by_externalid_and_object_type(
                account_id, external_id, object_type, request_options=request_options
            ),
        )

    async def get_all_scores_for_a_contact_by_id(
        self, account_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_all_scores_for_a_contact_by_id(
                account_id, id_, request_options=request_options
            ),
        )

    async def get_all_segments_that_the_contact_belong_by_email_address(
        self, account_id: str, email_address: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_all_segments_that_the_contact_belong_by_email_address(
                account_id, email_address, request_options=request_options
            ),
        )

    async def get_all_segments_that_the_contact_belong_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to find the segments it belongs
            object_type: The objectType of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_all_segments_that_the_contact_belong_by_externalid_and_object_type(
                account_id, external_id, object_type, request_options=request_options
            ),
        )

    async def get_all_segments_that_the_contact_belong_by_id(
        self, account_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_all_segments_that_the_contact_belong_by_id(
                account_id, id_, request_options=request_options
            ),
        )

    async def get_contact_history_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        months_of_past_data: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_history_by_email_address(
                account_id, email_address, months_of_past_data=months_of_past_data, request_options=request_options
            ),
        )

    async def get_contact_history_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        months_of_past_data: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve the timeline data
            object_type: The objectType of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_history_by_externalid_and_object_type(
                account_id,
                external_id,
                object_type,
                months_of_past_data=months_of_past_data,
                request_options=request_options,
            ),
        )

    async def get_contact_history_by_id(
        self,
        account_id: str,
        id_: str,
        *,
        months_of_past_data: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_history_by_id(
                account_id, id_, months_of_past_data=months_of_past_data, request_options=request_options
            ),
        )

    async def get_contact_in_the_act_on_contacts_list_by_cookie_id(
        self, account_id: str, cookie_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            cookie_id: The cookieId of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_in_the_act_on_contacts_list_by_cookie_id(
                account_id, cookie_id, request_options=request_options
            ),
        )

    async def get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve
            object_type: The object type of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
                account_id, external_id, object_type, request_options=request_options
            ),
        )

    async def get_contact_in_the_act_on_contacts_list_by_id(
        self, account_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_in_the_act_on_contacts_list_by_id(
                account_id, id_, request_options=request_options
            ),
        )

    async def get_contacts_from_a_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        page: int | None = 0,
        page_size: int | None = 50,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            page: The page number to return
            page_size: The number of results to return per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contacts_from_a_segment(
                account_id, segment_id, page=page, page_size=page_size, request_options=request_options
            ),
        )

    async def get_contacts_from_the_act_on_contacts_list(
        self,
        account_id: str,
        *,
        created_after: str | None = None,
        created_before: str | None = None,
        page: int | None = 0,
        page_size: int | None = 50,
        updated_after: str | None = None,
        updated_before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            created_after: Optional filter for retrieving records created after the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            created_before: Optional filter for retrieving records created before the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            updated_after: Optional filter for retrieving records updated after the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            updated_before: Optional filter for retrieving records updated before the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contacts_from_the_act_on_contacts_list(
                account_id,
                created_after=created_after,
                created_before=created_before,
                page=page,
                page_size=page_size,
                updated_after=updated_after,
                updated_before=updated_before,
                request_options=request_options,
            ),
        )

    async def get_contacts_from_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        page: int | None = 0,
        page_size: int | None = 2,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contacts_from_the_act_on_contacts_list_by_email_address(
                account_id, email_address, page=page, page_size=page_size, request_options=request_options
            ),
        )

    async def get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned(
        self,
        account_id: str,
        *,
        created_after: str | None = None,
        created_before: str | None = None,
        page: int | None = 0,
        page_size: int | None = 50,
        updated_after: str | None = None,
        updated_before: str | None = None,
        body: UclV2ContactByFieldsRequest | UclV2ContactByFieldsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            created_after: Optional filter for retrieving records created after the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            created_before: Optional filter for retrieving records created before the specified timestamp in seconds
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            updated_after: Optional filter for retrieving records updated after the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            updated_before: Optional filter for retrieving records updated before the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned(
                account_id,
                created_after=created_after,
                created_before=created_before,
                page=page,
                page_size=page_size,
                updated_after=updated_after,
                updated_before=updated_before,
                body=body,
                request_options=request_options,
            ),
        )

    async def get_import_definition_by_id(
        self, account_id: str, import_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_import_definition_by_id(
                account_id, import_definition_id, request_options=request_options
            ),
        )

    async def get_import_definitions(
        self, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(await self._with_raw_response.get_import_definitions(account_id, request_options=request_options))

    async def get_import_status(
        self, account_id: str, import_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> UclV2ImportStatusResponse:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_id: The Id of the import to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_import_status(account_id, import_id, request_options=request_options)
        )

    async def get_schema(
        self,
        account_id: str,
        *,
        skip_hidden: bool | None = True,
        skip_read_only: bool | None = True,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            skip_hidden: If hidden columns should be included in the response
            skip_read_only: If read-only columns should be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_schema(
                account_id, skip_hidden=skip_hidden, skip_read_only=skip_read_only, request_options=request_options
            ),
        )

    async def get_segment_by_id(
        self, account_id: str, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_segment_by_id(account_id, segment_id, request_options=request_options)
        )

    async def get_segments(
        self,
        account_id: str,
        *,
        page: int | None = 0,
        page_size: int | None = 50,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            page: The page number to retrieve
            page_size: The number of results to return per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.get_segments(
                account_id, page=page, page_size=page_size, request_options=request_options
            ),
        )

    async def import_contacts(
        self,
        account_id: int,
        import_definition_id: int,
        *,
        cleanup_import_definition: bool | None = False,
        body: UclV2ImportContactsRequest | UclV2ImportContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UclV2ImportContactsResponse:
        """Send a ``POST`` request.

        Args:
            account_id: accountId
            import_definition_id: The id of the import definition
            cleanup_import_definition: Whether to delete the import definition after the import
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 401 403 413 415 500 ``error`` is ``UclV2ImportContacts400ErrorImportContacts | Any |
                RawError``."""
        return unwrap(
            await self._with_raw_response.import_contacts(
                account_id,
                import_definition_id,
                cleanup_import_definition=cleanup_import_definition,
                body=body,
                request_options=request_options,
            ),
        )

    async def remove_contacts_from_direct_select_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: (
            UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment
            | UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.remove_contacts_from_direct_select_segment(
                account_id, segment_id, body=body, request_options=request_options
            ),
        )

    async def remove_contacts_from_direct_select_segment_by_email(
        self,
        account_id: str,
        segment_id: str,
        email: str,
        *,
        policy: str = "OLDEST_CONTACT",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            email: The contact email for this request
            policy: The policy for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.remove_contacts_from_direct_select_segment_by_email(
                account_id, segment_id, email, policy=policy, request_options=request_options
            ),
        )

    async def remove_contacts_from_direct_select_segment_by_external_id(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.remove_contacts_from_direct_select_segment_by_external_id(
                account_id, segment_id, body=body, request_options=request_options
            ),
        )

    async def test_api(
        self,
        account_id: int,
        import_definition_id: int,
        *,
        raw_body: str | None = None,
        filter_: Filter | FilterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UclV2UclV2ImportContactsResponse:
        """Create one or more users for an account. Each user is sent as an element in a JSON array.

        Args:
            account_id: Value sent with the request.
            import_definition_id: Value sent with the request.
            raw_body: JSON object with the following required keys: userType, email, firstName, lastName, password.
            filter_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.test_api(
                account_id, import_definition_id, raw_body=raw_body, filter_=filter_, request_options=request_options
            ),
        )

    async def update_an_import_definition(
        self,
        account_id: int,
        import_definition_id: str,
        *,
        body: (
            UclV2ImportDefinitionRequestUpdateAnImportDefinition
            | UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.update_an_import_definition(
                account_id, import_definition_id, body=body, request_options=request_options
            ),
        )

    async def update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT,
        body: UclV2ContactExternalIdExternalIdRequest | UclV2ContactExternalIdExternalIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to update
            object_type: The object type of the contact to update
            upsert_contact_policy: The policy to update the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match(
                account_id,
                external_id,
                object_type,
                upsert_contact_policy=upsert_contact_policy,
                body=body,
                request_options=request_options,
            ),
        )

    async def update_contact_in_the_act_on_contacts_list_by_id(
        self,
        account_id: str,
        id_: str,
        *,
        body: UclV2ContactIdRequest | UclV2ContactIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_in_the_act_on_contacts_list_by_id(
                account_id, id_, body=body, request_options=request_options
            ),
        )

    async def update_contacts_in_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT,
        body: UclV2ContactEmailRequest | UclV2ContactEmailRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to update
            upsert_contact_policy: The policy to update the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 406 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.update_contacts_in_the_act_on_contacts_list_by_email_address(
                account_id,
                email_address,
                upsert_contact_policy=upsert_contact_policy,
                body=body,
                request_options=request_options,
            ),
        )

    async def update_fielddefinition(
        self,
        account_id: str,
        field_id: str,
        *,
        body: (
            UclV2SchemaFieldRequestUpdateFielddefinition | UclV2SchemaFieldRequestUpdateFielddefinitionDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            field_id: The fieldId of the field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 415 500 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.update_fielddefinition(
                account_id, field_id, body=body, request_options=request_options
            ),
        )

    async def update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: (
            UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated
            | UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 403 404 415 ``error`` is ``dict[str, Any] | Any | RawError``."""
        return unwrap(
            await self._with_raw_response.update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated(
                account_id, segment_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncUclWithRawResponse:
        return self._with_raw_response


class UclWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_a_single_contact_to_the_act_on_contacts_list(
        self,
        account_id: str,
        create_contact_method: CreateContactMethodOrStr,
        *,
        body: UclV2ContactRequest | UclV2ContactRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddASingleContactToTheActOnContactsListErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            create_contact_method: The method used for creating a new contact
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[param[CreateContactMethodOrStr]("createContactMethod", create_contact_method)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactRequest | UclV2ContactRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=add_a_single_contact_to_the_act_on_contacts_list_error_mapper,
            request_options=request_options,
        )

    def add_contacts_to_a_direct_select_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentContactsRequest | UclV2SegmentContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddContactsToADirectSelectSegmentErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/contacts"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2SegmentContactsRequest | UclV2SegmentContactsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=add_contacts_to_a_direct_select_segment_error_mapper,
            request_options=request_options,
        )

    def add_contacts_to_a_direct_select_segment_by_external_id(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddContactsToADirectSelectSegmentByExternalIdErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/externalId/contacts"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=add_contacts_to_a_direct_select_segment_by_external_id_error_mapper,
            request_options=request_options,
        )

    def add_field(
        self,
        account_id: str,
        *,
        body: UclV2SchemaFieldRequest | UclV2SchemaFieldRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UclV2SchemaFieldResponse, AddFieldErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/schema/field/"),
            path_params=[param[str]("accountId", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2SchemaFieldRequest | UclV2SchemaFieldRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[UclV2SchemaFieldResponse],
            error_mapper=add_field_error_mapper,
            request_options=request_options,
        )

    def create_a_segment(
        self,
        account_id: int,
        *,
        body: UclV2SegmentRequest | UclV2SegmentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UclV2SegmentResponse, CreateASegmentErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/"),
            path_params=[param[int]("accountId", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2SegmentRequest | UclV2SegmentRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[UclV2SegmentResponse],
            error_mapper=create_a_segment_error_mapper,
            request_options=request_options,
        )

    def create_an_import_definition(
        self,
        account_id: int,
        *,
        body: UclV2ImportDefinitionRequest | UclV2ImportDefinitionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UclV2ImportDefinitionResponse, CreateAnImportDefinitionErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/import/definition"),
            path_params=[param[int]("accountId", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ImportDefinitionRequest | UclV2ImportDefinitionRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[UclV2ImportDefinitionResponse],
            error_mapper=create_an_import_definition_error_mapper,
            request_options=request_options,
        )

    def delete_contact_in_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        delete_contact_policy: str | None = "OLDEST_CONTACT",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactInTheActOnContactsListByEmailAddressErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to delete
            delete_contact_policy: The policy to delete the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/email/{emailAddress}"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            query_params=[param[str | None]("deleteContactPolicy", delete_contact_policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_contact_in_the_act_on_contacts_list_by_email_address_error_mapper,
            request_options=request_options,
        )

    def delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[bool, DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to delete
            object_type: The object type of the contact to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/externalId/{objectType}/{externalId}"),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[bool],
            error_mapper=delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error_mapper,
            request_options=request_options,
        )

    def delete_contacts_in_the_act_on_contacts_list_by_emails(
        self,
        account_id: str,
        *,
        delete_contact_policy: str | None = "OLDEST_CONTACT",
        body: UclV2ContactEmailsRequest | UclV2ContactEmailsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactsInTheActOnContactsListByEmailsErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            delete_contact_policy: The policy to delete the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/emails"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[param[str | None]("deleteContactPolicy", delete_contact_policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactEmailsRequest | UclV2ContactEmailsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_contacts_in_the_act_on_contacts_list_by_emails_error_mapper,
            request_options=request_options,
        )

    def delete_contacts_in_the_act_on_contacts_list_by_ids(
        self,
        account_id: str,
        *,
        body: UclV2ContactIdsRequest | UclV2ContactIdsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactsInTheActOnContactsListByIdsErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/ids"),
            path_params=[param[str]("accountId", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactIdsRequest | UclV2ContactIdsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_contacts_in_the_act_on_contacts_list_by_ids_error_mapper,
            request_options=request_options,
        )

    def delete_field(
        self, account_id: str, field_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFieldErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            field_id: The fieldId of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/schema/field/{fieldId}"),
            path_params=[param[str]("accountId", account_id), param[str]("fieldId", field_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_field_error_mapper,
            request_options=request_options,
        )

    def delete_import_definition_by_id(
        self, account_id: str, import_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteImportDefinitionByIdErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/import/definition/{importDefinitionId}"),
            path_params=[param[str]("accountId", account_id), param[str]("importDefinitionId", import_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_import_definition_by_id_error_mapper,
            request_options=request_options,
        )

    def delete_segment(
        self, account_id: str, segment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSegmentErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_segment_error_mapper,
            request_options=request_options,
        )

    def get_all_scores_for_a_contact_by_email_address(
        self, account_id: str, email_address: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetAllScoresForAContactByEmailAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/email/{emailAddress}/scores"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_all_scores_for_a_contact_by_email_address_error_mapper,
            request_options=request_options,
        )

    def get_all_scores_for_a_contact_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetAllScoresForAContactByExternalidAndObjectTypeErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve the score cards
            object_type: The objectType of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ucl/v2/{accountId}/contactReport/externalId/{objectType}/{externalId}/scores"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_all_scores_for_a_contact_by_externalid_and_object_type_error_mapper,
            request_options=request_options,
        )

    def get_all_scores_for_a_contact_by_id(
        self, account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetAllScoresForAContactByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/id/{id}/scores"),
            path_params=[param[str]("accountId", account_id), param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_all_scores_for_a_contact_by_id_error_mapper,
            request_options=request_options,
        )

    def get_all_segments_that_the_contact_belong_by_email_address(
        self, account_id: str, email_address: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByEmailAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/email/{emailAddress}/segments"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_all_segments_that_the_contact_belong_by_email_address_error_mapper,
            request_options=request_options,
        )

    def get_all_segments_that_the_contact_belong_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByExternalidAndObjectTypeErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to find the segments it belongs
            object_type: The objectType of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ucl/v2/{accountId}/contactReport/externalId/{objectType}/{externalId}/segments"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_all_segments_that_the_contact_belong_by_externalid_and_object_type_error_mapper,
            request_options=request_options,
        )

    def get_all_segments_that_the_contact_belong_by_id(
        self, account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/id/{id}/segments"),
            path_params=[param[str]("accountId", account_id), param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_all_segments_that_the_contact_belong_by_id_error_mapper,
            request_options=request_options,
        )

    def get_contact_history_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        months_of_past_data: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactHistoryByEmailAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/email/{emailAddress}/activity"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            query_params=[param[str | None]("monthsOfPastData", months_of_past_data)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_contact_history_by_email_address_error_mapper,
            request_options=request_options,
        )

    def get_contact_history_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        months_of_past_data: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactHistoryByExternalidAndObjectTypeErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve the timeline data
            object_type: The objectType of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ucl/v2/{accountId}/contactReport/externalId/{objectType}/{externalId}/activity"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            query_params=[param[str | None]("monthsOfPastData", months_of_past_data)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_contact_history_by_externalid_and_object_type_error_mapper,
            request_options=request_options,
        )

    def get_contact_history_by_id(
        self,
        account_id: str,
        id_: str,
        *,
        months_of_past_data: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactHistoryByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/id/{id}/activity"),
            path_params=[param[str]("accountId", account_id), param[str]("id", id_)],
            query_params=[param[str | None]("monthsOfPastData", months_of_past_data)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_contact_history_by_id_error_mapper,
            request_options=request_options,
        )

    def get_contact_in_the_act_on_contacts_list_by_cookie_id(
        self, account_id: str, cookie_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetContactInTheActOnContactsListByCookieIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            cookie_id: The cookieId of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/cookieId/{cookieId}"),
            path_params=[param[str]("accountId", account_id), param[str]("cookieId", cookie_id)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_contact_in_the_act_on_contacts_list_by_cookie_id_error_mapper,
            request_options=request_options,
        )

    def get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve
            object_type: The object type of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/externalId/{objectType}/{externalId}"),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error_mapper,
            request_options=request_options,
        )

    def get_contact_in_the_act_on_contacts_list_by_id(
        self, account_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetContactInTheActOnContactsListByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/id/{id}"),
            path_params=[param[str]("accountId", account_id), param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_contact_in_the_act_on_contacts_list_by_id_error_mapper,
            request_options=request_options,
        )

    def get_contacts_from_a_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        page: int | None = 0,
        page_size: int | None = 50,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactsFromASegmentErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            page: The page number to return
            page_size: The number of results to return per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/contacts"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            query_params=[param[int | None]("page", page), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_contacts_from_a_segment_error_mapper,
            request_options=request_options,
        )

    def get_contacts_from_the_act_on_contacts_list(
        self,
        account_id: str,
        *,
        created_after: str | None = None,
        created_before: str | None = None,
        page: int | None = 0,
        page_size: int | None = 50,
        updated_after: str | None = None,
        updated_before: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            created_after: Optional filter for retrieving records created after the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            created_before: Optional filter for retrieving records created before the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            updated_after: Optional filter for retrieving records updated after the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            updated_before: Optional filter for retrieving records updated before the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[
                param[str | None]("createdAfter", created_after),
                param[str | None]("createdBefore", created_before),
                param[int | None]("page", page),
                param[int | None]("pageSize", page_size),
                param[str | None]("updatedAfter", updated_after),
                param[str | None]("updatedBefore", updated_before),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_contacts_from_the_act_on_contacts_list_error_mapper,
            request_options=request_options,
        )

    def get_contacts_from_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        page: int | None = 0,
        page_size: int | None = 2,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListByEmailAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/email/{emailAddress}"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            query_params=[param[int | None]("page", page), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_contacts_from_the_act_on_contacts_list_by_email_address_error_mapper,
            request_options=request_options,
        )

    def get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned(
        self,
        account_id: str,
        *,
        created_after: str | None = None,
        created_before: str | None = None,
        page: int | None = 0,
        page_size: int | None = 50,
        updated_after: str | None = None,
        updated_before: str | None = None,
        body: UclV2ContactByFieldsRequest | UclV2ContactByFieldsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            created_after: Optional filter for retrieving records created after the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            created_before: Optional filter for retrieving records created before the specified timestamp in seconds
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            updated_after: Optional filter for retrieving records updated after the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            updated_before: Optional filter for retrieving records updated before the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/byFields"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[
                param[str | None]("createdAfter", created_after),
                param[str | None]("createdBefore", created_before),
                param[int | None]("page", page),
                param[int | None]("pageSize", page_size),
                param[str | None]("updatedAfter", updated_after),
                param[str | None]("updatedBefore", updated_before),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactByFieldsRequest | UclV2ContactByFieldsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned_error_mapper,
            request_options=request_options,
        )

    def get_import_definition_by_id(
        self, account_id: str, import_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetImportDefinitionByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/import/definition/{importDefinitionId}"),
            path_params=[param[str]("accountId", account_id), param[str]("importDefinitionId", import_definition_id)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_import_definition_by_id_error_mapper,
            request_options=request_options,
        )

    def get_import_definitions(
        self, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetImportDefinitionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/import/definition"),
            path_params=[param[str]("accountId", account_id)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_import_definitions_error_mapper,
            request_options=request_options,
        )

    def get_import_status(
        self, account_id: str, import_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[UclV2ImportStatusResponse, GetImportStatusErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_id: The Id of the import to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/import/status/{importId}"),
            path_params=[param[str]("accountId", account_id), param[str]("importId", import_id)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[UclV2ImportStatusResponse],
            error_mapper=get_import_status_error_mapper,
            request_options=request_options,
        )

    def get_schema(
        self,
        account_id: str,
        *,
        skip_hidden: bool | None = True,
        skip_read_only: bool | None = True,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetSchemaErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            skip_hidden: If hidden columns should be included in the response
            skip_read_only: If read-only columns should be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/schema/"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[
                param[bool | None]("skipHidden", skip_hidden),
                param[bool | None]("skipReadOnly", skip_read_only),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_schema_error_mapper,
            request_options=request_options,
        )

    def get_segment_by_id(
        self, account_id: str, segment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetSegmentByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_segment_by_id_error_mapper,
            request_options=request_options,
        )

    def get_segments(
        self,
        account_id: str,
        *,
        page: int | None = 0,
        page_size: int | None = 50,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetSegmentsErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            page: The page number to retrieve
            page_size: The number of results to return per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[param[int | None]("page", page), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_segments_error_mapper,
            request_options=request_options,
        )

    def import_contacts(
        self,
        account_id: int,
        import_definition_id: int,
        *,
        cleanup_import_definition: bool | None = False,
        body: UclV2ImportContactsRequest | UclV2ImportContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UclV2ImportContactsResponse, ImportContactsErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: accountId
            import_definition_id: The id of the import definition
            cleanup_import_definition: Whether to delete the import definition after the import
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/import/contacts/{importDefinitionId}"),
            path_params=[param[int]("accountId", account_id), param[int]("importDefinitionId", import_definition_id)],
            query_params=[param[bool | None]("cleanupImportDefinition", cleanup_import_definition)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ImportContactsRequest | UclV2ImportContactsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[UclV2ImportContactsResponse],
            error_mapper=import_contacts_error_mapper,
            request_options=request_options,
        )

    def remove_contacts_from_direct_select_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: (
            UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment
            | UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/contacts"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment
                    | UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_contacts_from_direct_select_segment_error_mapper,
            request_options=request_options,
        )

    def remove_contacts_from_direct_select_segment_by_email(
        self,
        account_id: str,
        segment_id: str,
        email: str,
        *,
        policy: str = "OLDEST_CONTACT",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentByEmailErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            email: The contact email for this request
            policy: The policy for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/email/contact"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            query_params=[param[str]("email", email), param[str]("policy", policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_contacts_from_direct_select_segment_by_email_error_mapper,
            request_options=request_options,
        )

    def remove_contacts_from_direct_select_segment_by_external_id(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/externalId/contacts"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=remove_contacts_from_direct_select_segment_by_external_id_error_mapper,
            request_options=request_options,
        )

    def test_api(
        self,
        account_id: int,
        import_definition_id: int,
        *,
        raw_body: str | None = None,
        filter_: Filter | FilterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UclV2UclV2ImportContactsResponse, TestApiErrorBody]:
        """Create one or more users for an account. Each user is sent as an element in a JSON array.

        Args:
            account_id: Value sent with the request.
            import_definition_id: Value sent with the request.
            raw_body: JSON object with the following required keys: userType, email, firstName, lastName, password.
            filter_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/ucl/v2/{accountId}/import/contacts/{importDefinitionId}"),
            path_params=[param[int]("accountId", account_id), param[int]("importDefinitionId", import_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("RAW_BODY", raw_body), param[Filter | FilterDict | None]("filter", filter_)
            ),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[UclV2UclV2ImportContactsResponse],
            error_mapper=test_api_error_mapper,
            request_options=request_options,
        )

    def update_an_import_definition(
        self,
        account_id: int,
        import_definition_id: str,
        *,
        body: (
            UclV2ImportDefinitionRequestUpdateAnImportDefinition
            | UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateAnImportDefinitionErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/import/definition/{importDefinitionId}"),
            path_params=[param[int]("accountId", account_id), param[str]("importDefinitionId", import_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    UclV2ImportDefinitionRequestUpdateAnImportDefinition
                    | UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_an_import_definition_error_mapper,
            request_options=request_options,
        )

    def update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT,
        body: UclV2ContactExternalIdExternalIdRequest | UclV2ContactExternalIdExternalIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        dict[str, Any], UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to update
            object_type: The object type of the contact to update
            upsert_contact_policy: The policy to update the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/externalId/{objectType}/{externalId}"),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            query_params=[param[UpsertContactPolicyOrStr | None]("upsertContactPolicy", upsert_contact_policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UclV2ContactExternalIdExternalIdRequest | UclV2ContactExternalIdExternalIdRequestDict | None
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match_error_mapper,
            request_options=request_options,
        )

    def update_contact_in_the_act_on_contacts_list_by_id(
        self,
        account_id: str,
        id_: str,
        *,
        body: UclV2ContactIdRequest | UclV2ContactIdRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactInTheActOnContactsListByIdErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/id/{id}"),
            path_params=[param[str]("accountId", account_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactIdRequest | UclV2ContactIdRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contact_in_the_act_on_contacts_list_by_id_error_mapper,
            request_options=request_options,
        )

    def update_contacts_in_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT,
        body: UclV2ContactEmailRequest | UclV2ContactEmailRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactsInTheActOnContactsListByEmailAddressErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to update
            upsert_contact_policy: The policy to update the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/email/{emailAddress}"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            query_params=[param[UpsertContactPolicyOrStr | None]("upsertContactPolicy", upsert_contact_policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactEmailRequest | UclV2ContactEmailRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_contacts_in_the_act_on_contacts_list_by_email_address_error_mapper,
            request_options=request_options,
        )

    def update_fielddefinition(
        self,
        account_id: str,
        field_id: str,
        *,
        body: (
            UclV2SchemaFieldRequestUpdateFielddefinition | UclV2SchemaFieldRequestUpdateFielddefinitionDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFielddefinitionErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            field_id: The fieldId of the field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/schema/field/{fieldId}"),
            path_params=[param[str]("accountId", account_id), param[str]("fieldId", field_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UclV2SchemaFieldRequestUpdateFielddefinition | UclV2SchemaFieldRequestUpdateFielddefinitionDict | None
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_fielddefinition_error_mapper,
            request_options=request_options,
        )

    def update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: (
            UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated
            | UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated
                    | UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated_error_mapper,
            request_options=request_options,
        )


class AsyncUclWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_a_single_contact_to_the_act_on_contacts_list(
        self,
        account_id: str,
        create_contact_method: CreateContactMethodOrStr,
        *,
        body: UclV2ContactRequest | UclV2ContactRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddASingleContactToTheActOnContactsListErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            create_contact_method: The method used for creating a new contact
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[param[CreateContactMethodOrStr]("createContactMethod", create_contact_method)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactRequest | UclV2ContactRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=add_a_single_contact_to_the_act_on_contacts_list_error_mapper,
            request_options=request_options,
        )

    async def add_contacts_to_a_direct_select_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentContactsRequest | UclV2SegmentContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddContactsToADirectSelectSegmentErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/contacts"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2SegmentContactsRequest | UclV2SegmentContactsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=add_contacts_to_a_direct_select_segment_error_mapper,
            request_options=request_options,
        )

    async def add_contacts_to_a_direct_select_segment_by_external_id(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddContactsToADirectSelectSegmentByExternalIdErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/externalId/contacts"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=add_contacts_to_a_direct_select_segment_by_external_id_error_mapper,
            request_options=request_options,
        )

    async def add_field(
        self,
        account_id: str,
        *,
        body: UclV2SchemaFieldRequest | UclV2SchemaFieldRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UclV2SchemaFieldResponse, AddFieldErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/schema/field/"),
            path_params=[param[str]("accountId", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2SchemaFieldRequest | UclV2SchemaFieldRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[UclV2SchemaFieldResponse],
            error_mapper=add_field_error_mapper,
            request_options=request_options,
        )

    async def create_a_segment(
        self,
        account_id: int,
        *,
        body: UclV2SegmentRequest | UclV2SegmentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UclV2SegmentResponse, CreateASegmentErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/"),
            path_params=[param[int]("accountId", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2SegmentRequest | UclV2SegmentRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[UclV2SegmentResponse],
            error_mapper=create_a_segment_error_mapper,
            request_options=request_options,
        )

    async def create_an_import_definition(
        self,
        account_id: int,
        *,
        body: UclV2ImportDefinitionRequest | UclV2ImportDefinitionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UclV2ImportDefinitionResponse, CreateAnImportDefinitionErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/import/definition"),
            path_params=[param[int]("accountId", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ImportDefinitionRequest | UclV2ImportDefinitionRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[UclV2ImportDefinitionResponse],
            error_mapper=create_an_import_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_contact_in_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        delete_contact_policy: str | None = "OLDEST_CONTACT",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactInTheActOnContactsListByEmailAddressErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to delete
            delete_contact_policy: The policy to delete the contact
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/email/{emailAddress}"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            query_params=[param[str | None]("deleteContactPolicy", delete_contact_policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_contact_in_the_act_on_contacts_list_by_email_address_error_mapper,
            request_options=request_options,
        )

    async def delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[bool, DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to delete
            object_type: The object type of the contact to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/externalId/{objectType}/{externalId}"),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[bool],
            error_mapper=delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error_mapper,
            request_options=request_options,
        )

    async def delete_contacts_in_the_act_on_contacts_list_by_emails(
        self,
        account_id: str,
        *,
        delete_contact_policy: str | None = "OLDEST_CONTACT",
        body: UclV2ContactEmailsRequest | UclV2ContactEmailsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactsInTheActOnContactsListByEmailsErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            delete_contact_policy: The policy to delete the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/emails"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[param[str | None]("deleteContactPolicy", delete_contact_policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactEmailsRequest | UclV2ContactEmailsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_contacts_in_the_act_on_contacts_list_by_emails_error_mapper,
            request_options=request_options,
        )

    async def delete_contacts_in_the_act_on_contacts_list_by_ids(
        self,
        account_id: str,
        *,
        body: UclV2ContactIdsRequest | UclV2ContactIdsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteContactsInTheActOnContactsListByIdsErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/ids"),
            path_params=[param[str]("accountId", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactIdsRequest | UclV2ContactIdsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_contacts_in_the_act_on_contacts_list_by_ids_error_mapper,
            request_options=request_options,
        )

    async def delete_field(
        self, account_id: str, field_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFieldErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            field_id: The fieldId of the field to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/schema/field/{fieldId}"),
            path_params=[param[str]("accountId", account_id), param[str]("fieldId", field_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_field_error_mapper,
            request_options=request_options,
        )

    async def delete_import_definition_by_id(
        self, account_id: str, import_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteImportDefinitionByIdErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/import/definition/{importDefinitionId}"),
            path_params=[param[str]("accountId", account_id), param[str]("importDefinitionId", import_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_import_definition_by_id_error_mapper,
            request_options=request_options,
        )

    async def delete_segment(
        self, account_id: str, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSegmentErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_segment_error_mapper,
            request_options=request_options,
        )

    async def get_all_scores_for_a_contact_by_email_address(
        self, account_id: str, email_address: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetAllScoresForAContactByEmailAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/email/{emailAddress}/scores"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_all_scores_for_a_contact_by_email_address_error_mapper,
            request_options=request_options,
        )

    async def get_all_scores_for_a_contact_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetAllScoresForAContactByExternalidAndObjectTypeErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve the score cards
            object_type: The objectType of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ucl/v2/{accountId}/contactReport/externalId/{objectType}/{externalId}/scores"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_all_scores_for_a_contact_by_externalid_and_object_type_error_mapper,
            request_options=request_options,
        )

    async def get_all_scores_for_a_contact_by_id(
        self, account_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetAllScoresForAContactByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve the score cards
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/id/{id}/scores"),
            path_params=[param[str]("accountId", account_id), param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_all_scores_for_a_contact_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_all_segments_that_the_contact_belong_by_email_address(
        self, account_id: str, email_address: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByEmailAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/email/{emailAddress}/segments"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_all_segments_that_the_contact_belong_by_email_address_error_mapper,
            request_options=request_options,
        )

    async def get_all_segments_that_the_contact_belong_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByExternalidAndObjectTypeErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to find the segments it belongs
            object_type: The objectType of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ucl/v2/{accountId}/contactReport/externalId/{objectType}/{externalId}/segments"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_all_segments_that_the_contact_belong_by_externalid_and_object_type_error_mapper,
            request_options=request_options,
        )

    async def get_all_segments_that_the_contact_belong_by_id(
        self, account_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetAllSegmentsThatTheContactBelongByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to find the segments it belongs
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/id/{id}/segments"),
            path_params=[param[str]("accountId", account_id), param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_all_segments_that_the_contact_belong_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_contact_history_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        months_of_past_data: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactHistoryByEmailAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/email/{emailAddress}/activity"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            query_params=[param[str | None]("monthsOfPastData", months_of_past_data)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_contact_history_by_email_address_error_mapper,
            request_options=request_options,
        )

    async def get_contact_history_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        months_of_past_data: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactHistoryByExternalidAndObjectTypeErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve the timeline data
            object_type: The objectType of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/ucl/v2/{accountId}/contactReport/externalId/{objectType}/{externalId}/activity"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            query_params=[param[str | None]("monthsOfPastData", months_of_past_data)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_contact_history_by_externalid_and_object_type_error_mapper,
            request_options=request_options,
        )

    async def get_contact_history_by_id(
        self,
        account_id: str,
        id_: str,
        *,
        months_of_past_data: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactHistoryByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve the timeline data
            months_of_past_data: The number of past months of data to retrieve the activities
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contactReport/id/{id}/activity"),
            path_params=[param[str]("accountId", account_id), param[str]("id", id_)],
            query_params=[param[str | None]("monthsOfPastData", months_of_past_data)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_contact_history_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_contact_in_the_act_on_contacts_list_by_cookie_id(
        self, account_id: str, cookie_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetContactInTheActOnContactsListByCookieIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            cookie_id: The cookieId of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/cookieId/{cookieId}"),
            path_params=[param[str]("accountId", account_id), param[str]("cookieId", cookie_id)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_contact_in_the_act_on_contacts_list_by_cookie_id_error_mapper,
            request_options=request_options,
        )

    async def get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to retrieve
            object_type: The object type of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/externalId/{objectType}/{externalId}"),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error_mapper,
            request_options=request_options,
        )

    async def get_contact_in_the_act_on_contacts_list_by_id(
        self, account_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetContactInTheActOnContactsListByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/id/{id}"),
            path_params=[param[str]("accountId", account_id), param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_contact_in_the_act_on_contacts_list_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_contacts_from_a_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        page: int | None = 0,
        page_size: int | None = 50,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactsFromASegmentErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            page: The page number to return
            page_size: The number of results to return per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/contacts"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            query_params=[param[int | None]("page", page), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_contacts_from_a_segment_error_mapper,
            request_options=request_options,
        )

    async def get_contacts_from_the_act_on_contacts_list(
        self,
        account_id: str,
        *,
        created_after: str | None = None,
        created_before: str | None = None,
        page: int | None = 0,
        page_size: int | None = 50,
        updated_after: str | None = None,
        updated_before: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            created_after: Optional filter for retrieving records created after the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            created_before: Optional filter for retrieving records created before the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            updated_after: Optional filter for retrieving records updated after the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            updated_before: Optional filter for retrieving records updated before the specified timestamp in seconds
                <p>Use Example Value: Unix Timestamp in seconds</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[
                param[str | None]("createdAfter", created_after),
                param[str | None]("createdBefore", created_before),
                param[int | None]("page", page),
                param[int | None]("pageSize", page_size),
                param[str | None]("updatedAfter", updated_after),
                param[str | None]("updatedBefore", updated_before),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_contacts_from_the_act_on_contacts_list_error_mapper,
            request_options=request_options,
        )

    async def get_contacts_from_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        page: int | None = 0,
        page_size: int | None = 2,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListByEmailAddressErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to retrieve
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/email/{emailAddress}"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            query_params=[param[int | None]("page", page), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_contacts_from_the_act_on_contacts_list_by_email_address_error_mapper,
            request_options=request_options,
        )

    async def get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned(
        self,
        account_id: str,
        *,
        created_after: str | None = None,
        created_before: str | None = None,
        page: int | None = 0,
        page_size: int | None = 50,
        updated_after: str | None = None,
        updated_before: str | None = None,
        body: UclV2ContactByFieldsRequest | UclV2ContactByFieldsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            created_after: Optional filter for retrieving records created after the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            created_before: Optional filter for retrieving records created before the specified timestamp in seconds
            page: The page number to retrieve
            page_size: The number of records to retrieve per page
            updated_after: Optional filter for retrieving records updated after the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            updated_before: Optional filter for retrieving records updated before the specified timestamp in seconds
                <p>Use example value: Unix Timestamp in seconds</p>
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/byFields"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[
                param[str | None]("createdAfter", created_after),
                param[str | None]("createdBefore", created_before),
                param[int | None]("page", page),
                param[int | None]("pageSize", page_size),
                param[str | None]("updatedAfter", updated_after),
                param[str | None]("updatedBefore", updated_before),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactByFieldsRequest | UclV2ContactByFieldsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned_error_mapper,
            request_options=request_options,
        )

    async def get_import_definition_by_id(
        self, account_id: str, import_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetImportDefinitionByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/import/definition/{importDefinitionId}"),
            path_params=[param[str]("accountId", account_id), param[str]("importDefinitionId", import_definition_id)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_import_definition_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_import_definitions(
        self, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetImportDefinitionsErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/import/definition"),
            path_params=[param[str]("accountId", account_id)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_import_definitions_error_mapper,
            request_options=request_options,
        )

    async def get_import_status(
        self, account_id: str, import_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[UclV2ImportStatusResponse, GetImportStatusErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_id: The Id of the import to retrieve
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/import/status/{importId}"),
            path_params=[param[str]("accountId", account_id), param[str]("importId", import_id)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[UclV2ImportStatusResponse],
            error_mapper=get_import_status_error_mapper,
            request_options=request_options,
        )

    async def get_schema(
        self,
        account_id: str,
        *,
        skip_hidden: bool | None = True,
        skip_read_only: bool | None = True,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetSchemaErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            skip_hidden: If hidden columns should be included in the response
            skip_read_only: If read-only columns should be included in the response
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/schema/"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[
                param[bool | None]("skipHidden", skip_hidden),
                param[bool | None]("skipReadOnly", skip_read_only),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_schema_error_mapper,
            request_options=request_options,
        )

    async def get_segment_by_id(
        self, account_id: str, segment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetSegmentByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_segment_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_segments(
        self,
        account_id: str,
        *,
        page: int | None = 0,
        page_size: int | None = 50,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetSegmentsErrorBody]:
        """Send a ``GET`` request.

        Args:
            account_id: The Act-On account Id for this request
            page: The page number to retrieve
            page_size: The number of results to return per page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[param[int | None]("page", page), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_segments_error_mapper,
            request_options=request_options,
        )

    async def import_contacts(
        self,
        account_id: int,
        import_definition_id: int,
        *,
        cleanup_import_definition: bool | None = False,
        body: UclV2ImportContactsRequest | UclV2ImportContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UclV2ImportContactsResponse, ImportContactsErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: accountId
            import_definition_id: The id of the import definition
            cleanup_import_definition: Whether to delete the import definition after the import
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/{accountId}/import/contacts/{importDefinitionId}"),
            path_params=[param[int]("accountId", account_id), param[int]("importDefinitionId", import_definition_id)],
            query_params=[param[bool | None]("cleanupImportDefinition", cleanup_import_definition)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ImportContactsRequest | UclV2ImportContactsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[UclV2ImportContactsResponse],
            error_mapper=import_contacts_error_mapper,
            request_options=request_options,
        )

    async def remove_contacts_from_direct_select_segment(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: (
            UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment
            | UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/contacts"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment
                    | UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_contacts_from_direct_select_segment_error_mapper,
            request_options=request_options,
        )

    async def remove_contacts_from_direct_select_segment_by_email(
        self,
        account_id: str,
        segment_id: str,
        email: str,
        *,
        policy: str = "OLDEST_CONTACT",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentByEmailErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            email: The contact email for this request
            policy: The policy for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/email/contact"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            query_params=[param[str]("email", email), param[str]("policy", policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_contacts_from_direct_select_segment_by_email_error_mapper,
            request_options=request_options,
        )

    async def remove_contacts_from_direct_select_segment_by_external_id(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RemoveContactsFromDirectSelectSegmentByExternalIdErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}/externalId/contacts"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2SegmentExternalIdContactsRequest | UclV2SegmentExternalIdContactsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=remove_contacts_from_direct_select_segment_by_external_id_error_mapper,
            request_options=request_options,
        )

    async def test_api(
        self,
        account_id: int,
        import_definition_id: int,
        *,
        raw_body: str | None = None,
        filter_: Filter | FilterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UclV2UclV2ImportContactsResponse, TestApiErrorBody]:
        """Create one or more users for an account. Each user is sent as an element in a JSON array.

        Args:
            account_id: Value sent with the request.
            import_definition_id: Value sent with the request.
            raw_body: JSON object with the following required keys: userType, email, firstName, lastName, password.
            filter_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ucl/v2/ucl/v2/{accountId}/import/contacts/{importDefinitionId}"),
            path_params=[param[int]("accountId", account_id), param[int]("importDefinitionId", import_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("RAW_BODY", raw_body), param[Filter | FilterDict | None]("filter", filter_)
            ),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[UclV2UclV2ImportContactsResponse],
            error_mapper=test_api_error_mapper,
            request_options=request_options,
        )

    async def update_an_import_definition(
        self,
        account_id: int,
        import_definition_id: str,
        *,
        body: (
            UclV2ImportDefinitionRequestUpdateAnImportDefinition
            | UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateAnImportDefinitionErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            import_definition_id: The Id of the import definition to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/import/definition/{importDefinitionId}"),
            path_params=[param[int]("accountId", account_id), param[str]("importDefinitionId", import_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    UclV2ImportDefinitionRequestUpdateAnImportDefinition
                    | UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_an_import_definition_error_mapper,
            request_options=request_options,
        )

    async def update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match(
        self,
        account_id: str,
        external_id: str,
        object_type: str,
        *,
        upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT,
        body: UclV2ContactExternalIdExternalIdRequest | UclV2ContactExternalIdExternalIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        dict[str, Any], UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            external_id: The externalId of the contact to update
            object_type: The object type of the contact to update
            upsert_contact_policy: The policy to update the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/externalId/{objectType}/{externalId}"),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("externalId", external_id),
                param[str]("objectType", object_type),
            ],
            query_params=[param[UpsertContactPolicyOrStr | None]("upsertContactPolicy", upsert_contact_policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UclV2ContactExternalIdExternalIdRequest | UclV2ContactExternalIdExternalIdRequestDict | None
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match_error_mapper,
            request_options=request_options,
        )

    async def update_contact_in_the_act_on_contacts_list_by_id(
        self,
        account_id: str,
        id_: str,
        *,
        body: UclV2ContactIdRequest | UclV2ContactIdRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactInTheActOnContactsListByIdErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            id_: The id of the contact to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/id/{id}"),
            path_params=[param[str]("accountId", account_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactIdRequest | UclV2ContactIdRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contact_in_the_act_on_contacts_list_by_id_error_mapper,
            request_options=request_options,
        )

    async def update_contacts_in_the_act_on_contacts_list_by_email_address(
        self,
        account_id: str,
        email_address: str,
        *,
        upsert_contact_policy: UpsertContactPolicyOrStr | None = UpsertContactPolicy.OLDEST_CONTACT,
        body: UclV2ContactEmailRequest | UclV2ContactEmailRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateContactsInTheActOnContactsListByEmailAddressErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            email_address: The email address of the contact to update
            upsert_contact_policy: The policy to update the contacts
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/contact/email/{emailAddress}"),
            path_params=[param[str]("accountId", account_id), param[str]("emailAddress", email_address)],
            query_params=[param[UpsertContactPolicyOrStr | None]("upsertContactPolicy", upsert_contact_policy)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UclV2ContactEmailRequest | UclV2ContactEmailRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_contacts_in_the_act_on_contacts_list_by_email_address_error_mapper,
            request_options=request_options,
        )

    async def update_fielddefinition(
        self,
        account_id: str,
        field_id: str,
        *,
        body: (
            UclV2SchemaFieldRequestUpdateFielddefinition | UclV2SchemaFieldRequestUpdateFielddefinitionDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFielddefinitionErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            field_id: The fieldId of the field to update
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/schema/field/{fieldId}"),
            path_params=[param[str]("accountId", account_id), param[str]("fieldId", field_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                UclV2SchemaFieldRequestUpdateFielddefinition | UclV2SchemaFieldRequestUpdateFielddefinitionDict | None
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_fielddefinition_error_mapper,
            request_options=request_options,
        )

    async def update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated(
        self,
        account_id: str,
        segment_id: str,
        *,
        body: (
            UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated
            | UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            segment_id: The Act-On segment Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/ucl/v2/{accountId}/segment/{segmentId}"),
            path_params=[param[str]("accountId", account_id), param[str]("segmentId", segment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated
                    | UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated_error_mapper,
            request_options=request_options,
        )
