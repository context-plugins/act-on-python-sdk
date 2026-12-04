from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class Api1MediaRequest(SdkBaseModel):
    file: Optional[FileResponse] = Field(default=UNSET, alias="File")


class Api1MediaRequestDict(TypedDict):
    file: NotRequired[FileResponse]
