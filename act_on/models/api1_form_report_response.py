from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .result import Result, ResultDict


class Api1FormReportResponse(SdkBaseModel):
    count: int = 0
    result: Optional[list[Result]] = UNSET


class Api1FormReportResponseDict(TypedDict):
    count: NotRequired[int]
    result: NotRequired[list[ResultDict]]
