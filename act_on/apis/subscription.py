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
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..models.api1_subscription_optout_request import Api1SubscriptionOptoutRequest, Api1SubscriptionOptoutRequestDict
from ..models.api1_subscription_setcategories_request import (
    Api1SubscriptionSetcategoriesRequest,
    Api1SubscriptionSetcategoriesRequestDict,
)
from ..server.server import Server


class Subscription:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SubscriptionWithRawResponse(client, server, auth)

    def get_subscription_categories(self, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Returns the subscription categories defined in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_subscription_categories(request_options=request_options))

    def get_subscription_opt_outs_by_category(
        self,
        *,
        category: str | None = None,
        count: str | None = None,
        offset: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Download list of records specifically opted out of a specific category

        Args:
            category: Subscription Category Name
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_subscription_opt_outs_by_category(
                category=category, count=count, offset=offset, request_options=request_options
            ),
        )

    def set_multiple_subscriptions_by_email_address(
        self,
        *,
        body: Api1SubscriptionSetcategoriesRequest | Api1SubscriptionSetcategoriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add/remove individual records from a subscription category by email address.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.set_multiple_subscriptions_by_email_address(
                body=body, request_options=request_options
            ),
        )

    def update_subscription_by_email(
        self,
        *,
        body: Api1SubscriptionOptoutRequest | Api1SubscriptionOptoutRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add/remove individual records from a subscription category by email address.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_subscription_by_email(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> SubscriptionWithRawResponse:
        return self._with_raw_response


class AsyncSubscription:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSubscriptionWithRawResponse(client, server, auth)

    async def get_subscription_categories(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> None:
        """Returns the subscription categories defined in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_subscription_categories(request_options=request_options))

    async def get_subscription_opt_outs_by_category(
        self,
        *,
        category: str | None = None,
        count: str | None = None,
        offset: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Download list of records specifically opted out of a specific category

        Args:
            category: Subscription Category Name
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_subscription_opt_outs_by_category(
                category=category, count=count, offset=offset, request_options=request_options
            ),
        )

    async def set_multiple_subscriptions_by_email_address(
        self,
        *,
        body: Api1SubscriptionSetcategoriesRequest | Api1SubscriptionSetcategoriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add/remove individual records from a subscription category by email address.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_multiple_subscriptions_by_email_address(
                body=body, request_options=request_options
            ),
        )

    async def update_subscription_by_email(
        self,
        *,
        body: Api1SubscriptionOptoutRequest | Api1SubscriptionOptoutRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add/remove individual records from a subscription category by email address.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            200

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_subscription_by_email(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSubscriptionWithRawResponse:
        return self._with_raw_response


class SubscriptionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_subscription_categories(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Returns the subscription categories defined in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/subscription/category"),
            auth_scheme=self._auth.sec0,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_subscription_opt_outs_by_category(
        self,
        *,
        category: str | None = None,
        count: str | None = None,
        offset: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Download list of records specifically opted out of a specific category

        Args:
            category: Subscription Category Name
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/subscription/optout"),
            query_params=[
                param[str | None]("category", category),
                param[str | None]("count", count),
                param[str | None]("offset", offset),
            ],
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def set_multiple_subscriptions_by_email_address(
        self,
        *,
        body: Api1SubscriptionSetcategoriesRequest | Api1SubscriptionSetcategoriesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Add/remove individual records from a subscription category by email address.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/subscription/setcategories"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1SubscriptionSetcategoriesRequest | Api1SubscriptionSetcategoriesRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def update_subscription_by_email(
        self,
        *,
        body: Api1SubscriptionOptoutRequest | Api1SubscriptionOptoutRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Add/remove individual records from a subscription category by email address.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/subscription/optout"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1SubscriptionOptoutRequest | Api1SubscriptionOptoutRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncSubscriptionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_subscription_categories(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Returns the subscription categories defined in the account.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/subscription/category"),
            auth_scheme=self._auth.sec0,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_subscription_opt_outs_by_category(
        self,
        *,
        category: str | None = None,
        count: str | None = None,
        offset: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Download list of records specifically opted out of a specific category

        Args:
            category: Subscription Category Name
            count: Specify the number of elements to fetch. (Maximum=1000)
            offset: Specify the element offset to begin the fetch. (Default=0)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/1/subscription/optout"),
            query_params=[
                param[str | None]("category", category),
                param[str | None]("count", count),
                param[str | None]("offset", offset),
            ],
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def set_multiple_subscriptions_by_email_address(
        self,
        *,
        body: Api1SubscriptionSetcategoriesRequest | Api1SubscriptionSetcategoriesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Add/remove individual records from a subscription category by email address.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/subscription/setcategories"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1SubscriptionSetcategoriesRequest | Api1SubscriptionSetcategoriesRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def update_subscription_by_email(
        self,
        *,
        body: Api1SubscriptionOptoutRequest | Api1SubscriptionOptoutRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], RawError]:
        """Add/remove individual records from a subscription category by email address.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/1/subscription/optout"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Api1SubscriptionOptoutRequest | Api1SubscriptionOptoutRequestDict | None](body),
            auth_scheme=self._auth.sec0,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
