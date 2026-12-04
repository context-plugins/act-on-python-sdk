from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data import Data, DataDict


class UclV2ImportContactsResponse(SdkBaseModel):
    data: Optional[Data] = UNSET


class UclV2ImportContactsResponseDict(TypedDict):
    data: NotRequired[DataDict]
