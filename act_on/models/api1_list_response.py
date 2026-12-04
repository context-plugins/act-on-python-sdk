from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1ListResponse(SdkBaseModel):
    list_id: Optional[str] = Field(default=UNSET, alias="listId")
    offset: int = 0
    count: int = 0
    total_count: int = Field(default=0, alias="totalCount")
    email_column: int = Field(default=0, alias="emailColumn")
    headers: Optional[list[str]] = UNSET
    data: Optional[list[list[str]]] = UNSET


class Api1ListResponseDict(TypedDict):
    list_id: NotRequired[str]
    offset: NotRequired[int]
    count: NotRequired[int]
    total_count: NotRequired[int]
    email_column: NotRequired[int]
    headers: NotRequired[list[str]]
    data: NotRequired[list[list[str]]]
