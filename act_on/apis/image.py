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
from ..errors.add_an_image_error import AddAnImageErrorBody, add_an_image_error_mapper
from ..errors.delete_an_image_error import DeleteAnImageErrorBody, delete_an_image_error_mapper
from ..models.api1_image_request import Api1ImageRequest, Api1ImageRequestDict
from ..models.api1_image_request_update_an_image import Api1ImageRequestUpdateAnImage, Api1ImageRequestUpdateAnImageDict
from ..models.api1_image_response import Api1ImageResponse
from ..models.api1_image_response_delete_an_image import Api1ImageResponseDeleteAnImage
from ..models.api1_image_response_get_an_image import Api1ImageResponseGetAnImage
from ..server.server import Server


class Image:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ImageWithRawResponse(client, server, auth)

    def add_an_image(
        self,
        *,
        body: Api1ImageRequest | Api1ImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Add a new image to your account. NOTE: This is a "multipart/form-data" post.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1Image400ErrorAddAnImage | RawError``."""
        return unwrap(self._with_raw_response.add_an_image(body=body, request_options=request_options))

    def delete_an_image(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Api1ImageResponseDeleteAnImage:
        """Delete an image (by id) from your account. To obtain a list of all images in the account the associated ids,
        use Get image list

        Args:
            id_: Specify the ID of the image
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Api1Image404ErrorDeleteAnImage | RawError``."""
        return unwrap(self._with_raw_response.delete_an_image(id_, request_options=request_options))

    def get_an_image(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Api1ImageResponseGetAnImage:
        """Get the image, specified by Act-On id, from the account. To obtain a list of all images in the account the
        associated ids, use Get image list.

        Args:
            id_: Specify the ID of the image
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_an_image(id_, request_options=request_options))

    def get_image_list(self, *, request_options: RequestOptionsOrDict | None = None) -> list[Api1ImageResponse]:
        """Get a list of the images in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_image_list(request_options=request_options))

    def update_an_image(
        self,
        id_: str,
        *,
        body: Api1ImageRequestUpdateAnImage | Api1ImageRequestUpdateAnImageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Any:
        """Replace an existing image in the image repository.

        Args:
            id_: Specify the ID of the image
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_an_image(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ImageWithRawResponse:
        return self._with_raw_response


class AsyncImage:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncImageWithRawResponse(client, server, auth)

    async def add_an_image(
        self,
        *,
        body: Api1ImageRequest | Api1ImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Add a new image to your account. NOTE: This is a "multipart/form-data" post.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 400 ``error`` is ``Api1Image400ErrorAddAnImage | RawError``."""
        return unwrap(await self._with_raw_response.add_an_image(body=body, request_options=request_options))

    async def delete_an_image(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1ImageResponseDeleteAnImage:
        """Delete an image (by id) from your account. To obtain a list of all images in the account the associated ids,
        use Get image list

        Args:
            id_: Specify the ID of the image
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: 404 ``error`` is ``Api1Image404ErrorDeleteAnImage | RawError``."""
        return unwrap(await self._with_raw_response.delete_an_image(id_, request_options=request_options))

    async def get_an_image(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Api1ImageResponseGetAnImage:
        """Get the image, specified by Act-On id, from the account. To obtain a list of all images in the account the
        associated ids, use Get image list.

        Args:
            id_: Specify the ID of the image
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_an_image(id_, request_options=request_options))

    async def get_image_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[Api1ImageResponse]:
        """Get a list of the images in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_image_list(request_options=request_options))

    async def update_an_image(
        self,
        id_: str,
        *,
        body: Api1ImageRequestUpdateAnImage | Api1ImageRequestUpdateAnImageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Any:
        """Replace an existing image in the image repository.

        Args:
            id_: Specify the ID of the image
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_an_image(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncImageWithRawResponse:
        return self._with_raw_response


class ImageWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_an_image(
        self,
        *,
        body: Api1ImageRequest | Api1ImageRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, AddAnImageErrorBody]:
        """Add a new image to your account. NOTE: This is a "multipart/form-data" post.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/image"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ImageRequest | Api1ImageRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Any],
            error_mapper=add_an_image_error_mapper,
            request_options=request_options,
        )

    def delete_an_image(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ImageResponseDeleteAnImage, DeleteAnImageErrorBody]:
        """Delete an image (by id) from your account. To obtain a list of all images in the account the associated ids,
        use Get image list

        Args:
            id_: Specify the ID of the image
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/image/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1ImageResponseDeleteAnImage],
            error_mapper=delete_an_image_error_mapper,
            request_options=request_options,
        )

    def get_an_image(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ImageResponseGetAnImage, RawError]:
        """Get the image, specified by Act-On id, from the account. To obtain a list of all images in the account the
        associated ids, use Get image list.

        Args:
            id_: Specify the ID of the image
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/image/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Api1ImageResponseGetAnImage],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_image_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1ImageResponse], RawError]:
        """Get a list of the images in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/image"),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[list[Api1ImageResponse]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_an_image(
        self,
        id_: str,
        *,
        body: Api1ImageRequestUpdateAnImage | Api1ImageRequestUpdateAnImageDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, RawError]:
        """Replace an existing image in the image repository.

        Args:
            id_: Specify the ID of the image
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/image/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ImageRequestUpdateAnImage | Api1ImageRequestUpdateAnImageDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncImageWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_an_image(
        self,
        *,
        body: Api1ImageRequest | Api1ImageRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, AddAnImageErrorBody]:
        """Add a new image to your account. NOTE: This is a "multipart/form-data" post.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/1/image"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ImageRequest | Api1ImageRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Any],
            error_mapper=add_an_image_error_mapper,
            request_options=request_options,
        )

    async def delete_an_image(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ImageResponseDeleteAnImage, DeleteAnImageErrorBody]:
        """Delete an image (by id) from your account. To obtain a list of all images in the account the associated ids,
        use Get image list

        Args:
            id_: Specify the ID of the image
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/1/image/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1ImageResponseDeleteAnImage],
            error_mapper=delete_an_image_error_mapper,
            request_options=request_options,
        )

    async def get_an_image(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Api1ImageResponseGetAnImage, RawError]:
        """Get the image, specified by Act-On id, from the account. To obtain a list of all images in the account the
        associated ids, use Get image list.

        Args:
            id_: Specify the ID of the image
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/image/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Api1ImageResponseGetAnImage],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_image_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[Api1ImageResponse], RawError]:
        """Get a list of the images in your account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/image"),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[list[Api1ImageResponse]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_an_image(
        self,
        id_: str,
        *,
        body: Api1ImageRequestUpdateAnImage | Api1ImageRequestUpdateAnImageDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Any, RawError]:
        """Replace an existing image in the image repository.

        Args:
            id_: Specify the ID of the image
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/image/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1ImageRequestUpdateAnImage | Api1ImageRequestUpdateAnImageDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[Any],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
