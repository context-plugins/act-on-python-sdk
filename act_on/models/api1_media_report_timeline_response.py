from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MediaReportTimelineResponse(SdkBaseModel):
    date: Optional[str] = UNSET
    unique: int = 0
    total: int = 0
    known: int = 0
    unknown: int = 0


class Api1MediaReportTimelineResponseDict(TypedDict):
    date: NotRequired[str]
    unique: NotRequired[int]
    total: NotRequired[int]
    known: NotRequired[int]
    unknown: NotRequired[int]
