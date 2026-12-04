from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_ucl_v2_segment_response import SourceUclV2SegmentResponse, SourceUclV2SegmentResponseDict


class UclV2SegmentResponse(SdkBaseModel):
    source: Optional[SourceUclV2SegmentResponse] = UNSET
    error_message: Optional[Any] = Field(default=UNSET, alias="errorMessage")
    status_code: int = Field(default=0, alias="statusCode")
    object_id: Optional[Any] = Field(default=UNSET, alias="objectId")
    is_success: bool = Field(default=True, alias="isSuccess")


class UclV2SegmentResponseDict(TypedDict):
    source: NotRequired[SourceUclV2SegmentResponseDict]
    error_message: NotRequired[Any]
    status_code: NotRequired[int]
    object_id: NotRequired[Any]
    is_success: NotRequired[bool]
