from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.expression_evaluation_type import ExpressionEvaluationTypeOrStr
from .expression import Expression, ExpressionDict


class Filter(SdkBaseModel):
    type_: str = Field(alias="type")
    expression_evaluation_type: ExpressionEvaluationTypeOrStr = Field(alias="expressionEvaluationType")
    custom_boolean_expression: str = Field(default="NULL", alias="customBooleanExpression")
    expressions: Optional[list[Expression]] = UNSET


class FilterDict(TypedDict):
    type_: str
    expression_evaluation_type: ExpressionEvaluationTypeOrStr
    custom_boolean_expression: NotRequired[str]
    expressions: NotRequired[list[ExpressionDict]]
