from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MediaReportViewsResponse(SdkBaseModel):
    known: bool = True
    recipient: Optional[str] = UNSET
    campaign: Optional[str] = UNSET
    action: Optional[str] = UNSET
    total_count: int = 0
    srcid: Optional[str] = UNSET
    cid: Optional[str] = UNSET
    tstamp: Optional[str] = UNSET


class Api1MediaReportViewsResponseDict(TypedDict):
    known: NotRequired[bool]
    recipient: NotRequired[str]
    campaign: NotRequired[str]
    action: NotRequired[str]
    total_count: NotRequired[int]
    srcid: NotRequired[str]
    cid: NotRequired[str]
    tstamp: NotRequired[str]
