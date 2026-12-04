from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel
from .enums.direction import Direction, DirectionOrStr


class SortFieldDto(SdkBaseModel):
    """Sort field configuration"""

    field: str
    """Field name to sort by. Must be prefixed with 'aoc.' for Act-On Contacts fields or 'co.' for custom object
    fields."""

    direction: DirectionOrStr = Direction.ASC
    """Sort direction"""


class SortFieldDtoDict(TypedDict):
    field: str
    direction: NotRequired[DirectionOrStr]
