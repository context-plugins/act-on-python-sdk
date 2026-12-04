from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class Api1LogoRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Specify a name for the image"""

    alttext: Optional[str] = UNSET
    """Specify the alternative text for the image"""

    tooltip: Optional[str] = UNSET
    """Specify the text to display when hovering over the image"""

    targeturl: Optional[str] = UNSET
    """Specify the target URL for the image."""

    file: Optional[FileResponse] = UNSET
    """Attach the image file"""

    imagelink: Optional[str] = UNSET
    """Specify the link to the image file."""


class Api1LogoRequestDict(TypedDict):
    name: NotRequired[str]
    alttext: NotRequired[str]
    tooltip: NotRequired[str]
    targeturl: NotRequired[str]
    file: NotRequired[FileResponse]
    imagelink: NotRequired[str]
