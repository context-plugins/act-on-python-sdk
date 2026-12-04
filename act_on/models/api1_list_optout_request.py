from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class Api1ListOptoutRequest(SdkBaseModel):
    file: Optional[FileResponse] = UNSET
    """A CSV format file to upload with one column containing emails only."""


class Api1ListOptoutRequestDict(TypedDict):
    file: NotRequired[FileResponse]
