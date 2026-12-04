from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1HeaderRequestAddAHeader(SdkBaseModel):
    title: Optional[str] = UNSET
    """Header Name"""

    html: Optional[str] = UNSET
    """Contents of HTML version of header"""

    text: Optional[str] = UNSET
    """Contents of plain text version of header"""


class Api1HeaderRequestAddAHeaderDict(TypedDict):
    title: NotRequired[str]
    html: NotRequired[str]
    text: NotRequired[str]
