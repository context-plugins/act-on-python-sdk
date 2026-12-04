from __future__ import annotations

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
    json_decoder,
    param,
    unwrap,
)
from ..errors.ete_request_error import EteRequestErrorBody, ete_request_error_mapper
from ..models.ete_v1_email_response import EteV1EmailResponse
from ..server.server import Server


class Ete:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EteWithRawResponse(client, server, auth)

    def ete_request(
        self, accountid: str, templateid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> EteV1EmailResponse:
        """Send a ``POST`` request.

        Args:
            accountid: Value sent with the request.
            templateid: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 500 ``error`` is ``EteV1EmailResponseEteRequest | EteV1Email500ErrorEteRequest |
                RawError``."""
        return unwrap(self._with_raw_response.ete_request(accountid, templateid, request_options=request_options))

    @property
    def with_raw_response(self) -> EteWithRawResponse:
        return self._with_raw_response


class AsyncEte:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEteWithRawResponse(client, server, auth)

    async def ete_request(
        self, accountid: str, templateid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> EteV1EmailResponse:
        """Send a ``POST`` request.

        Args:
            accountid: Value sent with the request.
            templateid: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 500 ``error`` is ``EteV1EmailResponseEteRequest | EteV1Email500ErrorEteRequest |
                RawError``."""
        return unwrap(await self._with_raw_response.ete_request(accountid, templateid, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEteWithRawResponse:
        return self._with_raw_response


class EteWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def ete_request(
        self, accountid: str, templateid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[EteV1EmailResponse, EteRequestErrorBody]:
        """Send a ``POST`` request.

        Args:
            accountid: Value sent with the request.
            templateid: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ete/v1/email/{accountid}/{templateid}"),
            path_params=[param[str]("accountid", accountid), param[str]("templateid", templateid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[EteV1EmailResponse],
            error_mapper=ete_request_error_mapper,
            request_options=request_options,
        )


class AsyncEteWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def ete_request(
        self, accountid: str, templateid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[EteV1EmailResponse, EteRequestErrorBody]:
        """Send a ``POST`` request.

        Args:
            accountid: Value sent with the request.
            templateid: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/ete/v1/email/{accountid}/{templateid}"),
            path_params=[param[str]("accountid", accountid), param[str]("templateid", templateid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[EteV1EmailResponse],
            error_mapper=ete_request_error_mapper,
            request_options=request_options,
        )
