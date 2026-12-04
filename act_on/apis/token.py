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
    json_decoder,
    param,
    unwrap,
)
from ..errors.grant_type_password_error import GrantTypePasswordErrorBody, grant_type_password_error_mapper
from ..errors.grant_type_password_scott_error import (
    GrantTypePasswordScottErrorBody,
    grant_type_password_scott_error_mapper,
)
from ..models.token_grant_type_password_response import TokenGrantTypePasswordResponse
from ..server.server import Server


class Token:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TokenWithRawResponse(client, server, auth)

    def grant_type_password(
        self,
        username: str,
        password: str,
        client_id: str,
        client_secret: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TokenGrantTypePasswordResponse:
        """Use Username and password to get access token and refresh token

        Args:
            username: Act-On username (email) for the account
            password: Act-On password for the username
            client_id: Client ID
            client_secret: Client Secret
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: Invalid client_id or client_secret Invalid username or password ``error`` is ``dict[str, Any] |
                RawError``."""
        return unwrap(
            self._with_raw_response.grant_type_password(
                username, password, client_id, client_secret, request_options=request_options
            ),
        )

    def grant_type_password_scott(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.grant_type_password_scott(request_options=request_options))

    @property
    def with_raw_response(self) -> TokenWithRawResponse:
        return self._with_raw_response


class AsyncToken:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTokenWithRawResponse(client, server, auth)

    async def grant_type_password(
        self,
        username: str,
        password: str,
        client_id: str,
        client_secret: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TokenGrantTypePasswordResponse:
        """Use Username and password to get access token and refresh token

        Args:
            username: Act-On username (email) for the account
            password: Act-On password for the username
            client_id: Client ID
            client_secret: Client Secret
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: Invalid client_id or client_secret Invalid username or password ``error`` is ``dict[str, Any] |
                RawError``."""
        return unwrap(
            await self._with_raw_response.grant_type_password(
                username, password, client_id, client_secret, request_options=request_options
            ),
        )

    async def grant_type_password_scott(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.grant_type_password_scott(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTokenWithRawResponse:
        return self._with_raw_response


class TokenWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def grant_type_password(
        self,
        username: str,
        password: str,
        client_id: str,
        client_secret: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TokenGrantTypePasswordResponse, GrantTypePasswordErrorBody]:
        """Use Username and password to get access token and refresh token

        Args:
            username: Act-On username (email) for the account
            password: Act-On password for the username
            client_id: Client ID
            client_secret: Client Secret
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/token?grant_type=password"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("username", username),
                param[str]("password", password),
                param[str]("client_id", client_id),
                param[str]("client_secret", client_secret),
            ),
            decoder=json_decoder[TokenGrantTypePasswordResponse],
            error_mapper=grant_type_password_error_mapper,
            request_options=request_options,
        )

    def grant_type_password_scott(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GrantTypePasswordScottErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=grant_type_password_scott_error_mapper,
            request_options=request_options,
        )


class AsyncTokenWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def grant_type_password(
        self,
        username: str,
        password: str,
        client_id: str,
        client_secret: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TokenGrantTypePasswordResponse, GrantTypePasswordErrorBody]:
        """Use Username and password to get access token and refresh token

        Args:
            username: Act-On username (email) for the account
            password: Act-On password for the username
            client_id: Client ID
            client_secret: Client Secret
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/token?grant_type=password"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("username", username),
                param[str]("password", password),
                param[str]("client_id", client_id),
                param[str]("client_secret", client_secret),
            ),
            decoder=async_json_decoder[TokenGrantTypePasswordResponse],
            error_mapper=grant_type_password_error_mapper,
            request_options=request_options,
        )

    async def grant_type_password_scott(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GrantTypePasswordScottErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=grant_type_password_scott_error_mapper,
            request_options=request_options,
        )
