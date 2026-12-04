from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_ucl_v2_segment_request import TypeUclV2SegmentRequestOrStr


class UclV2SegmentRequest(SdkBaseModel):
    name: str
    parent_id: str = Field(alias="parentId")
    """For top-level segments, set this to "l-unified-contacts"
    """

    type_: TypeUclV2SegmentRequestOrStr = Field(alias="type")
    """See "What's Next" for information on segmentation types."""

    filter: Optional[dict[str, Any]] = UNSET


class UclV2SegmentRequestDict(TypedDict):
    name: str
    parent_id: str
    type_: TypeUclV2SegmentRequestOrStr
    filter: NotRequired[dict[str, Any]]
