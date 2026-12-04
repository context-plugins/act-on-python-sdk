from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition import Condition, ConditionDict
from .enums.type_expression import TypeExpressionOrStr


class Expression(SdkBaseModel):
    type_: Optional[TypeExpressionOrStr] = Field(default=UNSET, alias="type")
    id: Optional[str] = UNSET
    field: Optional[str] = UNSET
    condition: Optional[Condition] = UNSET


class ExpressionDict(TypedDict):
    type_: NotRequired[TypeExpressionOrStr]
    id: NotRequired[str]
    field: NotRequired[str]
    condition: NotRequired[ConditionDict]
