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
from ..models.api1_customevents_request import Api1CustomeventsRequest, Api1CustomeventsRequestDict
from ..server.server import Server


class CustomEvents:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomEventsWithRawResponse(client, server, auth)

    def get_upload_custom_event_status(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get the status of a custom event upload a simple HTTP GET to the Fact & Reporting API

        Args:
            id_: The jobId returned from the "Upload Custom Event" request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_upload_custom_event_status(id_, request_options=request_options))

    def upload_custom_events(
        self,
        *,
        body: Api1CustomeventsRequest | Api1CustomeventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Upload a set of custom events with a simple HTTP POST to the Fact API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.upload_custom_events(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CustomEventsWithRawResponse:
        return self._with_raw_response


class AsyncCustomEvents:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomEventsWithRawResponse(client, server, auth)

    async def get_upload_custom_event_status(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get the status of a custom event upload a simple HTTP GET to the Fact & Reporting API

        Args:
            id_: The jobId returned from the "Upload Custom Event" request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_upload_custom_event_status(id_, request_options=request_options)
        )

    async def upload_custom_events(
        self,
        *,
        body: Api1CustomeventsRequest | Api1CustomeventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Upload a set of custom events with a simple HTTP POST to the Fact API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.upload_custom_events(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCustomEventsWithRawResponse:
        return self._with_raw_response


class CustomEventsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_upload_custom_event_status(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get the status of a custom event upload a simple HTTP GET to the Fact & Reporting API

        Args:
            id_: The jobId returned from the "Upload Custom Event" request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/customevents/{id}/status"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def upload_custom_events(
        self,
        *,
        body: Api1CustomeventsRequest | Api1CustomeventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Upload a set of custom events with a simple HTTP POST to the Fact API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/customevents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1CustomeventsRequest | Api1CustomeventsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncCustomEventsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_upload_custom_event_status(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get the status of a custom event upload a simple HTTP GET to the Fact & Reporting API

        Args:
            id_: The jobId returned from the "Upload Custom Event" request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/customevents/{id}/status"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def upload_custom_events(
        self,
        *,
        body: Api1CustomeventsRequest | Api1CustomeventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Upload a set of custom events with a simple HTTP POST to the Fact API.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/customevents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1CustomeventsRequest | Api1CustomeventsRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
