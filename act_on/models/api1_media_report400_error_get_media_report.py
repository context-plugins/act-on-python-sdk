from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MediaReport400ErrorGetMediaReport(SdkBaseModel):
    error_code: int = Field(default=0, alias="errorCode")
    message: Optional[str] = UNSET


class Api1MediaReport400ErrorGetMediaReportDict(TypedDict):
    error_code: NotRequired[int]
    message: NotRequired[str]
