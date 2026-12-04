from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entry_act_on_api1_image_api import EntryActOnApi1ImageApi, EntryActOnApi1ImageApiDict


class Api1ImageResponse(SdkBaseModel):
    entries: Optional[list[EntryActOnApi1ImageApi]] = UNSET
    name: Optional[str] = UNSET


class Api1ImageResponseDict(TypedDict):
    entries: NotRequired[list[EntryActOnApi1ImageApiDict]]
    name: NotRequired[str]
