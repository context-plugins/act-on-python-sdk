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
from ..models.api1_footer_request import Api1FooterRequest, Api1FooterRequestDict
from ..models.api1_footer_request_add_a_new_footer import (
    Api1FooterRequestAddANewFooter,
    Api1FooterRequestAddANewFooterDict,
)
from ..server.server import Server


class Footer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FooterWithRawResponse(client, server, auth)

    def add_a_new_footer(
        self,
        *,
        body: Api1FooterRequestAddANewFooter | Api1FooterRequestAddANewFooterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add a new footer to your account. To view default formatting for footers, use the Get footer list API. The
        default footer (id 0) contains standard elements that you might want to re-use while creating a new footer. When
        you add a new footer, Act-On automatically assigns an id. You can, however, assign a meaningful footer title of
        your choosing.

        NOTE: the request must be URL form encoded.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_a_new_footer(body=body, request_options=request_options))

    def delete_a_footer(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Delete an existing footer from the account.

        Args:
            id_: Specify the ID of the footer to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_a_footer(id_, request_options=request_options))

    def get_a_footer(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Get the specified footer by ID. Act-On assigns integer IDs to footers in numerical order when added, starting
        with the default footer with ID of 0 at account initiation.

        Args:
            id_: Specify the ID of the footer
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_a_footer(id_, request_options=request_options))

    def get_footer_list(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Get a list of footers in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_footer_list(request_options=request_options))

    def update_a_footer(
        self,
        id_: str,
        *,
        body: Api1FooterRequest | Api1FooterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update an existing footer in the account.

        Args:
            id_: Specify the ID of the footer
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_a_footer(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> FooterWithRawResponse:
        return self._with_raw_response


class AsyncFooter:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFooterWithRawResponse(client, server, auth)

    async def add_a_new_footer(
        self,
        *,
        body: Api1FooterRequestAddANewFooter | Api1FooterRequestAddANewFooterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add a new footer to your account. To view default formatting for footers, use the Get footer list API. The
        default footer (id 0) contains standard elements that you might want to re-use while creating a new footer. When
        you add a new footer, Act-On automatically assigns an id. You can, however, assign a meaningful footer title of
        your choosing.

        NOTE: the request must be URL form encoded.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_a_new_footer(body=body, request_options=request_options))

    async def delete_a_footer(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Delete an existing footer from the account.

        Args:
            id_: Specify the ID of the footer to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_a_footer(id_, request_options=request_options))

    async def get_a_footer(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get the specified footer by ID. Act-On assigns integer IDs to footers in numerical order when added, starting
        with the default footer with ID of 0 at account initiation.

        Args:
            id_: Specify the ID of the footer
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_a_footer(id_, request_options=request_options))

    async def get_footer_list(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Get a list of footers in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_footer_list(request_options=request_options))

    async def update_a_footer(
        self,
        id_: str,
        *,
        body: Api1FooterRequest | Api1FooterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update an existing footer in the account.

        Args:
            id_: Specify the ID of the footer
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_a_footer(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFooterWithRawResponse:
        return self._with_raw_response


class FooterWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_a_new_footer(
        self,
        *,
        body: Api1FooterRequestAddANewFooter | Api1FooterRequestAddANewFooterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Add a new footer to your account. To view default formatting for footers, use the Get footer list API. The
        default footer (id 0) contains standard elements that you might want to re-use while creating a new footer. When
        you add a new footer, Act-On automatically assigns an id. You can, however, assign a meaningful footer title of
        your choosing.

        NOTE: the request must be URL form encoded.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/footer/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1FooterRequestAddANewFooter | Api1FooterRequestAddANewFooterDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_a_footer(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete an existing footer from the account.

        Args:
            id_: Specify the ID of the footer to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/footer/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_a_footer(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get the specified footer by ID. Act-On assigns integer IDs to footers in numerical order when added, starting
        with the default footer with ID of 0 at account initiation.

        Args:
            id_: Specify the ID of the footer
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/footer/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_footer_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a list of footers in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/footer"),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_a_footer(
        self,
        id_: str,
        *,
        body: Api1FooterRequest | Api1FooterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Update an existing footer in the account.

        Args:
            id_: Specify the ID of the footer
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/footer/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1FooterRequest | Api1FooterRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncFooterWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_a_new_footer(
        self,
        *,
        body: Api1FooterRequestAddANewFooter | Api1FooterRequestAddANewFooterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Add a new footer to your account. To view default formatting for footers, use the Get footer list API. The
        default footer (id 0) contains standard elements that you might want to re-use while creating a new footer. When
        you add a new footer, Act-On automatically assigns an id. You can, however, assign a meaningful footer title of
        your choosing.

        NOTE: the request must be URL form encoded.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/footer/"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1FooterRequestAddANewFooter | Api1FooterRequestAddANewFooterDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_a_footer(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Delete an existing footer from the account.

        Args:
            id_: Specify the ID of the footer to be deleted
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/footer/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_a_footer(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get the specified footer by ID. Act-On assigns integer IDs to footers in numerical order when added, starting
        with the default footer with ID of 0 at account initiation.

        Args:
            id_: Specify the ID of the footer
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/footer/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_footer_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a list of footers in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/footer"),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_a_footer(
        self,
        id_: str,
        *,
        body: Api1FooterRequest | Api1FooterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Update an existing footer in the account.

        Args:
            id_: Specify the ID of the footer
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/footer/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1FooterRequest | Api1FooterRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
