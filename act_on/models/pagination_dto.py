from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.page_strategy import PageStrategyOrStr


class PaginationDto(SdkBaseModel):
    """Pagination information for data query requests"""

    page: Optional[int] = UNSET
    """Page number (0-based) for offset-based pagination"""

    size: Optional[int] = UNSET
    """Number of items per page"""

    next_page_token: Optional[str] = Field(default=UNSET, alias="nextPageToken")
    """Token for cursor-based pagination. Use null or omit for the first page."""

    page_strategy: Optional[PageStrategyOrStr] = Field(default=UNSET, alias="pageStrategy")
    """Pagination strategy to use. Defaults to OFFSET if not specified."""


class PaginationDtoDict(TypedDict):
    page: NotRequired[int]
    size: NotRequired[int]
    next_page_token: NotRequired[str]
    page_strategy: NotRequired[PageStrategyOrStr]
