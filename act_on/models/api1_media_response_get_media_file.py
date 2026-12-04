from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MediaResponseGetMediaFile(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    url: Optional[str] = UNSET
    target_url: Optional[str] = UNSET
    creation_time: int = 0
    last_modified: int = 0


class Api1MediaResponseGetMediaFileDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    url: NotRequired[str]
    target_url: NotRequired[str]
    creation_time: NotRequired[int]
    last_modified: NotRequired[int]
