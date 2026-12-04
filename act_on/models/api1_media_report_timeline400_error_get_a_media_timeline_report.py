from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MediaReportTimeline400ErrorGetAMediaTimelineReport(SdkBaseModel):
    error_code: int = Field(default=0, alias="errorCode")
    message: Optional[str] = UNSET


class Api1MediaReportTimeline400ErrorGetAMediaTimelineReportDict(TypedDict):
    error_code: NotRequired[int]
    message: NotRequired[str]
