from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.standard_field_mapping import StandardFieldMappingOrStr
from .enums.type import TypeOrStr


class UclV2SchemaFieldRequest(SdkBaseModel):
    name: str
    """The name of the column"""

    type_: TypeOrStr = Field(alias="type")
    """The type of the column"""

    standard_field_mapping: Optional[StandardFieldMappingOrStr] = Field(default=UNSET, alias="standardFieldMapping")
    """Include to select one of the standard contact fields"""

    required: Optional[bool] = UNSET
    hidden: Optional[bool] = UNSET
    readonly: Optional[bool] = UNSET


class UclV2SchemaFieldRequestDict(TypedDict):
    name: str
    type_: TypeOrStr
    standard_field_mapping: NotRequired[StandardFieldMappingOrStr]
    required: NotRequired[bool]
    hidden: NotRequired[bool]
    readonly: NotRequired[bool]
