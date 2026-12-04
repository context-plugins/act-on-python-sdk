from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpsertContactPolicy(str, Enum):
    OLDEST_CONTACT = "OLDEST_CONTACT"
    NEWEST_CONTACT = "NEWEST_CONTACT"
    ADD_NEW_CONTACT = "ADD_NEW_CONTACT"
    ALL_CONTACTS = "ALL_CONTACTS"
    SKIP_EXISTING_CONTACT = "SKIP_EXISTING_CONTACT"
    SKIP_NEW_CONTACT = "SKIP_NEW_CONTACT"

    __str__ = str.__str__


UpsertContactPolicyOrStr: TypeAlias = Annotated[UpsertContactPolicy | str, open_enum_validator(UpsertContactPolicy)]
