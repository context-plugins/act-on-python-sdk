from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1ListRecordResponseDeleteRecordsFromAList(SdkBaseModel):
    success_count: int = 0
    fail_count: int = 0
    failed_list: Optional[list[Any]] = Field(default=UNSET, alias="failedList")


class Api1ListRecordResponseDeleteRecordsFromAListDict(TypedDict):
    success_count: NotRequired[int]
    fail_count: NotRequired[int]
    failed_list: NotRequired[list[Any]]
