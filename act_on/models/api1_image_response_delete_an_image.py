from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1ImageResponseDeleteAnImage(SdkBaseModel):
    status: Optional[str] = UNSET
    message: Optional[str] = UNSET


class Api1ImageResponseDeleteAnImageDict(TypedDict):
    status: NotRequired[str]
    message: NotRequired[str]
