from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    form_body,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.add_a_contact_error import AddAContactErrorBody, add_a_contact_error_mapper
from ..errors.delete_a_contact_error import DeleteAContactErrorBody, delete_a_contact_error_mapper
from ..errors.get_contact_from_list_based_on_cookie_id_or_e_mail_error import (
    GetContactFromListBasedOnCookieIdOrEMailErrorBody,
    get_contact_from_list_based_on_cookie_id_or_e_mail_error_mapper,
)
from ..errors.get_contact_record_error import GetContactRecordErrorBody, get_contact_record_error_mapper
from ..errors.get_list_upload_status_error import GetListUploadStatusErrorBody, get_list_upload_status_error_mapper
from ..errors.get_rejected_records_from_an_upload_error import (
    GetRejectedRecordsFromAnUploadErrorBody,
    get_rejected_records_from_an_upload_error_mapper,
)
from ..errors.update_a_contact_by_record_id_error import (
    UpdateAContactByRecordIdErrorBody,
    update_a_contact_by_record_id_error_mapper,
)
from ..errors.update_or_merge_a_list_error import UpdateOrMergeAListErrorBody, update_or_merge_a_list_error_mapper
from ..models.api1_list_optin_request import Api1ListOptinRequest, Api1ListOptinRequestDict
from ..models.api1_list_optout_request import Api1ListOptoutRequest, Api1ListOptoutRequestDict
from ..models.api1_list_record_response import Api1ListRecordResponse
from ..models.api1_list_record_response_add_a_contact import Api1ListRecordResponseAddAContact
from ..models.api1_list_record_response_delete_records_from_a_list import Api1ListRecordResponseDeleteRecordsFromAList
from ..models.api1_list_request import Api1ListRequest, Api1ListRequestDict
from ..models.api1_list_request_update_or_merge_a_list import (
    Api1ListRequestUpdateOrMergeAList,
    Api1ListRequestUpdateOrMergeAListDict,
)
from ..models.api1_list_response import Api1ListResponse
from ..models.api1_list_response_update_or_merge_a_list import Api1ListResponseUpdateOrMergeAList
from ..models.unions.api1_list_status_response import Api1ListStatusResponse
from ..server.server import Server


class ListApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListApiWithRawResponse(client, server, auth)

    def add_a_contact(
        self, listid: str, *, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> Api1ListRecordResponseAddAContact:
        r"""Add a contact record to the specified list.

        Args:
            listid: Specify the list id
            raw_body: Use Example Value <p>"{\n \"EMAIL\": \"name@domain.com\",\n \"FIRSTNAME\": \"John\",\n
                \"LASTNAME\": \"Smith\"\n}"</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Any | RawError``."""
        return unwrap(self._with_raw_response.add_a_contact(listid, raw_body=raw_body, request_options=request_options))

    def create_a_new_list(
        self,
        *,
        body: Api1ListRequest | Api1ListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Create a new list in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_a_new_list(body=body, request_options=request_options))

    def delete_a_contact(
        self, listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Api1ListRecordResponse:
        """Remove the specified contact record from the specified list.

        Args:
            listid: Specify the list id
            recordid: Specify the id of the record ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1ListRecord400ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_contact(listid, recordid, request_options=request_options))

    def delete_a_list(self, listid: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete the specified list from your account.

        Args:
            listid: Specify the list ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_a_list(listid, request_options=request_options))

    def delete_records_from_a_list(
        self, listid: str, *, contactids: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> Api1ListRecordResponseDeleteRecordsFromAList:
        """Delete multiple records from the specified list.

        Args:
            listid: Specift the list ID
            contactids: Up to 100 record ids in the format of l-0001:1,l-0001:2,l-0001:a
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_records_from_a_list(
                listid, contactids=contactids, request_options=request_options
            ),
        )

    def download_list(
        self,
        listid: str,
        *,
        count: int | None = None,
        offset: int | None = 0,
        modbefore: str | None = None,
        modafter: str | None = None,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        fields: str | None = None,
        datequalifiers: str | None = None,
        responseformat: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Api1ListResponse:
        """Get listing of lists

        Args:
            listid: Specify the list id
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            modbefore: Filter records modified before the specified date. Unix timestamps
            modafter: Filter records modified after the specified date. Unix timestamps
            createdbefore: Filter records created before the specified date. Unix timestamps
            createdafter: Filter records created after the specified date. Unix timestamps
            fields: Using a semicolon as the delimiter specify the fields (URLEncoded Required) you would like returned.
                <p>The query parameter "datequalifiers" cannot be used in conjunction with this option.</p>
            datequalifiers: A "true" values return the dates created and modified. These columns will be headed with the
                names "created_date" and "modified_date". <p>The query parameter "fields" cannot be used in conjunction
                with this option.</p>
            responseformat: Specify the desired response format. <p>("JSON", "CSV")</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.download_list(
                listid,
                count=count,
                offset=offset,
                modbefore=modbefore,
                modafter=modafter,
                createdbefore=createdbefore,
                createdafter=createdafter,
                fields=fields,
                datequalifiers=datequalifiers,
                responseformat=responseformat,
                request_options=request_options,
            ),
        )

    def get_contact_from_list_based_on_cookie_id_or_e_mail(
        self,
        listid: str,
        *,
        email: str | None = None,
        cookieid: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Gets a contact record from a list based on a cookie ID and/or email address.

        Args:
            listid: Specify the List ID that contains the record
            email: Specify the email address of the record
            cookieid: Specify the Cookie id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.get_contact_from_list_based_on_cookie_id_or_e_mail(
                listid, email=email, cookieid=cookieid, request_options=request_options
            ),
        )

    def get_contact_history_and_score(
        self, listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Download a contact record from your account. For information about how to get a contact record when you do
        not know the record's recID and only have their email address, please review question #8 on our API FAQ

        Args:
            listid: Specify the list id
            recordid: Specify the record id. ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_contact_history_and_score(listid, recordid, request_options=request_options)
        )

    def get_contact_record(
        self, listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[str]:
        """Download a contact record from your account. For information about how to get a contact record when you do
        not know the record's recID and only have their email address, please review question #8 on our API FAQ

        Args:
            listid: Specify the list id
            recordid: Specify the record id ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1ListRecord400ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.get_contact_record(listid, recordid, request_options=request_options))

    def get_contact_record_id_based_on_cookie_value(
        self, *, cookie: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Gets a contact record ID from your account based on a cookie ID.

        Args:
            cookie: Specify the cookie id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_contact_record_id_based_on_cookie_value(
                cookie=cookie, request_options=request_options
            ),
        )

    def get_hard_bounce_list(
        self,
        *,
        count: str | None = None,
        offset: str | None = "0",
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Get a list of hard bounces associated with the account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date.
            createdafter: Filter records created after the specified date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_hard_bounce_list(
                count=count,
                offset=offset,
                createdbefore=createdbefore,
                createdafter=createdafter,
                request_options=request_options,
            ),
        )

    def get_list_of_act_on_assets(
        self,
        *,
        listingtype: str | None = None,
        count: int | None = None,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Get listing of lists

        Args:
            listingtype: Specify the type of assets to pull using one of the following values: "contact_list", "header",
                "footer", "sender", "media", "pages", "custom_events", "template_message", "draft_message",
                "landing_page", "sent_message", "triggered_message", "test_message", "failed_message",
                "scheduled_message"
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_list_of_act_on_assets(
                listingtype=listingtype, count=count, offset=offset, request_options=request_options
            ),
        )

    def get_list_upload_status(
        self, jobid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Api1ListStatusResponse:
        """Check on the status of a list upload.

        Args:
            jobid: Specify the "jobId" of the list being uploaded.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1ListStatus400ErrorGetListUploadStatus | RawError``."""
        return unwrap(self._with_raw_response.get_list_upload_status(jobid, request_options=request_options))

    def get_opt_out_list(
        self,
        *,
        count: int | None = None,
        offset: int | None = 0,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Get a list of spam complaints from your account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date. UNIX timestamp
            createdafter: Filter records created after the specified date. UNIX timestamp
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_opt_out_list(
                count=count,
                offset=offset,
                createdbefore=createdbefore,
                createdafter=createdafter,
                request_options=request_options,
            ),
        )

    def get_rejected_records_from_an_upload(
        self, *, filename: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Download CSV file containing rejected upload records.

        Args:
            filename: Use the name of the file in the response of the endpoint "Get List Upload Status" if there were
                records to failed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.get_rejected_records_from_an_upload(
                filename=filename, request_options=request_options
            ),
        )

    def get_spam_complaint_list(
        self,
        *,
        count: int | None = None,
        offset: int | None = 0,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Get a list of spam complaints from your account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date. UNIX timestamp
            createdafter: Filter records created after the specified date. UNIX timestamp
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_spam_complaint_list(
                count=count,
                offset=offset,
                createdbefore=createdbefore,
                createdafter=createdafter,
                request_options=request_options,
            ),
        )

    def remove_opt_outs_1(
        self,
        *,
        body: Api1ListOptinRequest | Api1ListOptinRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_opt_outs_1(body=body, request_options=request_options))

    def update_a_contact_by_record_id(
        self,
        listid: str,
        recordid: str,
        *,
        returncontact: str | None = None,
        raw_body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Api1ListRecordResponse:
        r"""Update the specified contact record in the specified list. NOTE: This only updates the identified record in
        list that you specify.

        Args:
            listid: Specify the list id
            recordid: Specify the record id ("{listid}:{recordid}")
            returncontact: Return the data of the updated contact in the response? <p>("Y"/"N")</p>
            raw_body: Use Example Value :
                <p>"{\"EMAIL\":\"name@domain.com\",\"FIRSTNAME\":\"Joe\",\"LASTNAME\":\"Joe\"}"</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1ListRecord400ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.update_a_contact_by_record_id(
                listid, recordid, returncontact=returncontact, raw_body=raw_body, request_options=request_options
            ),
        )

    def update_optout_list(
        self,
        *,
        body: Api1ListOptoutRequest | Api1ListOptoutRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update or Merge to an existing optout list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_optout_list(body=body, request_options=request_options))

    def update_or_merge_a_list(
        self,
        listid: str,
        *,
        body: Api1ListRequestUpdateOrMergeAList | Api1ListRequestUpdateOrMergeAListDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Api1ListResponseUpdateOrMergeAList:
        """Update or Merge to an existing Act-On list.

        Args:
            listid: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1ListResponseUpdateOrMergeAListOneOf | RawError``."""
        return unwrap(
            self._with_raw_response.update_or_merge_a_list(listid, body=body, request_options=request_options)
        )

    def upsert_a_contact_record_by_email(
        self,
        listid: str,
        *,
        email: str | None = None,
        raw_body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        r"""Update an existing record or insert a new contact record using the email address that you specify using the
        following logic: If the email address exists in the list, only the first record matching that email address is
        updated with the data you provide.

        If the email address is not already in the list, a new record is added.

        Please take note that this means that any duplicate records are NOT updated.

        Args:
            listid: Specify the list id
            email: Specify the email address
            raw_body: Use Example Value:
                <p>"{\"EMAIL\":\"name@domain.com\",\"FIRSTNAME\":\"John\",\"LASTNAME\":\"Joe\"}" </p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.upsert_a_contact_record_by_email(
                listid, email=email, raw_body=raw_body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ListApiWithRawResponse:
        return self._with_raw_response


class AsyncListApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListApiWithRawResponse(client, server, auth)

    async def add_a_contact(
        self, listid: str, *, raw_body: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1ListRecordResponseAddAContact:
        r"""Add a contact record to the specified list.

        Args:
            listid: Specify the list id
            raw_body: Use Example Value <p>"{\n \"EMAIL\": \"name@domain.com\",\n \"FIRSTNAME\": \"John\",\n
                \"LASTNAME\": \"Smith\"\n}"</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Any | RawError``."""
        return unwrap(
            await self._with_raw_response.add_a_contact(listid, raw_body=raw_body, request_options=request_options)
        )

    async def create_a_new_list(
        self,
        *,
        body: Api1ListRequest | Api1ListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Create a new list in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_a_new_list(body=body, request_options=request_options))

    async def delete_a_contact(
        self, listid: str, recordid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1ListRecordResponse:
        """Remove the specified contact record from the specified list.

        Args:
            listid: Specify the list id
            recordid: Specify the id of the record ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1ListRecord400ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_contact(listid, recordid, request_options=request_options))

    async def delete_a_list(
        self, listid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete the specified list from your account.

        Args:
            listid: Specify the list ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_a_list(listid, request_options=request_options))

    async def delete_records_from_a_list(
        self, listid: str, *, contactids: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1ListRecordResponseDeleteRecordsFromAList:
        """Delete multiple records from the specified list.

        Args:
            listid: Specift the list ID
            contactids: Up to 100 record ids in the format of l-0001:1,l-0001:2,l-0001:a
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_records_from_a_list(
                listid, contactids=contactids, request_options=request_options
            ),
        )

    async def download_list(
        self,
        listid: str,
        *,
        count: int | None = None,
        offset: int | None = 0,
        modbefore: str | None = None,
        modafter: str | None = None,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        fields: str | None = None,
        datequalifiers: str | None = None,
        responseformat: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Api1ListResponse:
        """Get listing of lists

        Args:
            listid: Specify the list id
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            modbefore: Filter records modified before the specified date. Unix timestamps
            modafter: Filter records modified after the specified date. Unix timestamps
            createdbefore: Filter records created before the specified date. Unix timestamps
            createdafter: Filter records created after the specified date. Unix timestamps
            fields: Using a semicolon as the delimiter specify the fields (URLEncoded Required) you would like returned.
                <p>The query parameter "datequalifiers" cannot be used in conjunction with this option.</p>
            datequalifiers: A "true" values return the dates created and modified. These columns will be headed with the
                names "created_date" and "modified_date". <p>The query parameter "fields" cannot be used in conjunction
                with this option.</p>
            responseformat: Specify the desired response format. <p>("JSON", "CSV")</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.download_list(
                listid,
                count=count,
                offset=offset,
                modbefore=modbefore,
                modafter=modafter,
                createdbefore=createdbefore,
                createdafter=createdafter,
                fields=fields,
                datequalifiers=datequalifiers,
                responseformat=responseformat,
                request_options=request_options,
            ),
        )

    async def get_contact_from_list_based_on_cookie_id_or_e_mail(
        self,
        listid: str,
        *,
        email: str | None = None,
        cookieid: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Gets a contact record from a list based on a cookie ID and/or email address.

        Args:
            listid: Specify the List ID that contains the record
            email: Specify the email address of the record
            cookieid: Specify the Cookie id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_from_list_based_on_cookie_id_or_e_mail(
                listid, email=email, cookieid=cookieid, request_options=request_options
            ),
        )

    async def get_contact_history_and_score(
        self, listid: str, recordid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Download a contact record from your account. For information about how to get a contact record when you do
        not know the record's recID and only have their email address, please review question #8 on our API FAQ

        Args:
            listid: Specify the list id
            recordid: Specify the record id. ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_history_and_score(
                listid, recordid, request_options=request_options
            ),
        )

    async def get_contact_record(
        self, listid: str, recordid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[str]:
        """Download a contact record from your account. For information about how to get a contact record when you do
        not know the record's recID and only have their email address, please review question #8 on our API FAQ

        Args:
            listid: Specify the list id
            recordid: Specify the record id ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1ListRecord400ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_record(listid, recordid, request_options=request_options)
        )

    async def get_contact_record_id_based_on_cookie_value(
        self, *, cookie: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Gets a contact record ID from your account based on a cookie ID.

        Args:
            cookie: Specify the cookie id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_contact_record_id_based_on_cookie_value(
                cookie=cookie, request_options=request_options
            ),
        )

    async def get_hard_bounce_list(
        self,
        *,
        count: str | None = None,
        offset: str | None = "0",
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Get a list of hard bounces associated with the account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date.
            createdafter: Filter records created after the specified date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_hard_bounce_list(
                count=count,
                offset=offset,
                createdbefore=createdbefore,
                createdafter=createdafter,
                request_options=request_options,
            ),
        )

    async def get_list_of_act_on_assets(
        self,
        *,
        listingtype: str | None = None,
        count: int | None = None,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Get listing of lists

        Args:
            listingtype: Specify the type of assets to pull using one of the following values: "contact_list", "header",
                "footer", "sender", "media", "pages", "custom_events", "template_message", "draft_message",
                "landing_page", "sent_message", "triggered_message", "test_message", "failed_message",
                "scheduled_message"
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_list_of_act_on_assets(
                listingtype=listingtype, count=count, offset=offset, request_options=request_options
            ),
        )

    async def get_list_upload_status(
        self, jobid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1ListStatusResponse:
        """Check on the status of a list upload.

        Args:
            jobid: Specify the "jobId" of the list being uploaded.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1ListStatus400ErrorGetListUploadStatus | RawError``."""
        return unwrap(await self._with_raw_response.get_list_upload_status(jobid, request_options=request_options))

    async def get_opt_out_list(
        self,
        *,
        count: int | None = None,
        offset: int | None = 0,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Get a list of spam complaints from your account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date. UNIX timestamp
            createdafter: Filter records created after the specified date. UNIX timestamp
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_opt_out_list(
                count=count,
                offset=offset,
                createdbefore=createdbefore,
                createdafter=createdafter,
                request_options=request_options,
            ),
        )

    async def get_rejected_records_from_an_upload(
        self, *, filename: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Download CSV file containing rejected upload records.

        Args:
            filename: Use the name of the file in the response of the endpoint "Get List Upload Status" if there were
                records to failed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.get_rejected_records_from_an_upload(
                filename=filename, request_options=request_options
            ),
        )

    async def get_spam_complaint_list(
        self,
        *,
        count: int | None = None,
        offset: int | None = 0,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Get a list of spam complaints from your account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date. UNIX timestamp
            createdafter: Filter records created after the specified date. UNIX timestamp
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_spam_complaint_list(
                count=count,
                offset=offset,
                createdbefore=createdbefore,
                createdafter=createdafter,
                request_options=request_options,
            ),
        )

    async def remove_opt_outs_1(
        self,
        *,
        body: Api1ListOptinRequest | Api1ListOptinRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_opt_outs_1(body=body, request_options=request_options))

    async def update_a_contact_by_record_id(
        self,
        listid: str,
        recordid: str,
        *,
        returncontact: str | None = None,
        raw_body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Api1ListRecordResponse:
        r"""Update the specified contact record in the specified list. NOTE: This only updates the identified record in
        list that you specify.

        Args:
            listid: Specify the list id
            recordid: Specify the record id ("{listid}:{recordid}")
            returncontact: Return the data of the updated contact in the response? <p>("Y"/"N")</p>
            raw_body: Use Example Value :
                <p>"{\"EMAIL\":\"name@domain.com\",\"FIRSTNAME\":\"Joe\",\"LASTNAME\":\"Joe\"}"</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1ListRecord400ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.update_a_contact_by_record_id(
                listid, recordid, returncontact=returncontact, raw_body=raw_body, request_options=request_options
            ),
        )

    async def update_optout_list(
        self,
        *,
        body: Api1ListOptoutRequest | Api1ListOptoutRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update or Merge to an existing optout list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_optout_list(body=body, request_options=request_options))

    async def update_or_merge_a_list(
        self,
        listid: str,
        *,
        body: Api1ListRequestUpdateOrMergeAList | Api1ListRequestUpdateOrMergeAListDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Api1ListResponseUpdateOrMergeAList:
        """Update or Merge to an existing Act-On list.

        Args:
            listid: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1ListResponseUpdateOrMergeAListOneOf | RawError``."""
        return unwrap(
            await self._with_raw_response.update_or_merge_a_list(listid, body=body, request_options=request_options)
        )

    async def upsert_a_contact_record_by_email(
        self,
        listid: str,
        *,
        email: str | None = None,
        raw_body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        r"""Update an existing record or insert a new contact record using the email address that you specify using the
        following logic: If the email address exists in the list, only the first record matching that email address is
        updated with the data you provide.

        If the email address is not already in the list, a new record is added.

        Please take note that this means that any duplicate records are NOT updated.

        Args:
            listid: Specify the list id
            email: Specify the email address
            raw_body: Use Example Value:
                <p>"{\"EMAIL\":\"name@domain.com\",\"FIRSTNAME\":\"John\",\"LASTNAME\":\"Joe\"}" </p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.upsert_a_contact_record_by_email(
                listid, email=email, raw_body=raw_body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncListApiWithRawResponse:
        return self._with_raw_response


class ListApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_a_contact(
        self, listid: str, *, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ListRecordResponseAddAContact, AddAContactErrorBody]:
        r"""Add a contact record to the specified list.

        Args:
            listid: Specify the list id
            raw_body: Use Example Value <p>"{\n \"EMAIL\": \"name@domain.com\",\n \"FIRSTNAME\": \"John\",\n
                \"LASTNAME\": \"Smith\"\n}"</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/list/{listid}/record"),
            path_params=[param[str]("listid", listid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("RAW_BODY", raw_body)),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1ListRecordResponseAddAContact],
            error_mapper=add_a_contact_error_mapper,
            request_options=request_options,
        )

    def create_a_new_list(
        self,
        *,
        body: Api1ListRequest | Api1ListRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Create a new list in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ListRequest | Api1ListRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_a_contact(
        self, listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ListRecordResponse, DeleteAContactErrorBody]:
        """Remove the specified contact record from the specified list.

        Args:
            listid: Specify the list id
            recordid: Specify the id of the record ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/list/{listid}/record/{recordid}"),
            path_params=[param[str]("listid", listid), param[str]("recordid", recordid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1ListRecordResponse],
            error_mapper=delete_a_contact_error_mapper,
            request_options=request_options,
        )

    def delete_a_list(
        self, listid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete the specified list from your account.

        Args:
            listid: Specify the list ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/list/{listid}"),
            path_params=[param[str]("listid", listid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_records_from_a_list(
        self, listid: str, *, contactids: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ListRecordResponseDeleteRecordsFromAList, RawError]:
        """Delete multiple records from the specified list.

        Args:
            listid: Specift the list ID
            contactids: Up to 100 record ids in the format of l-0001:1,l-0001:2,l-0001:a
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/list/{listid}/record"),
            path_params=[param[str]("listid", listid)],
            query_params=[param[str | None]("contactids", contactids)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1ListRecordResponseDeleteRecordsFromAList],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def download_list(
        self,
        listid: str,
        *,
        count: int | None = None,
        offset: int | None = 0,
        modbefore: str | None = None,
        modafter: str | None = None,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        fields: str | None = None,
        datequalifiers: str | None = None,
        responseformat: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1ListResponse, RawError]:
        """Get listing of lists

        Args:
            listid: Specify the list id
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            modbefore: Filter records modified before the specified date. Unix timestamps
            modafter: Filter records modified after the specified date. Unix timestamps
            createdbefore: Filter records created before the specified date. Unix timestamps
            createdafter: Filter records created after the specified date. Unix timestamps
            fields: Using a semicolon as the delimiter specify the fields (URLEncoded Required) you would like returned.
                <p>The query parameter "datequalifiers" cannot be used in conjunction with this option.</p>
            datequalifiers: A "true" values return the dates created and modified. These columns will be headed with the
                names "created_date" and "modified_date". <p>The query parameter "fields" cannot be used in conjunction
                with this option.</p>
            responseformat: Specify the desired response format. <p>("JSON", "CSV")</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/{listid}"),
            path_params=[param[str]("listid", listid)],
            query_params=[
                param[int | None]("count", count),
                param[int | None]("offset", offset),
                param[str | None]("modbefore", modbefore),
                param[str | None]("modafter", modafter),
                param[str | None]("createdbefore", createdbefore),
                param[str | None]("createdafter", createdafter),
                param[str | None]("fields", fields),
                param[str | None]("datequalifiers", datequalifiers),
                param[str | None]("responseformat", responseformat),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1ListResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_contact_from_list_based_on_cookie_id_or_e_mail(
        self,
        listid: str,
        *,
        email: str | None = None,
        cookieid: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactFromListBasedOnCookieIdOrEMailErrorBody]:
        """Gets a contact record from a list based on a cookie ID and/or email address.

        Args:
            listid: Specify the List ID that contains the record
            email: Specify the email address of the record
            cookieid: Specify the Cookie id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/lookup/{listid}"),
            path_params=[param[str]("listid", listid)],
            query_params=[param[str | None]("email", email), param[str | None]("cookieid", cookieid)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_contact_from_list_based_on_cookie_id_or_e_mail_error_mapper,
            request_options=request_options,
        )

    def get_contact_history_and_score(
        self, listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Download a contact record from your account. For information about how to get a contact record when you do
        not know the record's recID and only have their email address, please review question #8 on our API FAQ

        Args:
            listid: Specify the list id
            recordid: Specify the record id. ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/{listid}/record/{recordid}/facts"),
            path_params=[param[str]("listid", listid), param[str]("recordid", recordid)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_contact_record(
        self, listid: str, recordid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[str], GetContactRecordErrorBody]:
        """Download a contact record from your account. For information about how to get a contact record when you do
        not know the record's recID and only have their email address, please review question #8 on our API FAQ

        Args:
            listid: Specify the list id
            recordid: Specify the record id ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/{listid}/record/{recordid}"),
            path_params=[param[str]("listid", listid), param[str]("recordid", recordid)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[list[str]],
            error_mapper=get_contact_record_error_mapper,
            request_options=request_options,
        )

    def get_contact_record_id_based_on_cookie_value(
        self, *, cookie: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Gets a contact record ID from your account based on a cookie ID.

        Args:
            cookie: Specify the cookie id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/lookup"),
            query_params=[param[str | None]("cookie", cookie)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_hard_bounce_list(
        self,
        *,
        count: str | None = None,
        offset: str | None = "0",
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a list of hard bounces associated with the account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date.
            createdafter: Filter records created after the specified date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/hardbounce"),
            query_params=[
                param[str | None]("count", count),
                param[str | None]("offset", offset),
                param[str | None]("createdbefore", createdbefore),
                param[str | None]("createdafter", createdafter),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_list_of_act_on_assets(
        self,
        *,
        listingtype: str | None = None,
        count: int | None = None,
        offset: int | None = 0,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, RawError]:
        """Get listing of lists

        Args:
            listingtype: Specify the type of assets to pull using one of the following values: "contact_list", "header",
                "footer", "sender", "media", "pages", "custom_events", "template_message", "draft_message",
                "landing_page", "sent_message", "triggered_message", "test_message", "failed_message",
                "scheduled_message"
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list"),
            query_params=[
                param[str | None]("listingtype", listingtype),
                param[int | None]("count", count),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_list_upload_status(
        self, jobid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ListStatusResponse, GetListUploadStatusErrorBody]:
        """Check on the status of a list upload.

        Args:
            jobid: Specify the "jobId" of the list being uploaded.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/{jobid}/status"),
            path_params=[param[str]("jobid", jobid)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1ListStatusResponse],
            error_mapper=get_list_upload_status_error_mapper,
            request_options=request_options,
        )

    def get_opt_out_list(
        self,
        *,
        count: int | None = None,
        offset: int | None = 0,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a list of spam complaints from your account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date. UNIX timestamp
            createdafter: Filter records created after the specified date. UNIX timestamp
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/optout"),
            query_params=[
                param[int | None]("count", count),
                param[int | None]("offset", offset),
                param[str | None]("createdbefore", createdbefore),
                param[str | None]("createdafter", createdafter),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_rejected_records_from_an_upload(
        self, *, filename: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRejectedRecordsFromAnUploadErrorBody]:
        """Download CSV file containing rejected upload records.

        Args:
            filename: Use the name of the file in the response of the endpoint "Get List Upload Status" if there were
                records to failed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/rejectedUploadRecords"),
            query_params=[param[str | None]("filename", filename)],
            auth_scheme=self._auth.sec0,
            decoder=empty_response,
            error_mapper=get_rejected_records_from_an_upload_error_mapper,
            request_options=request_options,
        )

    def get_spam_complaint_list(
        self,
        *,
        count: int | None = None,
        offset: int | None = 0,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a list of spam complaints from your account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date. UNIX timestamp
            createdafter: Filter records created after the specified date. UNIX timestamp
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/spamcomplaint"),
            query_params=[
                param[int | None]("count", count),
                param[int | None]("offset", offset),
                param[str | None]("createdbefore", createdbefore),
                param[str | None]("createdafter", createdafter),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def remove_opt_outs_1(
        self,
        *,
        body: Api1ListOptinRequest | Api1ListOptinRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Send a ``PUT`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/list/optin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ListOptinRequest | Api1ListOptinRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_a_contact_by_record_id(
        self,
        listid: str,
        recordid: str,
        *,
        returncontact: str | None = None,
        raw_body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1ListRecordResponse, UpdateAContactByRecordIdErrorBody]:
        r"""Update the specified contact record in the specified list. NOTE: This only updates the identified record in
        list that you specify.

        Args:
            listid: Specify the list id
            recordid: Specify the record id ("{listid}:{recordid}")
            returncontact: Return the data of the updated contact in the response? <p>("Y"/"N")</p>
            raw_body: Use Example Value :
                <p>"{\"EMAIL\":\"name@domain.com\",\"FIRSTNAME\":\"Joe\",\"LASTNAME\":\"Joe\"}"</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/list/{listid}/record/{recordid}"),
            path_params=[param[str]("listid", listid), param[str]("recordid", recordid)],
            query_params=[param[str | None]("returncontact", returncontact)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("RAW_BODY", raw_body)),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1ListRecordResponse],
            error_mapper=update_a_contact_by_record_id_error_mapper,
            request_options=request_options,
        )

    def update_optout_list(
        self,
        *,
        body: Api1ListOptoutRequest | Api1ListOptoutRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Update or Merge to an existing optout list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/list/optout"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ListOptoutRequest | Api1ListOptoutRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_or_merge_a_list(
        self,
        listid: str,
        *,
        body: Api1ListRequestUpdateOrMergeAList | Api1ListRequestUpdateOrMergeAListDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1ListResponseUpdateOrMergeAList, UpdateOrMergeAListErrorBody]:
        """Update or Merge to an existing Act-On list.

        Args:
            listid: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/list/{listid}"),
            path_params=[param[str]("listid", listid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ListRequestUpdateOrMergeAList | Api1ListRequestUpdateOrMergeAListDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1ListResponseUpdateOrMergeAList],
            error_mapper=update_or_merge_a_list_error_mapper,
            request_options=request_options,
        )

    def upsert_a_contact_record_by_email(
        self,
        listid: str,
        *,
        email: str | None = None,
        raw_body: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        r"""Update an existing record or insert a new contact record using the email address that you specify using the
        following logic: If the email address exists in the list, only the first record matching that email address is
        updated with the data you provide.

        If the email address is not already in the list, a new record is added.

        Please take note that this means that any duplicate records are NOT updated.

        Args:
            listid: Specify the list id
            email: Specify the email address
            raw_body: Use Example Value:
                <p>"{\"EMAIL\":\"name@domain.com\",\"FIRSTNAME\":\"John\",\"LASTNAME\":\"Joe\"}" </p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/list/{listid}/record"),
            path_params=[param[str]("listid", listid)],
            query_params=[param[str | None]("email", email)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("RAW_BODY", raw_body)),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncListApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_a_contact(
        self, listid: str, *, raw_body: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ListRecordResponseAddAContact, AddAContactErrorBody]:
        r"""Add a contact record to the specified list.

        Args:
            listid: Specify the list id
            raw_body: Use Example Value <p>"{\n \"EMAIL\": \"name@domain.com\",\n \"FIRSTNAME\": \"John\",\n
                \"LASTNAME\": \"Smith\"\n}"</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/list/{listid}/record"),
            path_params=[param[str]("listid", listid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("RAW_BODY", raw_body)),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1ListRecordResponseAddAContact],
            error_mapper=add_a_contact_error_mapper,
            request_options=request_options,
        )

    async def create_a_new_list(
        self,
        *,
        body: Api1ListRequest | Api1ListRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Create a new list in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/list"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ListRequest | Api1ListRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_a_contact(
        self, listid: str, recordid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ListRecordResponse, DeleteAContactErrorBody]:
        """Remove the specified contact record from the specified list.

        Args:
            listid: Specify the list id
            recordid: Specify the id of the record ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/list/{listid}/record/{recordid}"),
            path_params=[param[str]("listid", listid), param[str]("recordid", recordid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1ListRecordResponse],
            error_mapper=delete_a_contact_error_mapper,
            request_options=request_options,
        )

    async def delete_a_list(
        self, listid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete the specified list from your account.

        Args:
            listid: Specify the list ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/list/{listid}"),
            path_params=[param[str]("listid", listid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_records_from_a_list(
        self, listid: str, *, contactids: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ListRecordResponseDeleteRecordsFromAList, RawError]:
        """Delete multiple records from the specified list.

        Args:
            listid: Specift the list ID
            contactids: Up to 100 record ids in the format of l-0001:1,l-0001:2,l-0001:a
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/list/{listid}/record"),
            path_params=[param[str]("listid", listid)],
            query_params=[param[str | None]("contactids", contactids)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1ListRecordResponseDeleteRecordsFromAList],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def download_list(
        self,
        listid: str,
        *,
        count: int | None = None,
        offset: int | None = 0,
        modbefore: str | None = None,
        modafter: str | None = None,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        fields: str | None = None,
        datequalifiers: str | None = None,
        responseformat: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1ListResponse, RawError]:
        """Get listing of lists

        Args:
            listid: Specify the list id
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            modbefore: Filter records modified before the specified date. Unix timestamps
            modafter: Filter records modified after the specified date. Unix timestamps
            createdbefore: Filter records created before the specified date. Unix timestamps
            createdafter: Filter records created after the specified date. Unix timestamps
            fields: Using a semicolon as the delimiter specify the fields (URLEncoded Required) you would like returned.
                <p>The query parameter "datequalifiers" cannot be used in conjunction with this option.</p>
            datequalifiers: A "true" values return the dates created and modified. These columns will be headed with the
                names "created_date" and "modified_date". <p>The query parameter "fields" cannot be used in conjunction
                with this option.</p>
            responseformat: Specify the desired response format. <p>("JSON", "CSV")</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/{listid}"),
            path_params=[param[str]("listid", listid)],
            query_params=[
                param[int | None]("count", count),
                param[int | None]("offset", offset),
                param[str | None]("modbefore", modbefore),
                param[str | None]("modafter", modafter),
                param[str | None]("createdbefore", createdbefore),
                param[str | None]("createdafter", createdafter),
                param[str | None]("fields", fields),
                param[str | None]("datequalifiers", datequalifiers),
                param[str | None]("responseformat", responseformat),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1ListResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_contact_from_list_based_on_cookie_id_or_e_mail(
        self,
        listid: str,
        *,
        email: str | None = None,
        cookieid: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GetContactFromListBasedOnCookieIdOrEMailErrorBody]:
        """Gets a contact record from a list based on a cookie ID and/or email address.

        Args:
            listid: Specify the List ID that contains the record
            email: Specify the email address of the record
            cookieid: Specify the Cookie id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/lookup/{listid}"),
            path_params=[param[str]("listid", listid)],
            query_params=[param[str | None]("email", email), param[str | None]("cookieid", cookieid)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_contact_from_list_based_on_cookie_id_or_e_mail_error_mapper,
            request_options=request_options,
        )

    async def get_contact_history_and_score(
        self, listid: str, recordid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Download a contact record from your account. For information about how to get a contact record when you do
        not know the record's recID and only have their email address, please review question #8 on our API FAQ

        Args:
            listid: Specify the list id
            recordid: Specify the record id. ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/{listid}/record/{recordid}/facts"),
            path_params=[param[str]("listid", listid), param[str]("recordid", recordid)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_contact_record(
        self, listid: str, recordid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[str], GetContactRecordErrorBody]:
        """Download a contact record from your account. For information about how to get a contact record when you do
        not know the record's recID and only have their email address, please review question #8 on our API FAQ

        Args:
            listid: Specify the list id
            recordid: Specify the record id ("{listid}:{recordid}")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/{listid}/record/{recordid}"),
            path_params=[param[str]("listid", listid), param[str]("recordid", recordid)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[list[str]],
            error_mapper=get_contact_record_error_mapper,
            request_options=request_options,
        )

    async def get_contact_record_id_based_on_cookie_value(
        self, *, cookie: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Gets a contact record ID from your account based on a cookie ID.

        Args:
            cookie: Specify the cookie id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/lookup"),
            query_params=[param[str | None]("cookie", cookie)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_hard_bounce_list(
        self,
        *,
        count: str | None = None,
        offset: str | None = "0",
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a list of hard bounces associated with the account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date.
            createdafter: Filter records created after the specified date.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/hardbounce"),
            query_params=[
                param[str | None]("count", count),
                param[str | None]("offset", offset),
                param[str | None]("createdbefore", createdbefore),
                param[str | None]("createdafter", createdafter),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_list_of_act_on_assets(
        self,
        *,
        listingtype: str | None = None,
        count: int | None = None,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, RawError]:
        """Get listing of lists

        Args:
            listingtype: Specify the type of assets to pull using one of the following values: "contact_list", "header",
                "footer", "sender", "media", "pages", "custom_events", "template_message", "draft_message",
                "landing_page", "sent_message", "triggered_message", "test_message", "failed_message",
                "scheduled_message"
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list"),
            query_params=[
                param[str | None]("listingtype", listingtype),
                param[int | None]("count", count),
                param[int | None]("offset", offset),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_list_upload_status(
        self, jobid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ListStatusResponse, GetListUploadStatusErrorBody]:
        """Check on the status of a list upload.

        Args:
            jobid: Specify the "jobId" of the list being uploaded.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/{jobid}/status"),
            path_params=[param[str]("jobid", jobid)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1ListStatusResponse],
            error_mapper=get_list_upload_status_error_mapper,
            request_options=request_options,
        )

    async def get_opt_out_list(
        self,
        *,
        count: int | None = None,
        offset: int | None = 0,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a list of spam complaints from your account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date. UNIX timestamp
            createdafter: Filter records created after the specified date. UNIX timestamp
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/optout"),
            query_params=[
                param[int | None]("count", count),
                param[int | None]("offset", offset),
                param[str | None]("createdbefore", createdbefore),
                param[str | None]("createdafter", createdafter),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_rejected_records_from_an_upload(
        self, *, filename: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRejectedRecordsFromAnUploadErrorBody]:
        """Download CSV file containing rejected upload records.

        Args:
            filename: Use the name of the file in the response of the endpoint "Get List Upload Status" if there were
                records to failed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/rejectedUploadRecords"),
            query_params=[param[str | None]("filename", filename)],
            auth_scheme=self._auth.sec0,
            decoder=async_empty_response,
            error_mapper=get_rejected_records_from_an_upload_error_mapper,
            request_options=request_options,
        )

    async def get_spam_complaint_list(
        self,
        *,
        count: int | None = None,
        offset: int | None = 0,
        createdbefore: str | None = None,
        createdafter: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a list of spam complaints from your account.

        Args:
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch.
            createdbefore: Filter records created before the specified date. UNIX timestamp
            createdafter: Filter records created after the specified date. UNIX timestamp
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/list/spamcomplaint"),
            query_params=[
                param[int | None]("count", count),
                param[int | None]("offset", offset),
                param[str | None]("createdbefore", createdbefore),
                param[str | None]("createdafter", createdafter),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def remove_opt_outs_1(
        self,
        *,
        body: Api1ListOptinRequest | Api1ListOptinRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Send a ``PUT`` request.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/list/optin"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ListOptinRequest | Api1ListOptinRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_a_contact_by_record_id(
        self,
        listid: str,
        recordid: str,
        *,
        returncontact: str | None = None,
        raw_body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1ListRecordResponse, UpdateAContactByRecordIdErrorBody]:
        r"""Update the specified contact record in the specified list. NOTE: This only updates the identified record in
        list that you specify.

        Args:
            listid: Specify the list id
            recordid: Specify the record id ("{listid}:{recordid}")
            returncontact: Return the data of the updated contact in the response? <p>("Y"/"N")</p>
            raw_body: Use Example Value :
                <p>"{\"EMAIL\":\"name@domain.com\",\"FIRSTNAME\":\"Joe\",\"LASTNAME\":\"Joe\"}"</p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/list/{listid}/record/{recordid}"),
            path_params=[param[str]("listid", listid), param[str]("recordid", recordid)],
            query_params=[param[str | None]("returncontact", returncontact)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("RAW_BODY", raw_body)),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1ListRecordResponse],
            error_mapper=update_a_contact_by_record_id_error_mapper,
            request_options=request_options,
        )

    async def update_optout_list(
        self,
        *,
        body: Api1ListOptoutRequest | Api1ListOptoutRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Update or Merge to an existing optout list.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/list/optout"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ListOptoutRequest | Api1ListOptoutRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_or_merge_a_list(
        self,
        listid: str,
        *,
        body: Api1ListRequestUpdateOrMergeAList | Api1ListRequestUpdateOrMergeAListDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1ListResponseUpdateOrMergeAList, UpdateOrMergeAListErrorBody]:
        """Update or Merge to an existing Act-On list.

        Args:
            listid: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/list/{listid}"),
            path_params=[param[str]("listid", listid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ListRequestUpdateOrMergeAList | Api1ListRequestUpdateOrMergeAListDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1ListResponseUpdateOrMergeAList],
            error_mapper=update_or_merge_a_list_error_mapper,
            request_options=request_options,
        )

    async def upsert_a_contact_record_by_email(
        self,
        listid: str,
        *,
        email: str | None = None,
        raw_body: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        r"""Update an existing record or insert a new contact record using the email address that you specify using the
        following logic: If the email address exists in the list, only the first record matching that email address is
        updated with the data you provide.

        If the email address is not already in the list, a new record is added.

        Please take note that this means that any duplicate records are NOT updated.

        Args:
            listid: Specify the list id
            email: Specify the email address
            raw_body: Use Example Value:
                <p>"{\"EMAIL\":\"name@domain.com\",\"FIRSTNAME\":\"John\",\"LASTNAME\":\"Joe\"}" </p>
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/list/{listid}/record"),
            path_params=[param[str]("listid", listid)],
            query_params=[param[str | None]("email", email)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("RAW_BODY", raw_body)),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
