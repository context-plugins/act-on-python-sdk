from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Result(SdkBaseModel):
    source: Optional[str] = UNSET
    submits: int = 0
    unique: int = 0
    views: int = 0
    percent: int = 0
    non_submitters: Optional[str] = UNSET


class ResultDict(TypedDict):
    source: NotRequired[str]
    submits: NotRequired[int]
    unique: NotRequired[int]
    views: NotRequired[int]
    percent: NotRequired[int]
    non_submitters: NotRequired[str]
