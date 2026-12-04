from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1FormReport400ErrorGetFormReport(SdkBaseModel):
    error_code: int = Field(default=0, alias="errorCode")
    message: Optional[str] = UNSET


class Api1FormReport400ErrorGetFormReportDict(TypedDict):
    error_code: NotRequired[int]
    message: NotRequired[str]
