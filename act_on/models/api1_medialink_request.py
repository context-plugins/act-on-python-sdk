from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MedialinkRequest(SdkBaseModel):
    url: Optional[str] = UNSET
    """Specify the source URL"""

    foldername: Optional[str] = UNSET
    """Specify the folder name you would like the media file added to"""

    name: Optional[str] = UNSET
    """Specify a name for the media link"""


class Api1MedialinkRequestDict(TypedDict):
    url: NotRequired[str]
    foldername: NotRequired[str]
    name: NotRequired[str]
