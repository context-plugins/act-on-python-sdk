from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .incoming_traffic import IncomingTraffic, IncomingTrafficDict


class Api1PageReportResponse(SdkBaseModel):
    unique_unknown_visits: int = 0
    total_visits: int = 0
    incoming_traffic: Optional[IncomingTraffic] = UNSET


class Api1PageReportResponseDict(TypedDict):
    unique_unknown_visits: NotRequired[int]
    total_visits: NotRequired[int]
    incoming_traffic: NotRequired[IncomingTrafficDict]
