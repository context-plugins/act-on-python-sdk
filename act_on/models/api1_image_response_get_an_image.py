from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1ImageResponseGetAnImage(SdkBaseModel):
    id: Optional[str] = UNSET
    image_url: Optional[str] = UNSET
    thumb_url: Optional[str] = UNSET
    size: int = 0
    last_modified: int = 0
    creation_time: int = 0
    display_name: Optional[str] = UNSET
    folder_name: Optional[str] = UNSET
    version: int = 0


class Api1ImageResponseGetAnImageDict(TypedDict):
    id: NotRequired[str]
    image_url: NotRequired[str]
    thumb_url: NotRequired[str]
    size: NotRequired[int]
    last_modified: NotRequired[int]
    creation_time: NotRequired[int]
    display_name: NotRequired[str]
    folder_name: NotRequired[str]
    version: NotRequired[int]
