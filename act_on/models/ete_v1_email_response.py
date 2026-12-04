from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EteV1EmailResponse(SdkBaseModel):
    success: bool = True
    message: Optional[str] = UNSET
    suppressed_recipients: Optional[list[Any]] = Field(default=UNSET, alias="suppressedRecipients")


class EteV1EmailResponseDict(TypedDict):
    success: NotRequired[bool]
    message: NotRequired[str]
    suppressed_recipients: NotRequired[list[Any]]
