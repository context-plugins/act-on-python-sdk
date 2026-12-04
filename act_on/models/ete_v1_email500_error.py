from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EteV1Email500Error(SdkBaseModel):
    error_name: Optional[str] = Field(default=UNSET, alias="errorName")
    message: Optional[str] = UNSET


class EteV1Email500ErrorDict(TypedDict):
    error_name: NotRequired[str]
    message: NotRequired[str]
