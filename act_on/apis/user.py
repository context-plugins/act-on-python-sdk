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
    form_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.api1_user_response import Api1UserResponse
from ..server.server import Server


class User:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UserWithRawResponse(client, server, auth)

    def create_new_account_user(
        self, *, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[Api1UserResponse]:
        r"""Create one or more users for an account.

        Args:
            raw_body:
                "[{\n\"userType\":\"Marketing\",\n\"email\":\"name3@act-on.net\",\n\"firstName\":\"fName1\",\n\"lastName\":\"Surname1\",\n\"password\":\"pwxxx123\",\n\"title\":\"Marketing
                Manager\",\n\"phoneNumber\":\"111-111-1111\",\n\"mobileNumber\":\"111-111-1111\",\n\"faxNumber\":\"111-111-1111\",\n\"timeZone\":\"PT\",\n\"sendEmailConfirmation\":\"Y\"\n}\n]"
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_new_account_user(raw_body=raw_body, request_options=request_options)
        )

    def delete_account_user(self, email: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete one user from an account.

        Args:
            email: Enter the email address of the user
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_account_user(email, request_options=request_options))

    def delete_account_users(
        self, *, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        r"""Delete one or more users from an account.

        Args:
            raw_body: "[{\"email\":\"name3@act-on.net\"}]"
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_account_users(raw_body=raw_body, request_options=request_options))

    @property
    def with_raw_response(self) -> UserWithRawResponse:
        return self._with_raw_response


class AsyncUser:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUserWithRawResponse(client, server, auth)

    async def create_new_account_user(
        self, *, raw_body: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[Api1UserResponse]:
        r"""Create one or more users for an account.

        Args:
            raw_body:
                "[{\n\"userType\":\"Marketing\",\n\"email\":\"name3@act-on.net\",\n\"firstName\":\"fName1\",\n\"lastName\":\"Surname1\",\n\"password\":\"pwxxx123\",\n\"title\":\"Marketing
                Manager\",\n\"phoneNumber\":\"111-111-1111\",\n\"mobileNumber\":\"111-111-1111\",\n\"faxNumber\":\"111-111-1111\",\n\"timeZone\":\"PT\",\n\"sendEmailConfirmation\":\"Y\"\n}\n]"
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_new_account_user(raw_body=raw_body, request_options=request_options)
        )

    async def delete_account_user(
        self, email: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete one user from an account.

        Args:
            email: Enter the email address of the user
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_account_user(email, request_options=request_options))

    async def delete_account_users(
        self, *, raw_body: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        r"""Delete one or more users from an account.

        Args:
            raw_body: "[{\"email\":\"name3@act-on.net\"}]"
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_account_users(raw_body=raw_body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUserWithRawResponse:
        return self._with_raw_response


class UserWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_new_account_user(
        self, *, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1UserResponse], RawError]:
        r"""Create one or more users for an account.

        Args:
            raw_body:
                "[{\n\"userType\":\"Marketing\",\n\"email\":\"name3@act-on.net\",\n\"firstName\":\"fName1\",\n\"lastName\":\"Surname1\",\n\"password\":\"pwxxx123\",\n\"title\":\"Marketing
                Manager\",\n\"phoneNumber\":\"111-111-1111\",\n\"mobileNumber\":\"111-111-1111\",\n\"faxNumber\":\"111-111-1111\",\n\"timeZone\":\"PT\",\n\"sendEmailConfirmation\":\"Y\"\n}\n]"
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/user"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("RAW_BODY", raw_body)),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[list[Api1UserResponse]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_account_user(
        self, email: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete one user from an account.

        Args:
            email: Enter the email address of the user
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/user/{email}"),
            path_params=[param[str]("email", email)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_account_users(
        self, *, raw_body: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        r"""Delete one or more users from an account.

        Args:
            raw_body: "[{\"email\":\"name3@act-on.net\"}]"
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/user/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("RAW_BODY", raw_body)),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncUserWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_new_account_user(
        self, *, raw_body: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1UserResponse], RawError]:
        r"""Create one or more users for an account.

        Args:
            raw_body:
                "[{\n\"userType\":\"Marketing\",\n\"email\":\"name3@act-on.net\",\n\"firstName\":\"fName1\",\n\"lastName\":\"Surname1\",\n\"password\":\"pwxxx123\",\n\"title\":\"Marketing
                Manager\",\n\"phoneNumber\":\"111-111-1111\",\n\"mobileNumber\":\"111-111-1111\",\n\"faxNumber\":\"111-111-1111\",\n\"timeZone\":\"PT\",\n\"sendEmailConfirmation\":\"Y\"\n}\n]"
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/user"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("RAW_BODY", raw_body)),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[list[Api1UserResponse]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_account_user(
        self, email: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete one user from an account.

        Args:
            email: Enter the email address of the user
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/user/{email}"),
            path_params=[param[str]("email", email)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_account_users(
        self, *, raw_body: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        r"""Delete one or more users from an account.

        Args:
            raw_body: "[{\"email\":\"name3@act-on.net\"}]"
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/user/delete"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("RAW_BODY", raw_body)),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
