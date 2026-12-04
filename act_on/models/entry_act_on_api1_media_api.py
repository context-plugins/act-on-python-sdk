from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EntryActOnApi1MediaApi(SdkBaseModel):
    creation_time: int = 0
    size: Optional[str] = UNSET
    name: Optional[str] = UNSET
    id: Optional[str] = UNSET
    last_modified: Optional[str] = UNSET
    url: Optional[str] = UNSET


class EntryActOnApi1MediaApiDict(TypedDict):
    creation_time: NotRequired[int]
    size: NotRequired[str]
    name: NotRequired[str]
    id: NotRequired[str]
    last_modified: NotRequired[str]
    url: NotRequired[str]
