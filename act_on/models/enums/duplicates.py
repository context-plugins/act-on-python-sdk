from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Duplicates(str, Enum):
    """Strategy for handling duplicates. If not provided, defaults to 'noJoinFieldsDuplicates for Custom Objects with
    'one-to-one' relationship and 'noActOnContactsJoinFieldsDuplicates' for 'one-to-many' relationship"""

    ALLOW = "allow"
    NO_OTHER_JOIN_FIELDS_DUPLICATES = "noOtherJoinFieldsDuplicates"
    NO_BASE_JOIN_FIELDS_DUPLICATES = "noBaseJoinFieldsDuplicates"
    NO_JOIN_FIELDS_DUPLICATES = "noJoinFieldsDuplicates"

    __str__ = str.__str__


DuplicatesOrStr: TypeAlias = Annotated[Duplicates | str, open_enum_validator(Duplicates)]
