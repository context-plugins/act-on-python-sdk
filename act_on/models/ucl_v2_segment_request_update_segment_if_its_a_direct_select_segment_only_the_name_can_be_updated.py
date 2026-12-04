from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdated(SdkBaseModel):
    filter: Optional[dict[str, Any]] = UNSET
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    parent_id: Optional[str] = Field(default=UNSET, alias="parentId")
    type_: Optional[str] = Field(default=UNSET, alias="type")


class UclV2SegmentRequestUpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedDict(TypedDict):
    filter: NotRequired[dict[str, Any]]
    id: NotRequired[str]
    name: NotRequired[str]
    parent_id: NotRequired[str]
    type_: NotRequired[str]
