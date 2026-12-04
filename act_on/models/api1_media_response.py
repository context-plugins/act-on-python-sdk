from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entry_act_on_api1_media_api import EntryActOnApi1MediaApi, EntryActOnApi1MediaApiDict


class Api1MediaResponse(SdkBaseModel):
    entries: Optional[list[EntryActOnApi1MediaApi]] = UNSET
    name: Optional[str] = UNSET


class Api1MediaResponseDict(TypedDict):
    entries: NotRequired[list[EntryActOnApi1MediaApiDict]]
    name: NotRequired[str]
