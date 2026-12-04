from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Delimiter(str, Enum):
    """An optional attribute to specify CSV delimiter (acknowledging that if you use something other than a comma, the
    file is no longer a CSV...)"""

    COMMA = "COMMA"
    SEMI_COLON = "SEMI_COLON"
    TAB = "TAB"

    __str__ = str.__str__


DelimiterOrStr: TypeAlias = Annotated[Delimiter | str, open_enum_validator(Delimiter)]
