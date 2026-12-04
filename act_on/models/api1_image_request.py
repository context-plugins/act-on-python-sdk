from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class Api1ImageRequest(SdkBaseModel):
    name: Optional[str] = UNSET
    """Specify a name for the image"""

    file: Optional[FileResponse] = UNSET
    foldername: Optional[str] = UNSET
    """Specify the foler name you would like the image to be added to"""


class Api1ImageRequestDict(TypedDict):
    name: NotRequired[str]
    file: NotRequired[FileResponse]
    foldername: NotRequired[str]
