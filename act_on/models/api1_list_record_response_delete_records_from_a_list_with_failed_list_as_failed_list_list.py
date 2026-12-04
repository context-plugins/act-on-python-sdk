from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .failed_list import FailedList, FailedListDict


class Api1ListRecordResponseDeleteRecordsFromAListWithFailedListAsFailedListList(SdkBaseModel):
    success_count: int = 0
    fail_count: int = 0
    failed_list: Optional[list[FailedList]] = Field(default=UNSET, alias="failedList")


class Api1ListRecordResponseDeleteRecordsFromAListWithFailedListAsFailedListListDict(TypedDict):
    success_count: NotRequired[int]
    fail_count: NotRequired[int]
    failed_list: NotRequired[list[FailedListDict]]
