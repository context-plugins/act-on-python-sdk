from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BaseSelector(str, Enum):
    """Selection strategy for the base data when duplicates exist. If not provided, defaults to 'last'"""

    FIRST = "first"
    LAST = "last"

    __str__ = str.__str__


BaseSelectorOrStr: TypeAlias = Annotated[BaseSelector | str, open_enum_validator(BaseSelector)]
