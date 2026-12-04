from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Details(SdkBaseModel):
    status: Optional[str] = UNSET
    list_id: Optional[str] = Field(default=UNSET, alias="listId")
    append_count: int = Field(default=0, alias="appendCount")
    update_count: int = Field(default=0, alias="updateCount")
    failed_count: int = Field(default=0, alias="failedCount")
    rejected_count: int = Field(default=0, alias="rejectedCount")


class DetailsDict(TypedDict):
    status: NotRequired[str]
    list_id: NotRequired[str]
    append_count: NotRequired[int]
    update_count: NotRequired[int]
    failed_count: NotRequired[int]
    rejected_count: NotRequired[int]
