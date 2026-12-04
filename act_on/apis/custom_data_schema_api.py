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
from ..errors.add_fields_error import AddFieldsErrorBody, add_fields_error_mapper
from ..errors.create_schema_error import CreateSchemaErrorBody, create_schema_error_mapper
from ..errors.delete_all_schemas_error import DeleteAllSchemasErrorBody, delete_all_schemas_error_mapper
from ..errors.delete_fields_error import DeleteFieldsErrorBody, delete_fields_error_mapper
from ..errors.delete_schema_error import DeleteSchemaErrorBody, delete_schema_error_mapper
from ..errors.get_all_schemas_error import GetAllSchemasErrorBody, get_all_schemas_error_mapper
from ..errors.get_schema_api_error import GetSchemaApiErrorBody, get_schema_api_error_mapper
from ..errors.update_fields_error import UpdateFieldsErrorBody, update_fields_error_mapper
from ..errors.update_schema_error import UpdateSchemaErrorBody, update_schema_error_mapper
from ..models.create_schema_request_dto import CreateSchemaRequestDto, CreateSchemaRequestDtoDict
from ..models.field_definition_dto import FieldDefinitionDto, FieldDefinitionDtoDict
from ..server.server import Server


class CustomDataSchemaApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomDataSchemaApiWithRawResponse(client, server, auth)

    def add_fields(
        self,
        account_id: str,
        object_id: str,
        body: list[FieldDefinitionDto | FieldDefinitionDtoDict],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Fields added successfully

        Raises:
            ApiError: Received a bad request Unauthorized Schema not found Unsupported Media Type Internal Server Error
                ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.add_fields(account_id, object_id, body, request_options=request_options))

    def create_schema(
        self,
        account_id: str,
        body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict,
        *,
        dry_run: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            dry_run: When true, validates the request without creating the schema
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Schema already exists Unsupported Media Type Internal Server
                Error ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.create_schema(account_id, body, dry_run=dry_run, request_options=request_options)
        )

    def delete_all_schemas(
        self, account_id: str, *, hard: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            hard: Whether to perform a hard delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved.

        Raises:
            ApiError: Received a bad request. Unauthorized Unsupported Media Type. Internal Server Error. ``error`` is
                ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.delete_all_schemas(account_id, hard=hard, request_options=request_options)
        )

    def delete_fields(
        self, account_id: str, object_id: str, body: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Fields deleted successfully

        Raises:
            ApiError: Received a bad request Unauthorized Schema or fields not found Unsupported Media Type Internal
                Server Error ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.delete_fields(account_id, object_id, body, request_options=request_options)
        )

    def delete_schema(
        self,
        account_id: str,
        object_id: str,
        *,
        hard: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id to delete
            hard: Whether to perform a hard delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved.

        Raises:
            ApiError: Received a bad request. Unauthorized Object Schema not found. Unsupported Media Type. Internal
                Server Error. ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.delete_schema(account_id, object_id, hard=hard, request_options=request_options)
        )

    def get_all_schemas(
        self, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get all Custom Data schemas

        Args:
            account_id: The Act-On account Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved.

        Raises:
            ApiError: Received a bad request. Unauthorized Unsupported Media Type. Internal Server Error. ``error`` is
                ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_all_schemas(account_id, request_options=request_options))

    def get_schema(
        self, account_id: str, object_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get a Custom Data schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data Schema Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved.

        Raises:
            ApiError: Received a bad request. Unauthorized Object schema not found. Unsupported Media Type. Internal
                Server Error. ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_schema(account_id, object_id, request_options=request_options))

    def update_fields(
        self,
        account_id: str,
        object_id: str,
        body: list[FieldDefinitionDto | FieldDefinitionDtoDict],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a Custom Data schema fields basic properties

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Fields updated successfully

        Raises:
            ApiError: Bad request Unauthorized Schema or fields not found Internal Server Error ``error`` is
                ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.update_fields(account_id, object_id, body, request_options=request_options)
        )

    def update_schema(
        self,
        account_id: str,
        object_id: str,
        body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Schema updated successfully

        Raises:
            ApiError: Bad request Unauthorized Schema not found Internal Server Error ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.update_schema(account_id, object_id, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CustomDataSchemaApiWithRawResponse:
        return self._with_raw_response


class AsyncCustomDataSchemaApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomDataSchemaApiWithRawResponse(client, server, auth)

    async def add_fields(
        self,
        account_id: str,
        object_id: str,
        body: list[FieldDefinitionDto | FieldDefinitionDtoDict],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Fields added successfully

        Raises:
            ApiError: Received a bad request Unauthorized Schema not found Unsupported Media Type Internal Server Error
                ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.add_fields(account_id, object_id, body, request_options=request_options)
        )

    async def create_schema(
        self,
        account_id: str,
        body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict,
        *,
        dry_run: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            dry_run: When true, validates the request without creating the schema
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Schema already exists Unsupported Media Type Internal Server
                Error ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.create_schema(
                account_id, body, dry_run=dry_run, request_options=request_options
            ),
        )

    async def delete_all_schemas(
        self, account_id: str, *, hard: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            hard: Whether to perform a hard delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved.

        Raises:
            ApiError: Received a bad request. Unauthorized Unsupported Media Type. Internal Server Error. ``error`` is
                ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_all_schemas(account_id, hard=hard, request_options=request_options)
        )

    async def delete_fields(
        self,
        account_id: str,
        object_id: str,
        body: list[str],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Fields deleted successfully

        Raises:
            ApiError: Received a bad request Unauthorized Schema or fields not found Unsupported Media Type Internal
                Server Error ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_fields(account_id, object_id, body, request_options=request_options)
        )

    async def delete_schema(
        self,
        account_id: str,
        object_id: str,
        *,
        hard: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id to delete
            hard: Whether to perform a hard delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved.

        Raises:
            ApiError: Received a bad request. Unauthorized Object Schema not found. Unsupported Media Type. Internal
                Server Error. ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_schema(
                account_id, object_id, hard=hard, request_options=request_options
            ),
        )

    async def get_all_schemas(
        self, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get all Custom Data schemas

        Args:
            account_id: The Act-On account Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved.

        Raises:
            ApiError: Received a bad request. Unauthorized Unsupported Media Type. Internal Server Error. ``error`` is
                ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_all_schemas(account_id, request_options=request_options))

    async def get_schema(
        self, account_id: str, object_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Get a Custom Data schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data Schema Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Retrieved.

        Raises:
            ApiError: Received a bad request. Unauthorized Object schema not found. Unsupported Media Type. Internal
                Server Error. ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_schema(account_id, object_id, request_options=request_options))

    async def update_fields(
        self,
        account_id: str,
        object_id: str,
        body: list[FieldDefinitionDto | FieldDefinitionDtoDict],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a Custom Data schema fields basic properties

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Fields updated successfully

        Raises:
            ApiError: Bad request Unauthorized Schema or fields not found Internal Server Error ``error`` is
                ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.update_fields(account_id, object_id, body, request_options=request_options)
        )

    async def update_schema(
        self,
        account_id: str,
        object_id: str,
        body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Schema updated successfully

        Raises:
            ApiError: Bad request Unauthorized Schema not found Internal Server Error ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.update_schema(account_id, object_id, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCustomDataSchemaApiWithRawResponse:
        return self._with_raw_response


class CustomDataSchemaApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_fields(
        self,
        account_id: str,
        object_id: str,
        body: list[FieldDefinitionDto | FieldDefinitionDtoDict],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddFieldsErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}/field"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[FieldDefinitionDto | FieldDefinitionDtoDict]](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=add_fields_error_mapper,
            request_options=request_options,
        )

    def create_schema(
        self,
        account_id: str,
        body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict,
        *,
        dry_run: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateSchemaErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            dry_run: When true, validates the request without creating the schema
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api("/v1/{accountId}/schema"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[param[bool | None]("dryRun", dry_run)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateSchemaRequestDto | CreateSchemaRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_schema_error_mapper,
            request_options=request_options,
        )

    def delete_all_schemas(
        self, account_id: str, *, hard: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAllSchemasErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            hard: Whether to perform a hard delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/all"
            ),
            path_params=[param[str]("accountId", account_id)],
            query_params=[param[bool | None]("hard", hard)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_all_schemas_error_mapper,
            request_options=request_options,
        )

    def delete_fields(
        self, account_id: str, object_id: str, body: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFieldsErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}/field"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[str]](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_fields_error_mapper,
            request_options=request_options,
        )

    def delete_schema(
        self,
        account_id: str,
        object_id: str,
        *,
        hard: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSchemaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id to delete
            hard: Whether to perform a hard delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            query_params=[param[bool | None]("hard", hard)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_schema_error_mapper,
            request_options=request_options,
        )

    def get_all_schemas(
        self, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetAllSchemasErrorBody]:
        """Get all Custom Data schemas

        Args:
            account_id: The Act-On account Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/all"
            ),
            path_params=[param[str]("accountId", account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_all_schemas_error_mapper,
            request_options=request_options,
        )

    def get_schema(
        self, account_id: str, object_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetSchemaApiErrorBody]:
        """Get a Custom Data schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data Schema Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_schema_api_error_mapper,
            request_options=request_options,
        )

    def update_fields(
        self,
        account_id: str,
        object_id: str,
        body: list[FieldDefinitionDto | FieldDefinitionDtoDict],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFieldsErrorBody]:
        """Updates a Custom Data schema fields basic properties

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}/field"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[FieldDefinitionDto | FieldDefinitionDtoDict]](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_fields_error_mapper,
            request_options=request_options,
        )

    def update_schema(
        self,
        account_id: str,
        object_id: str,
        body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSchemaErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateSchemaRequestDto | CreateSchemaRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_schema_error_mapper,
            request_options=request_options,
        )


class AsyncCustomDataSchemaApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_fields(
        self,
        account_id: str,
        object_id: str,
        body: list[FieldDefinitionDto | FieldDefinitionDtoDict],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], AddFieldsErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}/field"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[FieldDefinitionDto | FieldDefinitionDtoDict]](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=add_fields_error_mapper,
            request_options=request_options,
        )

    async def create_schema(
        self,
        account_id: str,
        body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict,
        *,
        dry_run: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateSchemaErrorBody]:
        """Send a ``POST`` request.

        Args:
            account_id: The Act-On account Id for this request
            body: The request body.
            dry_run: When true, validates the request without creating the schema
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api("/v1/{accountId}/schema"),
            path_params=[param[str]("accountId", account_id)],
            query_params=[param[bool | None]("dryRun", dry_run)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateSchemaRequestDto | CreateSchemaRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_schema_error_mapper,
            request_options=request_options,
        )

    async def delete_all_schemas(
        self, account_id: str, *, hard: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteAllSchemasErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            hard: Whether to perform a hard delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/all"
            ),
            path_params=[param[str]("accountId", account_id)],
            query_params=[param[bool | None]("hard", hard)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_all_schemas_error_mapper,
            request_options=request_options,
        )

    async def delete_fields(
        self,
        account_id: str,
        object_id: str,
        body: list[str],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteFieldsErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}/field"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[str]](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_fields_error_mapper,
            request_options=request_options,
        )

    async def delete_schema(
        self,
        account_id: str,
        object_id: str,
        *,
        hard: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteSchemaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id to delete
            hard: Whether to perform a hard delete
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            query_params=[param[bool | None]("hard", hard)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_schema_error_mapper,
            request_options=request_options,
        )

    async def get_all_schemas(
        self, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetAllSchemasErrorBody]:
        """Get all Custom Data schemas

        Args:
            account_id: The Act-On account Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/all"
            ),
            path_params=[param[str]("accountId", account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_all_schemas_error_mapper,
            request_options=request_options,
        )

    async def get_schema(
        self, account_id: str, object_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetSchemaApiErrorBody]:
        """Get a Custom Data schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data Schema Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_schema_api_error_mapper,
            request_options=request_options,
        )

    async def update_fields(
        self,
        account_id: str,
        object_id: str,
        body: list[FieldDefinitionDto | FieldDefinitionDtoDict],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFieldsErrorBody]:
        """Updates a Custom Data schema fields basic properties

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}/field"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[FieldDefinitionDto | FieldDefinitionDtoDict]](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_fields_error_mapper,
            request_options=request_options,
        )

    async def update_schema(
        self,
        account_id: str,
        object_id: str,
        body: CreateSchemaRequestDto | CreateSchemaRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSchemaErrorBody]:
        """Send a ``PUT`` request.

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom Data schema Id for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/schema/{objectId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateSchemaRequestDto | CreateSchemaRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_schema_error_mapper,
            request_options=request_options,
        )
