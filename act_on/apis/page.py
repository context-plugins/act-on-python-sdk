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
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.get_landing_page_report_error import GetLandingPageReportErrorBody, get_landing_page_report_error_mapper
from ..models.api1_page_report_response import Api1PageReportResponse
from ..models.api1_page_response import Api1PageResponse
from ..server.server import Server


class Page:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PageWithRawResponse(client, server, auth)

    def delete_landing_page(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete a page

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_landing_page(id_, request_options=request_options))

    def get_landing_page(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_landing_page(id_, request_options=request_options))

    def get_landing_page_list(self, *, request_options: RequestOptionsOrDict | None = None) -> list[Api1PageResponse]:
        """Get a list of pages in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_landing_page_list(request_options=request_options))

    def get_landing_page_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Api1PageReportResponse:
        """Get a list of the pages listed in the account.

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1PageReport400ErrorGetLandingPageReport | RawError``."""
        return unwrap(self._with_raw_response.get_landing_page_report(id_, request_options=request_options))

    def get_landing_page_urls(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Get the URLs for the specified promotional page.

        Args:
            id_: Specify the ID of the landing page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_landing_page_urls(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> PageWithRawResponse:
        return self._with_raw_response


class AsyncPage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPageWithRawResponse(client, server, auth)

    async def delete_landing_page(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete a page

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_landing_page(id_, request_options=request_options))

    async def get_landing_page(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_landing_page(id_, request_options=request_options))

    async def get_landing_page_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[Api1PageResponse]:
        """Get a list of pages in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_landing_page_list(request_options=request_options))

    async def get_landing_page_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1PageReportResponse:
        """Get a list of the pages listed in the account.

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1PageReport400ErrorGetLandingPageReport | RawError``."""
        return unwrap(await self._with_raw_response.get_landing_page_report(id_, request_options=request_options))

    async def get_landing_page_urls(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get the URLs for the specified promotional page.

        Args:
            id_: Specify the ID of the landing page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_landing_page_urls(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPageWithRawResponse:
        return self._with_raw_response


class PageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_landing_page(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete a page

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/page/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_landing_page(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Send a ``GET`` request.

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/page/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_landing_page_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1PageResponse], RawError]:
        """Get a list of pages in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/page"),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[list[Api1PageResponse]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_landing_page_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1PageReportResponse, GetLandingPageReportErrorBody]:
        """Get a list of the pages listed in the account.

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/page/{id}/report"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1PageReportResponse],
            error_mapper=get_landing_page_report_error_mapper,
            request_options=request_options,
        )

    def get_landing_page_urls(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get the URLs for the specified promotional page.

        Args:
            id_: Specify the ID of the landing page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/page/{id}/urls"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncPageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_landing_page(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete a page

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/page/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_landing_page(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Send a ``GET`` request.

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/page/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_landing_page_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1PageResponse], RawError]:
        """Get a list of pages in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/page"),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[list[Api1PageResponse]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_landing_page_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1PageReportResponse, GetLandingPageReportErrorBody]:
        """Get a list of the pages listed in the account.

        Args:
            id_: Specify the ID of the landing page
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/page/{id}/report"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1PageReportResponse],
            error_mapper=get_landing_page_report_error_mapper,
            request_options=request_options,
        )

    async def get_landing_page_urls(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get the URLs for the specified promotional page.

        Args:
            id_: Specify the ID of the landing page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/page/{id}/urls"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
