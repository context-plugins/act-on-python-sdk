from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entry import Entry, EntryDict


class Api1FormResponse(SdkBaseModel):
    entries: Optional[list[Entry]] = UNSET
    folder: Optional[str] = UNSET


class Api1FormResponseDict(TypedDict):
    entries: NotRequired[list[EntryDict]]
    folder: NotRequired[str]
