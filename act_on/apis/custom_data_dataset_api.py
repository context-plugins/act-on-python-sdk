from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncFileInput,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    FileInput,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    file_part,
    json_body,
    json_decoder,
    multipart_body,
    param,
    unwrap,
)
from ..errors.create_dataset_error import CreateDatasetErrorBody, create_dataset_error_mapper
from ..errors.delete_dataset_error import DeleteDatasetErrorBody, delete_dataset_error_mapper
from ..errors.delete_ids_error import DeleteIdsErrorBody, delete_ids_error_mapper
from ..errors.describe_dataset_error import DescribeDatasetErrorBody, describe_dataset_error_mapper
from ..errors.get_job_report_error import GetJobReportErrorBody, get_job_report_error_mapper
from ..errors.get_job_status_error import GetJobStatusErrorBody, get_job_status_error_mapper
from ..errors.ingest_file_error import IngestFileErrorBody, ingest_file_error_mapper
from ..errors.ingest_json_stream_error import IngestJsonStreamErrorBody, ingest_json_stream_error_mapper
from ..errors.list_all_datasets_error import ListAllDatasetsErrorBody, list_all_datasets_error_mapper
from ..errors.list_datasets_by_schema_id_error import (
    ListDatasetsBySchemaIdErrorBody,
    list_datasets_by_schema_id_error_mapper,
)
from ..errors.update_dataset_error import UpdateDatasetErrorBody, update_dataset_error_mapper
from ..errors.validate_file_error import ValidateFileErrorBody, validate_file_error_mapper
from ..models.create_dataset_request_dto import CreateDatasetRequestDto, CreateDatasetRequestDtoDict
from ..models.delete_records_request_dto import DeleteRecordsRequestDto, DeleteRecordsRequestDtoDict
from ..models.enums.ingest_mode import IngestMode, IngestModeOrStr
from ..models.update_dataset_request_dto import UpdateDatasetRequestDto, UpdateDatasetRequestDtoDict
from ..server.server import Server


class CustomDataDatasetApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CustomDataDatasetApiWithRawResponse(client, server, auth)

    def create_dataset(
        self,
        account_id: str,
        object_id: str,
        body: CreateDatasetRequestDto | CreateDatasetRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates an empty dataset for a specific Custom Data schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The schema ID for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal Server Error. ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.create_dataset(account_id, object_id, body, request_options=request_options)
        )

    def delete_dataset(
        self, account_id: str, object_id: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Permanently removes a dataset and all its data

        Args:
            account_id: The Act-On account Id for the deletion request
            object_id: The Custom Object Id for the deletion request
            identifier: The custom object dataset Id or dataset name for the deletion request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal Server Error. ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.delete_dataset(account_id, object_id, identifier, request_options=request_options)
        )

    def delete_ids(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        body: DeleteRecordsRequestDto | DeleteRecordsRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for the deletion request
            object_id: The custom object schema Id for the deletion request
            identifier: The custom object dataset Id or name for the deletion request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal Server Error. ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.delete_ids(account_id, object_id, identifier, body, request_options=request_options)
        )

    def describe_dataset(
        self, account_id: str, object_id: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Returns detailed information about a dataset

        Args:
            account_id: The Act-On account Id
            object_id: The Custom Object Id
            identifier: The dataset ID or name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Dataset details retrieved successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Dataset not found Internal Server Error ``error`` is
                ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.describe_dataset(account_id, object_id, identifier, request_options=request_options)
        )

    def get_job_report(
        self, account_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a report for a completed job

        Args:
            account_id: The Act-On account Id for this request
            job_id: The custom object job Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Unsupported Media Type. Internal Server Error. ``error`` is
                ``HttpErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_job_report(account_id, job_id, request_options=request_options))

    def get_job_status(
        self, account_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """If complete and not successful, also retrieves the report download endpoint

        Args:
            account_id: The Act-On account Id for this request
            job_id: The custom object job Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Unsupported Media Type. Internal Server Error. ``error`` is
                ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.get_job_status(account_id, job_id, request_options=request_options))

    def ingest_file(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        file: FileInput,
        *,
        ingest_mode: IngestModeOrStr | None = IngestMode.UPSERT,
        create_new_dataset: bool | None = False,
        abort_on_invalid_row: bool | None = False,
        description: str | None = None,
        file_type: str | None = "csv",
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Uploads and processes a data file for the specified dataset

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom ObjectId for this request
            identifier: The dataset ID or name
            file: Value sent with the request.
            ingest_mode: The ingest mode (UPSERT, REPLACE, or DELETE)
            create_new_dataset: Whether to create a new dataset
            abort_on_invalid_row: Whether to abort on invalid row
            description: Dataset description
            file_type: File type (csv or json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden CSV Validation failed Unsupported Media Type. Internal Server
                Error. ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.ingest_file(
                account_id,
                object_id,
                identifier,
                file,
                ingest_mode=ingest_mode,
                create_new_dataset=create_new_dataset,
                abort_on_invalid_row=abort_on_invalid_row,
                description=description,
                file_type=file_type,
                request_options=request_options,
            ),
        )

    def ingest_json_stream(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        ingest_mode: str,
        abort_on_invalid_row: bool,
        *,
        description: str | None = None,
        create_new_dataset: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Processes a JSON data stream for the specified dataset

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom ObjectId for this request
            identifier: The dataset ID or name
            ingest_mode: The ingest mode (upsert, replace, or delete)
            abort_on_invalid_row: Whether to abort processing on invalid data
            description: Optional description for the dataset
            create_new_dataset: Whether to create a new dataset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden JSON Validation failed Unsupported Media Type. Internal Server
                Error. ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.ingest_json_stream(
                account_id,
                object_id,
                identifier,
                ingest_mode,
                abort_on_invalid_row,
                description=description,
                create_new_dataset=create_new_dataset,
                request_options=request_options,
            ),
        )

    def list_all_datasets(
        self, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Returns all datasets available for the account

        Args:
            account_id: The Act-On account Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal Server Error ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(self._with_raw_response.list_all_datasets(account_id, request_options=request_options))

    def list_datasets_by_schema_id(
        self, account_id: str, object_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Returns all datasets for a specific custom object schema

        Args:
            account_id: The Act-On account Id
            object_id: The schema Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal Server Error. ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.list_datasets_by_schema_id(account_id, object_id, request_options=request_options)
        )

    def update_dataset(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        body: UpdateDatasetRequestDto | UpdateDatasetRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Modifies metadata for an existing dataset

        Args:
            account_id: The Act-On account Id
            object_id: The Custom Object Id
            identifier: The dataset ID or name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Dataset successfully updated

        Raises:
            ApiError: Bad request - invalid name format Unauthorized Forbidden Dataset not found Dataset name already
                exists Internal Server Error ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.update_dataset(
                account_id, object_id, identifier, body, request_options=request_options
            ),
        )

    def validate_file(
        self,
        account_id: str,
        object_id: str,
        file: FileInput,
        *,
        file_type: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Checks if a file is valid for the specified schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The schema Id for this request
            file: The file to validate.
            file_type: The type of file being ingested. Either csv or json. Default is csv.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden CSV Validation failed Unsupported Media Type. Internal Server
                Error. ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            self._with_raw_response.validate_file(
                account_id, object_id, file, file_type=file_type, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CustomDataDatasetApiWithRawResponse:
        return self._with_raw_response


class AsyncCustomDataDatasetApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCustomDataDatasetApiWithRawResponse(client, server, auth)

    async def create_dataset(
        self,
        account_id: str,
        object_id: str,
        body: CreateDatasetRequestDto | CreateDatasetRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Creates an empty dataset for a specific Custom Data schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The schema ID for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal Server Error. ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.create_dataset(account_id, object_id, body, request_options=request_options)
        )

    async def delete_dataset(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Permanently removes a dataset and all its data

        Args:
            account_id: The Act-On account Id for the deletion request
            object_id: The Custom Object Id for the deletion request
            identifier: The custom object dataset Id or dataset name for the deletion request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal Server Error. ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_dataset(
                account_id, object_id, identifier, request_options=request_options
            ),
        )

    async def delete_ids(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        body: DeleteRecordsRequestDto | DeleteRecordsRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for the deletion request
            object_id: The custom object schema Id for the deletion request
            identifier: The custom object dataset Id or name for the deletion request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal Server Error. ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ids(
                account_id, object_id, identifier, body, request_options=request_options
            ),
        )

    async def describe_dataset(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Returns detailed information about a dataset

        Args:
            account_id: The Act-On account Id
            object_id: The Custom Object Id
            identifier: The dataset ID or name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Dataset details retrieved successfully

        Raises:
            ApiError: Bad request Unauthorized Forbidden Dataset not found Internal Server Error ``error`` is
                ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_dataset(
                account_id, object_id, identifier, request_options=request_options
            ),
        )

    async def get_job_report(
        self, account_id: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a report for a completed job

        Args:
            account_id: The Act-On account Id for this request
            job_id: The custom object job Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Unsupported Media Type. Internal Server Error. ``error`` is
                ``HttpErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_job_report(account_id, job_id, request_options=request_options))

    async def get_job_status(
        self, account_id: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """If complete and not successful, also retrieves the report download endpoint

        Args:
            account_id: The Act-On account Id for this request
            job_id: The custom object job Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Unsupported Media Type. Internal Server Error. ``error`` is
                ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.get_job_status(account_id, job_id, request_options=request_options))

    async def ingest_file(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        file: AsyncFileInput,
        *,
        ingest_mode: IngestModeOrStr | None = IngestMode.UPSERT,
        create_new_dataset: bool | None = False,
        abort_on_invalid_row: bool | None = False,
        description: str | None = None,
        file_type: str | None = "csv",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Uploads and processes a data file for the specified dataset

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom ObjectId for this request
            identifier: The dataset ID or name
            file: Value sent with the request.
            ingest_mode: The ingest mode (UPSERT, REPLACE, or DELETE)
            create_new_dataset: Whether to create a new dataset
            abort_on_invalid_row: Whether to abort on invalid row
            description: Dataset description
            file_type: File type (csv or json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden CSV Validation failed Unsupported Media Type. Internal Server
                Error. ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.ingest_file(
                account_id,
                object_id,
                identifier,
                file,
                ingest_mode=ingest_mode,
                create_new_dataset=create_new_dataset,
                abort_on_invalid_row=abort_on_invalid_row,
                description=description,
                file_type=file_type,
                request_options=request_options,
            ),
        )

    async def ingest_json_stream(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        ingest_mode: str,
        abort_on_invalid_row: bool,
        *,
        description: str | None = None,
        create_new_dataset: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Processes a JSON data stream for the specified dataset

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom ObjectId for this request
            identifier: The dataset ID or name
            ingest_mode: The ingest mode (upsert, replace, or delete)
            abort_on_invalid_row: Whether to abort processing on invalid data
            description: Optional description for the dataset
            create_new_dataset: Whether to create a new dataset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden JSON Validation failed Unsupported Media Type. Internal Server
                Error. ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.ingest_json_stream(
                account_id,
                object_id,
                identifier,
                ingest_mode,
                abort_on_invalid_row,
                description=description,
                create_new_dataset=create_new_dataset,
                request_options=request_options,
            ),
        )

    async def list_all_datasets(
        self, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Returns all datasets available for the account

        Args:
            account_id: The Act-On account Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal Server Error ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(await self._with_raw_response.list_all_datasets(account_id, request_options=request_options))

    async def list_datasets_by_schema_id(
        self, account_id: str, object_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Returns all datasets for a specific custom object schema

        Args:
            account_id: The Act-On account Id
            object_id: The schema Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden Internal Server Error. ``error`` is ``HttpErrorResponse |
                dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.list_datasets_by_schema_id(
                account_id, object_id, request_options=request_options
            ),
        )

    async def update_dataset(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        body: UpdateDatasetRequestDto | UpdateDatasetRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Modifies metadata for an existing dataset

        Args:
            account_id: The Act-On account Id
            object_id: The Custom Object Id
            identifier: The dataset ID or name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Dataset successfully updated

        Raises:
            ApiError: Bad request - invalid name format Unauthorized Forbidden Dataset not found Dataset name already
                exists Internal Server Error ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.update_dataset(
                account_id, object_id, identifier, body, request_options=request_options
            ),
        )

    async def validate_file(
        self,
        account_id: str,
        object_id: str,
        file: AsyncFileInput,
        *,
        file_type: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Checks if a file is valid for the specified schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The schema Id for this request
            file: The file to validate.
            file_type: The type of file being ingested. Either csv or json. Default is csv.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successful response

        Raises:
            ApiError: Bad request Unauthorized Forbidden CSV Validation failed Unsupported Media Type. Internal Server
                Error. ``error`` is ``HttpErrorResponse | dict[str, Any] | RawError``."""
        return unwrap(
            await self._with_raw_response.validate_file(
                account_id, object_id, file, file_type=file_type, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCustomDataDatasetApiWithRawResponse:
        return self._with_raw_response


class CustomDataDatasetApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_dataset(
        self,
        account_id: str,
        object_id: str,
        body: CreateDatasetRequestDto | CreateDatasetRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateDatasetErrorBody]:
        """Creates an empty dataset for a specific Custom Data schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The schema ID for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDatasetRequestDto | CreateDatasetRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=create_dataset_error_mapper,
            request_options=request_options,
        )

    def delete_dataset(
        self, account_id: str, object_id: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDatasetErrorBody]:
        """Permanently removes a dataset and all its data

        Args:
            account_id: The Act-On account Id for the deletion request
            object_id: The Custom Object Id for the deletion request
            identifier: The custom object dataset Id or dataset name for the deletion request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_dataset_error_mapper,
            request_options=request_options,
        )

    def delete_ids(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        body: DeleteRecordsRequestDto | DeleteRecordsRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIdsErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for the deletion request
            object_id: The custom object schema Id for the deletion request
            identifier: The custom object dataset Id or name for the deletion request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}/ids"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteRecordsRequestDto | DeleteRecordsRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_ids_error_mapper,
            request_options=request_options,
        )

    def describe_dataset(
        self, account_id: str, object_id: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DescribeDatasetErrorBody]:
        """Returns detailed information about a dataset

        Args:
            account_id: The Act-On account Id
            object_id: The Custom Object Id
            identifier: The dataset ID or name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=describe_dataset_error_mapper,
            request_options=request_options,
        )

    def get_job_report(
        self, account_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetJobReportErrorBody]:
        """Returns a report for a completed job

        Args:
            account_id: The Act-On account Id for this request
            job_id: The custom object job Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/report/{jobId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("jobId", job_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=empty_response,
            error_mapper=get_job_report_error_mapper,
            request_options=request_options,
        )

    def get_job_status(
        self, account_id: str, job_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetJobStatusErrorBody]:
        """If complete and not successful, also retrieves the report download endpoint

        Args:
            account_id: The Act-On account Id for this request
            job_id: The custom object job Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/status/{jobId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("jobId", job_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=get_job_status_error_mapper,
            request_options=request_options,
        )

    def ingest_file(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        file: FileInput,
        *,
        ingest_mode: IngestModeOrStr | None = IngestMode.UPSERT,
        create_new_dataset: bool | None = False,
        abort_on_invalid_row: bool | None = False,
        description: str | None = None,
        file_type: str | None = "csv",
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], IngestFileErrorBody]:
        """Uploads and processes a data file for the specified dataset

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom ObjectId for this request
            identifier: The dataset ID or name
            file: Value sent with the request.
            ingest_mode: The ingest mode (UPSERT, REPLACE, or DELETE)
            create_new_dataset: Whether to create a new dataset
            abort_on_invalid_row: Whether to abort on invalid row
            description: Dataset description
            file_type: File type (csv or json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}/file"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            query_params=[
                param[IngestModeOrStr | None]("ingestMode", ingest_mode),
                param[bool | None]("createNewDataset", create_new_dataset),
                param[bool | None]("abortOnInvalidRow", abort_on_invalid_row),
                param[str | None]("description", description),
                param[str | None]("fileType", file_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(file_part("file", file)),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=ingest_file_error_mapper,
            request_options=request_options,
        )

    def ingest_json_stream(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        ingest_mode: str,
        abort_on_invalid_row: bool,
        *,
        description: str | None = None,
        create_new_dataset: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], IngestJsonStreamErrorBody]:
        """Processes a JSON data stream for the specified dataset

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom ObjectId for this request
            identifier: The dataset ID or name
            ingest_mode: The ingest mode (upsert, replace, or delete)
            abort_on_invalid_row: Whether to abort processing on invalid data
            description: Optional description for the dataset
            create_new_dataset: Whether to create a new dataset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}/json"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            query_params=[
                param[str]("ingestMode", ingest_mode),
                param[bool]("abortOnInvalidRow", abort_on_invalid_row),
                param[str | None]("description", description),
                param[bool | None]("createNewDataset", create_new_dataset),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=ingest_json_stream_error_mapper,
            request_options=request_options,
        )

    def list_all_datasets(
        self, account_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ListAllDatasetsErrorBody]:
        """Returns all datasets available for the account

        Args:
            account_id: The Act-On account Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/all"
            ),
            path_params=[param[str]("accountId", account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=list_all_datasets_error_mapper,
            request_options=request_options,
        )

    def list_datasets_by_schema_id(
        self, account_id: str, object_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ListDatasetsBySchemaIdErrorBody]:
        """Returns all datasets for a specific custom object schema

        Args:
            account_id: The Act-On account Id
            object_id: The schema Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/all"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=list_datasets_by_schema_id_error_mapper,
            request_options=request_options,
        )

    def update_dataset(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        body: UpdateDatasetRequestDto | UpdateDatasetRequestDtoDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDatasetErrorBody]:
        """Modifies metadata for an existing dataset

        Args:
            account_id: The Act-On account Id
            object_id: The Custom Object Id
            identifier: The dataset ID or name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDatasetRequestDto | UpdateDatasetRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_dataset_error_mapper,
            request_options=request_options,
        )

    def validate_file(
        self,
        account_id: str,
        object_id: str,
        file: FileInput,
        *,
        file_type: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ValidateFileErrorBody]:
        """Checks if a file is valid for the specified schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The schema Id for this request
            file: The file to validate.
            file_type: The type of file being ingested. Either csv or json. Default is csv.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/validate"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(file_part("file", file), param[str | None]("fileType", file_type)),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=validate_file_error_mapper,
            request_options=request_options,
        )


class AsyncCustomDataDatasetApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_dataset(
        self,
        account_id: str,
        object_id: str,
        body: CreateDatasetRequestDto | CreateDatasetRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CreateDatasetErrorBody]:
        """Creates an empty dataset for a specific Custom Data schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The schema ID for this request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateDatasetRequestDto | CreateDatasetRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=create_dataset_error_mapper,
            request_options=request_options,
        )

    async def delete_dataset(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteDatasetErrorBody]:
        """Permanently removes a dataset and all its data

        Args:
            account_id: The Act-On account Id for the deletion request
            object_id: The Custom Object Id for the deletion request
            identifier: The custom object dataset Id or dataset name for the deletion request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_dataset_error_mapper,
            request_options=request_options,
        )

    async def delete_ids(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        body: DeleteRecordsRequestDto | DeleteRecordsRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIdsErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            account_id: The Act-On account Id for the deletion request
            object_id: The custom object schema Id for the deletion request
            identifier: The custom object dataset Id or name for the deletion request
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}/ids"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteRecordsRequestDto | DeleteRecordsRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_ids_error_mapper,
            request_options=request_options,
        )

    async def describe_dataset(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DescribeDatasetErrorBody]:
        """Returns detailed information about a dataset

        Args:
            account_id: The Act-On account Id
            object_id: The Custom Object Id
            identifier: The dataset ID or name
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=describe_dataset_error_mapper,
            request_options=request_options,
        )

    async def get_job_report(
        self, account_id: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetJobReportErrorBody]:
        """Returns a report for a completed job

        Args:
            account_id: The Act-On account Id for this request
            job_id: The custom object job Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/report/{jobId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("jobId", job_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_empty_response,
            error_mapper=get_job_report_error_mapper,
            request_options=request_options,
        )

    async def get_job_status(
        self, account_id: str, job_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GetJobStatusErrorBody]:
        """If complete and not successful, also retrieves the report download endpoint

        Args:
            account_id: The Act-On account Id for this request
            job_id: The custom object job Id for this request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/status/{jobId}"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("jobId", job_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=get_job_status_error_mapper,
            request_options=request_options,
        )

    async def ingest_file(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        file: AsyncFileInput,
        *,
        ingest_mode: IngestModeOrStr | None = IngestMode.UPSERT,
        create_new_dataset: bool | None = False,
        abort_on_invalid_row: bool | None = False,
        description: str | None = None,
        file_type: str | None = "csv",
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], IngestFileErrorBody]:
        """Uploads and processes a data file for the specified dataset

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom ObjectId for this request
            identifier: The dataset ID or name
            file: Value sent with the request.
            ingest_mode: The ingest mode (UPSERT, REPLACE, or DELETE)
            create_new_dataset: Whether to create a new dataset
            abort_on_invalid_row: Whether to abort on invalid row
            description: Dataset description
            file_type: File type (csv or json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}/file"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            query_params=[
                param[IngestModeOrStr | None]("ingestMode", ingest_mode),
                param[bool | None]("createNewDataset", create_new_dataset),
                param[bool | None]("abortOnInvalidRow", abort_on_invalid_row),
                param[str | None]("description", description),
                param[str | None]("fileType", file_type),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(file_part("file", file)),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=ingest_file_error_mapper,
            request_options=request_options,
        )

    async def ingest_json_stream(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        ingest_mode: str,
        abort_on_invalid_row: bool,
        *,
        description: str | None = None,
        create_new_dataset: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], IngestJsonStreamErrorBody]:
        """Processes a JSON data stream for the specified dataset

        Args:
            account_id: The Act-On account Id for this request
            object_id: The Custom ObjectId for this request
            identifier: The dataset ID or name
            ingest_mode: The ingest mode (upsert, replace, or delete)
            abort_on_invalid_row: Whether to abort processing on invalid data
            description: Optional description for the dataset
            create_new_dataset: Whether to create a new dataset
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}/json"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            query_params=[
                param[str]("ingestMode", ingest_mode),
                param[bool]("abortOnInvalidRow", abort_on_invalid_row),
                param[str | None]("description", description),
                param[bool | None]("createNewDataset", create_new_dataset),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=ingest_json_stream_error_mapper,
            request_options=request_options,
        )

    async def list_all_datasets(
        self, account_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ListAllDatasetsErrorBody]:
        """Returns all datasets available for the account

        Args:
            account_id: The Act-On account Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/all"
            ),
            path_params=[param[str]("accountId", account_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=list_all_datasets_error_mapper,
            request_options=request_options,
        )

    async def list_datasets_by_schema_id(
        self, account_id: str, object_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ListDatasetsBySchemaIdErrorBody]:
        """Returns all datasets for a specific custom object schema

        Args:
            account_id: The Act-On account Id
            object_id: The schema Id
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/all"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=list_datasets_by_schema_id_error_mapper,
            request_options=request_options,
        )

    async def update_dataset(
        self,
        account_id: str,
        object_id: str,
        identifier: str,
        body: UpdateDatasetRequestDto | UpdateDatasetRequestDtoDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDatasetErrorBody]:
        """Modifies metadata for an existing dataset

        Args:
            account_id: The Act-On account Id
            object_id: The Custom Object Id
            identifier: The dataset ID or name
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/{identifier}"
            ),
            path_params=[
                param[str]("accountId", account_id),
                param[str]("objectId", object_id),
                param[str]("identifier", identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDatasetRequestDto | UpdateDatasetRequestDtoDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_dataset_error_mapper,
            request_options=request_options,
        )

    async def validate_file(
        self,
        account_id: str,
        object_id: str,
        file: AsyncFileInput,
        *,
        file_type: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ValidateFileErrorBody]:
        """Checks if a file is valid for the specified schema

        Args:
            account_id: The Act-On account Id for this request
            object_id: The schema Id for this request
            file: The file to validate.
            file_type: The type of file being ingested. Either csv or json. Default is csv.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_custom_objects_service_custom_data_dataset_api(
                "/v1/{accountId}/data/{objectId}/validate"
            ),
            path_params=[param[str]("accountId", account_id), param[str]("objectId", object_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=multipart_body(file_part("file", file), param[str | None]("fileType", file_type)),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=validate_file_error_mapper,
            request_options=request_options,
        )
