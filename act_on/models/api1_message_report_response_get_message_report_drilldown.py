from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MessageReportResponseGetMessageReportDrilldown(SdkBaseModel):
    offset: int = 0
    count: int = 0
    total_count: int = Field(default=0, alias="totalCount")
    result: Optional[list[Any]] = UNSET


class Api1MessageReportResponseGetMessageReportDrilldownDict(TypedDict):
    offset: NotRequired[int]
    count: NotRequired[int]
    total_count: NotRequired[int]
    result: NotRequired[list[Any]]
