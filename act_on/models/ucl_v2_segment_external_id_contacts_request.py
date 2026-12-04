from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UclV2SegmentExternalIdContactsRequest(SdkBaseModel):
    object_: Optional[list[Any]] = Field(default=UNSET, alias="OBJECT")


class UclV2SegmentExternalIdContactsRequestDict(TypedDict):
    object_: NotRequired[list[Any]]
