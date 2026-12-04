from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MergeStrategy(str, Enum):
    """The merge strategy to use for the import"""

    EMAIL = "EMAIL"
    EXTERNAL_ID = "EXTERNAL_ID"

    __str__ = str.__str__


MergeStrategyOrStr: TypeAlias = Annotated[MergeStrategy | str, open_enum_validator(MergeStrategy)]
