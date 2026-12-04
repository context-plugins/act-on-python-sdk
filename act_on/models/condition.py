from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Condition(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    comparison: Optional[str] = UNSET
    values: Optional[list[str]] = UNSET


class ConditionDict(TypedDict):
    type_: NotRequired[str]
    comparison: NotRequired[str]
    values: NotRequired[list[str]]
