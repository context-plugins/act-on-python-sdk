from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .msgresult import Msgresult, MsgresultDict


class Api1MessageResponse(SdkBaseModel):
    count: int = 0
    total_count: int = Field(default=0, alias="totalCount")
    offset: int = 0
    msgresult: Optional[list[Msgresult]] = UNSET
    id: int = 0


class Api1MessageResponseDict(TypedDict):
    count: NotRequired[int]
    total_count: NotRequired[int]
    offset: NotRequired[int]
    msgresult: NotRequired[list[MsgresultDict]]
    id: NotRequired[int]
