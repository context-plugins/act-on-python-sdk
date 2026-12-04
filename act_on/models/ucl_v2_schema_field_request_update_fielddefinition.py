from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class UclV2SchemaFieldRequestUpdateFielddefinition(SdkBaseModel):
    column_index: Optional[int] = Field(default=UNSET, alias="columnIndex")
    field_id: Optional[int] = Field(default=UNSET, alias="fieldId")
    hidden: Optional[bool] = UNSET
    name: str
    """The name of the column"""

    readonly: Optional[bool] = UNSET
    required: Optional[bool] = UNSET
    standard_field_mapping: Optional[str] = Field(default=UNSET, alias="standardFieldMapping")
    type_: TypeOrStr = Field(alias="type")
    """The type of the column"""


class UclV2SchemaFieldRequestUpdateFielddefinitionDict(TypedDict):
    column_index: NotRequired[int]
    field_id: NotRequired[int]
    hidden: NotRequired[bool]
    name: str
    readonly: NotRequired[bool]
    required: NotRequired[bool]
    standard_field_mapping: NotRequired[str]
    type_: TypeOrStr
