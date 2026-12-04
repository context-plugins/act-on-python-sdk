from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .source_new_custom_field import SourceNewCustomField, SourceNewCustomFieldDict


class NewCustomField(SdkBaseModel):
    source: Optional[SourceNewCustomField] = UNSET
    error_message: Optional[Any] = Field(default=UNSET, alias="errorMessage")
    status_code: int = Field(default=0, alias="statusCode")
    object_id: Optional[str] = Field(default=UNSET, alias="objectId")
    is_success: bool = Field(default=True, alias="isSuccess")


class NewCustomFieldDict(TypedDict):
    source: NotRequired[SourceNewCustomFieldDict]
    error_message: NotRequired[Any]
    status_code: NotRequired[int]
    object_id: NotRequired[str]
    is_success: NotRequired[bool]
