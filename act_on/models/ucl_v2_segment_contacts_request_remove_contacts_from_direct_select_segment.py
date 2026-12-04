from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegment(SdkBaseModel):
    add_string: Optional[list[str]] = Field(default=UNSET, alias="ADD STRING")


class UclV2SegmentContactsRequestRemoveContactsFromDirectSelectSegmentDict(TypedDict):
    add_string: NotRequired[list[str]]
