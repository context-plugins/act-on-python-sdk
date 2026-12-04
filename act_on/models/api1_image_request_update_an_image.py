from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class Api1ImageRequestUpdateAnImage(SdkBaseModel):
    foldername: Optional[str] = UNSET
    """Specify the folder name you would like the image added. If the image does not exist in the specified folder a new
    image will be uploaded to the specified folder."""

    file: Optional[FileResponse] = UNSET
    ignorefolder: Optional[str] = UNSET
    """Do you want to ignore the foldername parameter? ("Y")"""


class Api1ImageRequestUpdateAnImageDict(TypedDict):
    foldername: NotRequired[str]
    file: NotRequired[FileResponse]
    ignorefolder: NotRequired[str]
