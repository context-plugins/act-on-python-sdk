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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.add_a_media_link_error import AddAMediaLinkErrorBody, add_a_media_link_error_mapper
from ..models.api1_medialink_request import Api1MedialinkRequest, Api1MedialinkRequestDict
from ..server.server import Server


class Medialink:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MedialinkWithRawResponse(client, server, auth)

    def add_a_media_link(
        self,
        *,
        body: Api1MedialinkRequest | Api1MedialinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Add a new URL as a trackable link in your media library. NOTE: This is a "x-www-form-urlencoded" post

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1Medialink400ErrorAddAMediaLink | RawError``."""
        return unwrap(self._with_raw_response.add_a_media_link(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MedialinkWithRawResponse:
        return self._with_raw_response


class AsyncMedialink:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMedialinkWithRawResponse(client, server, auth)

    async def add_a_media_link(
        self,
        *,
        body: Api1MedialinkRequest | Api1MedialinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Add a new URL as a trackable link in your media library. NOTE: This is a "x-www-form-urlencoded" post

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1Medialink400ErrorAddAMediaLink | RawError``."""
        return unwrap(await self._with_raw_response.add_a_media_link(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMedialinkWithRawResponse:
        return self._with_raw_response


class MedialinkWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_a_media_link(
        self,
        *,
        body: Api1MedialinkRequest | Api1MedialinkRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, AddAMediaLinkErrorBody]:
        """Add a new URL as a trackable link in your media library. NOTE: This is a "x-www-form-urlencoded" post

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/medialink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MedialinkRequest | Api1MedialinkRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Any],
            error_mapper=add_a_media_link_error_mapper,
            request_options=request_options,
        )


class AsyncMedialinkWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_a_media_link(
        self,
        *,
        body: Api1MedialinkRequest | Api1MedialinkRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, AddAMediaLinkErrorBody]:
        """Add a new URL as a trackable link in your media library. NOTE: This is a "x-www-form-urlencoded" post

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/medialink"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MedialinkRequest | Api1MedialinkRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Any],
            error_mapper=add_a_media_link_error_mapper,
            request_options=request_options,
        )
