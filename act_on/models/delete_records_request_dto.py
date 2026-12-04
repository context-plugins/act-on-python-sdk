from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRecordsRequestDto(SdkBaseModel):
    """The record deletion details"""

    ids: Optional[str] = UNSET
    """One or more unique identifiers for the records to delete separated by comas"""

    first_id: Optional[str] = Field(default=UNSET, alias="firstId")
    """The first unique identifier for a range of records to delete"""

    last_id: Optional[str] = Field(default=UNSET, alias="lastId")
    """The last unique identifier for a range of records to delete"""


class DeleteRecordsRequestDtoDict(TypedDict):
    ids: NotRequired[str]
    first_id: NotRequired[str]
    last_id: NotRequired[str]
