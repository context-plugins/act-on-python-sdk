from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import SdkBaseModel


class IncomingTraffic(SdkBaseModel):
    default: int = Field(default=0, alias="Default")


class IncomingTrafficDict(TypedDict):
    default: NotRequired[int]
