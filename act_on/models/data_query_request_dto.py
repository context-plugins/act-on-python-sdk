from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .join_strategy_dto_data_query_request_dto import (
    JoinStrategyDtoDataQueryRequestDto,
    JoinStrategyDtoDataQueryRequestDtoDict,
)
from .pagination_dto_data_query_request_dto import (
    PaginationDtoDataQueryRequestDto,
    PaginationDtoDataQueryRequestDtoDict,
)
from .sort_field_dto import SortFieldDto, SortFieldDtoDict


class DataQueryRequestDto(SdkBaseModel):
    """The data query specification"""

    other_object: Optional[str] = Field(default=UNSET, alias="otherObject")
    """Locator of the other data source to join with."""

    other_dataset: Optional[str] = Field(default=UNSET, alias="otherDataset")
    """Optional locator (id, name) of the other data source dataset (if Custom Object) to join with."""

    select_fields: Optional[list[str]] = Field(default=UNSET, alias="selectFields")
    """List of fields to select. Must be prefixed with 'aoc.' for Act-On Contacts fields or 'co.' for custom object
    fields. Use 'aoc.*' or 'co.*' to select all fields from respective source."""

    page: Optional[int] = UNSET
    """Page number (0-based). DEPRECATED: Use pagination object instead."""

    size: Optional[int] = UNSET
    """Number of items per page. DEPRECATED: Use pagination object instead."""

    pagination: Optional[PaginationDtoDataQueryRequestDto] = UNSET
    """Pagination information supporting both offset and cursor-based pagination"""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """Sort by field. Reference Act-On Contacts fields by the prefix ``aoc.`` if they overlap with custom object fields.
    DEPRECATED: Use sortFields instead for multiple field sorting."""

    sort_by_direction: Optional[str] = Field(default=UNSET, alias="sortByDirection")
    """Sort direction. Either ``asc`` or ``desc``. If anything else no sorting will be applied. DEPRECATED: Use
    sortFields instead for multiple field sorting."""

    sort_fields: Optional[list[SortFieldDto]] = Field(default=UNSET, alias="sortFields")
    """List of fields to sort by with their directions. Takes precedence over sortBy/sortByDirection. Each field must be
    prefixed with 'aoc.' for Act-On Contacts fields or 'co.' for custom object fields."""

    filter_expression: Optional[str] = Field(default=UNSET, alias="filterExpression")
    """Filter expression."""

    join_strategy: Optional[JoinStrategyDtoDataQueryRequestDto] = Field(default=UNSET, alias="joinStrategy")
    """Join strategy."""

    search_term: Optional[str] = Field(default=UNSET, alias="searchTerm")
    """Search term."""

    datetime_fields_timezone: Optional[str] = Field(default=UNSET, alias="datetimeFieldsTimezone")
    """Override timezone for all DATETIME fields in the query. Must be a valid timezone identifier (e.g., 'US/Eastern',
    'Europe/London', 'UTC'). If specified, this overrides both account-level and field-level timezone settings."""


class DataQueryRequestDtoDict(TypedDict):
    other_object: NotRequired[str]
    other_dataset: NotRequired[str]
    select_fields: NotRequired[list[str]]
    page: NotRequired[int]
    size: NotRequired[int]
    pagination: NotRequired[PaginationDtoDataQueryRequestDtoDict]
    sort_by: NotRequired[str]
    sort_by_direction: NotRequired[str]
    sort_fields: NotRequired[list[SortFieldDtoDict]]
    filter_expression: NotRequired[str]
    join_strategy: NotRequired[JoinStrategyDtoDataQueryRequestDtoDict]
    search_term: NotRequired[str]
    datetime_fields_timezone: NotRequired[str]
