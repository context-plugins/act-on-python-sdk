from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1HeaderRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    """Name of Header"""

    html: Optional[str] = UNSET
    """Content of HTML version"""

    text: Optional[str] = UNSET
    """Content of plain text version"""


class Api1HeaderRequestDict(TypedDict):
    title: NotRequired[str]
    html: NotRequired[str]
    text: NotRequired[str]
