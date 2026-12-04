from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class Api1MediaReportResponse(SdkBaseModel):
    total_known_views: int = 0
    total_unknown_views: int = 0
    unique_known_views: int = 0
    unique_unknown_views: int = 0
    total_messages: int = 0
    total_from_messages: int = 0
    unique_from_messages: int = 0


class Api1MediaReportResponseDict(TypedDict):
    total_known_views: NotRequired[int]
    total_unknown_views: NotRequired[int]
    unique_known_views: NotRequired[int]
    unique_unknown_views: NotRequired[int]
    total_messages: NotRequired[int]
    total_from_messages: NotRequired[int]
    unique_from_messages: NotRequired[int]
