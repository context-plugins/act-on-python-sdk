from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OtherSelector(str, Enum):
    """Selection strategy for joined data when duplicates exist. If not provided, defaults to 'last'"""

    FIRST = "first"
    LAST = "last"

    __str__ = str.__str__


OtherSelectorOrStr: TypeAlias = Annotated[OtherSelector | str, open_enum_validator(OtherSelector)]
