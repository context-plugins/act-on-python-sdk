from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RelationshipDefinitionDto(SdkBaseModel):
    name: Optional[str] = UNSET
    description: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    field_name: Optional[str] = Field(default=UNSET, alias="fieldName")
    field_value: Optional[str] = Field(default=UNSET, alias="fieldValue")
    other_object: Optional[str] = Field(default=UNSET, alias="otherObject")
    other_field_name: Optional[str] = Field(default=UNSET, alias="otherFieldName")
    other_field_value: Optional[str] = Field(default=UNSET, alias="otherFieldValue")
    properties: Optional[dict[str, str]] = UNSET


class RelationshipDefinitionDtoDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    type_: NotRequired[str]
    field_name: NotRequired[str]
    field_value: NotRequired[str]
    other_object: NotRequired[str]
    other_field_name: NotRequired[str]
    other_field_value: NotRequired[str]
    properties: NotRequired[dict[str, str]]
