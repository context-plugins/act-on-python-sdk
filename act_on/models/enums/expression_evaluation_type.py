from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpressionEvaluationType(str, Enum):
    AND = "AND"
    OR = "OR"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


ExpressionEvaluationTypeOrStr: TypeAlias = Annotated[
    ExpressionEvaluationType | str, open_enum_validator(ExpressionEvaluationType)
]
