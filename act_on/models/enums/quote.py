from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Quote(str, Enum):
    """An optional attribute to specify how text strings are identified. (QUOTE is for "double quote". SIMPLE_QUOTE is a
    'single quote'.)"""

    QUOTE = "QUOTE"
    SIMPLE_QUOTE = "SIMPLE_QUOTE"

    __str__ = str.__str__


QuoteOrStr: TypeAlias = Annotated[Quote | str, open_enum_validator(Quote)]
