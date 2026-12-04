from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CreateContactMethod(str, Enum):
    EMAIL = "EMAIL"
    EXTERNAL_ID = "EXTERNAL_ID"

    __str__ = str.__str__


CreateContactMethodOrStr: TypeAlias = Annotated[CreateContactMethod | str, open_enum_validator(CreateContactMethod)]
