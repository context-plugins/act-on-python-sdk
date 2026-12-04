from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UclV2SegmentContactsRequest(SdkBaseModel):
    raw_body: Optional[list[str]] = Field(default=UNSET, alias="RAW_BODY")
    """Array of UCL contact IDs"""


class UclV2SegmentContactsRequestDict(TypedDict):
    raw_body: NotRequired[list[str]]
