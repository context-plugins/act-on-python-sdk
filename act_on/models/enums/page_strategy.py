from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PageStrategy(str, Enum):
    """Pagination strategy to use. Defaults to OFFSET if not specified."""

    OFFSET = "OFFSET"
    CURSOR = "CURSOR"

    __str__ = str.__str__


PageStrategyOrStr: TypeAlias = Annotated[PageStrategy | str, open_enum_validator(PageStrategy)]
