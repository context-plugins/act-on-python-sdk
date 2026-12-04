from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FailedList(SdkBaseModel):
    id: Optional[str] = UNSET
    reason: Optional[str] = UNSET


class FailedListDict(TypedDict):
    id: NotRequired[str]
    reason: NotRequired[str]
