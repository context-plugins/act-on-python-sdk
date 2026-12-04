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
from ..errors.add_a_media_file_error import AddAMediaFileErrorBody, add_a_media_file_error_mapper
from ..errors.delete_a_media_object_error import DeleteAMediaObjectErrorBody, delete_a_media_object_error_mapper
from ..errors.get_a_media_timeline_report_error import (
    GetAMediaTimelineReportErrorBody,
    get_a_media_timeline_report_error_mapper,
)
from ..errors.get_a_media_view_report_error import GetAMediaViewReportErrorBody, get_a_media_view_report_error_mapper
from ..errors.get_media_report_error import GetMediaReportErrorBody, get_media_report_error_mapper
from ..errors.update_media_file_error import UpdateMediaFileErrorBody, update_media_file_error_mapper
from ..models.api1_media_report_response import Api1MediaReportResponse
from ..models.api1_media_report_timeline_response import Api1MediaReportTimelineResponse
from ..models.api1_media_report_views_response import Api1MediaReportViewsResponse
from ..models.api1_media_request import Api1MediaRequest, Api1MediaRequestDict
from ..models.api1_media_request_add_a_media_file import (
    Api1MediaRequestAddAMediaFile,
    Api1MediaRequestAddAMediaFileDict,
)
from ..models.api1_media_response import Api1MediaResponse
from ..models.api1_media_response_delete_a_media_object import Api1MediaResponseDeleteAMediaObject
from ..models.api1_media_response_get_media_file import Api1MediaResponseGetMediaFile
from ..models.api1_media_response_with_status import Api1MediaResponseWithStatus
from ..server.server import Server


class Media:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MediaWithRawResponse(client, server, auth)

    def add_a_media_file(
        self,
        *,
        body: Api1MediaRequestAddAMediaFile | Api1MediaRequestAddAMediaFileDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Api1MediaResponseWithStatus:
        """Add a media file to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Api1Media403ErrorAddAMediaFile | RawError``."""
        return unwrap(self._with_raw_response.add_a_media_file(body=body, request_options=request_options))

    def delete_a_media_object(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Api1MediaResponseDeleteAMediaObject:
        """Delete a media file from your account.

        Args:
            id_: The id of the media object you want to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Api1Media404ErrorDeleteAMediaObject | RawError``."""
        return unwrap(self._with_raw_response.delete_a_media_object(id_, request_options=request_options))

    def get_a_media_timeline_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[Api1MediaReportTimelineResponse]:
        """Get a timeline report for specified media.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1MediaReportTimeline400ErrorGetAMediaTimelineReport | RawError``."""
        return unwrap(self._with_raw_response.get_a_media_timeline_report(id_, request_options=request_options))

    def get_a_media_view_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[Api1MediaReportViewsResponse]:
        """Get a media view report from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1MediaReportViews400ErrorGetAMediaViewReport | RawError``."""
        return unwrap(self._with_raw_response.get_a_media_view_report(id_, request_options=request_options))

    def get_media_file(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Api1MediaResponseGetMediaFile:
        """Gets a path to the specified media file that was previously added to your account.

        Args:
            id_: Specify the ID of the media file
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_media_file(id_, request_options=request_options))

    def get_media_list(self, *, request_options: RequestOptionsOrDict | None = None) -> list[Api1MediaResponse]:
        """Get a listing of media objects stored in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_media_list(request_options=request_options))

    def get_media_message_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get a media message report from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_media_message_report(id_, request_options=request_options))

    def get_media_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Api1MediaReportResponse:
        """Get a report on the specified media from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1MediaReport400ErrorGetMediaReport | RawError``."""
        return unwrap(self._with_raw_response.get_media_report(id_, request_options=request_options))

    def update_media_file(
        self,
        id_: str,
        *,
        body: Api1MediaRequest | Api1MediaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Api1MediaResponseWithStatus:
        """Update/replace an existing media file in your account.

        Args:
            id_: Specify the ID of the media file
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1Media400ErrorUpdateMediaFile | RawError``."""
        return unwrap(self._with_raw_response.update_media_file(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> MediaWithRawResponse:
        return self._with_raw_response


class AsyncMedia:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMediaWithRawResponse(client, server, auth)

    async def add_a_media_file(
        self,
        *,
        body: Api1MediaRequestAddAMediaFile | Api1MediaRequestAddAMediaFileDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Api1MediaResponseWithStatus:
        """Add a media file to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 403 ``error`` is ``Api1Media403ErrorAddAMediaFile | RawError``."""
        return unwrap(await self._with_raw_response.add_a_media_file(body=body, request_options=request_options))

    async def delete_a_media_object(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1MediaResponseDeleteAMediaObject:
        """Delete a media file from your account.

        Args:
            id_: The id of the media object you want to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Api1Media404ErrorDeleteAMediaObject | RawError``."""
        return unwrap(await self._with_raw_response.delete_a_media_object(id_, request_options=request_options))

    async def get_a_media_timeline_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[Api1MediaReportTimelineResponse]:
        """Get a timeline report for specified media.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1MediaReportTimeline400ErrorGetAMediaTimelineReport | RawError``."""
        return unwrap(await self._with_raw_response.get_a_media_timeline_report(id_, request_options=request_options))

    async def get_a_media_view_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[Api1MediaReportViewsResponse]:
        """Get a media view report from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1MediaReportViews400ErrorGetAMediaViewReport | RawError``."""
        return unwrap(await self._with_raw_response.get_a_media_view_report(id_, request_options=request_options))

    async def get_media_file(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1MediaResponseGetMediaFile:
        """Gets a path to the specified media file that was previously added to your account.

        Args:
            id_: Specify the ID of the media file
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_media_file(id_, request_options=request_options))

    async def get_media_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[Api1MediaResponse]:
        """Get a listing of media objects stored in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_media_list(request_options=request_options))

    async def get_media_message_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get a media message report from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_media_message_report(id_, request_options=request_options))

    async def get_media_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1MediaReportResponse:
        """Get a report on the specified media from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1MediaReport400ErrorGetMediaReport | RawError``."""
        return unwrap(await self._with_raw_response.get_media_report(id_, request_options=request_options))

    async def update_media_file(
        self,
        id_: str,
        *,
        body: Api1MediaRequest | Api1MediaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Api1MediaResponseWithStatus:
        """Update/replace an existing media file in your account.

        Args:
            id_: Specify the ID of the media file
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1Media400ErrorUpdateMediaFile | RawError``."""
        return unwrap(await self._with_raw_response.update_media_file(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMediaWithRawResponse:
        return self._with_raw_response


class MediaWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_a_media_file(
        self,
        *,
        body: Api1MediaRequestAddAMediaFile | Api1MediaRequestAddAMediaFileDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1MediaResponseWithStatus, AddAMediaFileErrorBody]:
        """Add a media file to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/media"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MediaRequestAddAMediaFile | Api1MediaRequestAddAMediaFileDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1MediaResponseWithStatus],
            error_mapper=add_a_media_file_error_mapper,
            request_options=request_options,
        )

    def delete_a_media_object(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1MediaResponseDeleteAMediaObject, DeleteAMediaObjectErrorBody]:
        """Delete a media file from your account.

        Args:
            id_: The id of the media object you want to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/media/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1MediaResponseDeleteAMediaObject],
            error_mapper=delete_a_media_object_error_mapper,
            request_options=request_options,
        )

    def get_a_media_timeline_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1MediaReportTimelineResponse], GetAMediaTimelineReportErrorBody]:
        """Get a timeline report for specified media.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/{id}/report/timeline"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[list[Api1MediaReportTimelineResponse]],
            error_mapper=get_a_media_timeline_report_error_mapper,
            request_options=request_options,
        )

    def get_a_media_view_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1MediaReportViewsResponse], GetAMediaViewReportErrorBody]:
        """Get a media view report from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/{id}/report/views"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[list[Api1MediaReportViewsResponse]],
            error_mapper=get_a_media_view_report_error_mapper,
            request_options=request_options,
        )

    def get_media_file(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1MediaResponseGetMediaFile, RawError]:
        """Gets a path to the specified media file that was previously added to your account.

        Args:
            id_: Specify the ID of the media file
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1MediaResponseGetMediaFile],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_media_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1MediaResponse], RawError]:
        """Get a listing of media objects stored in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/"),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[list[Api1MediaResponse]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_media_message_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a media message report from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/{id}/report/messages"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_media_report(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1MediaReportResponse, GetMediaReportErrorBody]:
        """Get a report on the specified media from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/{id}/report/"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1MediaReportResponse],
            error_mapper=get_media_report_error_mapper,
            request_options=request_options,
        )

    def update_media_file(
        self,
        id_: str,
        *,
        body: Api1MediaRequest | Api1MediaRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1MediaResponseWithStatus, UpdateMediaFileErrorBody]:
        """Update/replace an existing media file in your account.

        Args:
            id_: Specify the ID of the media file
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/media/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MediaRequest | Api1MediaRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1MediaResponseWithStatus],
            error_mapper=update_media_file_error_mapper,
            request_options=request_options,
        )


class AsyncMediaWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_a_media_file(
        self,
        *,
        body: Api1MediaRequestAddAMediaFile | Api1MediaRequestAddAMediaFileDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1MediaResponseWithStatus, AddAMediaFileErrorBody]:
        """Add a media file to your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/media"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MediaRequestAddAMediaFile | Api1MediaRequestAddAMediaFileDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1MediaResponseWithStatus],
            error_mapper=add_a_media_file_error_mapper,
            request_options=request_options,
        )

    async def delete_a_media_object(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1MediaResponseDeleteAMediaObject, DeleteAMediaObjectErrorBody]:
        """Delete a media file from your account.

        Args:
            id_: The id of the media object you want to delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/media/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1MediaResponseDeleteAMediaObject],
            error_mapper=delete_a_media_object_error_mapper,
            request_options=request_options,
        )

    async def get_a_media_timeline_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1MediaReportTimelineResponse], GetAMediaTimelineReportErrorBody]:
        """Get a timeline report for specified media.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/{id}/report/timeline"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[list[Api1MediaReportTimelineResponse]],
            error_mapper=get_a_media_timeline_report_error_mapper,
            request_options=request_options,
        )

    async def get_a_media_view_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1MediaReportViewsResponse], GetAMediaViewReportErrorBody]:
        """Get a media view report from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/{id}/report/views"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[list[Api1MediaReportViewsResponse]],
            error_mapper=get_a_media_view_report_error_mapper,
            request_options=request_options,
        )

    async def get_media_file(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1MediaResponseGetMediaFile, RawError]:
        """Gets a path to the specified media file that was previously added to your account.

        Args:
            id_: Specify the ID of the media file
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1MediaResponseGetMediaFile],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_media_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1MediaResponse], RawError]:
        """Get a listing of media objects stored in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/"),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[list[Api1MediaResponse]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_media_message_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Get a media message report from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/{id}/report/messages"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_media_report(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1MediaReportResponse, GetMediaReportErrorBody]:
        """Get a report on the specified media from your account.

        Args:
            id_: Specify the ID of the media object
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/media/{id}/report/"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1MediaReportResponse],
            error_mapper=get_media_report_error_mapper,
            request_options=request_options,
        )

    async def update_media_file(
        self,
        id_: str,
        *,
        body: Api1MediaRequest | Api1MediaRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Api1MediaResponseWithStatus, UpdateMediaFileErrorBody]:
        """Update/replace an existing media file in your account.

        Args:
            id_: Specify the ID of the media file
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/media/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1MediaRequest | Api1MediaRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1MediaResponseWithStatus],
            error_mapper=update_media_file_error_mapper,
            request_options=request_options,
        )
