from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .result_act_on_api1_logo_api import ResultActOnApi1LogoApi, ResultActOnApi1LogoApiDict


class Api1LogoResponse(SdkBaseModel):
    offset: int = 0
    count: int = 0
    total_count: int = Field(default=0, alias="totalCount")
    result: Optional[list[ResultActOnApi1LogoApi]] = UNSET


class Api1LogoResponseDict(TypedDict):
    offset: NotRequired[int]
    count: NotRequired[int]
    total_count: NotRequired[int]
    result: NotRequired[list[ResultActOnApi1LogoApiDict]]
