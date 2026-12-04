from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..invalid_template400 import InvalidTemplate400, InvalidTemplate400Dict
from ..suppressed400 import Suppressed400, Suppressed400Dict

EteV1EmailResponseEteRequest: TypeAlias = Annotated[
    InvalidTemplate400 | Suppressed400 | Unknown, Field(union_mode="left_to_right")
]

EteV1EmailResponseEteRequestDict: TypeAlias = InvalidTemplate400Dict | Suppressed400Dict
