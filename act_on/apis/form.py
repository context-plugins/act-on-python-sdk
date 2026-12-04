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
from ..errors.get_form_report_error import GetFormReportErrorBody, get_form_report_error_mapper
from ..models.api1_form_report_response import Api1FormReportResponse
from ..models.api1_form_response import Api1FormResponse
from ..server.server import Server


class Form:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FormWithRawResponse(client, server, auth)

    def get_classic_form_urls(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Get the promotional URLs associated with the specified form, by form ID. To get a listing of forms in an
        account with their associated IDs, use the Get Forms List API.

        Args:
            id_: Specify the ID of the classic form
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_classic_form_urls(id_, request_options=request_options))

    def get_form_list(self, *, request_options: RequestOptionsOrDict | None = None) -> list[Api1FormResponse]:
        """Get a list of the forms in your Forms repository.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_form_list(request_options=request_options))

    def get_form_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Api1FormReportResponse:
        """Get a report on a form by ID.

        Args:
            id_: Specify the ID of the form
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1FormReport400ErrorGetFormReport | RawError``."""
        return unwrap(self._with_raw_response.get_form_report(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> FormWithRawResponse:
        return self._with_raw_response


class AsyncForm:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFormWithRawResponse(client, server, auth)

    async def get_classic_form_urls(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get the promotional URLs associated with the specified form, by form ID. To get a listing of forms in an
        account with their associated IDs, use the Get Forms List API.

        Args:
            id_: Specify the ID of the classic form
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_classic_form_urls(id_, request_options=request_options))

    async def get_form_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[Api1FormResponse]:
        """Get a list of the forms in your Forms repository.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_form_list(request_options=request_options))

    async def get_form_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1FormReportResponse:
        """Get a report on a form by ID.

        Args:
            id_: Specify the ID of the form
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1FormReport400ErrorGetFormReport | RawError``."""
        return unwrap(await self._with_raw_response.get_form_report(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFormWithRawResponse:
        return self._with_raw_response


class FormWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_classic_form_urls(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get the promotional URLs associated with the specified form, by form ID. To get a listing of forms in an
        account with their associated IDs, use the Get Forms List API.

        Args:
            id_: Specify the ID of the classic form
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/form/{id}/urls"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_form_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1FormResponse], RawError]:
        """Get a list of the forms in your Forms repository.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/form"),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[list[Api1FormResponse]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_form_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1FormReportResponse, GetFormReportErrorBody]:
        """Get a report on a form by ID.

        Args:
            id_: Specify the ID of the form
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/form/{id}/report"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1FormReportResponse],
            error_mapper=get_form_report_error_mapper,
            request_options=request_options,
        )


class AsyncFormWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_classic_form_urls(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get the promotional URLs associated with the specified form, by form ID. To get a listing of forms in an
        account with their associated IDs, use the Get Forms List API.

        Args:
            id_: Specify the ID of the classic form
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/form/{id}/urls"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_form_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1FormResponse], RawError]:
        """Get a list of the forms in your Forms repository.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/form"),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[list[Api1FormResponse]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_form_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1FormReportResponse, GetFormReportErrorBody]:
        """Get a report on a form by ID.

        Args:
            id_: Specify the ID of the form
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/form/{id}/report"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1FormReportResponse],
            error_mapper=get_form_report_error_mapper,
            request_options=request_options,
        )
