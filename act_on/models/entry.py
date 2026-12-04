from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Entry(SdkBaseModel):
    creation_time: int = 0
    description: Optional[str] = UNSET
    modified: int = 0
    id: Optional[str] = UNSET
    title: Optional[str] = UNSET
    url: Optional[str] = UNSET


class EntryDict(TypedDict):
    creation_time: NotRequired[int]
    description: NotRequired[str]
    modified: NotRequired[int]
    id: NotRequired[str]
    title: NotRequired[str]
    url: NotRequired[str]
