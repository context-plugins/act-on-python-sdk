from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceNewCustomField(SdkBaseModel):
    field_id: int = Field(default=0, alias="fieldId")
    column_index: int = Field(default=0, alias="columnIndex")
    name: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    standard_field_mapping: Optional[Any] = Field(default=UNSET, alias="standardFieldMapping")
    required: bool = True
    readonly: bool = True
    hidden: bool = True


class SourceNewCustomFieldDict(TypedDict):
    field_id: NotRequired[int]
    column_index: NotRequired[int]
    name: NotRequired[str]
    type_: NotRequired[str]
    standard_field_mapping: NotRequired[Any]
    required: NotRequired[bool]
    readonly: NotRequired[bool]
    hidden: NotRequired[bool]
