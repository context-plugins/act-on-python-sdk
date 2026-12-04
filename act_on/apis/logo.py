from __future__ import annotations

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
from ..errors.add_a_logo_error import AddALogoErrorBody, add_a_logo_error_mapper
from ..errors.delete_a_logo_error import DeleteALogoErrorBody, delete_a_logo_error_mapper
from ..errors.get_a_logo_error import GetALogoErrorBody, get_a_logo_error_mapper
from ..errors.update_a_logo_error import UpdateALogoErrorBody, update_a_logo_error_mapper
from ..models.api1_logo_request import Api1LogoRequest, Api1LogoRequestDict
from ..models.api1_logo_request_update_a_logo import Api1LogoRequestUpdateALogo, Api1LogoRequestUpdateALogoDict
from ..models.api1_logo_response import Api1LogoResponse
from ..models.api1_logo_response_delete_a_logo import Api1LogoResponseDeleteALogo
from ..models.api1_logo_response_get_a_logo import Api1LogoResponseGetALogo
from ..models.api1_logo_response_with_status import Api1LogoResponseWithStatus
from ..server.server import Server


class Logo:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = LogoWithRawResponse(client, server, auth)

    def add_a_logo(
        self,
        *,
        body: Api1LogoRequest | Api1LogoRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Api1LogoResponseWithStatus:
        """Add a logo image file or URL to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 422 ``error`` is ``Api1Logo400ErrorModel | Api1Logo422ErrorAddALogo | RawError``."""
        return unwrap(self._with_raw_response.add_a_logo(body=body, request_options=request_options))

    def delete_a_logo(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Api1LogoResponseDeleteALogo:
        """Delete the specified logo from your account.

        Args:
            id_: Specify the ID of the logo
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Api1Logo404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.delete_a_logo(id_, request_options=request_options))

    def get_a_logo(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Api1LogoResponseGetALogo:
        """Gets the specified logo from your account.

        Args:
            id_: Specify the ID of the logo
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Api1Logo404ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.get_a_logo(id_, request_options=request_options))

    def get_logo_list(self, *, request_options: RequestOptionsOrDict | None = None) -> Api1LogoResponse:
        """Get a list of the logos in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_logo_list(request_options=request_options))

    def update_a_logo(
        self,
        id_: str,
        *,
        body: Api1LogoRequestUpdateALogo | Api1LogoRequestUpdateALogoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Api1LogoResponseWithStatus:
        """Updates the information for an existing logo in your logo repository.

        Args:
            id_: Specify the ID of the logo
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1Logo400ErrorModel | RawError``."""
        return unwrap(self._with_raw_response.update_a_logo(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> LogoWithRawResponse:
        return self._with_raw_response


class AsyncLogo:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncLogoWithRawResponse(client, server, auth)

    async def add_a_logo(
        self,
        *,
        body: Api1LogoRequest | Api1LogoRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Api1LogoResponseWithStatus:
        """Add a logo image file or URL to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 422 ``error`` is ``Api1Logo400ErrorModel | Api1Logo422ErrorAddALogo | RawError``."""
        return unwrap(await self._with_raw_response.add_a_logo(body=body, request_options=request_options))

    async def delete_a_logo(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1LogoResponseDeleteALogo:
        """Delete the specified logo from your account.

        Args:
            id_: Specify the ID of the logo
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Api1Logo404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_logo(id_, request_options=request_options))

    async def get_a_logo(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1LogoResponseGetALogo:
        """Gets the specified logo from your account.

        Args:
            id_: Specify the ID of the logo
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Api1Logo404ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.get_a_logo(id_, request_options=request_options))

    async def get_logo_list(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> Api1LogoResponse:
        """Get a list of the logos in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_logo_list(request_options=request_options))

    async def update_a_logo(
        self,
        id_: str,
        *,
        body: Api1LogoRequestUpdateALogo | Api1LogoRequestUpdateALogoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Api1LogoResponseWithStatus:
        """Updates the information for an existing logo in your logo repository.

        Args:
            id_: Specify the ID of the logo
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1Logo400ErrorModel | RawError``."""
        return unwrap(await self._with_raw_response.update_a_logo(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncLogoWithRawResponse:
        return self._with_raw_response


class LogoWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_a_logo(
        self,
        *,
        body: Api1LogoRequest | Api1LogoRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1LogoResponseWithStatus, AddALogoErrorBody]:
        """Add a logo image file or URL to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/logo"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1LogoRequest | Api1LogoRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1LogoResponseWithStatus],
            error_mapper=add_a_logo_error_mapper,
            request_options=request_options,
        )

    def delete_a_logo(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1LogoResponseDeleteALogo, DeleteALogoErrorBody]:
        """Delete the specified logo from your account.

        Args:
            id_: Specify the ID of the logo
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/logo/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1LogoResponseDeleteALogo],
            error_mapper=delete_a_logo_error_mapper,
            request_options=request_options,
        )

    def get_a_logo(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1LogoResponseGetALogo, GetALogoErrorBody]:
        """Gets the specified logo from your account.

        Args:
            id_: Specify the ID of the logo
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/logo/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1LogoResponseGetALogo],
            error_mapper=get_a_logo_error_mapper,
            request_options=request_options,
        )

    def get_logo_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1LogoResponse, RawError]:
        """Get a list of the logos in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/logo"),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1LogoResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_a_logo(
        self,
        id_: str,
        *,
        body: Api1LogoRequestUpdateALogo | Api1LogoRequestUpdateALogoDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1LogoResponseWithStatus, UpdateALogoErrorBody]:
        """Updates the information for an existing logo in your logo repository.

        Args:
            id_: Specify the ID of the logo
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/logo/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1LogoRequestUpdateALogo | Api1LogoRequestUpdateALogoDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1LogoResponseWithStatus],
            error_mapper=update_a_logo_error_mapper,
            request_options=request_options,
        )


class AsyncLogoWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_a_logo(
        self,
        *,
        body: Api1LogoRequest | Api1LogoRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1LogoResponseWithStatus, AddALogoErrorBody]:
        """Add a logo image file or URL to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/logo"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1LogoRequest | Api1LogoRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1LogoResponseWithStatus],
            error_mapper=add_a_logo_error_mapper,
            request_options=request_options,
        )

    async def delete_a_logo(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1LogoResponseDeleteALogo, DeleteALogoErrorBody]:
        """Delete the specified logo from your account.

        Args:
            id_: Specify the ID of the logo
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/logo/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1LogoResponseDeleteALogo],
            error_mapper=delete_a_logo_error_mapper,
            request_options=request_options,
        )

    async def get_a_logo(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1LogoResponseGetALogo, GetALogoErrorBody]:
        """Gets the specified logo from your account.

        Args:
            id_: Specify the ID of the logo
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/logo/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1LogoResponseGetALogo],
            error_mapper=get_a_logo_error_mapper,
            request_options=request_options,
        )

    async def get_logo_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1LogoResponse, RawError]:
        """Get a list of the logos in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/logo"),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1LogoResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_a_logo(
        self,
        id_: str,
        *,
        body: Api1LogoRequestUpdateALogo | Api1LogoRequestUpdateALogoDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1LogoResponseWithStatus, UpdateALogoErrorBody]:
        """Updates the information for an existing logo in your logo repository.

        Args:
            id_: Specify the ID of the logo
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/logo/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1LogoRequestUpdateALogo | Api1LogoRequestUpdateALogoDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1LogoResponseWithStatus],
            error_mapper=update_a_logo_error_mapper,
            request_options=request_options,
        )
