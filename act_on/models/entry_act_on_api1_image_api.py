from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EntryActOnApi1ImageApi(SdkBaseModel):
    creation_time: Optional[str] = UNSET
    size: int = 0
    thumb: Optional[str] = UNSET
    name: Optional[str] = UNSET
    width: Optional[str] = UNSET
    id: Optional[str] = UNSET
    last_modified: Optional[str] = UNSET
    url: Optional[str] = UNSET
    height: Optional[str] = UNSET


class EntryActOnApi1ImageApiDict(TypedDict):
    creation_time: NotRequired[str]
    size: NotRequired[int]
    thumb: NotRequired[str]
    name: NotRequired[str]
    width: NotRequired[str]
    id: NotRequired[str]
    last_modified: NotRequired[str]
    url: NotRequired[str]
    height: NotRequired[str]
