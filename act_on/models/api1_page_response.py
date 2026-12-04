from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entry_act_on_api1_page_api import EntryActOnApi1PageApi, EntryActOnApi1PageApiDict


class Api1PageResponse(SdkBaseModel):
    entries: Optional[list[EntryActOnApi1PageApi]] = UNSET
    folder: Optional[str] = UNSET


class Api1PageResponseDict(TypedDict):
    entries: NotRequired[list[EntryActOnApi1PageApiDict]]
    folder: NotRequired[str]
