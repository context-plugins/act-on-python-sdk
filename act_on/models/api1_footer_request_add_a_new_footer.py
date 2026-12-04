from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1FooterRequestAddANewFooter(SdkBaseModel):
    title: Optional[str] = UNSET
    """Name of footer"""

    html: Optional[str] = UNSET
    """Content of HTML version"""

    text: Optional[str] = UNSET
    """Content of plain text version"""


class Api1FooterRequestAddANewFooterDict(TypedDict):
    title: NotRequired[str]
    html: NotRequired[str]
    text: NotRequired[str]
