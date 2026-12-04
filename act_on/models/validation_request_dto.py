from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class ValidationRequestDto(SdkBaseModel):
    """The validation request details"""

    file: FileResponse
    """The file to validate."""

    file_type: Optional[str] = Field(default=UNSET, alias="fileType")
    """The type of file being ingested. Either csv or json. Default is csv."""


class ValidationRequestDtoDict(TypedDict):
    file: FileResponse
    file_type: NotRequired[str]
