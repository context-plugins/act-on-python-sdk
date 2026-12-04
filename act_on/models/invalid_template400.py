from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidTemplate400(SdkBaseModel):
    error_name: Optional[str] = Field(default=UNSET, alias="errorName")
    message: Optional[str] = UNSET


class InvalidTemplate400Dict(TypedDict):
    error_name: NotRequired[str]
    message: NotRequired[str]
