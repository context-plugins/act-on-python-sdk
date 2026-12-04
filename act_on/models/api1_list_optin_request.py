from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class Api1ListOptinRequest(SdkBaseModel):
    file: Optional[FileResponse] = UNSET
    """A CSV file to upload with one column containing emails only."""


class Api1ListOptinRequestDict(TypedDict):
    file: NotRequired[FileResponse]
