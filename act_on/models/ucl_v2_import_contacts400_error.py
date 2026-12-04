from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UclV2ImportContacts400Error(SdkBaseModel):
    errors: Optional[list[str]] = UNSET


class UclV2ImportContacts400ErrorDict(TypedDict):
    errors: NotRequired[list[str]]
