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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.get_message_report_by_time_period_error import (
    GetMessageReportByTimePeriodErrorBody,
    get_message_report_by_time_period_error_mapper,
)
from ..errors.get_message_report_drilldown_error import (
    GetMessageReportDrilldownErrorBody,
    get_message_report_drilldown_error_mapper,
)
from ..errors.get_message_report_error import GetMessageReportErrorBody, get_message_report_error_mapper
from ..errors.send_a_message_error import SendAMessageErrorBody, send_a_message_error_mapper
from ..models.api1_message_report_response import Api1MessageReportResponse
from ..models.api1_message_report_response_get_message_report_drilldown import (
    Api1MessageReportResponseGetMessageReportDrilldown,
)
from ..models.api1_message_request import Api1MessageRequest, Api1MessageRequestDict
from ..models.api1_message_request_update_template_or_draft_message import (
    Api1MessageRequestUpdateTemplateOrDraftMessage,
    Api1MessageRequestUpdateTemplateOrDraftMessageDict,
)
from ..models.api1_message_response import Api1MessageResponse
from ..models.api1_message_send_request import Api1MessageSendRequest, Api1MessageSendRequestDict
from ..models.api1_message_send_request_resend_a_message import (
    Api1MessageSendRequestResendAMessage,
    Api1MessageSendRequestResendAMessageDict,
)
from ..server.server import Server


class Message:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MessageWithRawResponse(client, server, auth)

    def add_new_template_or_draft_message(
        self,
        *,
        body: Api1MessageRequest | Api1MessageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add a draft message or template message to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.add_new_template_or_draft_message(body=body, request_options=request_options)
        )

    def delete_a_message(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete a specified message or template.

        Args:
            id_: Specify the ID of the message
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_a_message(id_, request_options=request_options))

    def get_message_html_contents(
        self, id_: str, recid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get the HTML content of a Sent, Draft or Message Template

        Args:
            id_: Specify the ID of the message
            recid: To see the personalization of a specific record specify a recipient ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_message_html_contents(id_, recid, request_options=request_options))

    def get_message_list(
        self,
        *,
        type_: str | None = None,
        count: str | None = None,
        offset: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Api1MessageResponse:
        """Use to retrieve a listing of emails by type.

        Args:
            type_: Specify the type of message to return. <p>("DRAFT", "TEMPLATE", "SENT", "TRIGGERED", "FAILED",
                "SCHEDULED")</p>
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_message_list(
                type_=type_, count=count, offset=offset, request_options=request_options
            ),
        )

    def get_message_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Api1MessageReportResponse:
        """Get a report on the specified message.

        Args:
            id_: Specify the ID of the message
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1MessageReport400ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.get_message_report(id_, request_options=request_options))

    def get_message_report_by_time_period(
        self, *, period: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Fetch the message rollup report from your account.

        Args:
            period: Specify the time period for the report. (Format: YYMM, eg. "1401")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1MessageReport400ErrorModel | RawError``."""
        return unwrap(
            self._with_raw_response.get_message_report_by_time_period(period=period, request_options=request_options)
        )

    def get_message_report_drilldown(
        self,
        id_: str,
        drilldown: str,
        *,
        count: str | None = None,
        offset: str | None = None,
        responseformat: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Api1MessageReportResponseGetMessageReportDrilldown:
        """Get a drilldown report for a specific email message.

        Args:
            id_: Specify the ID of the message
            drilldown: Specify the type to be returned. ("SENT", "SUPPRESSED", "OPENED", "CLICKED", "BOUNCED",
                "OPT_OUT", "SPAM")
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            responseformat: Specify the desired response format. ("JSON", "CSV")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 ``error`` is ``Api1MessageReport400ErrorModel |
                Api1MessageReport404ErrorGetMessageReportDrilldown | RawError``."""
        return unwrap(
            self._with_raw_response.get_message_report_drilldown(
                id_,
                drilldown,
                count=count,
                offset=offset,
                responseformat=responseformat,
                request_options=request_options,
            ),
        )

    def resend_a_message(
        self,
        msgid: str,
        *,
        body: Api1MessageSendRequestResendAMessage | Api1MessageSendRequestResendAMessageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update/resend the specified message.

        Args:
            msgid: Specify the ID of the previously sent message.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.resend_a_message(msgid, body=body, request_options=request_options))

    def send_a_message(
        self,
        msgid: str,
        *,
        body: Api1MessageSendRequest | Api1MessageSendRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send the specified message with a simple HTTP POST to the Email Campaign API.

        Args:
            msgid: If custom set the value to "custom" otherwise specify the ID of the Draft, Template, or Previously
                Sent Message.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.send_a_message(msgid, body=body, request_options=request_options))

    def update_template_or_draft_message(
        self,
        id_: str,
        *,
        body: (
            Api1MessageRequestUpdateTemplateOrDraftMessage | Api1MessageRequestUpdateTemplateOrDraftMessageDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update an existing draft message or template in your account.

        Args:
            id_: Specify the ID of the template or draft message
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_template_or_draft_message(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> MessageWithRawResponse:
        return self._with_raw_response


class AsyncMessage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMessageWithRawResponse(client, server, auth)

    async def add_new_template_or_draft_message(
        self,
        *,
        body: Api1MessageRequest | Api1MessageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add a draft message or template message to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.add_new_template_or_draft_message(body=body, request_options=request_options)
        )

    async def delete_a_message(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete a specified message or template.

        Args:
            id_: Specify the ID of the message
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_a_message(id_, request_options=request_options))

    async def get_message_html_contents(
        self, id_: str, recid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get the HTML content of a Sent, Draft or Message Template

        Args:
            id_: Specify the ID of the message
            recid: To see the personalization of a specific record specify a recipient ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_message_html_contents(id_, recid, request_options=request_options)
        )

    async def get_message_list(
        self,
        *,
        type_: str | None = None,
        count: str | None = None,
        offset: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Api1MessageResponse:
        """Use to retrieve a listing of emails by type.

        Args:
            type_: Specify the type of message to return. <p>("DRAFT", "TEMPLATE", "SENT", "TRIGGERED", "FAILED",
                "SCHEDULED")</p>
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_message_list(
                type_=type_, count=count, offset=offset, request_options=request_options
            ),
        )

    async def get_message_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1MessageReportResponse:
        """Get a report on the specified message.

        Args:
            id_: Specify the ID of the message
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1MessageReport400ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.get_message_report(id_, request_options=request_options))

    async def get_message_report_by_time_period(
        self, *, period: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Fetch the message rollup report from your account.

        Args:
            period: Specify the time period for the report. (Format: YYMM, eg. "1401")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1MessageReport400ErrorModel | RawError``."""
        return unwrap(
            await self._with_raw_response.get_message_report_by_time_period(
                period=period, request_options=request_options
            ),
        )

    async def get_message_report_drilldown(
        self,
        id_: str,
        drilldown: str,
        *,
        count: str | None = None,
        offset: str | None = None,
        responseformat: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Api1MessageReportResponseGetMessageReportDrilldown:
        """Get a drilldown report for a specific email message.

        Args:
            id_: Specify the ID of the message
            drilldown: Specify the type to be returned. ("SENT", "SUPPRESSED", "OPENED", "CLICKED", "BOUNCED",
                "OPT_OUT", "SPAM")
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            responseformat: Specify the desired response format. ("JSON", "CSV")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 404 ``error`` is ``Api1MessageReport400ErrorModel |
                Api1MessageReport404ErrorGetMessageReportDrilldown | RawError``."""
        return unwrap(
            await self._with_raw_response.get_message_report_drilldown(
                id_,
                drilldown,
                count=count,
                offset=offset,
                responseformat=responseformat,
                request_options=request_options,
            ),
        )

    async def resend_a_message(
        self,
        msgid: str,
        *,
        body: Api1MessageSendRequestResendAMessage | Api1MessageSendRequestResendAMessageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update/resend the specified message.

        Args:
            msgid: Specify the ID of the previously sent message.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.resend_a_message(msgid, body=body, request_options=request_options))

    async def send_a_message(
        self,
        msgid: str,
        *,
        body: Api1MessageSendRequest | Api1MessageSendRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send the specified message with a simple HTTP POST to the Email Campaign API.

        Args:
            msgid: If custom set the value to "custom" otherwise specify the ID of the Draft, Template, or Previously
                Sent Message.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.send_a_message(msgid, body=body, request_options=request_options))

    async def update_template_or_draft_message(
        self,
        id_: str,
        *,
        body: (
            Api1MessageRequestUpdateTemplateOrDraftMessage | Api1MessageRequestUpdateTemplateOrDraftMessageDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update an existing draft message or template in your account.

        Args:
            id_: Specify the ID of the template or draft message
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_template_or_draft_message(
                id_, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMessageWithRawResponse:
        return self._with_raw_response


class MessageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_new_template_or_draft_message(
        self,
        *,
        body: Api1MessageRequest | Api1MessageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Add a draft message or template message to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/message"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MessageRequest | Api1MessageRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_a_message(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete a specified message or template.

        Args:
            id_: Specify the ID of the message
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/message/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_message_html_contents(
        self, id_: str, recid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get the HTML content of a Sent, Draft or Message Template

        Args:
            id_: Specify the ID of the message
            recid: To see the personalization of a specific record specify a recipient ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/message/{id}/{recid}"),
            path_params=[param[str]("id", id_), param[str]("recid", recid)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_message_list(
        self,
        *,
        type_: str | None = None,
        count: str | None = None,
        offset: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1MessageResponse, RawError]:
        """Use to retrieve a listing of emails by type.

        Args:
            type_: Specify the type of message to return. <p>("DRAFT", "TEMPLATE", "SENT", "TRIGGERED", "FAILED",
                "SCHEDULED")</p>
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/message?"),
            query_params=[
                param[str | None]("type", type_),
                param[str | None]("count", count),
                param[str | None]("offset", offset),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1MessageResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_message_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1MessageReportResponse, GetMessageReportErrorBody]:
        """Get a report on the specified message.

        Args:
            id_: Specify the ID of the message
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/message/{id}/report"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1MessageReportResponse],
            error_mapper=get_message_report_error_mapper,
            request_options=request_options,
        )

    def get_message_report_by_time_period(
        self, *, period: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, GetMessageReportByTimePeriodErrorBody]:
        """Fetch the message rollup report from your account.

        Args:
            period: Specify the time period for the report. (Format: YYMM, eg. "1401")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/message/report"),
            query_params=[param[str | None]("period", period)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Any],
            error_mapper=get_message_report_by_time_period_error_mapper,
            request_options=request_options,
        )

    def get_message_report_drilldown(
        self,
        id_: str,
        drilldown: str,
        *,
        count: str | None = None,
        offset: str | None = None,
        responseformat: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1MessageReportResponseGetMessageReportDrilldown, GetMessageReportDrilldownErrorBody]:
        """Get a drilldown report for a specific email message.

        Args:
            id_: Specify the ID of the message
            drilldown: Specify the type to be returned. ("SENT", "SUPPRESSED", "OPENED", "CLICKED", "BOUNCED",
                "OPT_OUT", "SPAM")
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            responseformat: Specify the desired response format. ("JSON", "CSV")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/message/{id}/report/{drilldown}"),
            path_params=[param[str]("id", id_), param[str]("drilldown", drilldown)],
            query_params=[
                param[str | None]("count", count),
                param[str | None]("offset", offset),
                param[str | None]("responseformat", responseformat),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1MessageReportResponseGetMessageReportDrilldown],
            error_mapper=get_message_report_drilldown_error_mapper,
            request_options=request_options,
        )

    def resend_a_message(
        self,
        msgid: str,
        *,
        body: Api1MessageSendRequestResendAMessage | Api1MessageSendRequestResendAMessageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Update/resend the specified message.

        Args:
            msgid: Specify the ID of the previously sent message.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/message/{msgid}/send"),
            path_params=[param[str]("msgid", msgid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MessageSendRequestResendAMessage | Api1MessageSendRequestResendAMessageDict | None](
                body
            ),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def send_a_message(
        self,
        msgid: str,
        *,
        body: Api1MessageSendRequest | Api1MessageSendRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SendAMessageErrorBody]:
        """Send the specified message with a simple HTTP POST to the Email Campaign API.

        Args:
            msgid: If custom set the value to "custom" otherwise specify the ID of the Draft, Template, or Previously
                Sent Message.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/message/{msgid}/send"),
            path_params=[param[str]("msgid", msgid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MessageSendRequest | Api1MessageSendRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=send_a_message_error_mapper,
            request_options=request_options,
        )

    def update_template_or_draft_message(
        self,
        id_: str,
        *,
        body: (
            Api1MessageRequestUpdateTemplateOrDraftMessage | Api1MessageRequestUpdateTemplateOrDraftMessageDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Update an existing draft message or template in your account.

        Args:
            id_: Specify the ID of the template or draft message
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/message/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    Api1MessageRequestUpdateTemplateOrDraftMessage
                    | Api1MessageRequestUpdateTemplateOrDraftMessageDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncMessageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_new_template_or_draft_message(
        self,
        *,
        body: Api1MessageRequest | Api1MessageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Add a draft message or template message to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/message"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MessageRequest | Api1MessageRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_a_message(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete a specified message or template.

        Args:
            id_: Specify the ID of the message
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/message/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_message_html_contents(
        self, id_: str, recid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get the HTML content of a Sent, Draft or Message Template

        Args:
            id_: Specify the ID of the message
            recid: To see the personalization of a specific record specify a recipient ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/message/{id}/{recid}"),
            path_params=[param[str]("id", id_), param[str]("recid", recid)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_message_list(
        self,
        *,
        type_: str | None = None,
        count: str | None = None,
        offset: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1MessageResponse, RawError]:
        """Use to retrieve a listing of emails by type.

        Args:
            type_: Specify the type of message to return. <p>("DRAFT", "TEMPLATE", "SENT", "TRIGGERED", "FAILED",
                "SCHEDULED")</p>
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/message?"),
            query_params=[
                param[str | None]("type", type_),
                param[str | None]("count", count),
                param[str | None]("offset", offset),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1MessageResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_message_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1MessageReportResponse, GetMessageReportErrorBody]:
        """Get a report on the specified message.

        Args:
            id_: Specify the ID of the message
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/message/{id}/report"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1MessageReportResponse],
            error_mapper=get_message_report_error_mapper,
            request_options=request_options,
        )

    async def get_message_report_by_time_period(
        self, *, period: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, GetMessageReportByTimePeriodErrorBody]:
        """Fetch the message rollup report from your account.

        Args:
            period: Specify the time period for the report. (Format: YYMM, eg. "1401")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/message/report"),
            query_params=[param[str | None]("period", period)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Any],
            error_mapper=get_message_report_by_time_period_error_mapper,
            request_options=request_options,
        )

    async def get_message_report_drilldown(
        self,
        id_: str,
        drilldown: str,
        *,
        count: str | None = None,
        offset: str | None = None,
        responseformat: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1MessageReportResponseGetMessageReportDrilldown, GetMessageReportDrilldownErrorBody]:
        """Get a drilldown report for a specific email message.

        Args:
            id_: Specify the ID of the message
            drilldown: Specify the type to be returned. ("SENT", "SUPPRESSED", "OPENED", "CLICKED", "BOUNCED",
                "OPT_OUT", "SPAM")
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            responseformat: Specify the desired response format. ("JSON", "CSV")
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/message/{id}/report/{drilldown}"),
            path_params=[param[str]("id", id_), param[str]("drilldown", drilldown)],
            query_params=[
                param[str | None]("count", count),
                param[str | None]("offset", offset),
                param[str | None]("responseformat", responseformat),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1MessageReportResponseGetMessageReportDrilldown],
            error_mapper=get_message_report_drilldown_error_mapper,
            request_options=request_options,
        )

    async def resend_a_message(
        self,
        msgid: str,
        *,
        body: Api1MessageSendRequestResendAMessage | Api1MessageSendRequestResendAMessageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Update/resend the specified message.

        Args:
            msgid: Specify the ID of the previously sent message.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/message/{msgid}/send"),
            path_params=[param[str]("msgid", msgid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MessageSendRequestResendAMessage | Api1MessageSendRequestResendAMessageDict | None](
                body
            ),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def send_a_message(
        self,
        msgid: str,
        *,
        body: Api1MessageSendRequest | Api1MessageSendRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SendAMessageErrorBody]:
        """Send the specified message with a simple HTTP POST to the Email Campaign API.

        Args:
            msgid: If custom set the value to "custom" otherwise specify the ID of the Draft, Template, or Previously
                Sent Message.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/message/{msgid}/send"),
            path_params=[param[str]("msgid", msgid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MessageSendRequest | Api1MessageSendRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=send_a_message_error_mapper,
            request_options=request_options,
        )

    async def update_template_or_draft_message(
        self,
        id_: str,
        *,
        body: (
            Api1MessageRequestUpdateTemplateOrDraftMessage | Api1MessageRequestUpdateTemplateOrDraftMessageDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Update an existing draft message or template in your account.

        Args:
            id_: Specify the ID of the template or draft message
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/message/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    Api1MessageRequestUpdateTemplateOrDraftMessage
                    | Api1MessageRequestUpdateTemplateOrDraftMessageDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
