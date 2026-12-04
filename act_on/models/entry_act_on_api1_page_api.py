from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EntryActOnApi1PageApi(SdkBaseModel):
    creation_time: Optional[str] = UNSET
    modified: Optional[str] = UNSET
    id: Optional[str] = UNSET
    title: Optional[str] = UNSET
    url: Optional[str] = UNSET


class EntryActOnApi1PageApiDict(TypedDict):
    creation_time: NotRequired[str]
    modified: NotRequired[str]
    id: NotRequired[str]
    title: NotRequired[str]
    url: NotRequired[str]
