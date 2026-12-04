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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.cache_hydration_preflight_error import (
    CacheHydrationPreflightErrorBody,
    cache_hydration_preflight_error_mapper,
)
from ..errors.internal_query_data_error import InternalQueryDataErrorBody, internal_query_data_error_mapper
from ..errors.query_data_error import QueryDataErrorBody, query_data_error_mapper
from ..models.data_query_request_dto import DataQueryRequestDto, DataQueryRequestDtoDict
from ..server.server import Server


class CustomDataQueryApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomDataQueryApiWithRawResponse(client, server, auth)

    def cache_hydration_preflight(
        self, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Performs cache hydration to optimize subsequent query performance

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Cache hydration completed successfully

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal server error ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.cache_hydration_preflight(account_id, request_options=request_options))

    def internal_query_data(
        self,
        account_id: str,
        object_id: str,
        dataset_id: str,
        body: DataQueryRequestDto | DataQueryRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Performs an internal query on custom object data with a simple join with Account Object Context

        Args:
            account_id: Account ID
            object_id: The Custom Object Schema Id for this request
            dataset_id: The Custom Object Dataset Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Query executed successfully

        Raises:
            ApiError: Bad request - invalid query parameters Unauthorized Forbidden Dataset or object not found Internal
                server error ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.internal_query_data(
                account_id, object_id, dataset_id, body, request_options=request_options
            ),
        )

    def query_data(
        self,
        account_id: str,
        object_id: str,
        dataset_id: str,
        body: DataQueryRequestDto | DataQueryRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Performs a query on Custom Data dataset with a simple join with Account Object Context

        Args:
            account_id: Account ID
            object_id: The Custom Data Schema Id for this request
            dataset_id: The Custom Data Dataset Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Query executed successfully

        Raises:
            ApiError: Bad request - invalid query parameters Unauthorized Forbidden Dataset or object not found Internal
                server error ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.query_data(account_id, object_id, dataset_id, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CustomDataQueryApiWithRawResponse:
        return self._with_raw_response


class AsyncCustomDataQueryApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomDataQueryApiWithRawResponse(client, server, auth)

    async def cache_hydration_preflight(
        self, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Performs cache hydration to optimize subsequent query performance

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Cache hydration completed successfully

        Raises:
            ApiError: Bad Request Unauthorized Forbidden Internal server error ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.cache_hydration_preflight(account_id, request_options=request_options)
        )

    async def internal_query_data(
        self,
        account_id: str,
        object_id: str,
        dataset_id: str,
        body: DataQueryRequestDto | DataQueryRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Performs an internal query on custom object data with a simple join with Account Object Context

        Args:
            account_id: Account ID
            object_id: The Custom Object Schema Id for this request
            dataset_id: The Custom Object Dataset Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Query executed successfully

        Raises:
            ApiError: Bad request - invalid query parameters Unauthorized Forbidden Dataset or object not found Internal
                server error ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.internal_query_data(
                account_id, object_id, dataset_id, body, request_options=request_options
            ),
        )

    async def query_data(
        self,
        account_id: str,
        object_id: str,
        dataset_id: str,
        body: DataQueryRequestDto | DataQueryRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Performs a query on Custom Data dataset with a simple join with Account Object Context

        Args:
            account_id: Account ID
            object_id: The Custom Data Schema Id for this request
            dataset_id: The Custom Data Dataset Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Query executed successfully

        Raises:
            ApiError: Bad request - invalid query parameters Unauthorized Forbidden Dataset or object not found Internal
                server error ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.query_data(
                account_id, object_id, dataset_id, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCustomDataQueryApiWithRawResponse:
        return self._with_raw_response


class CustomDataQueryApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def cache_hydration_preflight(
        self, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CacheHydrationPreflightErrorBody]:
        """Performs cache hydration to optimize subsequent query performance

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/query/joinWithOtherPreflight"
            ),
            path_params=[param[str]("accountId", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cache_hydration_preflight_error_mapper,
            request_options=request_options,
        )

    def internal_query_data(
        self,
        account_id: str,
        object_id: str,
        dataset_id: str,
        body: DataQueryRequestDto | DataQueryRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], InternalQueryDataErrorBody]:
        """Performs an internal query on custom object data with a simple join with Account Object Context

        Args:
            account_id: Account ID
            object_id: The Custom Object Schema Id for this request
            dataset_id: The Custom Object Dataset Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/query/{objectId}/{datasetId}/joinWithOtherInternal"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("datasetId", dataset_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataQueryRequestDto | DataQueryRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=internal_query_data_error_mapper,
            request_options=request_options,
        )

    def query_data(
        self,
        account_id: str,
        object_id: str,
        dataset_id: str,
        body: DataQueryRequestDto | DataQueryRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], QueryDataErrorBody]:
        """Performs a query on Custom Data dataset with a simple join with Account Object Context

        Args:
            account_id: Account ID
            object_id: The Custom Data Schema Id for this request
            dataset_id: The Custom Data Dataset Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/query/{objectId}/{datasetId}/joinWithOther"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("datasetId", dataset_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataQueryRequestDto | DataQueryRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=query_data_error_mapper,
            request_options=request_options,
        )


class AsyncCustomDataQueryApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def cache_hydration_preflight(
        self, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CacheHydrationPreflightErrorBody]:
        """Performs cache hydration to optimize subsequent query performance

        Args:
            account_id: Account ID
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/query/joinWithOtherPreflight"
            ),
            path_params=[param[str]("accountId", account_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cache_hydration_preflight_error_mapper,
            request_options=request_options,
        )

    async def internal_query_data(
        self,
        account_id: str,
        object_id: str,
        dataset_id: str,
        body: DataQueryRequestDto | DataQueryRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], InternalQueryDataErrorBody]:
        """Performs an internal query on custom object data with a simple join with Account Object Context

        Args:
            account_id: Account ID
            object_id: The Custom Object Schema Id for this request
            dataset_id: The Custom Object Dataset Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/query/{objectId}/{datasetId}/joinWithOtherInternal"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("datasetId", dataset_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataQueryRequestDto | DataQueryRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=internal_query_data_error_mapper,
            request_options=request_options,
        )

    async def query_data(
        self,
        account_id: str,
        object_id: str,
        dataset_id: str,
        body: DataQueryRequestDto | DataQueryRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], QueryDataErrorBody]:
        """Performs a query on Custom Data dataset with a simple join with Account Object Context

        Args:
            account_id: Account ID
            object_id: The Custom Data Schema Id for this request
            dataset_id: The Custom Data Dataset Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/query/{objectId}/{datasetId}/joinWithOther"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("datasetId", dataset_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DataQueryRequestDto | DataQueryRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=query_data_error_mapper,
            request_options=request_options,
        )
