from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IngestMode(str, Enum):
    UPSERT = "UPSERT"
    REPLACE = "REPLACE"
    DELETE = "DELETE"
    DELETE_DATASET = "DELETE_DATASET"

    __str__ = str.__str__


IngestModeOrStr: TypeAlias = Annotated[IngestMode | str, open_enum_validator(IngestMode)]
