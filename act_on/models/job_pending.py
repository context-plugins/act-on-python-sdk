from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class JobPending(SdkBaseModel):
    status: Optional[str] = UNSET


class JobPendingDict(TypedDict):
    status: NotRequired[str]
