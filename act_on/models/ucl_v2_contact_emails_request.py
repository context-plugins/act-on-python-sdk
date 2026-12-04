from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UclV2ContactEmailsRequest(SdkBaseModel):
    string: Optional[list[str]] = Field(default=UNSET, alias="STRING")


class UclV2ContactEmailsRequestDict(TypedDict):
    string: NotRequired[list[str]]
