from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeExpression(str, Enum):
    PROFILE = "profile"
    SYSTEM = "system"

    __str__ = str.__str__


TypeExpressionOrStr: TypeAlias = Annotated[TypeExpression | str, open_enum_validator(TypeExpression)]
