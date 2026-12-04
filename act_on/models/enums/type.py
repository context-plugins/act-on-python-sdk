from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of the column"""

    BOOLEAN = "BOOLEAN"
    DATE = "DATE"
    DATETIME = "DATETIME"
    TEXT = "TEXT"
    NUMBER = "NUMBER"
    SCORE = "SCORE"
    EMAIL = "EMAIL"
    MULTI_TEXT = "MULTI-TEXT"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
