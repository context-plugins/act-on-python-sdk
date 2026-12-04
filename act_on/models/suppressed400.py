from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Suppressed400(SdkBaseModel):
    success: bool = True
    message: Optional[str] = UNSET
    suppressed_recipients: Optional[list[str]] = Field(default=UNSET, alias="suppressedRecipients")


class Suppressed400Dict(TypedDict):
    success: NotRequired[bool]
    message: NotRequired[str]
    suppressed_recipients: NotRequired[list[str]]
