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


class Program:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ProgramWithRawResponse(client, server, auth)

    def get_list_of_programs(
        self, *, type_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get a list of all programs of a specified type.

        Args:
            type_: Specify the type of program you would like returned. ("TRACK" for automated programs, "EVENT" for
                webinars, "LIST_MAINT" for list maintenance)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_list_of_programs(type_=type_, request_options=request_options))

    @property
    def with_raw_response(self) -> ProgramWithRawResponse:
        return self._with_raw_response


class AsyncProgram:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncProgramWithRawResponse(client, server, auth)

    async def get_list_of_programs(
        self, *, type_: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get a list of all programs of a specified type.

        Args:
            type_: Specify the type of program you would like returned. ("TRACK" for automated programs, "EVENT" for
                webinars, "LIST_MAINT" for list maintenance)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_list_of_programs(type_=type_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncProgramWithRawResponse:
        return self._with_raw_response


class ProgramWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_list_of_programs(
        self, *, type_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a list of all programs of a specified type.

        Args:
            type_: Specify the type of program you would like returned. ("TRACK" for automated programs, "EVENT" for
                webinars, "LIST_MAINT" for list maintenance)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/program"),
            query_params=[param[str | None]("type", type_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncProgramWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_list_of_programs(
        self, *, type_: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a list of all programs of a specified type.

        Args:
            type_: Specify the type of program you would like returned. ("TRACK" for automated programs, "EVENT" for
                webinars, "LIST_MAINT" for list maintenance)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/program"),
            query_params=[param[str | None]("type", type_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
