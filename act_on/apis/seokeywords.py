from __future__ import annotations

from typing import Any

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
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..server.server import Server


class Seokeywords:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SeokeywordsWithRawResponse(client, server, auth)

    def get_seo_keywords(
        self, *, url: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Fetch the SEO keywords defined in your account.

        Args:
            url: Specify a URL encoded URL
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_seo_keywords(url=url, request_options=request_options))

    @property
    def with_raw_response(self) -> SeokeywordsWithRawResponse:
        return self._with_raw_response


class AsyncSeokeywords:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSeokeywordsWithRawResponse(client, server, auth)

    async def get_seo_keywords(
        self, *, url: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Fetch the SEO keywords defined in your account.

        Args:
            url: Specify a URL encoded URL
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_seo_keywords(url=url, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSeokeywordsWithRawResponse:
        return self._with_raw_response


class SeokeywordsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_seo_keywords(
        self, *, url: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Fetch the SEO keywords defined in your account.

        Args:
            url: Specify a URL encoded URL
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/seokeywords"),
            query_params=[param[str | None]("url", url)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSeokeywordsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_seo_keywords(
        self, *, url: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Fetch the SEO keywords defined in your account.

        Args:
            url: Specify a URL encoded URL
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/seokeywords"),
            query_params=[param[str | None]("url", url)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
