from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeUclV2SegmentRequest(str, Enum):
    """See "What's Next" for information on segmentation types."""

    DIRECT_SELECT = "DIRECT_SELECT"
    QUERY = "QUERY"
    SEARCH = "SEARCH"

    __str__ = str.__str__


TypeUclV2SegmentRequestOrStr: TypeAlias = Annotated[
    TypeUclV2SegmentRequest | str, open_enum_validator(TypeUclV2SegmentRequest)
]
