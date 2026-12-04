from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UclV2UclV2ImportContactsResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    key_point: Optional[str] = Field(default=UNSET, alias="keyPoint")


class UclV2UclV2ImportContactsResponseDict(TypedDict):
    status: NotRequired[str]
    key_point: NotRequired[str]
